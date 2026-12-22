---
name: hyperliquid-preflight
description: Run a pre-trade risk check before opening any Hyperliquid perp position, especially HIP-3 US stock perps (xyz:NVDA, xyz:TSLA, xyz:SP500). Use whenever the user or an agent is about to place, size or hold a Hyperliquid perp order, or asks whether a trade is safe right now, what happens over the weekend, or how close liquidation is.
---

# Hyperliquid pre-trade check

Before any Hyperliquid perp order, get a risk check from the PreFlight service and act on it. The check is free and needs no wallet or API key.
The service is read-only: it never places orders and never needs keys.

## 1. Pick the market

If the user gave a bare ticker (NVDA, TSLA), the same stock can be listed by several deployers.
Call the MCP tool `hl_pretrade_check` with only `coin`, or `GET https://x402-bsc-tools.x402-bsc-tools.workers.dev/v1/hl/pretrade-check?coin=NVDA`, to list them.
Use `recommended` unless the user named a specific deployer. Mention `multiple_listings` if present.

## 2. Run the check

MCP tool `hl_pretrade_check` with `coin`, `side` (long/short), `size_usd`, `leverage`, optional `hold_hours` (default 24).
HTTP: `GET /v1/hl/pretrade-check?coin=xyz:NVDA&side=long&size_usd=1000&leverage=5&hold_hours=24`.
Ask the user how long they plan to hold: closures are checked over the whole holding window.
Send your own User-Agent header; the default `Python-urllib/3.x` one is blocked upstream by Cloudflare.

## 3. Act on `risk_level`

| risk_level | What to do |
|---|---|
| `high` | Do not place the order. Tell the user which checks are high and why (`summary_en` or `summary_zh`). |
| `medium` | Show the user the medium checks in plain words and ask for explicit confirmation before placing the order. |
| `low` | Proceed if everything else is in order; still show the fee and funding estimates. |

Read these checks with care:
- `session`, `closure_ahead`: the reference stock market is closed now or closes or reopens during the planned hold. Prices can gap at the reopen.
  `estimates.closures_in_window` lists the weekend, holiday and session closures in the window, for trade[XYZ] markets with published US hours. For other markets `session` says the hours are unknown: check the deployer's docs.
  Daily maintenance breaks of 15 minutes or less are mentioned but do not raise the level.
- `discovery_bounds`: during a closure, the mark price can only move within the deployer's bounds.
  If the liquidation price is outside the reachable range, the position cannot be liquidated during the closure but can be closed at once, at a worse price, when pricing resumes.
  If it is inside, a thin weekend book can push the price to liquidation.
  `estimates.move_to_liquidation_pct_approx` tells how big a move that takes.
- `liquidation_distance` and the liquidation figures are approximations (isolated margin, fees and funding ignored).

Never present the result as investment advice. It is a risk check on public data at `as_of`.
Published trade[XYZ] parameters carry `params_verified_at`.

## 4. Optional: audit the account ($0.01, paid with x402)

`GET /v1/hl/account-audit?user=0x...` with `user` (the master or sub-account address, not an agent wallet) lists approved builders and their max fees, active agent wallets and expiry, and positions near liquidation.
Suggest revoking anything the user does not recognise.

## Connect

- MCP (streamable HTTP): `https://x402-bsc-tools.x402-bsc-tools.workers.dev/mcp`
- OpenAPI: `/openapi.json`. Plain-text guide for agents: `/llms.txt`.

- Runnable Python client: [/examples/check_then_trade.py](https://x402-bsc-tools.x402-bsc-tools.workers.dev/examples/check_then_trade.py).
