# 14 December 2026 — Checkpoint 11 product review and monetization hypothesis

## Product-to-engineering handover

### Verified product baseline
- Primary repository: `logan9e7/Market_memory_pro`, default branch `main`.
- Repository API confirms pull, push, maintain and admin permissions for the connected GitHub identity.
- The older `Immrtldragon98/Market_Memory` is a separate TypeScript repository. The connected identity has pull-only access; it remains reference material, not the development target.
- The current README describes a runnable FastAPI + same-origin UI with SQLite/PostgreSQL, owner-scoped journal data, manual observations and immutable snapshots, alerts, a deterministic historical-rule opportunity detector, per-opportunity approval, and once-only paper order creation.
- No real broker execution exists. The current opportunity gate uses self-reported completed journal reviews (at least 10 and at least 70% win rate); this is a minimum evidence filter, not a calibrated probability.
- The current README does not establish a CoinSwitch futures feed. Do not label spot quotes as futures data.
- The existing quant API calculates statistics from supplied returns; it is not itself a realized fill-and-cost ledger.
- AI Insights is optional and sends selected journal evidence to a configured OpenAI-compatible provider only when requested. Provider charges and privacy implications must be disclosed.

### Checkpoint 10 validation — actual GitHub evidence
For commit `68a988770e0c3dde7aebdb22ac4b4b17f2893b72` (PR #23), GitHub Actions reported:
- Application checks: success. The workflow ran `python -m unittest discover -s tests -v`, `node --check web/app.js`, shell validation and the PostgreSQL TLS workflow.
- Browser smoke: success. Chromium exercised the Research Desk UI.
- Hybrid quant checks: success. Standalone C++ tests, pybind11 build, native selection and parity checks passed.
These are CI results for PR #23, not a merge or production release. PR #23 remains open/draft at this review point.

### Product review
The strongest user value is a disciplined short-horizon decision-memory loop:
1. Record a timestamped, source-labelled observation.
2. Review a transparent setup and its exact trigger/invalidation rule.
3. Calculate quantity from a user-selected loss budget and costs.
4. Explicitly approve a paper-only action.
5. Reconcile simulated fills, fees, funding and slippage.
6. Evaluate chronological net outcomes and uncertainty.

The app should not imply that historical journal win rate is a forward probability, that a proposed opportunity is a recommendation, or that a simulated approval is an executed fill.

### Prioritized release blockers
1. Resolve and integrate the small open PR stack deliberately; avoid assuming draft branches are on `main`.
2. Verify stale/future quote rejection and visible source/timestamp state end-to-end.
3. Decide whether the risk calculator is to be integrated; PR #19 currently describes a standalone module.
4. Implement a simulated fill ledger with immutable entry/exit events, partial exits, fees and funding records before claiming realized net performance.
5. Connect quant evaluation to closed, chronological ledger outcomes; disclose missing costs and sample size.
6. Verify production configuration, backup enablement, restore drill and operational readiness independently. CI is not production sign-off.

### Monetization hypothesis — later, not now
**Do not monetize signals or promise returns.** First validate that a small cohort repeatedly uses the journal and risk workflow and that cost-aware reporting improves review discipline.

Potential staged model:
- Free core: manual observations, journal, basic watchlists, paper-only workflow and transparent basic risk calculations. This keeps the product useful without external credentials.
- Paid individual tier (hypothesis): richer personal analytics, exports, configurable review reports and optional multi-device sync/backup after privacy and operating costs are understood.
- Optional AI add-on: explicitly opt-in evidence summaries with provider/cost disclosure and user controls. Do not bundle unbounded model usage into a low fixed subscription.
- Later team tier only if real demand emerges: shared research workspaces and audit controls, with strict tenant isolation.

Avoid broker referral commissions, paid signal ranking, performance-based claims and any monetization that rewards excessive trading. Do not buy infrastructure or enable paid providers during this sprint.

### Validation gates before pricing
- Measure activation, weekly retained journal users, completed paper reviews and the fraction of trades with complete costs.
- Validate net-performance calculations against hand-computed fixtures.
- Test export, account deletion/retention policy, privacy disclosures and backup recovery.
- Estimate hosting, data and optional LLM cost per active user before selecting prices.
- Run a small opt-in user study; do not infer willingness to pay from repository activity.

### Engineering-to-product handover
- Changed files in this checkpoint: this handover only.
- Commit and PR details are recorded in the pull request after creation.
- Tests: no application code changed; no new tests run. Existing PR #23 CI evidence is recorded above.
- Blockers: no local checkout/runtime was available in this connector session; no production service or secret configuration was inspected.
- Next action (checkpoint 12): stabilize and review open PRs, verify CI for each relevant code change, reconcile duplicated request-resilience PR #22/#23, and produce a truthful release-readiness checklist. Do not merge, deploy, or enable real-money execution.
