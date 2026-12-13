# Sprint checkpoint 02 — quote freshness contract

Date: 2026-12-14
Workstream: product + engineering
Branch: `sprint/2026-12-14-market-data-freshness`

## Product handover

For short-horizon crypto decisions, a quote must communicate whether it came from a live provider request or a short-lived application cache. A timestamp alone is insufficient if the UI cannot tell the user that the response was served from cache.

Acceptance criteria:
- Every successful discovery-price response identifies cache hit/miss.
- A cache hit reports its age in seconds and the configured 15-second maximum.
- Cached data is never labelled stale while within the TTL.
- Expired cache entries are fetched again; provider failure remains an explicit error rather than silently presenting expired data.
- Existing quote timestamps, provider identity, currency, and fallback semantics remain unchanged.

## Engineering changes

- `app/api_discovery.py`: cache responses now include a `cache` object with `hit`, `age_seconds`, `max_age_seconds`, and `stale`. Cached payloads are copied before adding response metadata so the stored payload is not mutated.
- `tests/test_discovery.py`: extended provider/cache regression coverage for cache miss and hit metadata, age bound, stale=false, and single upstream request.

## Verification status

- Tests were added/updated but were **not executed in this environment**. Run:
  `python -m unittest tests.test_discovery -v`
  and then the complete repository suite from README.
- No live exchange request was made as part of this checkpoint.
- No deployment, merge, or real-money execution was performed.

## Known limits / next handover

- The 15-second cache is process-local and serializes concurrent discovery fetches under one async lock; multi-worker cache consistency is not provided.
- This change exposes API metadata. Confirm the frontend visibly renders provider, quote timestamp, cache age, and an explicit stale/error state before treating a quote as decision-ready.
- Next: inspect quote rendering in `web/app.js`, add a clear freshness indicator and tests for provider outage/expired-cache behavior, then evaluate futures-specific feed requirements separately from spot.
