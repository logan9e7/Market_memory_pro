import math
import unittest

from app.risk import calculate_position


class PositionRiskTests(unittest.TestCase):
    def test_long_sizes_from_stop_risk_including_round_trip_costs(self):
        result = calculate_position(
            side="long", entry=100, stop=95, target=110,
            risk_budget=100, fee_bps=10, slippage_bps=5, leverage=5,
        )
        per_unit_risk = 5 + (100 + 95) * 0.0015
        per_unit_reward = 10 - (100 + 110) * 0.0015
        self.assertTrue(math.isclose(result["quantity"], 100 / per_unit_risk))
        self.assertTrue(math.isclose(result["estimated_stop_loss_including_costs"], 100))
        self.assertTrue(math.isclose(result["net_reward_risk"], per_unit_reward / per_unit_risk))
        self.assertTrue(math.isclose(
            result["estimated_initial_margin"], result["entry_notional"] / 5
        ))

    def test_short_uses_mirrored_stop_and_target_geometry(self):
        result = calculate_position(
            side="short", entry=100, stop=105, target=90,
            risk_budget=50, fee_bps=10, slippage_bps=5, leverage=2,
        )
        self.assertEqual(result["side"], "short")
        self.assertTrue(math.isclose(result["estimated_stop_loss_including_costs"], 50))

    def test_leverage_changes_margin_not_quantity_or_risk(self):
        base = dict(
            side="long", entry=100, stop=95, target=110, risk_budget=100,
        )
        one_x = calculate_position(**base, leverage=1)
        ten_x = calculate_position(**base, leverage=10)
        self.assertEqual(one_x["quantity"], ten_x["quantity"])
        self.assertEqual(
            one_x["estimated_stop_loss_including_costs"],
            ten_x["estimated_stop_loss_including_costs"],
        )
        self.assertTrue(math.isclose(
            ten_x["estimated_initial_margin"],
            one_x["estimated_initial_margin"] / 10,
        ))

    def test_rejects_wrong_side_geometry(self):
        with self.assertRaises(ValueError):
            calculate_position(
                side="long", entry=100, stop=105, target=110, risk_budget=10
            )
        with self.assertRaises(ValueError):
            calculate_position(
                side="short", entry=100, stop=95, target=90, risk_budget=10
            )

    def test_rejects_target_consumed_by_costs(self):
        with self.assertRaisesRegex(ValueError, "consumed"):
            calculate_position(
                side="long", entry=100, stop=99, target=100.01,
                risk_budget=10, fee_bps=20, slippage_bps=20,
            )

    def test_rejects_non_finite_and_unsupported_leverage(self):
        for kwargs in (
            dict(entry=float("nan")),
            dict(leverage=126),
            dict(fee_bps=-1),
        ):
            params = dict(
                side="long", entry=100, stop=95, target=110,
                risk_budget=10,
            )
            params.update(kwargs)
            with self.assertRaises(ValueError):
                calculate_position(**params)


if __name__ == "__main__":
    unittest.main()
