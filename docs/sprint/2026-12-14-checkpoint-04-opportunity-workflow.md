# Sprint checkpoint 04 — opportunity workflow handover

Date: 2026-12-14 (IST)
Branch: sprint/2026-12-14-opportunity-workflow-handover
Base: main

## Product review

The existing product already has the essential workflow primitives. Do not rebuild them:
- Account-owned discovery watchlists (maximum 20 instruments).
- Structured strategies derived from journal decisions.
- Strategy qualification requires at least 10 completed reviews and a 70% observed win rate.
- A proposal is created when a newly recorded user price enters a qualified strategy's matching condition.
- Every proposal requires explicit approval or rejection.
- Approval rechecks strategy eligibility, matching condition, quote freshness and displayed quote ID; paper order creation is serialized and idempotent.
- No broker order is sent.

## Verified limitations and product gaps

1. Watchlist discovery prices are not automatically persisted as journal quotes. A user must deliberately record an observation before strategy evaluation can create a proposal. Preserve this explicit boundary; do not silently turn streaming market ticks into journal evidence.
2. A strategy stores a single threshold condition (above / below) and trigger price. The current model does not define timeframe, entry zone, stop/invalidation level, target, or setup expiry. Do not imply those are supported.
3. A proposal is a historical-rule match, not a validated trading signal. Historical journal outcomes are self-reported and do not establish predictive probability.
4. Existing approval freshness is based on the recorded quote timestamp. It is not a live exchange execution price, nor a futures quote.
5. Crypto discovery is spot-oriented. CoinSwitch futures, funding, mark/index prices, open interest and liquidation feeds remain separate future integrations.

## Acceptance criteria for the next implementation

- A watchlist asset can be taken into an explicit observation flow without losing exact market/instrument identity.
- Before a decision is recorded, show asset, currency, provider/source (when known), observation timestamp, and whether it is user-recorded or provider-retrieved.
- A proposal displays the exact strategy rule, completed review count, wins, observed win rate, trigger price, and quote observation that caused the match.
- Clearly label proposals as historical-rule matches, not buy/sell recommendations or probability forecasts.
- Missing or stale evidence blocks provider-based proposal approval; manual observation remains available but is labelled as such.
- Rejections remain final; approval remains explicit, owner-scoped, and paper-only.
- No background websocket tick silently creates a quote, snapshot, decision, or order.
- Tests cover owner isolation, qualification boundaries, threshold crossing/re-entry, stale/missing quote rejection, quote-ID mismatch, rejected proposals, and concurrent once-only approval.

## Engineering sequence

1. Complete and validate PR #16 (visible stale quote handling) before relying on its UI changes.
2. Implement an explicit watchlist-to-observation action with source/time context.
3. Improve proposal presentation using existing persisted evidence; avoid schema expansion until timeframe/invalidation semantics are designed.
4. Add regression tests against the real API and disposable database.
5. Keep futures integration out of scope until a read-only provider and instrument semantics are verified.

## Validation evidence at handover

- Repository code inspected on main: web/discovery.js, app/api_discovery.py, app/api_strategy.py, and app/strategy_engine.py.
- PR #16 GitHub Actions run 49166948864 completed successfully. Its build-and-test job passed dependency installation, standalone C++ tests, pybind11 build, native engine selection and parity checks.
- This documentation-only handover has not run the application test suite.
- No merge, deployment, paid service, exchange credential, or real-money action was used.

## Product-to-engineering handover

Build the next thin slice around explicit watchlist → observation → explainable historical-rule proposal → user approval. The product must be honest about what it knows and must not manufacture a timeframe, invalidation, or futures context that the current data model does not contain.