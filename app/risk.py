"""Transparent position sizing for spot and linear-contract paper-trade planning.

All fee and slippage inputs are basis points charged on each side. Leverage
changes estimated initial margin only; it never reduces price-move P&L risk.
This module does not submit orders or fetch market prices.
"""
from math import isfinite


def calculate_position(
    *, side: str, entry: float, stop: float, target: float,
    risk_budget: float, fee_bps: float = 0.0,
    slippage_bps: float = 0.0, leverage: float = 1.0,
) -> dict:
    """Return quantity/notional estimates after round-trip costs.

    The same per-side fee and slippage rates are applied to entry, stop exit,
    and target exit notionals. This is a conservative planning estimate, not
    an exchange margin or liquidation calculator.
    """
    values = (entry, stop, target, risk_budget, fee_bps, slippage_bps, leverage)
    if any(not isinstance(v, (int, float)) or not isfinite(v) for v in values):
        raise ValueError("All inputs must be finite numbers")
    if side not in ("long", "short"):
        raise ValueError("side must be 'long' or 'short'")
    if min(entry, stop, target, risk_budget, leverage) <= 0:
        raise ValueError("Prices, risk budget and leverage must be positive")
    if min(fee_bps, slippage_bps) < 0 or fee_bps > 5000 or slippage_bps > 5000:
        raise ValueError("Fee and slippage must be between 0 and 5000 bps")
    if leverage > 125:
        raise ValueError("leverage cannot exceed 125x")

    if side == "long" and not stop < entry < target:
        raise ValueError("Long setup requires stop < entry < target")
    if side == "short" and not target < entry < stop:
        raise ValueError("Short setup requires target < entry < stop")

    rate = (fee_bps + slippage_bps) / 10000.0
    stop_risk_per_unit = abs(entry - stop) + (entry + stop) * rate
    target_reward_per_unit = abs(target - entry) - (entry + target) * rate
    if stop_risk_per_unit <= 0:
        raise ValueError("Estimated stop risk must be positive")
    if target_reward_per_unit <= 0:
        raise ValueError("Target reward is consumed by estimated fees and slippage")

    quantity = risk_budget / stop_risk_per_unit
    entry_notional = quantity * entry
    stop_loss_cost = quantity * stop_risk_per_unit
    target_profit_net = quantity * target_reward_per_unit
    notional = entry_notional
    return {
        "side": side,
        "quantity": quantity,
        "entry_notional": notional,
        "estimated_initial_margin": notional / leverage,
        "risk_budget": risk_budget,
        "estimated_stop_loss_including_costs": stop_loss_cost,
        "estimated_target_profit_after_costs": target_profit_net,
        "net_reward_risk": target_reward_per_unit / stop_risk_per_unit,
        "leverage": leverage,
        "fee_bps_per_side": fee_bps,
        "slippage_bps_per_side": slippage_bps,
        "cost_model": "linear notional; same fee and slippage bps on entry and exit",
        "caveat": (
            "Planning estimate only. Excludes funding, maintenance margin, "
            "liquidation rules, lot sizes, minimum notional, partial fills, "
            "spread variation and exchange-specific fee tiers. Leverage does "
            "not reduce P&L risk. Verify contract specifications before use."
        ),
    }
