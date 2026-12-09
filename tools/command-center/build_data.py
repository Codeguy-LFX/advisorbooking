#!/usr/bin/env python3
"""Advisor Booking Command Center: pull facts, READ ONLY, and write data.json.

Sources
  GoHighLevel  services.leadconnectorhq.com, sub-account key injected by the session proxy
               (send the literal word proxy-injected; never put a real key in this file).
  Gmail        optional. The Apps Script bridge in gmail-bridge/ (POST, read only).
               Set GMAIL_BRIDGE_URL and GMAIL_BRIDGE_KEY in the environment of the command.

Usage
  python3 -I build_data.py --out DIR [--drafts drafts.json]

Every request here is a GET, except the Gmail bridge POST, which only reads mail.
Nothing is created, updated, moved or deleted anywhere.
"""
import argparse, datetime as dt, html, json, os, re, subprocess, sys  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "config.json")))
for _x in filter(None, (os.environ.get("CC_INTERNAL") or "").split(",")):
    _x = _x.strip().lower()
    (CFG["internalEmails"] if "@" in _x else CFG["internalPhones"]).append(_x if "@" in _x else re.sub(r"[^\d+]", "", _x))
GHL = "https://services.leadconnectorhq.com"
LOC = CFG["locationId"]
NOW = dt.datetime.now(dt.timezone.utc)

STOP_RE = re.compile(r"\b(stop|unsubscribe|remove me|take me off|opt ?out|do not (?:contact|email|text) me|don'?t (?:contact|email|text) me|not interested|quit|cancel)\b", re.I)
AUTO_REPLY_RE = re.compile(r"(?i)(^(automatic reply|auto(matic)?[- ]?reply|autoreply|out of (the )?office|ooo\b)|\b(i will be|i am|i'm) (out of the office|away|traveling)\b|limited access to (my )?email|will respond (to your email )?(when|upon) (i|my) return)")
AUTO_SUBJ_RE = re.compile(r"^(invitation|updated invitation|cancell?ed|accepted|declined|new ab lead|your call is confirmed|here is why you may want)", re.I)
AUTO_SOURCES = {"workflow", "campaign", "bulk_actions", "bulk_action", "automation", "trigger_link", "review_request"}


def curl(args):
    r = subprocess.run(["curl", "-sS", "-m", "40"] + args, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[:300])
    return r.stdout


def ghl(path, version="2021-07-28"):
    out = curl(["-H", "Authorization: Bearer proxy-injected", "-H", f"Version: {version}",
                "-H", "Accept: application/json", GHL + path])
    d = json.loads(out)
    if isinstance(d, dict) and d.get("statusCode") in (401, 403):
        raise RuntimeError(f"GoHighLevel refused {path.split('?')[0]}: {d.get('message')}")
    return d


def ts(v):
    """GHL dates come as ISO strings or epoch milliseconds."""
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)) or (isinstance(v, str) and v.isdigit()):
        return dt.datetime.fromtimestamp(int(v) / 1000, dt.timezone.utc)
    try:
        t = dt.datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def plain(body):
    t = re.sub(r"(?is)<(script|style).*?</\1>", "", body or "")
    t = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</li>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", t)).strip()


SIG_CUT = re.compile(r"(?i)^(--\s*$|thank you,?$|thanks,?$|best( regards)?,?$|regards,?$|sent from my|this e-?mail|confidentiality notice|important notice|the statements contained herein|follow me on|p\.?s\.?\b|\[cid:|<https?://|https?://)")
SIG_LINE = re.compile(r"(\b\d{3}[\s.)-]+\d{3}[\s.-]\d{4}\b|@|\b(CFP|CFA|CPA|CRPC|ChFC|CLU|AIF|LLC|Inc\.?|Partners?|Advisors?|Planners?|Financial|Wealth|Capital|President|Principal|Founder|Managing|Director|Suite|Road|Street|Ave)\b)")
NAME_LINE = re.compile(r"^[A-Z][a-zA-Z.'-]*(\s+[A-Z][a-zA-Z.'-]*\.?){1,3},?$")
WROTE_RE = re.compile(r"(?s)(\bOn (Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*,? .{0,220}?wrote:|-{2,} ?Original Message|\bFrom: .{0,200}?Sent: )")


def own_words(text):
    """The writer's own words: drop quoted history, then stop at the signature block."""
    t = WROTE_RE.split(text or "")[0]
    t = t.split("\n\n")[0] if "\n\n" in t.strip() else t
    keep = []
    for l in (x.strip() for x in t.splitlines()):
        if not l or l.startswith(">"):
            continue
        if keep and (SIG_CUT.match(l) or SIG_LINE.search(l) or NAME_LINE.match(l)):
            break
        if not keep and SIG_CUT.match(l):
            break
        keep.append(l)
    out = " ".join(keep).strip()
    out = re.sub(r"\[(?:cid:)?[^\]]*\.(?:png|jpe?g|gif|pdf|docx?|xlsx?)\]", "", out, flags=re.I).strip()
    if out and len(out) < 160 and re.search(r"\b(CFP|CFA|CPA|CRPC|ChFC|CLU|AIF|PARTNER|ADVISOR|Partner|Advisor|Office:|Suite)\b|®|\d{3}[.\s-]\d{3}[.\s-]\d{4}", out) \
            and not re.search(r"[a-z]{3,}[.?!](\s|$)", out):
        return ""  # only a signature block, no message
    out = re.sub(r"\[?<?https?://\S+>?\]?", "", out)
    return re.sub(r"\s{2,}", " ", out).strip()


QUOTE_RE = re.compile(r"On (?P<when>[A-Z][a-z]{2}, [A-Z][a-z]{2} \d{1,2}, \d{4} at \d{1,2}:\d{2}\s?[AP]M)[^\n]*?(?:&lt;|<)(?P<email>[^>&\s]+@[^>&\s]+)(?:&gt;|>)\s*wrote:\s*\n(?P<body>.*)", re.S)


def quoted_inbound(text_with_breaks, tzname):
    """Their words, as quoted at the bottom of an email we sent. Returns (iso_date, email, words)."""
    m = QUOTE_RE.search(text_with_breaks)
    if not m:
        return None
    try:
        from zoneinfo import ZoneInfo
        when = dt.datetime.strptime(m.group("when").replace(" ", " "), "%a, %b %d, %Y at %I:%M %p").replace(tzinfo=ZoneInfo(tzname))
    except Exception:
        when = None
    words = own_words(m.group("body"))
    return (when, m.group("email").lower(), words)


def is_internal(contact):
    em = (contact.get("email") or "").lower()
    ph = re.sub(r"[^\d+]", "", contact.get("phone") or "")
    if em and (em in CFG["internalEmails"] or any(em.endswith("@" + d) for d in CFG["internalEmailDomains"])):
        return True
    if em.startswith("nick+"):
        return True
    return bool(ph) and ph in CFG["internalPhones"]


def all_pages(path, key, limit=100, max_pages=100):
    out, page = [], 1
    while page <= max_pages:
        sep = "&" if "?" in path else "?"
        d = ghl(f"{path}{sep}limit={limit}&page={page}")
        rows = d.get(key, [])
        out += rows
        if len(rows) < limit:
            break
        page += 1
    return out


def gmail_bridge(emails):
    url, key = os.environ.get("GMAIL_BRIDGE_URL"), os.environ.get("GMAIL_BRIDGE_KEY")
    if not (url and key):
        return None, "not set up yet (GMAIL_BRIDGE_URL and GMAIL_BRIDGE_KEY are empty)"
    payload = json.dumps({"key": key, "emails": emails, "days": CFG["gmailBridgeDays"]})
    try:
        out = curl(["-L", "-H", "Content-Type: application/json", "--data-binary", payload, url])
        d = json.loads(out)
    except Exception as e:
        return None, f"bridge call failed: {e}"
    if not d.get("ok"):
        return None, f"bridge said: {d.get('error')}"
    return d, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--drafts")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    notes = []

    # ---------- GoHighLevel ----------
    loc = ghl(f"/locations/{LOC}").get("location", {})
    tzname = loc.get("timezone") or CFG["ownerTimezone"]
    contacts = all_pages(f"/contacts/?locationId={LOC}", "contacts")
    pipes = ghl(f"/opportunities/pipelines?locationId={LOC}").get("pipelines", [])
    stage_name = {s["id"]: (p["name"], s["name"]) for p in pipes for s in p.get("stages", [])}
    opps = all_pages(f"/opportunities/search?location_id={LOC}", "opportunities")
    convs, after = [], None
    for _ in range(50):
        q = f"/conversations/search?locationId={LOC}&limit=100&sort=desc&sortBy=last_message_date" + (f"&startAfterDate={after}" if after else "")
        rows = ghl(q).get("conversations", [])
        convs += rows
        if len(rows) < 100:
            break
        after = rows[-1].get("lastMessageDate")

    msgs_by_contact = {}
    for c in convs:
        d = ghl(f"/conversations/{c['id']}/messages?limit=100", version="2021-04-15").get("messages", {})
        for m in (d.get("messages", []) if isinstance(d, dict) else []):
            msgs_by_contact.setdefault(c.get("contactId"), []).append(m)

    opp_by_contact = {}
    for o in opps:
        opp_by_contact.setdefault(o.get("contactId"), []).append(o)

    cf_names = {f["id"]: f["name"] for f in ghl(f"/locations/{LOC}/customFields").get("customFields", [])}

    def fields(c):
        out = {}
        for f in c.get("customFields") or c.get("customField") or []:
            v = f.get("value")
            out[cf_names.get(f.get("id"), f.get("id"))] = v[0] if isinstance(v, list) and len(v) == 1 else v
        return out

    prospects = [c for c in contacts if not is_internal(c)]
    emails = sorted({(c.get("email") or "").lower() for c in prospects if c.get("email")})

    # ---------- Gmail (optional) ----------
    gm, gm_err = gmail_bridge(emails)
    gmail_by_email = {}
    if gm:
        for t in gm.get("threads", []):
            for e in t.get("participants", []):
                gmail_by_email.setdefault(e.lower(), []).append(t)
    else:
        notes.append(f"Gmail: {gm_err}. Their replies that only live in Gmail are not counted.")

    people = []
    for c in prospects:
        cid, em = c.get("id"), (c.get("email") or "").lower()
        events = []  # (when, direction, channel, words, source)
        auto_last = None
        gmail_calls = []
        quoted = []
        for m in msgs_by_contact.get(cid, []):
            mt, src = m.get("messageType", ""), (m.get("source") or "").lower()
            if mt.startswith("TYPE_ACTIVITY"):
                continue
            when = ts(m.get("dateAdded"))
            body_html = m.get("body") or ""
            if mt == "TYPE_EMAIL" and not body_html:
                ids = ((m.get("meta") or {}).get("email") or {}).get("messageIds") or []
                if ids:
                    em_d = ghl(f"/conversations/messages/email/{ids[0]}")
                    body_html = (em_d.get("emailMessage") or em_d).get("body") or ""
                    subj = (em_d.get("emailMessage") or em_d).get("subject") or ""
                else:
                    subj = ""
            else:
                subj = m.get("subject") or ""
            m["_subject"], m["_body"] = subj, body_html
            automated = src in AUTO_SOURCES or bool(AUTO_SUBJ_RE.match(subj or "")) or (
                m.get("direction") == "inbound" and bool(AUTO_REPLY_RE.search((subj or "") + "\n" + plain(body_html)[:400])))
            text = plain(re.sub(r"(?i)<br\s*/?>", "\n", body_html))
            if m.get("direction") == "outbound" and mt == "TYPE_EMAIL":
                q = quoted_inbound(text, tzname)
                if q and q[1] == em:
                    quoted.append(q)
            if automated:
                if when and (not auto_last or when > auto_last):
                    auto_last = when
                continue
            events.append((when, m.get("direction"), mt.replace("TYPE_", "").lower(), own_words(text), "GoHighLevel", subj))
        for q in quoted:  # their message, seen only as a quote inside our reply
            events.append((q[0], "inbound", "email", q[2], "GoHighLevel (quoted in your reply)", ""))
        for t in gmail_by_email.get(em, []):
            for gi, gmsg in enumerate(t.get("messages", [])):
                when = ts(gmsg.get("date"))
                sender = (gmsg.get("from") or "").lower()
                # Decide from the sender address itself; the bridge's own fromMe flag is not trusted.
                direction = "outbound" if any(("@" + d) in sender for d in CFG["internalEmailDomains"]) else "inbound"
                if any(e[0] and when and abs((e[0] - when).total_seconds()) < 180 and e[1] == direction for e in events):
                    continue
                tsubj = t.get("subject") or ""
                cal_thread = re.match(r"(?i)^(re: )?(accepted|invitation|updated invitation|declined|tentatively accepted|canceled|cancelled)\b.*\bnick\b", tsubj)
                meet_invite = re.search(r"(?i)inviting you to a scheduled zoom meeting|join zoom meeting|join with google meet|microsoft teams meeting", (gmsg.get("body") or "")[:600])
                if gi == 0 and (cal_thread or meet_invite):
                    if not any(c.get("when", "")[:10] == (when.isoformat()[:10] if when else "") for c in gmail_calls):
                        gmail_calls.append({"when": when.isoformat()[:10] if when else "", "source": "calendar invite in email",
                                            "status": "declined" if re.match(r"(?i)^(re: )?(declined|canceled|cancelled)", tsubj) else "booked"})
                    if when and (not auto_last or when > auto_last):
                        auto_last = when
                    continue
                if direction == "inbound" and AUTO_REPLY_RE.search(tsubj + "\n" + (gmsg.get("body") or "")[:400]):
                    continue
                events.append((when, direction, "email", own_words(gmsg.get("body") or ""), "Gmail", t.get("subject") or ""))
        events = [e for e in events if e[0]]
        events.sort(key=lambda e: e[0])
        last = events[-1] if events else None
        last_in = next((e for e in reversed(events) if e[1] == "inbound" and (e[3] or "").strip()), None)
        stop_hit = next((e for e in events if e[1] == "inbound" and STOP_RE.search(e[3] or "")), None)
        o = sorted(opp_by_contact.get(cid, []), key=lambda x: x.get("monetaryValue") or 0, reverse=True)
        open_o = [x for x in o if x.get("status") == "open"]
        fx = fields(c)
        try:
            notes = [n.get("body", "") for n in ghl(f"/contacts/{cid}/notes").get("notes", []) if n.get("body")]
            tasks = [t.get("title", "") for t in ghl(f"/contacts/{cid}/tasks").get("tasks", []) if not t.get("completed")]
        except Exception:
            notes, tasks = None, None
        calls = []
        if fx.get("iclosed_call_id") or fx.get("event_start_time") or "meeting booked" in [t.lower() for t in (c.get("tags") or [])]:
            calls.append({"when": str(fx.get("event_start_time") or "")[:25], "source": "iClosed booking in GoHighLevel",
                          "status": str(fx.get("call_status") or fx.get("Call Outcome") or "booked")})
        for m in msgs_by_contact.get(cid, []):
            subj = m.get("_subject") or m.get("subject") or ""
            if re.match(r"(?i)^(accepted|invitation): .*\bx nick\b|^accepted: .*nick", subj):
                calls.append({"when": (m.get("dateAdded") or "")[:10], "source": "calendar invite in email", "status": "booked"})
                break
        for gc in gmail_calls:
            if not any(x["when"][:10] == gc["when"] for x in calls):
                calls.append(gc)
        calls = [x for x in calls if x["status"] != "declined"]
        name = " ".join(x for x in [c.get("firstName"), c.get("lastName")] if x) or c.get("contactName") or ""
        if "@" in name:
            name = ""
        if name and name == name.lower():
            name = " ".join(w[:1].upper() + w[1:] for w in name.split())
        domain = em.split("@")[-1] if "@" in em else ""
        people.append({
            "id": cid,
            "name": name or "not in CRM",
            "email": c.get("email") or "",
            "phone": c.get("phone") or "",
            "domain": domain,
            "timezone": c.get("timezone") or "",
            "tags": c.get("tags") or [],
            "dnd": bool(c.get("dnd")),
            "added": (c.get("dateAdded") or "")[:10],
            "dealValue": (open_o[0].get("monetaryValue") if open_o else None),
            "stage": (" / ".join(stage_name.get(open_o[0].get("pipelineStageId"), ("?", "?"))) if open_o else None),
            "lastContact": last[0].isoformat() if last else None,
            "daysQuiet": (NOW - last[0]).days if last else None,
            "spokeLast": ("them" if last and last[1] == "inbound" else "us") if last else None,
            "lastChannel": last[2] if last else None,
            "lastSubject": next((e[5] for e in reversed(events) if e[5]), ""),
            "theirLastWords": (last_in[3] if last_in else None),
            "theirLastWordsDate": (last_in[0].isoformat() if last_in else None),
            "theirLastWordsSource": (last_in[4] if last_in else None),
            "ourLastWords": next((e[3][:400] for e in reversed(events) if e[1] == "outbound"), None),
            "humanMessages": len(events),
            "outsideUs": any(domain.endswith(t) for t in CFG["outsideIcpCountryTlds"]),
            "_autoLast": auto_last,
            "notes": notes,
            "openTasks": tasks,
            "calls": calls,
            "company": fx.get("Company/Firm") or c.get("companyName") or "",
            "aum": fx.get("AUM") or "",
            "sources": sorted({e[4].split(" (")[0] for e in events}),
            "lastInbound": (last_in[0].isoformat() if last_in else None),
            "humanIn7": sum(1 for e in events if e[1] == "inbound" and (NOW - e[0]).days < 7),
            "skip": ("do not contact flag in CRM" if c.get("dnd") else (f'replied "{stop_hit[3][:60]}"' if stop_hit else None)),
        })

    def why_stalled(p):
        d = lambda iso: dt.datetime.fromisoformat(iso).astimezone(dt.timezone.utc).strftime("%b %-d")
        if not p["lastContact"]:
            return "No conversation on record."
        if p["spokeLast"] == "them":
            return f"They wrote on {d(p['lastContact'])} and nobody has answered."
        if p["calls"]:
            return f"Had a call booked; your last message went out {d(p['lastContact'])} and nothing has come back."
        if p["theirLastWords"]:
            return f"They replied \"{p['theirLastWords'][:40]}\", you answered on {d(p['lastContact'])}, and nothing since."
        return f"You wrote on {d(p['lastContact'])}; no reply from them is on record."
    for p in people:
        p["whyStalled"] = why_stalled(p)
        al = p.pop("_autoLast", None)
        if al and p["lastContact"] and al > dt.datetime.fromisoformat(p["lastContact"]):
            p["autoNote"] = f"An automated email went out {al.strftime('%b %-d')}; not counted as contact, so days quiet is from the last real message."
        else:
            p["autoNote"] = None

    stale = [p for p in people if p["daysQuiet"] is not None and p["daysQuiet"] >= CFG["staleDays"] and not p["skip"]]
    active = [p for p in people if p["lastContact"] and not p["skip"]]

    # One-sentence rule: client spoke last beats us; then anyone who has had a call; then deal value; then a real reply in their own words;
    # then most days quiet; out-of-US domains last.
    def rank_key(p):
        real_words = bool(p["theirLastWords"]) and len(p["theirLastWords"]) > 6
        return (p["outsideUs"], p["spokeLast"] != "them", not p["calls"], -(p["dealValue"] or 0), not real_words,
                not bool(p["theirLastWords"]), -(p["daysQuiet"] or 0), p["email"])
    pool = stale if len(stale) >= 5 else stale + [p for p in sorted(active, key=rank_key) if p not in stale]
    five = sorted(pool, key=rank_key)[:5] if len(stale) < 5 else sorted(stale, key=rank_key)[:5]

    drafts = json.load(open(a.drafts)) if a.drafts and os.path.exists(a.drafts) else {}
    for p in five:
        p["draft"] = drafts.get(p["id"])

    added_week = {}
    for c in prospects:
        d = ts(c.get("dateAdded"))
        if d:
            wk = (d - dt.timedelta(days=d.weekday())).date().isoformat()
            added_week[wk] = added_week.get(wk, 0) + 1
    weeks = []
    start = (NOW - dt.timedelta(days=NOW.weekday())).date()
    for i in range(7, -1, -1):
        w = (start - dt.timedelta(weeks=i)).isoformat()
        weeks.append({"week": w, "count": added_week.get(w, 0)})

    stage_counts = {}
    for o in opps:
        if o.get("status") == "open":
            k = " / ".join(stage_name.get(o.get("pipelineStageId"), ("?", "?")))
            stage_counts[k] = stage_counts.get(k, 0) + 1

    sys.path.insert(0, HERE)
    import google_ads, karat, stripe_reader
    gads, gads_err = google_ads.snapshot()
    if gads_err:
        notes.append(f"Google Ads: {gads_err}.")
    bank, bank_err = karat.snapshot()
    if bank_err:
        notes.append(f"Karat: {bank_err}.")

    stripe, stripe_err = stripe_reader.snapshot()
    if stripe_err:
        notes.append(f"Stripe: {stripe_err}.")

    # ---------- this week ----------
    calls_all = [dict(c, person=p["name"] if p["name"] != "not in CRM" else p["email"]) for p in people for c in p["calls"]]
    def recent(iso, days):
        t = ts(iso)
        return bool(t) and (NOW - t).days < days
    week = {
        "newProspects": sum(1 for c in prospects if recent(c.get("dateAdded"), 7)),
        "repliesIn": sum(p["humanIn7"] for p in people),
        "callsBooked": sum(1 for c in calls_all if recent(c["when"], 7)),
        "callsBooked30": sum(1 for c in calls_all if recent(c["when"], 30)),
        "callsAttended30": sum(1 for c in calls_all if recent(c["when"], 30) and re.search(r"(?i)show|attend|complete", c["status"])),
    }

    # ---------- CRM hygiene (proposals only, nothing is changed) ----------
    hyg = []
    noname = [p["email"] for p in people if p["name"] == "not in CRM"]
    if noname:
        hyg.append({"issue": f"{len(noname)} prospects have no first or last name", "fix": "Add names so drafts and reports read correctly", "who": noname})
    nopipe = [p["email"] for p in people if p["lastContact"] and not p["stage"]]
    if nopipe:
        hyg.append({"issue": f"{len(nopipe)} prospects with a conversation are not in the Sales pipeline", "fix": "Add them as opportunities so deal value shows", "who": nopipe})
    abroad = [p["email"] for p in people if p["outsideUs"]]
    if abroad:
        hyg.append({"issue": "Prospects outside the US", "fix": "Tag as not a fit or remove from outreach", "who": abroad})
    seen_em = {}
    for c in contacts:
        e = (c.get("email") or "").lower()
        if e:
            seen_em[e] = seen_em.get(e, 0) + 1
    dups = [e for e, n in seen_em.items() if n > 1]
    if dups:
        hyg.append({"issue": "Duplicate contacts with the same email", "fix": "Merge them in GoHighLevel", "who": dups})
    tests = [c.get("email") or c.get("phone") or c.get("id") for c in contacts if is_internal(c)]
    if tests:
        hyg.append({"issue": f"{len(tests)} of your own test contacts are in the CRM", "fix": "Tag them as test so they stay out of counts", "who": tests})
    broken = set()
    for msgs in msgs_by_contact.values():
        for m in msgs:
            b = (m.get("_body") or m.get("body") or "")
            if re.search(r"(?<!\{)\bcontact\.[a-z_]+\}\}", b):
                broken.add((m.get("subject") or "(no subject)")[:60])
    if broken:
        hyg.append({"issue": "A workflow email has a broken merge tag (shows contact.last_name}} as text)", "fix": "Fix the tag to {{contact.last_name}} in the workflow", "who": sorted(broken)})
    no_ph = [p["email"] for p in people if p["lastContact"] and not p["phone"]]
    if no_ph:
        hyg.append({"issue": f"{len(no_ph)} active prospects have no phone number", "fix": "Add one when you have it, for call follow up", "who": no_ph})

    urgent = None
    if stale:
        u = sorted(stale, key=rank_key)[0]
        urgent = {"name": u["name"] if u["name"] != "not in CRM" else u["email"], "why": u["whyStalled"]}

    data = {
        "builtAt": NOW.isoformat(),
        "week": week,
        "calls": calls_all,
        "hygiene": hyg,
        "mostUrgent": urgent,
        "active": [{k: p[k] for k in ("id", "name", "email", "phone", "company", "stage", "dealValue", "lastContact", "spokeLast",
                                      "theirLastWords", "theirLastWordsDate", "whyStalled", "autoNote", "calls", "openTasks", "outsideUs", "skip")}
                   for p in sorted(active, key=lambda p: p["lastContact"])],
        "kpiConfig": CFG.get("kpis", []),
        "stripe": stripe,
        "googleAds": gads,
        "karat": bank,
        "timezone": tzname,
        "business": CFG["businessName"],
        "sources": {
            "GoHighLevel": "live",
            "Gmail": "live" if gm else "not connected",
            "Google Ads": "live" if gads else "not in this run",
            "Karat": "live" if bank else "not connected",
            "Stripe": "live" if stripe else "not in this run",
            "LinkedIn Ads": "not connected", "Meta Ads": "not connected",
        },
        "counts": {
            "contacts": len(contacts), "prospects": len(prospects),
            "prospectsWithConversation": len(active),
            "openOpportunities": sum(1 for o in opps if o.get("status") == "open"),
            "openPipelineValue": sum((o.get("monetaryValue") or 0) for o in opps if o.get("status") == "open"),
            "staleCount": len(stale),
            "staleValue": sum((p["dealValue"] or 0) for p in stale),
            "newProspectsThisWeek": weeks[-1]["count"],
        },
        "pipelines": [{"name": p["name"], "stages": [s["name"] for s in p.get("stages", [])]} for p in pipes],
        "stageCounts": stage_counts,
        "foundingSeats": {"total": CFG["foundingSeatsTotal"], "sold": CFG["foundingSeatsSold"], "asOf": CFG["foundingSeatsAsOf"], "source": CFG["foundingSeatsSource"]},
        "weeklyNewProspects": weeks,
        "five": five,
        "stale": sorted(stale, key=rank_key),
        "skipped": [{"name": p["name"] or p["email"], "email": p["email"], "why": p["skip"]} for p in people if p["skip"]],
        "staleDays": CFG["staleDays"],
        "notes": notes,
    }
    json.dump(data, open(os.path.join(a.out, "data.json"), "w"), indent=1, default=str)
    json.dump(people, open(os.path.join(a.out, "people.json"), "w"), indent=1, default=str)
    print(f"built {a.out}/data.json: {len(prospects)} prospects, {len(stale)} quiet {CFG['staleDays']}+ days, five={[p['email'] for p in five]}")
    for n in notes:
        print("NOTE", n)


if __name__ == "__main__":
    main()
