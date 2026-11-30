"""Google Ads, READ ONLY. Only googleAds:search is ever called; no mutate exists in this file.

Credentials come from a keys file given in GADS_KEYS_FILE (JSON or the RTF note with
refresh_token, Client ID and Client secret). They are parsed in memory and never printed.
"""
import json, os, re, urllib.error, urllib.parse, urllib.request

CID = "4886283570"
API = f"https://googleads.googleapis.com/v23/customers/{CID}/googleAds:search"


def _creds(path):
    raw = open(path, encoding="utf-8", errors="ignore").read()
    rt = re.search(r'"?refresh_token"?\s*[:=]\s*"?([0-9A-Za-z/_\-]+)', raw)
    ci = re.search(r'([0-9]+-[a-z0-9]+\.apps\.googleusercontent\.com)', raw)
    cs = re.search(r'(GOCSPX-[A-Za-z0-9_\-]+)', raw)
    if not (rt and ci and cs):
        raise RuntimeError("keys file is missing the refresh token, client ID or client secret")
    return rt.group(1), ci.group(1), cs.group(1)


def _post(url, data, headers, secrets):
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:400]
        for s in secrets:
            body = body.replace(s, "<hidden>")
        raise RuntimeError(f"HTTP {e.code} from {url.split('/v23')[0]}: {body}")


class Reader:
    def __init__(self, keys_file, creds=None):
        rt, ci, cs = creds or _creds(keys_file)
        self._secrets = (rt, ci, cs)
        form = urllib.parse.urlencode(dict(client_id=ci, client_secret=cs, refresh_token=rt, grant_type="refresh_token")).encode()
        self._tok = _post("https://oauth2.googleapis.com/token", form, {"Content-Type": "application/x-www-form-urlencoded"}, self._secrets)["access_token"]

    def search(self, q):
        out, page = [], None
        while True:
            body = {"query": q, **({"pageToken": page} if page else {})}
            d = _post(API, json.dumps(body).encode(), {"Authorization": f"Bearer {self._tok}", "Content-Type": "application/json"}, self._secrets + (self._tok,))
            out += d.get("results", [])
            page = d.get("nextPageToken")
            if not page:
                return out


def snapshot():
    """Returns (data, error). data is None when Google Ads is not available for this run.
    Keys come from GADS_KEYS_FILE, or from GADS_CLIENT_ID, GADS_CLIENT_SECRET and GADS_REFRESH_TOKEN."""
    path = os.environ.get("GADS_KEYS_FILE")
    env = [os.environ.get(k, "").strip() for k in ("GADS_REFRESH_TOKEN", "GADS_CLIENT_ID", "GADS_CLIENT_SECRET")]
    if (not path or not os.path.exists(path)) and not all(env):
        return None, "no keys available to this run"
    try:
        g = Reader(path) if path and os.path.exists(path) else Reader(None, tuple(env))
        camps = g.search("SELECT campaign.id, campaign.name, campaign.status, campaign.serving_status, campaign_budget.amount_micros FROM campaign WHERE campaign.status != 'REMOVED'")
        m30 = {r["campaign"]["id"]: r.get("metrics", {}) for r in g.search(
            "SELECT campaign.id, metrics.cost_micros, metrics.impressions, metrics.clicks, metrics.conversions FROM campaign WHERE campaign.status != 'REMOVED' AND segments.date DURING LAST_30_DAYS")}
        daily = g.search("SELECT segments.date, metrics.cost_micros, metrics.clicks, metrics.conversions FROM customer WHERE segments.date DURING LAST_14_DAYS")
        ads = g.search("SELECT campaign.name, ad_group.name, ad_group_ad.ad.id, ad_group_ad.policy_summary.approval_status, ad_group_ad.policy_summary.review_status FROM ad_group_ad WHERE campaign.status = 'ENABLED' AND ad_group.status = 'ENABLED' AND ad_group_ad.status = 'ENABLED'")
        conv = g.search("SELECT conversion_action.name, conversion_action.primary_for_goal FROM conversion_action WHERE conversion_action.status = 'ENABLED'")
        terms = g.search("SELECT search_term_view.search_term, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions FROM search_term_view WHERE segments.date DURING LAST_30_DAYS ORDER BY metrics.cost_micros DESC LIMIT 10")
    except Exception as e:
        return None, f"read failed: {e}"
    money = lambda m: round(int(m.get("costMicros", 0)) / 1e6, 2)
    campaigns = []
    for r in camps:
        c, m = r["campaign"], m30.get(r["campaign"]["id"], {})
        campaigns.append({"name": c["name"], "status": c["status"], "serving": c.get("servingStatus"),
                          "dailyBudget": round(int(r.get("campaignBudget", {}).get("amountMicros", 0)) / 1e6, 2),
                          "spend30": money(m), "impressions30": int(m.get("impressions", 0)), "clicks30": int(m.get("clicks", 0)),
                          "conversions30": float(m.get("conversions", 0))})
    review = {}
    for r in ads:
        p = r["adGroupAd"].get("policySummary", {})
        k = "approved" if p.get("approvalStatus", "").startswith("APPROVED") else ("disapproved" if p.get("approvalStatus") == "DISAPPROVED" else "under review")
        review[k] = review.get(k, 0) + 1
    pending = [f'{r["campaign"]["name"].split("|")[2].strip()} / {r["adGroup"]["name"]}' for r in ads
               if not r["adGroupAd"].get("policySummary", {}).get("approvalStatus", "").startswith("APPROVED")]
    by_day = {r["segments"]["date"]: r.get("metrics", {}) for r in daily}
    spend30 = round(sum(c["spend30"] for c in campaigns), 2)
    conv30 = round(sum(c["conversions30"] for c in campaigns), 2)
    return {
        "customerId": CID,
        "campaigns": campaigns,
        "spend30": spend30, "clicks30": sum(c["clicks30"] for c in campaigns),
        "impressions30": sum(c["impressions30"] for c in campaigns), "conversions30": conv30,
        "costPerConversion30": round(spend30 / conv30, 2) if conv30 else None,
        "dailyBudgetTotal": round(sum(c["dailyBudget"] for c in campaigns if c["status"] == "ENABLED"), 2),
        "adReview": review, "adsNotApproved": pending,
        "primaryConversion": [r["conversionAction"]["name"] for r in conv if r["conversionAction"].get("primaryForGoal")],
        "daily": [{"date": d, "spend": money(by_day[d]), "clicks": int(by_day[d].get("clicks", 0))} for d in sorted(by_day)],
        "topSearchTerms": [{"term": r["searchTermView"]["searchTerm"], "clicks": int(r["metrics"].get("clicks", 0)),
                            "spend": money(r["metrics"]), "conversions": float(r["metrics"].get("conversions", 0))} for r in terms],
    }, None
