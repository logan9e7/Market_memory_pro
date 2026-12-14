# Checkpoint 08 — performance evaluation contract

Date: 2026-12-14
Base: main at 8d74e562ebed961942af4d691989497e5da0a543

## Product-to-engineering handover

The product goal is to determine whether a paper-trading process has positive, repeatable results after execution costs. Do not infer realized performance from strategy-review labels.

### Verified current implementation

- `POST /api/quant/trades` accepts a list of decimal-fraction returns and delegates to `quant_hybrid.trade_stats`.
- `app/quant.py` reports count, win rate with Wilson interval, mean and sample standard deviation, profit factor, compounded return and maximum drawdown.
- The quant API validates finite returns in the interval (-1, 1000).
- The service caveat explicitly says inputs must already be net of costs.
- The journal's decision review stores only a self-reported win/loss and lesson. The current paper approval workflow is not an exchange fill ledger.
- No verified closed-trade ledger, partial-fill accounting, funding ledger or per-trade fee/slippage record exists in the current main branch.
- Existing `app/database.py` has a fixed insert-ID allowlist; any future ledger tables need deliberate PostgreSQL ID handling and versioned migrations.

## Critical dependency

Do not implement performance aggregation against hypothetical fills. Checkpoint 07's proposed ledger specification is on open PR #20, not main, and must be reviewed before the evaluator is integrated. Its documentation is not a persisted ledger implementation.

## Evaluation contract (after a ledger exists)

1. Use only closed, owner-scoped paper trades with complete entry and exit quantities and prices.
2. Preserve every fill as an immutable event. Support partial exits and remaining open quantity.
3. Store fee amount, fee currency, funding amount and slippage assumptions/observations separately. Unknown is not zero.
4. Normalize all P&L into the trade's declared reporting currency using a timestamped, sourced conversion rate. If conversion is missing, exclude from normalized totals and disclose the excluded count.
5. Calculate gross realized P&L from matched quantities, then subtract known fees and funding to produce net realized P&L. Never double-count estimated costs already embedded in fill prices.
6. Keep open/unrealized P&L separate from closed realized performance.
7. Expose sample size, date range, excluded/incomplete trades and cost coverage beside every metric.
8. Report expectancy per closed trade, win rate with Wilson interval, average win/loss, payoff ratio, profit factor, cumulative net return and peak-to-trough drawdown. Define treatment of zero-P&L trades explicitly.
9. Group by strategy, side and timeframe only when those labels were captured at decision time. Avoid survivorship and look-ahead leakage.
10. Do not present a small-sample win rate as a forecast or guarantee.

## Acceptance tests for the future implementation

- Long and short round trips with entry/exit fees.
- Partial exit followed by final close; quantities reconcile exactly.
- Funding debit and credit affect net P&L with correct sign.
- Missing fee, funding or FX conversion remains unknown and is disclosed.
- Duplicate event submission is idempotent; conflicting reuse returns 409.
- Cross-user reads and writes are rejected.
- Open trades are excluded from realized metrics.
- Zero trades and all-win/no-loss samples do not crash or imply infinite certainty.
- Drawdown uses chronological equity after each closed trade, with an explicit starting capital convention.
- Reordered timestamps are rejected or deterministically ordered by persisted event sequence.
- Cost coverage and excluded-trade counts reconcile with source rows.

## Engineering next steps

1. Review and reconcile PR #20 with the current schema before implementation.
2. Build versioned SQLite and PostgreSQL migrations for ledger events; update the Postgres insert-ID allowlist if required.
3. Add owner-scoped ledger endpoints and immutable, idempotent fill/cost events.
4. Add deterministic realized-P&L service with currency and completeness checks.
5. Extend API and UI only after the service tests pass.
6. Run `python -m unittest discover -s tests -v`, `node --check web/app.js`, and the optional browser smoke test where Chromium/Playwright are available.

## Engineering-to-product handover

This checkpoint intentionally commits a verified implementation contract rather than fabricating ledger-backed metrics. Current main already has a useful statistics endpoint, but it relies on caller-supplied net returns and is not connected to actual simulated fills. The ledger is the prerequisite for trustworthy performance evaluation.

No deployment, merge, broker connection or live order is authorized by this work.
