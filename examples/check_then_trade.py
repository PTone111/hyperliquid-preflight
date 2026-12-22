"""Free Hyperliquid pre-trade risk report with Python 3.9+. No wallet or API key needed.

Usage: python3 check_then_trade.py xyz:NVDA long 1000 5 24
Prints the JSON report. Exit code: 0 low or medium risk, 3 high risk, 1 request failed.
"""
import argparse
import json
import sys
from urllib import error, parse, request

BASE = "https://x402-bsc-tools.x402-bsc-tools.workers.dev"


def preflight(coin, side, size_usd, leverage, hold_hours=24):
    query = parse.urlencode(dict(coin=coin, side=side, size_usd=size_usd,
                                 leverage=leverage, hold_hours=hold_hours))
    req = request.Request(BASE + "/v1/hl/pretrade-check?" + query, headers={"User-Agent": "preflight-agent/1"})
    try:
        with request.urlopen(req, timeout=35) as response:
            return json.load(response)
    except error.HTTPError as exc:
        raise RuntimeError(f"Report request failed (HTTP {exc.code}): {exc.read(500).decode(errors='replace')}") from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("coin")
    parser.add_argument("side", choices=["long", "short"])
    parser.add_argument("size_usd", type=float)
    parser.add_argument("leverage", type=float)
    parser.add_argument("hold_hours", type=float, nargs="?", default=24)
    try:
        report = preflight(**vars(parser.parse_args()))
    except (OSError, ValueError, RuntimeError) as exc:
        sys.exit(str(exc))
    print(json.dumps(report, ensure_ascii=False))
    sys.exit(3 if report["risk_level"] == "high" else 0)
