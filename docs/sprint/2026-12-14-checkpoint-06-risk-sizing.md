# Checkpoint 06 — cost-aware position sizing

Date: 2026-12-14
Product owner handover: position sizing must be derived from user-entered entry, stop, target and absolute risk budget. Support long and short geometry. Fees and slippage are basis points **per side** and are included on both entry and exit estimates.

## Delivered

- `app/risk.py`: deterministic, side-aware position sizing for linear notional instruments.
- `tests/test_risk.py`: six unit tests for long/short calculations, cost inclusion, leverage/margin separation, invalid stop geometry, targets consumed by costs, and invalid inputs.
- Estimated quantity is risk budget divided by stop distance plus estimated round-trip fees and slippage.
- Leverage changes estimated initial margin only; it does not reduce price-move P&L risk.
- Rejects a target whose estimated net reward is zero or negative.

## Explicit limitations

This is a standalone Python service, not yet wired to an HTTP endpoint or browser UI. It does not submit orders. It excludes funding, exchange liquidation/maintenance-margin rules, contract multipliers, lot-size/minimum-notional constraints, partial fills, dynamic spread and fee tiers. Do not treat its margin estimate as an exchange margin guarantee. Do not use it for inverse contracts without a separate model.

## Acceptance criteria

1. Long requires stop < entry < target; short requires target < entry < stop.
2. All numeric inputs must be finite; prices, risk budget and leverage positive.
3. Fees/slippage are nonnegative, bounded basis points charged per side.
4. Quantity is calculated from the user risk budget and net stop risk per unit.
5. Changing leverage changes estimated margin but not quantity or stop-loss P&L.
6. Targets consumed by estimated costs are rejected.
7. Tests run under the repository's unittest command before merge.

## Engineering handover

Branch: `sprint/2026-12-14-risk-sizing`
Files: `app/risk.py`, `tests/test_risk.py`, this document.
No API/UI integration, local test run, CI result, merge or deployment is claimed in this checkpoint.

## Next

Run `python -m unittest tests.test_risk -v` (or repository-supported discovery command), then wire a validated request model and authenticated `POST /api/risk/position-size` endpoint. The UI must display assumptions and caveats before any paper approval.
