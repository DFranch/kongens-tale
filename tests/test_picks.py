import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import picks   # noqa: E402

FEATS = {"never_said": 0.0, "opening_said": 0.0}


def views(**changes):
    return {"v1": 0.6, "v2": 0.6, "v1_panel": 0.55, "v2_panel": 0.55, "panel": 0.45, "low_v2": 0.45,
            "x13": 0.55, "change": 0.5} | changes


class PickTests(unittest.TestCase):
    def test_the_minimum_price_holds_for_every_rule_in_force(self):
        # each case has another rule as the last one to give way when the price falls
        cases = {"rule": views(), "panel": views(panel=0.36), "low end": views(low_v2=0.36),
                 "own view": views(x13=0.42, panel=0.6, low_v2=0.6)}
        for name, v in cases.items():
            with self.subTest(name):
                low = picks.min_odds(v, FEATS, own_view=True, panel_required=True)
                self.assertEqual(picks.failures(v, low, FEATS, True, True), [])
                self.assertNotEqual(picks.failures(v, round(low - 0.01, 2), FEATS, True, True), [])
        self.assertEqual(picks.min_odds(cases["panel"], FEATS, True, True), 2.78)     # just above 1 / 0.36
        self.assertGreater(picks.min_odds(cases["low end"], FEATS, True, True), picks.min_odds(views(), FEATS, True, True))

    def test_the_panel_rule_closes_the_other_route(self):
        v = views(panel=0.3)
        self.assertEqual(picks.failures(v, 3.0, FEATS), [])
        self.assertEqual(picks.failures(v, 3.0, FEATS, panel_required=True), ["panel below market"])
        self.assertEqual(picks.failures(views(panel=None), 3.0, FEATS, panel_required=True), ["panel below market"])

    def test_no_minimum_when_no_price_is_enough(self):
        self.assertIsNone(picks.min_odds(views(), {"never_said": 1.0, "opening_said": 0.0}))

    def test_the_earlier_price_is_the_same_bookmakers_last_one_before(self):
        def row(book, day, odds, word="Fred"):
            return {"bookmaker": book, "observed_date": day, "odds": odds, "selection": word}
        rows = [row("A", "2026-12-14", 2.0), row("A", "2026-12-20", 2.5), row("B", "2026-12-20", 9.0),
                row("A", "2026-12-20", 7.0, "Far"), row("A", "2026-12-26", 3.0), row("A", None, 5.0)]
        forms = frozenset({("fred",)})
        self.assertEqual(picks.price_before(rows, "A", forms, "2026-12-26"), 2.5)
        self.assertEqual(picks.price_before(rows, "A", forms, "2026-12-27", "2026-12-20"), 2.5)
        self.assertEqual(picks.price_before(rows, "A", forms, "2026-12-27"), 3.0)
        self.assertIsNone(picks.price_before(rows, "C", forms, "2026-12-26"))


if __name__ == "__main__":
    unittest.main()
