# Checkpoint 05 — fail closed on future-dated evidence

## Product decision
A strategy setup is decision-ready only when its quote timestamp is parseable, timezone-aware, no older than the configured freshness window, and not materially in the future. A future timestamp must never authorize an opportunity or paper approval.

## Engineering changes
- Strategy freshness now rejects missing quotes, malformed timestamps, timezone-naive timestamps and timestamps more than five seconds ahead of UTC.
- Existing maximum quote-age policy remains unchanged.
- Added a workflow regression covering a future-dated latest quote and confirming paper approval is rejected without creating a paper order.

## Acceptance criteria
- Fresh timezone-aware observations within the configured age remain eligible.
- Expired, malformed, naive and materially future-dated observations fail closed.
- Paper approval rechecks the latest quote and does not create an order when evidence is invalid.

## Validation status
- Source and test changes committed on an isolated branch.
- Automated tests have not been executed in this environment. Opening the PR requests repository CI; results must be checked before approval.
- No merge, deployment, external market calls, credentials, or live execution.

## Next handover
Add explicit entry/invalidation/stop/target fields only with user-defined semantics and instrument precision. Then implement risk sizing with fees/slippage and ensure no historical look-ahead.