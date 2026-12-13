# Market Memory sprint handover — 14 December 2026

## Checkpoint 01: repository and product audit

**Primary repository:** https://github.com/logan9e7/Market_memory_pro  
**Base:** `main` at `8d74e562ebed961942af4d691989497e5da0a543`  
**Working branch:** `sprint/2026-12-14-market-memory-audit`  
**Audit date:** 2026-12-14

### Product developer handover

The strongest existing product loop is not a new signal generator. It is a decision-quality loop:

1. Discover a crypto spot pair.
2. Observe a quote with venue, currency and timestamp.
3. Record the thesis, side, condition and exact trigger.
4. Review completed outcomes using realized results.
5. Let the deterministic engine propose only evidence-qualified setups.
6. Require explicit user approval for paper-only execution.
7. Review performance after fees and slippage before changing rules.

This matches the product's existing memory-first principle and avoids pretending that a short historical win rate predicts future results.

**MVP acceptance criteria**
- A user can maintain a watchlist of crypto pairs and distinguish exchange/quote source.
- Every quote visibly carries provider and observation time; stale or unavailable data is never silently treated as current.
- A decision stores the setup, side, condition, trigger, entry/observation price and rationale.
- Outcome review is immutable once completed.
- Performance summaries disclose sample size and costs; no forward win-probability claim.
- Any opportunity remains a proposal until individually approved; execution stays paper-only.
- The workflow remains useful without paid AI or broker credentials.

### Software developer handover: observed repository state

Verified from current source and README:
- FastAPI same-origin web application; SQLite local and PostgreSQL hosted configuration.
- Authenticated owner-scoped journal, quote capture, snapshots, visit capture, decisions and immutable reviews.
- Strategy engine, alerts, historical evidence qualification and explicit paper-only approvals.
- Discovery supports crypto prices, search/quotes for India/FO and US markets, plus account-owned watchlists (up to 20).
- Crypto discovery adapter uses Binance spot with Kraken spot fallback and returns provider, currency and timestamps.
- Read-only market candle routes exist for Binance spot, Upstox and Alpaca; India/US integrations require server credentials.
- Quant endpoints provide deterministic trade statistics and Black-Scholes calculations; native C++ may be optional outside strict production.
- AI Insights is optional and sends selected private journal evidence to a configured LLM only on demand.
- Tests directory includes discovery, backend contracts, authentication, AI evidence, browser smoke, PostgreSQL smoke and additional suites.

### Important scope correction

The existing crypto feed is **spot**, not CoinSwitch futures. No connected futures execution or CoinSwitch order adapter was verified. Do not label spot quotes as futures data, infer funding/open interest where absent, or enable live orders. The first sprint should improve the spot decision-memory workflow and establish a clean provider boundary before any futures integration is considered.

### Risks / gaps to validate next
1. Confirm the actual test suite and CI status against this exact base SHA; source inspection is not a test run.
2. Verify quote timestamps and stale-state handling end-to-end in Discovery UI, not just the provider adapter.
3. Check Binance/Kraken fallback pair mapping and ensure mixed-provider results are clearly identified per quote.
4. Confirm fees, spread and slippage can be recorded or incorporated in realized paper-trade reviews; current quant endpoint expects returns already net of costs.
5. Verify production deployment revision and database readiness independently. Documentation says a Render service exists but also lists operator items not yet verified; do not deploy or change service settings in this sprint without separate authorization.
6. Confirm actual current GitHub Actions workflow status before calling CI green.

### Next checkpoint

Product developer: convert the above into a short, testable acceptance checklist for quote freshness, provider identity and a single crypto spot watchlist-to-decision-to-review journey.

Software developer: inspect the UI and tests for those paths; run the documented SQLite suite in a safe disposable environment, record exact counts/results, and fix only reproducible issues. Do not modify production data or merge/deploy.

### Sprint constraints
- No live trades, exchange account writes, money movement, or broker execution.
- Never request API secrets in chat; use server-side secret management only if a later provider integration is approved.
- No paid services or subscriptions without explicit budget approval.
- No profitability guarantees. Evaluate strategies out of sample and net of realistic costs.
