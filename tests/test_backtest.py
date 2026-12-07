import unittest

import numpy as np

from kongens_tale import backtest as bt


class BacktestTests(unittest.TestCase):
    def test_locked_years_are_refused(self):
        with self.assertRaises(ValueError):
            bt.walk_forward([2019, 2020])

    def test_logistic_recovers_a_clear_signal(self):
        rng = np.random.default_rng(1)
        x = rng.normal(size=(2000, 2))
        y = (rng.random(2000) < 1 / (1 + np.exp(-(2 * x[:, 0] - 1)))).astype(float)
        model = bt.fit_logistic(x, y, 0.0)
        self.assertAlmostEqual(model[2][1] / model[1][0], 2.0, delta=0.3)
        self.assertAlmostEqual(model[2][2] / model[1][1], 0.0, delta=0.3)
        p = bt.predict_logistic(model, x)
        self.assertAlmostEqual(float(p.mean()), float(y.mean()), delta=0.01)

    def test_scores_on_known_rows(self):
        rows = [bt.Row(2000, "a", 1, {}, {"m": 0.8, "b": 0.5}), bt.Row(2000, "b", 0, {}, {"m": 0.2, "b": 0.5})]
        self.assertAlmostEqual(bt.brier(rows, "m"), 0.04)
        self.assertAlmostEqual(bt.skill(rows, "m", "b"), 1 - 0.04 / 0.25)


if __name__ == "__main__":
    unittest.main()
