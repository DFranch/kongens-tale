import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import collect_prices as cp   # noqa: E402


def outcome(name, price, status="ACTIVE"):
    return {"name": name, "status": status, "displayed": True, "prices": [{"decimal": price}]}


class CollectPricesTests(unittest.TestCase):
    def test_only_word_bets_are_filed_as_words(self):
        def event(name, *outcomes):
            return {"name": name, "markets": [{"status": "ACTIVE", "outcomes": list(outcomes)}]}
        data = {"data": {"events": [
            event("Kongens Nytårstale 2026: Hvilke ord nævner Hans Majestæt i Nytårstalen?", outcome("Fred", 1.25),
                  outcome("Krig", 1.1, "SUSPENDED")),
            event("Kombinationer: Hans Majestæt nævner ordene", outcome("BØRN & UNGE nævnes alle i Nytårstalen", 4.25)),
            event("Over/under antal gange", outcome("TAK/-KE nævnes under 4,5 gange", 1.8)),
            event("Kongens Nytårstale 2026: Ordsprog og Vendinger", outcome("Lev med det", 100.0))]}}
        rows = cp.danske_spil(data, "2026-12-27")
        self.assertEqual([(r["selection"], r["market"], r["line"], r["side"]) for r in rows],
                         [("Fred", "word_said", None, None),
                          ("BØRN & UNGE nævnes alle i Nytårstalen", "combination", None, None),
                          ("TAK/-KE nævnes under 4,5 gange", "count", 4.5, "under"),
                          ("Lev med det", "other", None, None)])

    def test_an_empty_feed_gives_no_rows(self):
        self.assertEqual(cp.bet25({"data": None}, "2026-12-27"), [])

    def test_affiliate_rows_get_the_date_the_page_shows(self):
        self.assertEqual(cp.page_date(["Sidst opdateret:", "23. december 2026 kl. 22:46", "31. december 2026"]), "2026-12-23")
        self.assertEqual(cp.page_date(["december 14, 2026 | december 22, 2026"]), "2026-12-22")
        with self.assertRaises(ValueError):
            cp.page_date(["no date"])

    def test_merkur_words_and_prices_pair_up(self):
        text = "Menu\n2026.12.31. 16:00\nFar\n2.75\nJason & Lucia\n30.00\nKUPON\n"
        rows = cp.merkur([{"url": "u", "text": text}], "2026-12-27")
        self.assertEqual([(r["selection"], r["odds"], r["market"]) for r in rows],
                         [("Far", 2.75, "word_said"), ("Jason & Lucia", 30.0, "other")])


if __name__ == "__main__":
    unittest.main()
