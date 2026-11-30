"""Karat, READ ONLY. Only GET /accounts and GET /accounts/{id}/transactions are called.
The proxy injects the API key for payouts.api.trykarat.com; this file sends the placeholder
word proxy-injected and never holds a real key. Karat's API covers checking accounts only,
not Karat Card charges."""
import datetime as dt, json, subprocess, urllib.parse

BASE = "https://payouts.api.trykarat.com"


def _get(path, params=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    r = subprocess.run(["curl", "-sS", "-m", "40", "-w", "\n%{http_code}", "-H", "Authorization: Bearer proxy-injected",
                        "-H", "Accept: application/json", url], capture_output=True, text=True)
    body, _, code = r.stdout.rpartition("\n")
    if code != "200":
        raise RuntimeError(f"HTTP {code or 'none'} on {path.split('/transactions')[0]}: {(body or r.stderr)[:200]}")
    return json.loads(body)


def snapshot(days=90):
    try:
        accounts = _get("/accounts").get("data", [])
        now = dt.datetime.now(dt.timezone.utc)
        start = (now - dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
        txs = []
        for a in accounts:
            off = 0
            while True:
                d = _get(f"/accounts/{a['id']}/transactions", {"startTime": start, "limit": 100, "offset": off})
                rows = d.get("data", [])
                txs += [dict(t, accountName=a.get("name")) for t in rows]
                off += 100
                if off >= (d.get("meta") or {}).get("total", 0) or not rows:
                    break
    except Exception as e:
        return None, f"read failed: {e}"
    seen, uniq = set(), []
    for t in txs:
        if t["id"] not in seen:
            seen.add(t["id"]); uniq.append(t)
    cut30 = now - dt.timedelta(days=30)
    def when(t):
        return dt.datetime.fromisoformat(t["transactionAt"].replace("Z", "+00:00"))
    posted30 = [t for t in uniq if t.get("status") == "posted" and when(t) >= cut30]
    return {
        "accounts": [{"name": a.get("name"), "availableBalance": (a.get("availableBalance") or 0) / 100} for a in accounts],
        "balanceTotal": sum((a.get("availableBalance") or 0) for a in accounts) / 100,
        "moneyIn30": round(sum(t["amount"] for t in posted30 if t["amount"] > 0) / 100, 2),
        "moneyOut30": round(-sum(t["amount"] for t in posted30 if t["amount"] < 0) / 100, 2),
        "pendingCount": sum(1 for t in uniq if t.get("status") == "pending"),
        "recent": [{"date": t["transactionAt"][:10], "amount": t["amount"] / 100, "status": t.get("status"),
                    "description": (t.get("description") or "")[:60], "account": t.get("accountName")}
                   for t in sorted(uniq, key=lambda t: t["transactionAt"], reverse=True)[:10]],
        "windowDays": days,
        "note": "Checking only. Karat Card charges are not available through Karat's API.",
    }, None
