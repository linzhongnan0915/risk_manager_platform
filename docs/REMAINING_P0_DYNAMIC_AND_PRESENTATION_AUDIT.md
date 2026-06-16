# Remaining P0 Dynamic And Presentation Audit

Audit date: 2026-06-16

Scope: remaining platform credibility and dynamic-scaling issues after the Strategy Monitor primary/secondary status hierarchy fix. This audit did not refactor application logic.

## Task 20B-2A Implementation Follow-Up

Implementation date: 2026-06-16

Status update: P0-DYN-006, P0-DYN-007, P0-DYN-008, P0-DYN-009, and P0-DYN-010 were addressed by the yfinance holding-to-strategy-to-portfolio refresh propagation pass. Missing-to-zero rendering was also corrected where touched for P0-DYN-002, P0-DYN-004, and P0-DYN-005. The original issue writeups below are retained as the audit baseline.

Remaining P0 areas after this pass include placeholder fallback artifacts, broader operating-period chart date alignment beyond the operational NAV path, hardcoded 16/17/18 dynamic-scaling assumptions, research universe static snapshots, correlation membership scaling, daily report date specificity, and remaining presentation wording outside the touched refresh/dashboard paths.

Strategy Monitor status hierarchy note: the old primary status, Paper Provenance Pending headline issue, Combined Active Composite primary status, and `#000018 APPROVED_PENDING / PRE_OPERATIONAL` display remain treated as already fixed/do-not-reopen items.

## Working Tree Baseline

- `git status --short` was first attempted from `D:\Global_Ai\Risk_Manager_Platform_Workspace` and failed because that folder is not a Git repository.
- Reran from repo root `D:\Global_Ai\Risk_Manager_Platform_Workspace\30_ui_phase1`.
- Current uncommitted files are only a subset of the allowed baseline:
  - `dashboard/foundation-app.js`
  - `dashboard/foundation.css`
  - `tests/test_phase1_foundation.py`
- `git diff --stat` from repo root:
  - `dashboard/foundation-app.js`: 5 lines changed
  - `dashboard/foundation.css`: 2 lines changed
  - `tests/test_phase1_foundation.py`: 38 lines changed
  - total: 37 insertions, 8 deletions
- No push or deploy was performed.
- Strategy Monitor primary/secondary status hierarchy was not changed.

## Issues

### P0-DYN-001

1. issue_id: P0-DYN-001
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 28-54, `fallbackArtifact`
5. current behavior: The legacy dashboard fallback artifact invents an `as_of_date` of `2026-06-04`, zero risk metrics, empty series, zero strategy count, and normal-looking news/watch fields when the generated artifact is unavailable.
6. why it damages credibility: Missing data can render as a valid zero-risk, zero-strategy, normal-watch dashboard instead of a hard data failure. This is especially dangerous for daily performance, risk, and operational credibility.
7. correct dynamic source or display rule: If the canonical artifact is missing, stale, or schema-invalid, the UI must render `DATA_MISSING` / `ARTIFACT_UNAVAILABLE` with no synthetic date, no zero risk metrics, and no normal status.
8. recommended fix: Remove the numeric/date fallback artifact from production render paths. Replace with an explicit unavailable contract carrying `data_state: DATA_MISSING`, `artifact_required: true`, and a blocking UI state.
9. suggested test: Add a test that temporarily makes `output/dashboard_artifact.json` unavailable and asserts the UI/server does not emit `2026-06-04`, zero risk metrics, or `normal` watch status.

### P0-DYN-002

1. issue_id: P0-DYN-002
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 64-66, `num`
5. current behavior: `num(value)` returns `"0.00"` for non-finite or missing values.
6. why it damages credibility: Missing Sharpe, volatility, quantity, exposure, and other numeric values can appear as real zeroes. A zero Sharpe or zero exposure has economic meaning; it must not be used as a missing-data placeholder.
7. correct dynamic source or display rule: Missing/non-finite values must display as `N/A`, `DATA_MISSING`, or a field-specific blocker, never as numeric zero.
8. recommended fix: Change general numeric formatting to return `N/A` for missing values, then only render true `0.00` when the source value is explicitly finite zero.
9. suggested test: Add a formatting test covering `null`, `undefined`, `NaN`, and `0`, asserting only finite zero renders as `0.00`.

### P0-DYN-003

1. issue_id: P0-DYN-003
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 2023-2075, `drawOperatingPeriodCharts` / `drawSingleMetricChart`
5. current behavior: Operating-period charts plot values only. Date arrays are not passed into the chart renderer, and the x-axis has no date ticks. Downsampling also drops date alignment.
6. why it damages credibility: The chart can look dynamic while hiding whether plotted points match the displayed operating/backtest period. This enables chart x-axis/index ambiguity and makes date errors hard to detect.
7. correct dynamic source or display rule: Charts must carry `{date, value}` points from the same ledger/artifact source as the displayed period. Downsampling must preserve date labels for first, last, and representative ticks.
8. recommended fix: Change chart data to point objects or pass aligned labels into `drawSingleMetricChart`; validate `series.dates.length === values.length` before drawing.
9. suggested test: Add a chart data-shape test asserting the operational chart receives ledger dates and rejects mismatched value/date lengths.

### P0-DYN-004

1. issue_id: P0-DYN-004
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 3135-3157, `renderOperatingLedgerOrCharts`
5. current behavior: When observation count is below 5, missing daily return, cumulative return, and drawdown values default to `0` via `|| 0`.
6. why it damages credibility: A short operating history is exactly when missing or incomplete data must be most visible. Defaulting missing values to 0 makes incomplete daily performance look valid and calm.
7. correct dynamic source or display rule: A missing ledger value must render as `N/A` / `DATA_MISSING`, and calculations such as NAV or P&L should be skipped unless the source field is finite.
8. recommended fix: Replace `|| 0` fallbacks with finite-value guards and row-level data-state badges.
9. suggested test: Add a short-ledger fixture with null drawdown/return and assert no `0.00%` or `$0` is rendered for missing values.

### P0-DYN-005

1. issue_id: P0-DYN-005
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 3160-3172 and 3223-3239, contributors and strategy tables
5. current behavior: Strategy daily P&L, daily return, current weight, volatility, current drawdown, and cost drag frequently use `|| 0` before formatting.
6. why it damages credibility: Strategy-level missing data can be shown as `$0`, `0.00%`, or a neutral/positive class. This directly confirms the concern that individual strategy-level data may appear healthy even when not refreshed or unavailable.
7. correct dynamic source or display rule: Strategy rows must distinguish finite zero from `DATA_MISSING`, `STALE_DATA`, `PENDING_EFFECTIVE_DATE`, and `NOT_APPLICABLE`.
8. recommended fix: Introduce a strategy metric formatter that requires finite source values and a freshness/status field before rendering numeric output.
9. suggested test: `test_stale_strategy_data_not_rendered_as_healthy`.

### P0-DYN-006

1. issue_id: P0-DYN-006
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 4459-4489, `operationalStrategyRows`
5. current behavior: Pending strategy rows synthesize sleeve weight, long/short counts, and `latest_signal_date: null`; they do not expose `latest_execution_date`, `latest_metric_date`, or a data freshness state.
6. why it damages credibility: Strategy cards/details/tables cannot prove that each individual strategy was updated in the latest refresh. Missing dates are hidden behind `pending`, `0`, or blank-like display.
7. correct dynamic source or display rule: Every strategy row should carry `latest_signal_date`, `latest_execution_date`, `latest_metric_date`, `artifact_version` or `snapshot_id`, and `data_freshness_status`.
8. recommended fix: Extend the strategy-level operational contract with explicit latest dates and freshness status for every strategy, including pending and stale rows.
9. suggested test: `test_strategy_latest_dates_are_displayed`.

### P0-DYN-007

1. issue_id: P0-DYN-007
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 4563-4577, `openOperationalStrategyDetail`
5. current behavior: Strategy detail reads from `activeArtifact.shadow_live` and `shadow.strategy_details` in the browser, not from `/api/artifact/strategy-detail` or the latest operational snapshot endpoint. It displays only summary P&L and generic limitations; no latest metric date, latest execution date, artifact version, or freshness status is shown.
6. why it damages credibility: The detail panel can stay stale relative to portfolio-level refreshes and does not let a reviewer verify whether strategy-level NAV, return, Sharpe, drawdown, turnover, cost drag, status, signal date, execution date, and metric date updated after refresh.
7. correct dynamic source or display rule: Strategy detail must read the same latest artifact/snapshot contract as portfolio-level views, and the UI must display the artifact version plus strategy-specific freshness dates.
8. recommended fix: Route operational strategy detail through a latest-snapshot strategy-detail endpoint or hydrate it from `/api/operational-snapshot` after every refresh; include full strategy metrics and freshness fields.
9. suggested test: `test_strategy_detail_uses_latest_artifact_snapshot`.

### P0-DYN-008

1. issue_id: P0-DYN-008
2. priority: P0
3. file path: `src/reporting/operational_snapshot.py`
4. line number or function/component name: lines 967-1053, `refresh_operational_snapshot`
5. current behavior: `/api/refresh` refreshes delayed holding prices and strategy estimated P&L from current holdings, but it does not regenerate strategy-level official NAV/return/Sharpe/drawdown/turnover/cost-drag metrics from a new strategy artifact/ledger contract. Research evidence is reused from the prior snapshot via `_snapshot_research_evidence(prior)`.
6. why it damages credibility: Portfolio-level estimated NAV can update while strategy-level official analytics remain stale, making the dashboard look live while strategy details are not actually refreshed.
7. correct dynamic source or display rule: Refresh must either update both portfolio and strategy-level artifacts from the same versioned ledger, or explicitly mark unchanged strategy analytics as `STALE_DATA` with prior snapshot/version.
8. recommended fix: Add an artifact-version reconciliation step after refresh: portfolio summary, strategy rows, strategy detail, charts, and summary cards must share the same ledger/artifact version, or stale fields must be blocked.
9. suggested test: `test_strategy_level_metrics_refresh_after_api_refresh` and `test_portfolio_and_strategy_views_share_same_artifact_version`.

### P0-DYN-009

1. issue_id: P0-DYN-009
2. priority: P0
3. file path: `scripts/run_workstation_server.py`
4. line number or function/component name: lines 372-414, `/api/refresh-data`; lines 193-204, `_overlay_from_intraday_snapshot`
5. current behavior: `/api/refresh-data` runs `run_intraday_refresh`, overlays market monitor/news/recommendations/factor exposure/`intraday_marks`, and returns shadow intraday marks, but does not rebuild the canonical operational snapshot used by the current foundation dashboard. It also relies on the static deployment artifact for baseline fields.
6. why it damages credibility: External/manual refresh can update portfolio-level overlay data while leaving strategy-level dashboard data and the current operational snapshot stale. This matches the reported concern that individual strategy-level data may not update with latest refresh.
7. correct dynamic source or display rule: All refresh endpoints should publish one canonical latest snapshot contract or explicitly state their scope as portfolio-overlay-only.
8. recommended fix: Either make `/api/refresh-data` call the same operational snapshot refresh pipeline, or rename/label it as market-overlay refresh and prevent strategy-level views from implying it refreshed strategy analytics.
9. suggested test: `test_portfolio_and_strategy_views_share_same_artifact_version`.

### P0-DYN-010

1. issue_id: P0-DYN-010
2. priority: P0
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 4580-4586, `renderOperationalDailyPerformance`
5. current behavior: The Operational NAV chart is titled `Combined Portfolio Daily Performance` and plots `ending_nav` values without a scope label that distinguishes portfolio NAV, individual strategy sleeve NAV, or research NAV. The chart renderer also receives values only, not dates.
6. why it damages credibility: Reviewers can misread the chart as individual strategy sleeve NAV or research NAV. Without scope/date labeling, the chart can conflict with strategy rows and summary cards.
7. correct dynamic source or display rule: The chart title/caption must state `Portfolio NAV - official operational ledger` or equivalent, include as-of/source fields, and use date-aligned points from the same ledger as the table.
8. recommended fix: Add explicit scope caption and date-axis data; verify the chart, strategy rows, and summary cards derive from the same ledger artifact.
9. suggested test: `test_operational_nav_chart_scope_label_is_unambiguous`.

### P0-DYN-011

1. issue_id: P0-DYN-011
2. priority: P0
3. file path: `dashboard/research_universe.js`
4. line number or function/component name: lines 156-157 and 172-174, `rowFromCatalogItem`
5. current behavior: Research strategy rows set `daily_return: 0`, `daily_pnl: 0`, `risk_status: "watch"` for active/reference rows, and `live_risk_status: "not applicable"`.
6. why it damages credibility: Research-only strategy data can appear as if it has a real zero daily return/P&L and a benign watch status, even though there is no daily operational strategy metric.
7. correct dynamic source or display rule: Research rows should use `null` metrics with `RESEARCH_ONLY_NOT_DAILY_LEDGER` or similar, and status should reflect evidence/data availability rather than defaulting to watch.
8. recommended fix: Replace zero defaults with null plus explicit data-state labels; update downstream renderers to avoid converting null to 0.
9. suggested test: `test_stale_strategy_data_not_rendered_as_healthy`.

### P0-DYN-012

1. issue_id: P0-DYN-012
2. priority: P0
3. file path: `dashboard/research_universe.js`
4. line number or function/component name: lines 248-267, `correlationDataset`
5. current behavior: The correlation matrix dynamically uses active underlying IDs, but missing pair values default to `0`.
6. why it damages credibility: A missing correlation is materially different from zero correlation. Defaulting to zero can make diversification look stronger than evidence supports.
7. correct dynamic source or display rule: Missing correlation values must render as `DATA_MISSING`/`N/A`, and the matrix should carry row/column coverage metadata for the ACTIVE eligible list.
8. recommended fix: Validate that every ACTIVE eligible pair exists in the source matrix. If not, mark the whole matrix partial and render missing cells as unavailable.
9. suggested test: Add a research-correlation fixture with a missing ACTIVE pair and assert no `0` correlation cell is rendered.

### P0-DYN-013

1. issue_id: P0-DYN-013
2. priority: P0
3. file path: `dashboard/research_universe.js`
4. line number or function/component name: lines 281-300, `workflowRows`
5. current behavior: Workflow gates are hardcoded to `data_validation: "complete"`, `signal: "complete"`, `backtest: "complete"`, `evidence_status: "complete"`, and `human_approval_required: false`.
6. why it damages credibility: A strategy with stale/missing artifacts can appear complete and not requiring approval, which conflicts with governance and data-quality requirements.
7. correct dynamic source or display rule: Gate status must come from strategy artifact metadata, validation outputs, walk-forward status, and human-approval policy. Missing fields should block or show `DATA_MISSING`.
8. recommended fix: Build workflow rows from artifact-provided validation/gate fields; remove hardcoded `complete` and `false`.
9. suggested test: Add a strategy with missing walk-forward/validation artifacts and assert the workflow row is not `complete`.

### P0-DYN-014

1. issue_id: P0-DYN-014
2. priority: P0
3. file path: `dashboard/research_universe.js`
4. line number or function/component name: lines 303-324, `dailyReportModel`
5. current behavior: Daily report data is mostly historical composite metrics, `report_date: artifact?.as_of_date`, and `pnl_label: "Unavailable"`; it does not verify date-specific daily strategy/portfolio rows.
6. why it damages credibility: The daily report can look like a static research summary rather than a report for a specific trading date.
7. correct dynamic source or display rule: Daily report must bind to a date-specific official ledger/report artifact with `report_date`, `as_of_date`, `latest_metric_date`, and source version. If unavailable, block report generation.
8. recommended fix: Create a report-specific view model from the official operational snapshot/report artifact, not from generic research composite history.
9. suggested test: Add a fixture where `artifact.as_of_date` changes but no date-specific ledger exists, and assert the report renders `DATA_MISSING` instead of historical metrics.

### P0-DYN-015

1. issue_id: P0-DYN-015
2. priority: P0
3. file path: `src/reporting/operational_snapshot.py`
4. line number or function/component name: lines 23-26, 581, 853-865
5. current behavior: Active sleeve counts and capital basis are constants: 16 ordinary, 17 current top-level, 18 post-admission; strategy sleeve weight is `1 / TOP_LEVEL_ACTIVE_SLEEVES`.
6. why it damages credibility: The system cannot dynamically scale if strategies are added/removed, and future data will still report old membership counts/weights.
7. correct dynamic source or display rule: Counts, top-level sleeves, pending sleeves, and equal weights must derive from the membership timeline/registry and effective date.
8. recommended fix: Replace constants with membership-derived counts, preserving the current fixed values only as validation expectations in fixtures.
9. suggested test: Add a fixture with a different number of executed/pending strategies and assert capital reconciliation and sleeve weights sum to 100%.

### P0-DYN-016

1. issue_id: P0-DYN-016
2. priority: P0
3. file path: `dashboard/foundation-app.js`
4. line number or function/component name: lines 20, 23-24
5. current behavior: The foundation dashboard still displays hardcoded presentation text such as pending count `1`, `16 standalone active strategies`, `16 ordinary + Combined`, `0%` live allocation, and `Research`.
6. why it damages credibility: Some values are true for the current fixture but not contract-derived. If the registry changes, the UI will contradict the data source.
7. correct dynamic source or display rule: All counts, live allocation, execution status, mode, and membership labels must be sourced from the canonical operational snapshot.
8. recommended fix: Bind these details to `strategy_entity_inventory`, `capital_reconciliation`, and explicit governance fields.
9. suggested test: Add a non-16/17/18 fixture and assert no hardcoded count text remains.

### P1-DYN-017

1. issue_id: P1-DYN-017
2. priority: P1
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 120-127, `investmentStart` / `portfolioSeriesForDisplay`
5. current behavior: `investmentStart` falls back to `2026-06-04`, and `portfolioSeriesForDisplay` falls back from live series to historical portfolio series.
6. why it damages credibility: A missing operating start date or live series can silently become a fixed period or historical series.
7. correct dynamic source or display rule: Fallback from live to historical series must be explicitly labeled and should not reuse an operating-period caption.
8. recommended fix: Return a source label with the series and block operating-period displays when the live series is unavailable.
9. suggested test: Assert missing live series renders `HISTORICAL_RESEARCH_CONTEXT` rather than an operating-period chart.

### P1-DYN-018

1. issue_id: P1-DYN-018
2. priority: P1
3. file path: `dashboard/app.js`
4. line number or function/component name: lines 4522-4529, `renderOperationalCommandCenter`
5. current behavior: The membership block says `Total research allocation 100%` beside operational membership and live allocation fields.
6. why it damages credibility: It can blur research allocation, paper/shadow allocation, and live funded allocation.
7. correct dynamic source or display rule: Use separate labels for research composite weights, operational paper/shadow sleeve weights, and real funded allocation.
8. recommended fix: Rename or split the summary strip into explicit scopes.
9. suggested test: Assert no operational command center label contains `Total research allocation 100%` unless it is inside a research-only panel.

## Already Fixed / Do Not Reopen

- Old primary status hierarchy issue.
- Paper Provenance Pending headline issue.
- Combined Active Composite primary status.
- `#000018 APPROVED_PENDING / PRE_OPERATIONAL` display.

## GPT_REPORT

- total remaining issues found: 18
- P0 remaining issues: 16
- top 5 next fixes in order:
  1. Make strategy-level refresh share the same artifact/snapshot version as portfolio-level refresh, or mark strategy analytics `STALE_DATA`.
  2. Remove numeric/date fallback artifacts and all missing-value-to-zero rendering in active dashboard paths.
  3. Add latest strategy dates: `latest_signal_date`, `latest_execution_date`, `latest_metric_date`, and data freshness status.
  4. Date-align performance charts and make Operational NAV chart scope unambiguous.
  5. Replace hardcoded 16/17/18 counts and hardcoded workflow gates with membership/artifact-derived values.
- files most likely requiring modification:
  - `dashboard/app.js`
  - `dashboard/research_universe.js`
  - `dashboard/foundation-app.js`
  - `src/reporting/operational_snapshot.py`
  - `scripts/run_workstation_server.py`
  - `src/market/artifact_bootstrap.py`
  - `tests/test_phase1_foundation.py`
  - `tests/test_shadow_live_dashboard.py`
- tests that should be added:
  - `test_strategy_level_metrics_refresh_after_api_refresh`
  - `test_strategy_detail_uses_latest_artifact_snapshot`
  - `test_stale_strategy_data_not_rendered_as_healthy`
  - `test_strategy_latest_dates_are_displayed`
  - `test_portfolio_and_strategy_views_share_same_artifact_version`
  - `test_operational_nav_chart_scope_label_is_unambiguous`
  - chart date/value alignment test for operating-period charts
  - missing correlation pair does not render as zero
  - non-16/17/18 membership fixture scales counts and weights dynamically
  - missing artifact does not render placeholder date or zero risk metrics
- whether current Strategy Monitor status changes remain untouched: Yes. No application or test refactor was performed; only this audit document was added.
