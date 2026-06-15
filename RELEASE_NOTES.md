# Release Notes

## Local Release Candidate: `edffdb1`

This release packages the Phase 1 Risk Manager Workstation for a clean GitHub repository and Render staging preparation.

## Highlights

- Command Center now presents official daily NAV/P&L separately from delayed intraday estimates.
- Strategy Monitor and Strategy Detail use the accepted count contract: 16 ordinary active strategies plus the active Combined strategy, with WQ_ALPHA_018 pending.
- Combined is modeled as its own active top-level strategy sleeve and derives its operating ledger from ordinary strategy net returns.
- Historical Research is connected from repository-relative canonical artifacts and remains separate from operational records.
- Strategy Library & Workflow documents data inputs, research artifacts, membership, paper execution, holdings, Combined, and dashboard contract state.
- Refresh / intraday P&L estimates use delayed market data and show coverage plus price staleness warnings when quote timestamps are stale.
- Incomplete pages are gated honestly with `IN_DEVELOPMENT` readiness and unavailable/blocker fields rather than fake charts or zero-filled values.

## Current Count Contract

- ordinary active strategies: 16
- Combined active strategy: 1
- current top-level active sleeves: 17
- pending candidates: 1
- total registry entities: 18
- top-level sleeve weight: 5.8823529%
- Combined internal constituents: 16
- Combined internal weight: 6.25%
- WQ_ALPHA_018 proposed post-admission sleeve: 5.5555556%

## Known Caveats

- Brokerage execution remains disabled.
- Real funded brokerage capital remains `$0`.
- There are no live brokerage fills.
- Intraday estimates use delayed `yfinance` quotes and are not official ledger entries.
- A full portfolio estimate may be available while some quote timestamps are stale; the UI labels this as `PRICE STALENESS WARNING`.
- VaR, expected shortfall, macro regime, and operational correlation are gated until canonical data/model artifacts exist.
- WQ_ALPHA_018 is research-connected but remains `PRE_OPERATIONAL` / `APPROVED_PENDING` until canonical signal, target, price, trade, position, and verified execution evidence exist.

## Verification

- Focused tests: `39 passed`
- Browser validation: PASS
- JavaScript syntax: PASS
- Console errors: `0`

See `docs/reviews/LOCAL_RELEASE_AUDIT.md` for the detailed audit.
