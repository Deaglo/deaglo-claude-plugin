---
name: tarf-pricing-guard
description: "Check the original ticket, returned evidence and policy before showing a TARF strike, premium or comparison from excel_tarf_program, excel_tarf_strike, excel_tarf, excel_hedge_compare or excel_hedge_from_book."
---

# TARF ticket and presentation

## Preserve the trade

- Confirm the ordered pair, currency the client buys or sells, fixing dates, base amount at each fixing, target in foreign cash, payout and leverage. Ask for missing terms. Never derive the target from pips.
- In USD/MXN a client selling USD sells base. Send `SELLS_BASE` (`is_bought=false` for a raw ticket). A client buying USD uses `BUYS_BASE` (`is_bought=true`). The same mapping applies to USD/BRL and every other supported pair.
- Keep the pair, budget, target and amounts unchanged. Never invert a pair or reciprocate a price to simulate the other side. Never infer one premium by negating another.
- For `excel_hedge_from_book`, book balances are foreign cash. Require an explicit, caller-confirmed `monthly_base_notional` and a tool schema that accepts it. Report this as a fixed-size scenario. Do not assume full coverage.
- Use path statistics only for consecutive monthly fixings with no step-up. For other schedules request a supported standalone strike or premium without changing the trade.

## Use the service result

Check the returned pair, side, schedule and units against the request wherever provided. Withhold the affected result on a mismatch, a validation warning, a missing or nonpositive strike on a solve, ambiguous terms or a failed call. Explain the reason. Present only independently supported alternatives. Never repair a quote, invent a control price or apply a client-side pricing tolerance.

Report the original pair, client side, fixing amounts, target, payout, leverage and number of fixings. Show the signed premium in its returned currency when available. A strike minus a comparable strip average is a difference. Higher rates benefit sellers of base and lower rates benefit buyers. Do not describe a live solve against a stored curve as historical pricing.

Keep each returned public `source`, `audit[]` origin, method, `as_of` and disclaimer. Label estimates indicative. Explain when the hedge ends and what exposure remains open. Separate simulated outcomes from prices.

## Policy and risk

Check `strategy_prior` or `my_risk_profile`. The policy must allow TARFs and `can_short_options` must be true. Label prohibited structures "Outside policy". If policy is unavailable, say it is unverified.

Always include "A TARF includes sold optionality. If the rate moves against the client, the leveraged amount can be settled at the strike, and losses can be large. Margin calls can apply."
