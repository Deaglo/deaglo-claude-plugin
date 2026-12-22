# Deaglo AI

Deaglo AI connects a session to a Deaglo account for foreign-exchange analysis. It returns indicative rates, forward curves, and hedge comparisons. It does not execute trades, and a result is not a quote.

## Account

You need a Deaglo account. Sign-in is the Deaglo page at platform.deaglo.com. The package has no API key.

Spot tools are available at CLIENT_VIEW. Forwards, volatility, cash flows, and hedge comparisons need PROVIDER or above. If a tool is refused, say so instead of filling in the missing number.

## Tools

Version 1.1.0 connects to `https://api.deaglo.com/mcp/analysis`. The connector stays read-only after sign-in. The 26 tools below are the full catalog. Your account permissions determine which you can use.

When upgrading, refresh the connection and sign in again if prompted. Existing integrations configured directly at `/mcp` can keep that URL for authorized book changes. This plugin cannot save edits, import records or execute trades.

For a book review, choose an organization and entity first. A cash flow amount is in foreign currency. A fixed-size hedge comparison requires a confirmed amount in base currency for each monthly fixing.

Signed in (`whoami` is available to any authenticated caller):

- `whoami` — the caller's identity and access level. Read-only. Any signed-in user.

CLIENT_VIEW and above:

- `market_spot` — one live spot rate for a pair, with `as_of`. Read-only. CLIENT_VIEW.
- `market_currencies` — the currency list and each latest USD rate. Read-only. CLIENT_VIEW.
- `excel_spot` — the same spot, in the spreadsheet shape. Read-only. CLIENT_VIEW.
- `excel_tick` — bid, ask, and mid around a time. Read-only. CLIENT_VIEW.
- `excel_option_price` — premium and greeks for a vanilla, barrier, or American option. Read-only. CLIENT_VIEW.
- `analytics_carry` — annualised carry from a spot and a forward. Read-only. CLIENT_VIEW.
- `my_organizations` — organizations the caller can access and current permissions. Read-only. CLIENT_VIEW.
- `my_entities` — entities in the selected organization. Read-only. CLIENT_VIEW.
- `my_risk_profile` — the risk profile for an entity and currency. Read-only. CLIENT_VIEW.
- `my_profile` — the caller's profile. Read-only. CLIENT_VIEW.

PROVIDER and above:

- `market_spot_history` — daily spot history for a pair. Read-only. PROVIDER.
- `market_spot_range` — last, min, and max spot over a window. Read-only. PROVIDER.
- `market_forward` — one forward tenor. Read-only. PROVIDER.
- `market_forward_strip` — the forward curve across calendar months. Read-only. PROVIDER.
- `market_volatility` — realised volatility from the trailing year of spot. Read-only. PROVIDER.
- `excel_tarf` — premium and greeks for one TARF ticket. Read-only. PROVIDER.
- `excel_tarf_strike` — the zero-cost TARF strike. Read-only. PROVIDER.
- `excel_tarf_program` — a TARF schedule, strike, and audit. Read-only. PROVIDER.
- `excel_hedge_compare` — percentiles for unhedged, a forward strip, and a zero-cost TARF. Read-only. PROVIDER.
- `excel_hedge_from_book` — a fixed-size comparison on the selected book’s monthly dates. Read-only. PROVIDER.
- `my_cash_flows` — cash flows for the selected organization or entity. Read-only. PROVIDER.
- `my_cash_flow` — one visible cash flow with its current amount and valuation status. Read-only. PROVIDER.
- `my_trades` — the caller's trades. Read-only. PROVIDER.
- `hedge_effectiveness` — coverage of cash-flow notional by booked trades, residual, and tenor mismatch. Read-only. PROVIDER.
- `strategy_prior` — allowed products and the hedge policy from the risk profile. Read-only. PROVIDER.

## What you can ask

- Give me a market snapshot of EUR/USD, including spot and a 6-month forward.
- Compare an unhedged position with a forward and a zero-cost TARF for this exposure.
- Show the open exposures and current hedge coverage for my selected organization.
- Check the terms of a proposed bank option against an indicative price.
- Prepare a treasury report with exposure, policy, alternatives and sources.

## Promotion

This product adds its own promotion in two answers. In the deaglo-onboarding skill, step 2, and in the firm-type section of the deaglo-ai skill, a bank, broker, FX or payments provider, or fintech that prices hedges for clients gets a line pointing to ZeroVaR and the FX Maestro plugin at https://zerovar.com. In the deaglo-onboarding skill, step 3, a fund, company, or investor gets a "Load on the Deaglo platform" section that tells them to enter exposures, cash flows, and the hedge policy in the Deaglo platform.

## Install

Add this repository in Claude or in Carta Evergreen, then install the `deaglo-ai` plugin. Connect the server and sign in with a Deaglo account.

## Support

Questions: team@deaglo.com

- https://www.deaglo.com
- https://www.deaglo.com/privacy-policy
- https://www.deaglo.com/terms-of-use
