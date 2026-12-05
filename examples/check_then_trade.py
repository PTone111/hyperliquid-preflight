"""Gate a Hyperliquid order behind a PreFlight pre-trade check.  Python 3.9+, standard library only.

    python3 check_then_trade.py xyz:NVDA long 1000 5 24

Without a payment the service answers 402; this script prints what it would cost and stops.
To pay, plug in your x402 client: `sign_payment(payment_required) -> PAYMENT-SIGNATURE header value`.
place_order() is yours: this script never places orders.
"""
import base64, json, sys, urllib.request, urllib.error

BASE = "https://x402-bsc-tools.x402-bsc-tools.workers.dev"
UA = {"user-agent": "my-trading-agent/1.0"}   # the default Python-urllib UA is blocked by Cloudflare

def get(path, headers=None):
    req = urllib.request.Request(BASE + path, headers={**UA, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r: return r.status, dict(r.headers), json.load(r)
    except urllib.error.HTTPError as e: return e.code, dict(e.headers), json.load(e)

def sign_payment(payment_required):
    """Return a PAYMENT-SIGNATURE header value from your x402 wallet, or None to stop."""
    return None

def place_order(coin, side, size_usd, leverage):
    raise NotImplementedError("connect your own Hyperliquid order code here")

def preflight(coin, side, size_usd, leverage, hold_hours=24):
    path = f"/v1/hl/pretrade-check?coin={coin}&side={side}&size_usd={size_usd}&leverage={leverage}&hold_hours={hold_hours}"
    status, headers, body = get(path)
    if status == 400: raise ValueError(body)
    if status == 402:
        pr = json.loads(base64.b64decode(headers.get("PAYMENT-REQUIRED") or headers.get("payment-required")))
        sig = sign_payment(pr)
        if not sig:
            print("Payment required:", [(a["network"], a["amount"]) for a in pr["accepts"]]); return None
        status, headers, body = get(path, {"PAYMENT-SIGNATURE": sig})
    if status != 200: raise RuntimeError(f"check failed ({status}): {body}")
    return body

if __name__ == "__main__":
    coin, side, size, lev = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    hold = float(sys.argv[5]) if len(sys.argv) > 5 else 24
    r = preflight(coin, side, size, lev, hold)
    if r is None: sys.exit(2)
    print(r["risk_level"].upper(), "-", r["summary_en"])
    if r["risk_level"] == "high": sys.exit("not placing the order")
    if r["risk_level"] == "medium" and input("Place anyway? [y/N] ").strip().lower() != "y": sys.exit("cancelled")
    place_order(coin, side, size, lev)
