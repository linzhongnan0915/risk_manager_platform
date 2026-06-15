# Strategy Entity Inventory

Phase: Missing Ordinary Strategy Ledger Recovery and Count Reconciliation

Source evidence inspected:

- `dashboard/data/canonical_operational.json`
- `dashboard/data/shadow_live_bundle.json`
- `output/shadow_live/strategy_daily_ledger.csv`
- `output/shadow_live/target_position_snapshots.csv`
- `output/shadow_live/trade_log.csv`
- `output/shadow_live/post_trade_holdings.csv`
- `src/strategies/shadow_live_membership.py`
- `src/strategies/frozen_active_signals.py`
- `src/strategies/shadow_live_operations.py`
- read-only legacy path `D:\Global_Ai\risk_manager_platform`

## Summary

| Measure | Value | Evidence |
|---|---:|---|
| Expected ordinary display slots | 17 | Product target requires `#000001` through `#000017`. |
| Ordinary operational daily ledgers present | 16 | `output/shadow_live/strategy_daily_ledger.csv` has 16 non-WQ strategy IDs. |
| Trade/position ledgers present | 16 | `trade_log.csv` and `post_trade_holdings.csv` contain the same 16 ordinary IDs. |
| Pending candidate | 1 | `WQ_ALPHA_018` has pending target rows only. |
| Combined Strategy | 1 | Derived from available ordinary operational ledgers. |
| Total inventory entities | 19 | 17 expected ordinary slots + Combined + pending WQ. |
| Current canonical rows | 18 | #000017 ordinary entity is absent from canonical registry. |

## Inventory

| Display ID | Internal ID | Strategy Name | Entity Type | Current Operational Status | Operational Daily Ledger | Trade Rows | Holdings / Position Rows | Research Artifacts | Effective Date | Blocker |
|---|---|---|---|---|---|---|---|---|---|---|
| #000001 | C3A1_002 | Relative Strength 12-1 | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000002 | C3A1_003 | Relative Strength 6-1 | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000003 | C3A1_013 | Low Amihud Illiquidity | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000004 | C3A2_008 | Slow Momentum 9-1 | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000005 | C3A1_001 | Residual Momentum 12-1 | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000006 | C3A1_015 | Price Efficiency | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000007 | FUNDAMENTAL_MOMENTUM | Fundamental Momentum | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000008 | EARNINGS_QUALITY | Earnings Quality | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000009 | MARGIN_IMPROVEMENT | Margin Improvement | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000010 | OVERNIGHT_INTRADAY_ENSEMBLE | Overnight & Intraday Reversal Ensemble | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000011 | FILING_SHOCK_CONTINUATION | Filing Improvement Continuation | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000012 | FUNDAMENTAL_SHOCK_RECOVERY | Fundamental Shock Recovery | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000013 | CASH_FLOW_GROWTH_QUALITY | Cash-Flow Growth Quality | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000014 | OVERNIGHT_GAP_REVERSAL_REDUCED_TURNOVER | Large-Gap Reversal, Reduced Turnover | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000015 | LIQUIDITY_ADJUSTED_MOMENTUM | Liquidity-Adjusted Momentum | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000016 | POST_FILING_CASH_FLOW_SURPRISE | Post-Filing Cash-Flow Surprise | ORDINARY_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | YES | YES | YES | 2026-06-04 |  |
| #000017 | MISSING | MISSING | ORDINARY_STRATEGY | ORDINARY_APPROVED_BUT_OPERATIONAL_LEDGER_MISSING | NO | NO | NO | NO | N/A | No ordinary strategy entity exists for `#000017` in the current canonical registry. The `configured_strategy_count=17` and `successful_strategy_count=17` are explained by `CURRENT_ACTIVE_IDS = LEGACY_ACTIVE_IDS + WQ_ALPHA_018`, while WQ only has pending target rows and no execution ledger. |
| #COMBINED | COMBINED_PORTFOLIO | Combined | COMBINED_STRATEGY | RECONSTRUCTED_PAPER_BACKFILL | YES | NO | NO | YES | 2026-06-04 | Derived from ordinary net strategy returns; no separate Combined trade ledger. |
| #000018 | WQ_ALPHA_018 | Low Intraday Range & Open-Close Correlation | PENDING_CANDIDATE | PRE_OPERATIONAL | NO | NO | NO | YES | 2026-06-15 | Pending target rows exist, but no canonical signal date, execution rows, position rows, or verified execution provenance exists. |

## Recovery Result

No valid 17th ordinary operational ledger was found in the current canonical bundle, current output ledgers, current strategy registry, current trade/holding ledgers, or the read-only legacy project path.

The missing ordinary entity is therefore the `#000017` ordinary strategy slot itself, not a recoverable named strategy. The current source data proves only 16 ordinary operational daily ledgers. `WQ_ALPHA_018` is `#000018` and remains a pending candidate; it must not be reclassified as the missing ordinary active strategy.

Result: `FAIL_WITH_DATA_BLOCKER`.
