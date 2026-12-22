# Changelog

## 0.2.0 (2026-12-22)
- `hl_pretrade_check` is now free. No wallet or x402 client needed.
- With only `coin`, it lists the markets for that symbol and the most liquid listing.
- Fixed: the check reported only the first closure in the holding window, so a daily maintenance break could hide a weekend or holiday. It now lists them all in `estimates.closures_in_window`.
- Maintenance breaks of 15 minutes or less no longer raise the risk level. Longer ones (60 to 75 minutes on some markets) still do.
- Fixed: 00:00 to 04:00 ET on early-close days is treated as open, as in the official overnight table.
- A window that reaches past the published holiday calendar is flagged.
- The Python example no longer needs a payment step. It exits with code 3 on high risk.
- Refreshed trade[XYZ] market parameters.

## 0.1.0 (2026-12-05)
- Agent Skill `hyperliquid-preflight`.
- Python example: gate your own order code behind the check.
- MCP connection guide.
- Weekend backtest of 12 trade[XYZ] stock perps (May to Nov 2026) with the script to reproduce it.
