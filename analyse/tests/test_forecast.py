import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import forecast   # noqa: E402
from kongens_tale import backtest as bt   # noqa: E402


class ForecastTests(unittest.TestCase):
    def test_count_lines_come_from_the_latest_prices(self):
        def book(line):
            return {"bookmakers": [{"bookmaker": "A", "odds": [
                {"speech_year": 2026, "market": "count", "selection": f"TAK/-KE nævnes over {line} gange", "odds": 1.8},
                {"speech_year": 2026, "market": "word_said", "selection": "Fred", "odds": 2.0}]}]}
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(forecast, "ROOT", Path(folder)):
            snapshots = Path(folder, "data/markets/snapshots")
            snapshots.mkdir(parents=True)
            for date, line in (("2026-12-14", "3,5"), ("2026-12-20", "4,5")):
                (snapshots / f"prices_{date}.json").write_text(json.dumps(book(line)), encoding="utf-8")
            lines = forecast.current_count_lines(2026)
        self.assertEqual([(c["word"], c["side"], c["line"]) for c in lines], [("TAK/-KE", "over", 4.5)])

    def test_the_year_record_reaches_the_forecast_rows(self):
        # the betting rule's direct signal needs it; the backtests always had it, the 2026 forecast at first did not
        # forecast() refuses a year whose speech exists, so it is given the texts as they stood before the speech
        with tempfile.TemporaryDirectory() as folder:
            for text in bt.TEXT.glob("*.txt"):
                if int(text.stem) < 2026:
                    Path(folder, text.name).symlink_to(text)
            with mock.patch.object(bt, "TEXT", Path(folder)):
                rows = bt.forecast(2026, ["Ukraine", "Grønland"], ("B3",), extra=["Letland"])
        self.assertTrue(all(r.feats["term_hit"] for r in rows), [r.feats["term_hit"] for r in rows])

    def test_a_speech_that_exists_is_not_forecast(self):
        with self.assertRaises(ValueError):
            bt.forecast(2025, ["Ukraine"], ("B3",))


if __name__ == "__main__":
    unittest.main()
