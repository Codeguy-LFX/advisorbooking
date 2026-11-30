"""Stripe, READ ONLY. Two ways in, both read only:
1. STRIPE_SNAPSHOT_FILE: a JSON snapshot Claude wrote from the Stripe connector in chat.
2. A restricted read-only key saved as a network secret for api.stripe.com (the proxy injects it;
   this file sends the placeholder word proxy-injected). Only GET requests are made."""
import datetime as dt, json, os, subprocess


def _get(path):
    r = subprocess.run(["curl", "-g", "-sS", "-m", "40", "-w", "\n%{http_code}", "-H", "Authorization: Bearer proxy-injected",
                        "https://api.stripe.com" + path], capture_output=True, text=True)
    body, _, code = r.stdout.rpartition("\n")
    if code != "200":
        raise RuntimeError(f"HTTP {code or 'none'}")
    return json.loads(body)


def snapshot():
    f = os.environ.get("STRIPE_SNAPSHOT_FILE")
    if f and os.path.exists(f):
        return json.load(open(f)), None
    if os.environ.get("STRIPE_LIVE") != "1":
        return None, "no read-only Stripe key saved for scheduled runs yet"
    try:
        since = int((dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=90)).timestamp())
        bal = _get("/v1/balance")
        charges = _get(f"/v1/charges?limit=100&created[gte]={since}").get("data", [])
    except Exception as e:
        return None, f"read failed: {e}"
    ok = [c for c in charges if c.get("paid") and c.get("status") == "succeeded"]
    cut30 = since + 60 * 86400
    return {
        "asOf": dt.datetime.now(dt.timezone.utc).isoformat(), "source": "Stripe API (read-only key)",
        "available": sum(b["amount"] for b in bal.get("available", [])) / 100,
        "pending": sum(b["amount"] for b in bal.get("pending", [])) / 100,
        "collected30": sum(c["amount"] - c.get("amount_refunded", 0) for c in ok if c["created"] >= cut30) / 100,
        "collected90": sum(c["amount"] - c.get("amount_refunded", 0) for c in ok) / 100,
        "failed90": sum(1 for c in charges if c.get("status") == "failed"),
        "payments": [{"date": dt.datetime.fromtimestamp(c["created"], dt.timezone.utc).date().isoformat(),
                      "amount": c["amount"] / 100, "customer": (c.get("billing_details") or {}).get("name") or c.get("description") or "",
                      "status": c.get("status")} for c in charges[:10]],
    }, None
