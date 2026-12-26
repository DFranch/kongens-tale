import unittest

from kongens_tale import betting, counts


class BettingRule(unittest.TestCase):
    def test_no_bet_on_never_said_word_without_a_signal(self):
        feats = {"never_said": 1.0}
        self.assertFalse(betting.should_bet(0.5, 10.0, feats))
        self.assertTrue(betting.should_bet(0.5, 10.0, {**feats, "wiki_said": 1.0}))

    def test_no_bet_above_the_odds_cap(self):
        self.assertFalse(betting.should_bet(0.9, 51.0, {"never_said": 0.0}))

    def test_blend_sits_between_model_and_market(self):
        p = betting.blended(0.6, 4.0)
        self.assertTrue(0.25 < p < 0.6)

    def test_realistic_prices_shorten_with_probability(self):
        odds = [betting.realistic_odds(p, 0.0) for p in (0.01, 0.1, 0.5, 0.9)]
        self.assertEqual(odds, sorted(odds, reverse=True))
        self.assertGreater(betting.realistic_odds(0.008, 1.0), betting.realistic_odds(0.008, 0.0))


class CountModel(unittest.TestCase):
    def test_distribution_sums_to_one_and_follows_the_counts(self):
        years = range(2000, 2026)
        lengths = {y: 1500 for y in years}
        low = counts.distribution({y: 1 for y in years}, lengths, 2026)
        high = counts.distribution({y: 8 for y in years}, lengths, 2026)
        self.assertAlmostEqual(sum(low), 1.0)
        self.assertLess(counts.prob_over(low, 3.5), counts.prob_over(high, 3.5))
        self.assertAlmostEqual(counts.expected_count({y: 8 for y in years}, lengths, 2026), 8.0)

    def test_shrink_pulls_toward_a_half(self):
        self.assertTrue(0.5 < counts.shrink(0.9) < 0.9)
        self.assertAlmostEqual(counts.shrink(0.5), 0.5)


if __name__ == "__main__":
    unittest.main()
