# Checkpoint 07 — paper-trade ledger product/engineering handover

Date: 2026-12-14

## Repository facts verified

- Current default branch is `main` at `8d74e562ebed961942af4d691989497e5da0a543`.
- Existing journal stores a decision's reference price, strategy, note, outcome (win/loss), lesson and review timestamp.
- Existing paper approval creates one idempotent `paper_orders` row with opportunity, quantity, reference price and timestamp.
- There is no broker fill, exchange order ID, executed quantity, actual entry/exit, realized P&L, funding or fee ledger in the current paper-order schema.
- The standalone cost-aware sizing service is proposed in PR #19 (`0430025a6e9236967862996a38099e3880c30b10`), not on `main`. It is not yet wired to an API or UI.
- PR #19's two GitHub Actions workflows (Application checks and Hybrid quant checks) completed successfully for that head commit. This confirms CI for that commit; it does not mean PR #19 is merged or that the sizing UI exists.

## Product decision

Do not label a win/loss journal review as realized trade performance. A useful paper-trade ledger must distinguish:

1. **Plan** — setup, side, timeframe, intended entry, stop, target, planned quantity, risk budget, leverage, fee and slippage assumptions.
2. **Simulated fills** — explicit user-entered entry/exit prices, filled quantity and timestamps; no fabricated exchange fill.
3. **Costs** — entry/exit fees, slippage and (where supplied) funding, with currency and assumptions recorded.
4. **Outcome** — gross P&L, net P&L, return on notional, return on allocated margin (clearly labelled), realized R multiple, exit reason and notes.
5. **Provenance** — manual/paper source, immutable event history and explicit distinction from live broker execution.

## Acceptance criteria for implementation

- Preserve the existing decisions and paper_orders tables; add versioned, non-destructive migration(s).
- Enforce owner scoping on every read/write.
- Use decimal-safe arithmetic for money/quantity (or document and test the chosen precision/rounding policy).
- Prevent negative quantities, unsupported sides, mismatched currencies and exit quantity above filled entry quantity.
- Support partial exits and calculate weighted realized P&L across fills.
- Idempotency keys prevent duplicate fill events on retries.
- Corrections are append-only reversal/adjustment events, not silent rewrites.
- Missing fees/funding remain explicitly unknown; never silently assume zero in a displayed net result.
- Add API tests for ownership, duplicate submissions, partial exits, rounding, cost handling, invalid geometry and immutable history.
- UI must visibly label all records as paper/manual; no exchange order submission.

## Engineering handover

The existing UI's completed win/loss review is useful qualitative feedback but is not an execution ledger. Implement the ledger as a separate domain linked optionally to a paper approval, without converting existing decisions into invented fills.

Branch: `sprint/2026-12-14-paper-trade-ledger-audit`
This checkpoint is an audit/specification handover only. No application code, schema or production data changed. No local tests were run in this environment.

## Next

First validate PR #19's risk module and review its cost model. Then implement the append-only paper fill ledger and tests; only after that connect the risk calculator to the approval UI.