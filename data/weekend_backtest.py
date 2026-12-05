"""Weekend backtest for trade[XYZ] US stock perps on Hyperliquid (public data, read-only).
For every past weekend closure (Fri 20:00 ET -> Sun 20:05 ET) in the 1h candle history:
  ref     = last traded price before the closure (close of the last external-session hour)
  low/high= extreme traded prices during the closure (internal pricing on the XYZ book)
  reopen  = close of the first full hour after external pricing resumes
and, for each leverage, whether an isolated long/short opened at ref would have hit its approximate liquidation
price during the closure, and whether the price was back past that level at the reopen ("whipsaw").
Approximation: traded candle prices stand in for the mark price; liquidation distance = 1/L - 1/(2*maxLev).
Run: python3 -I scripts/weekend_backtest.py   -> ../reports/weekend-backtest-YYYYMMDD.{md,json}"""
import json, os, sys, time, datetime, urllib.request, statistics
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/New_York"); HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "out"); os.makedirs(OUTDIR, exist_ok=True)
SPEC = json.load(open(os.environ.get("XYZ_SPEC", os.path.join(HERE, "xyz_spec.json"))))
LEVS = [3, 5, 10, 20]

def info(body):
    req = urllib.request.Request("https://api.hyperliquid.xyz/info", json.dumps(body).encode(), {"content-type": "application/json", "user-agent": "preflight-backtest/1.0"})
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
        except Exception as e: last = e; time.sleep(3 * (i + 1))
    raise last

def markets(n):
    meta, ctx = info({"type": "metaAndAssetCtxs", "dex": "xyz"})
    rows = []
    for u, c in zip(meta["universe"], ctx):
        s = SPEC["markets"].get(u["name"])
        if s and s["schedule"].get("overnight") and not u.get("isDelisted"): rows.append((float(c.get("dayNtlVlm") or 0), u["name"], u["maxLeverage"]))
    return [(name, ml) for _, name, ml in sorted(rows, reverse=True)[:n]]

def weekends(candles):
    by_t = {c["t"]: c for c in candles}; out = []
    if not candles: return out
    start = datetime.datetime.fromtimestamp(candles[0]["t"] / 1000, ET).date(); end = datetime.datetime.fromtimestamp(candles[-1]["t"] / 1000, ET).date()
    d = start
    while d <= end:
        if d.weekday() == 4:   # Friday
            close_et = datetime.datetime.combine(d, datetime.time(20, 0), ET); reopen_et = close_et + datetime.timedelta(days=2, minutes=5)
            c0, c1 = int(close_et.timestamp() * 1000), int(reopen_et.timestamp() * 1000)
            last = by_t.get(c0 - 3600000); inside = [c for c in candles if c0 <= c["t"] < c1 - 300000]
            after = [c for c in candles if c["t"] >= c1 - 300000 + 3300000][:1]   # first full hour after 20:05
            if last and inside and after:
                out.append({"friday": d.isoformat(), "ref": float(last["c"]), "low": min(float(c["l"]) for c in inside), "high": max(float(c["h"]) for c in inside), "reopen": float(after[0]["c"]), "hours": len(inside)})
        d += datetime.timedelta(days=1)
    return out

def main():
    now = int(time.time() * 1000); res = {}
    for coin, maxlev in markets(int(sys.argv[1]) if len(sys.argv) > 1 else 12):
        cs = info({"type": "candleSnapshot", "req": {"coin": coin, "interval": "1h", "startTime": now - 5000 * 3600000, "endTime": now}})
        ws = weekends(cs); time.sleep(0.5)
        if not ws: continue
        row = {"max_leverage": maxlev, "weekends": len(ws), "first": ws[0]["friday"], "last": ws[-1]["friday"],
               "median_weekend_range_pct": round(statistics.median((w["high"] - w["low"]) / w["ref"] * 100 for w in ws), 2),
               "max_drop_pct": round(max((w["ref"] - w["low"]) / w["ref"] * 100 for w in ws), 2), "max_rise_pct": round(max((w["high"] - w["ref"]) / w["ref"] * 100 for w in ws), 2),
               "median_reopen_gap_pct": round(statistics.median(abs(w["reopen"] - w["ref"]) / w["ref"] * 100 for w in ws), 2), "by_leverage": {}}
        b = SPEC["markets"][coin]["discovery_bound_pct"] / 100; r = SPEC["markets"][coin]["resets"]
        for L in LEVS:
            if L > maxlev: continue
            d = 1 / L - 1 / (2 * maxlev); hits = {"long_liq": 0, "long_whipsaw": 0, "short_liq": 0, "short_whipsaw": 0, "liq_outside_bounds": d > 1 - (1 - b) ** (r + 1)}
            for w in ws:
                ll, sl = w["ref"] * (1 - d), w["ref"] * (1 + d)
                if w["low"] <= ll: hits["long_liq"] += 1; hits["long_whipsaw"] += w["reopen"] > ll
                if w["high"] >= sl: hits["short_liq"] += 1; hits["short_whipsaw"] += w["reopen"] < sl
            hits["liq_distance_pct"] = round(d * 100, 2); row["by_leverage"][L] = hits
        res[coin] = row
    stamp = datetime.date.today().strftime("%Y%m%d")
    meta = {"generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "method": __doc__.strip().splitlines()[1:8], "markets": res}
    json.dump(meta, open(os.path.join(OUTDIR, f"weekend-backtest-{stamp}.json"), "w"), indent=1)
    L = [f"# Weekend backtest, trade[XYZ] stock perps ({meta['generated_at'][:10]})", "", "Isolated position opened at the Friday 20:00 ET last price, held through the weekend closure. Liquidation = approximate (1/L - 1/(2*maxLev)); traded 1h candles stand in for the mark price.", "",
         "| market | weekends | median weekend range | max drop | max rise | median reopen gap | 5x long liq (whipsaw) | 5x short liq (whipsaw) | 10x long liq (whipsaw) | 10x short liq (whipsaw) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for c, x in res.items():
        g = lambda Lv, s: (f"{x['by_leverage'][Lv][s + '_liq']} ({x['by_leverage'][Lv][s + '_whipsaw']})" if Lv in x["by_leverage"] else "n/a")
        L.append(f"| {c} | {x['weekends']} ({x['first']}..{x['last']}) | {x['median_weekend_range_pct']}% | {x['max_drop_pct']}% | {x['max_rise_pct']}% | {x['median_reopen_gap_pct']}% | {g(5, 'long')} | {g(5, 'short')} | {g(10, 'long')} | {g(10, 'short')} |")
    L += ["", "whipsaw = liquidated during the closure, but the price at the reopen was back on the safe side of the liquidation level."]
    open(os.path.join(OUTDIR, f"weekend-backtest-{stamp}.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))

if __name__ == "__main__": main()
