# hyperliquid-preflight

![hyperliquid-preflight](docs/banner.png)

[![CI](https://github.com/PTone111/hyperliquid-preflight/actions/workflows/ci.yml/badge.svg)](https://github.com/PTone111/hyperliquid-preflight/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![MCP](https://img.shields.io/badge/MCP-streamable%20HTTP-6e56cf)](examples/mcp-config.md)

Check a Hyperliquid perp trade before you place it. Built for AI agents, and it works from a plain script too. The check is free: no wallet, account or API key.

HIP-3 stock perps (xyz:NVDA, xyz:TSLA, ...) keep trading when the US stock market is closed.
During a closure the price comes only from the on-chain book, inside per-market discovery bounds.
A 10x position can be liquidated on a thin weekend book while the stock itself hasn't moved.
See [data/weekend-backtest-20261205.md](data/weekend-backtest-20261205.md): 12 markets, May to Nov 2026.
At 5x there were no weekend liquidations. At 10x, the volatile names were liquidated several times, and the price was often back by the Monday reopen.

The check returns `risk_level` low, medium or high with reasons, covering:
- leverage tier
- market session, and the weekend, holiday and session closures inside your holding window (trade[XYZ] markets with published US hours)
- discovery bounds and weekend book depth
- mark/oracle deviation
- funding cost
- slippage
- approximate liquidation distance
- fees

It is read-only: it never places orders and never needs keys.

## Quick start

```bash
# which listing of NVDA should I trade?
curl -A my-agent "https://x402-bsc-tools.x402-bsc-tools.workers.dev/v1/hl/pretrade-check?coin=NVDA"

# is this trade risky if I hold it for three days?
curl -A my-agent "https://x402-bsc-tools.x402-bsc-tools.workers.dev/v1/hl/pretrade-check?coin=xyz:NVDA&side=long&size_usd=1000&leverage=5&hold_hours=72"

# Claude Code: add the MCP server
claude mcp add --transport http preflight https://x402-bsc-tools.x402-bsc-tools.workers.dev/mcp
```

## Use it

- **Agent Skill:** copy [`skill/hyperliquid-preflight/`](skill/hyperliquid-preflight/SKILL.md) into your agent's skills folder.
- **MCP server** (streamable HTTP): `https://x402-bsc-tools.x402-bsc-tools.workers.dev/mcp`. See [examples/mcp-config.md](examples/mcp-config.md).
- **HTTP:**
  ```
  GET /v1/hl/pretrade-check?coin=xyz:NVDA&side=long&size_usd=1000&leverage=5&hold_hours=24
  ```
- **Python:** [examples/check_then_trade.py](examples/check_then_trade.py) gets the report from a script, using the standard library only. It exits with code 3 on high risk, so you can stop your own order code there.

The pre-trade check is free. One related endpoint is paid per call with [x402](https://x402.org) (USDC on Base or USDT on BNB Chain):
`/v1/hl/account-audit` ($0.01) reviews builder fee approvals, agent wallets and positions near liquidation. You are not charged if the data cannot be fetched.

The same MCP server also has `safe_swap`, a token check for BSC and Base with an optional unsigned swap quote (0.3% fee, only if you execute the swap).

Machine-readable: `/openapi.json`, `/llms.txt`.

## Limits

- Holidays are covered only for the year the exchange has published. A window that reaches past it is flagged.
- Liquidation figures are approximations: isolated margin, with fees and funding ignored.
- Published trade[XYZ] parameters carry `params_verified_at`.
- The backtest uses 1h traded candles as a stand-in for the mark price.
- Risk information only, not financial advice.

## License

MIT for the code and the Skill in this repository. The hosted API is a separate service.
