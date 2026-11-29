# Evidence integrity update

November 29, 2026. The user authorized improvements across the existing research and backtester apps following the comprehensive audit.

- `development.equal_account_volatility` is a descriptive comparison built from the strategy's complete daily account return series and same-date ETF returns. It includes cash days, reports achieved annual volatility on both sides, CAGR, drawdown and the ETF fraction. It is fitted retrospectively, assumes zero cash yield, and excludes financing and benchmark rebalancing costs. It does not change registered Lead v2/v3 definitions or their results.
- Evidence cards carry the exact SHA-256 of the simulation export. Filters from different code, data or development windows are excluded. The research reader also checks versions, dates and availability.
- Export JSON and trade-list CSV bytes are preserved by Git attributes so a checkout cannot invalidate evidence hashes by converting line endings.
- All three runners configure holdout identity using effective costs, windows, seed, draws and method. Existing ledger entries are reconciled read-only with their original trial metadata. Mismatches refuse reuse and automatic recomputation; append-only ledgers are not rewritten.
- Indicator-study method 4 bounds diagnostic forward outcomes at the holdout end. Existing legacy holdouts remain historical context, lose confirmation labels and cannot trigger a new look under their current study versions. A corrected research study requires separate preregistration; this update does not claim to restore an untouched sample.
- Trade and filter methods remain version 3. Rule locks and registered signal/exit/verdict parameters are unchanged. The weekly task now refuses an unexpected branch, staged changes or dirty research code.

Use **Run trade simulation**, then **Run filter tests** against the same committed code and data snapshot, and rebuild Research. The Review page shows the added account comparison. Source metadata and incompatible-data warnings are preferable to silently mixing results from different runs.

The research app's [usage guide](../../trading-research/docs/USING_INTRADAY_AND_REVIEW.md) describes the complete workflow.

Validation: 57 tests passed; all ten provenance tests passed again after adding the trade-list CSV hash. Trade and filter runs on committed code `d3196f1` generated the November 29 reports at 20:09:32 and 20:09:50 UTC. They preserve the same six Lead verdicts, export compatible evidence and append two normal trial records (20 total). The original holdout ledger bytes remain unchanged. Research's offline rebuild and browser/API checks passed, including the six equal-volatility comparison rows.
