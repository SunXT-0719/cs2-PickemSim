import unittest
from unittest.mock import patch

from config import MODEL
from main import get_teams_for_stage
from stage3_snapshot import load_stage3_forecast
from swiss_simulator import TeamState, series_probability


class Stage3SnapshotTest(unittest.TestCase):
    def test_opening_series_prices_apply_only_in_round_one(self):
        latest, table = load_stage3_forecast(get_teams_for_stage(3))
        self.assertEqual(sum(len(key) == 4 for key in table), 10)
        a, b = TeamState(latest["mouz"]), TeamState(latest["fut"])
        self.assertAlmostEqual(series_probability(a, b, True, table), 2.64 / (1.47 + 2.64))
        self.assertAlmostEqual(series_probability(b, a, True, table), 1.47 / (1.47 + 2.64))
        a.opponents.append(b.code)
        b.opponents.append(a.code)
        self.assertEqual(series_probability(a, b, True, table), table["mouz", "fut", True])
        self.assertNotEqual(table["mouz", "fut", True], table["mouz", "fut", True, "opening"])

    def test_unquoted_opener_uses_blended_series_probability(self):
        pool = get_teams_for_stage(3)
        _, baseline = load_stage3_forecast(pool, form_weight=0)
        _, form = load_stage3_forecast(pool, form_weight=1)
        latest, table = load_stage3_forecast(pool)
        a, b = TeamState(latest["furi"]), TeamState(latest["nip"])
        expected = (baseline[a.code, b.code, True] + form[a.code, b.code, True]) / 2
        self.assertAlmostEqual(series_probability(a, b, True, table), expected)
        self.assertAlmostEqual(expected, 0.8280994693464082)

    def test_wrong_seed_order_and_probability_endpoints(self):
        pool = get_teams_for_stage(3)
        pool["fut"]["seed"], pool["g2"]["seed"] = pool["g2"]["seed"], pool["fut"]["seed"]
        with self.assertRaisesRegex(ValueError, "seed order"):
            load_stage3_forecast(pool)
        with patch.dict(MODEL, upset_bo3=-30):
            _, table = load_stage3_forecast(get_teams_for_stage(3), form_weight=1)
        self.assertEqual(table["mouz", "100t", True], 1)
        self.assertEqual(table["100t", "mouz", True], 0)


if __name__ == "__main__":
    unittest.main()
