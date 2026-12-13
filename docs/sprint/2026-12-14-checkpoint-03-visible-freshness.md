# Sprint checkpoint 03 — visible quote freshness

Date: 2026-12-14
Branch: `sprint/2026-12-14-visible-quote-freshness-clean`

## Product handover

A quote can be recent when loaded and become stale while the user is reading it. Discovery must distinguish an available quote from a decision-ready quote. A missing or invalid timestamp is not proof of freshness.

## Acceptance criteria

- A quote is decision-ready only when it has a parseable timestamp no more than 90 seconds old.
- Timestamps more than five seconds in the future are rejected as fresh to allow small clock skew only.
- Discovery rows visibly label stale quotes.
- Asset details explain that stale quotes must be refreshed before capture.
- The capture action is disabled for missing, invalid, future-dated, or stale quotes.
- Manual capture remains available and is clearly distinct from provider-quoted capture.
- Provider and exchange identity remain visible; Binance and Kraken are spot feeds, not futures feeds.

## Engineering changes

- `web/discovery.js`: centralized quote freshness predicate and applied it consistently to discovery rows, asset detail capture, and the live-price capture control.
- A missing or malformed timestamp now fails closed rather than being treated as current.
- Existing 90-second freshness policy retained.

## Verification

- Run `node --check web/discovery.js`.
- Run the full application workflow checks and browser smoke test where Chromium is available.
- Verify stale and malformed timestamp scenarios in browser QA before release.

## Limits

- This is client-side freshness gating; the server must still validate quote age at any future automated or paper-order approval boundary.
- Binance WebSocket mini-ticker is explicitly Binance spot. REST fallback is Kraken spot. Neither supplies CoinSwitch futures funding, mark/index price, open interest, or liquidation streams.
- No real trading, deployment, or merge performed.

## Next handover

Connect the existing watchlist and paper journal into a coherent opportunity review without inventing signals. Any setup must include entry, invalidation, timeframe, data venue, and a fresh quote; otherwise remain an observation only.
