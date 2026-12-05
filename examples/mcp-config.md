# Connect PreFlight as an MCP server

Claude Code:

    claude mcp add --transport http preflight https://x402-bsc-tools.x402-bsc-tools.workers.dev/mcp

Any client with a JSON config (Claude Desktop connectors, Cursor-style `mcp.json`):

    { "mcpServers": { "preflight": { "url": "https://x402-bsc-tools.x402-bsc-tools.workers.dev/mcp" } } }

Tools: `hl_pretrade_check` ($0.02), `hl_account_audit` ($0.01), `hl_market_verify` (free),
`address_check`, `cross_chain_address_check`, `endpoint_probe`, `bsc_x402_snapshot`.
Paid tools need a client that supports x402 over MCP. Others will see the PaymentRequired object (`isError: true`) and can show it to the user.
To install the Skill, download `/skill/SKILL.md` into your skills folder as `hyperliquid-preflight/SKILL.md`.
