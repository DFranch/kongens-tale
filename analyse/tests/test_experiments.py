import unittest

from kongens_tale import backtest as bt
from kongens_tale import experiments as ex


class ExperimentTests(unittest.TestCase):
    def test_locked_years_are_refused(self):
        config = {"id": "T", "test_years": [2015, 2020], "base": {"model": "E4"}, "candidate": {"model": "E4"}}
        with self.assertRaises(ValueError):
            ex.run(config)

    def test_every_config_is_complete_and_stays_in_development_years(self):
        configs = ex.load_configs()
        self.assertTrue(configs)
        self.assertEqual(len({c["id"] for c in configs}), len(configs))
        for c in configs:
            for key in ("id", "date", "hypothesis", "source_of_idea", "test_years", "base", "candidate", "decision_rule"):
                self.assertTrue(c.get(key), f"{c.get('id')}: {key} is missing")
            self.assertLess(c["test_years"][1], bt.LOCKED_FROM, c["id"])
            for start, end in c.get("periods", []):
                self.assertLess(end, bt.LOCKED_FROM, c["id"])
            for spec in (c["base"], c["candidate"]):
                self.assertTrue(ex.columns(spec), c["id"])   # every named feature group exists

    def test_columns_add_and_drop(self):
        base = ex.columns({"model": "E4"})
        self.assertEqual(base, list(bt.MODEL_FEATURES["E4"]))
        more = ex.columns({"model": "E4", "add": ["register_never"], "drop": ["gap"]})
        self.assertNotIn("gap", more)
        self.assertEqual(more[-2:], list(ex.REGISTER_NEVER_FEATURES))

    def test_extra_features_use_earlier_years_only(self):
        # the features of a year must not change when later speeches are added to the corpus
        short = {(r.year, r.selection): r.feats for r in ex.rows_for(1972, 1992) if r.year == 1992}
        longer = {(r.year, r.selection): r.feats for r in ex.rows_for(1972, 1994) if r.year == 1992}
        self.assertTrue(short)
        self.assertEqual(short, longer)


if __name__ == "__main__":
    unittest.main()
