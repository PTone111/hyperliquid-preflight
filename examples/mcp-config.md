# Connect PreFlight as an MCP server

Claude Code:

    claude mcp add --transport http preflight https://x402-bsc-tools.x402-bsc-tools.workers.dev/mcp

Any client with a JSON config (Claude Desktop connectors, Cursor-style `mcp.json`):

    { "mcpServers": { "preflight": { "url": "https://x402-bsc-tools.x402-bsc-tools.workers.dev/mcp" } } }

Tools, all free, no wallet or API key needed:

- `safe_swap`: checks a BSC or Base token before you buy it. Add side, amount and wallet to also get an unsigned swap (0.3% fee, only if you execute it). Its Skill is at [/skill/safe-swap/SKILL.md](https://x402-bsc-tools.x402-bsc-tools.workers.dev/skill/safe-swap/SKILL.md).
- `hl_pretrade_check`: risk check before a Hyperliquid perp order. With only `coin` it lists the markets for that symbol. Its Skill is at [/skill/SKILL.md](https://x402-bsc-tools.x402-bsc-tools.workers.dev/skill/SKILL.md).
- `wallet_incident_check`: is a Bitcoin address affected by a known wallet-software incident.

To install a Skill, download it into your skills folder as `hyperliquid-preflight/SKILL.md` or `safe-swap/SKILL.md`.

For a runnable HTTP client, download [/examples/check_then_trade.py](https://x402-bsc-tools.x402-bsc-tools.workers.dev/examples/check_then_trade.py). With Python 3.9+ run:

    python3 check_then_trade.py xyz:NVDA long 1000 5 24

A few other HTTP endpoints are paid with x402 (USDC on Base or USDT on BSC); see [/llms.txt](https://x402-bsc-tools.x402-bsc-tools.workers.dev/llms.txt).
