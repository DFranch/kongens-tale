import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import postmortem   # noqa: E402


class PostmortemTests(unittest.TestCase):
    def test_scores_on_known_rows(self):
        rows = [
            {"said": 1, "never_said": 0, "said_in_last_10": 5,
             "p": {"baseline": 0.5, "v1": 0.8, "v2": 0.8, "panel": None, "v1+panel": 0.8, "v2+panel": 0.8, "market": 0.5}},
            {"said": 0, "never_said": 1, "said_in_last_10": 0,
             "p": {"baseline": 0.5, "v1": 0.2, "v2": 0.2, "panel": 0.1, "v1+panel": 0.2, "v2+panel": 0.2, "market": None}},
        ]
        table = {(line[0], line[1]): line for line in postmortem.scores(rows)}
        self.assertEqual(table["all", "v1"][2:5], [2, 1, "1.0"])
        self.assertEqual(table["all", "v1"][5], "0.0400")
        self.assertEqual(table["all", "baseline"][5], "0.2500")
        self.assertEqual(table["all", "panel"][2], 1)            # only the selection the panel answered
        self.assertEqual(table["never said before", "v1"][2:4], [1, 0])
        self.assertNotIn(("never said before", "market"), table)  # no price, no score

    def test_panel_rounds_are_scored_side_by_side(self):
        with tempfile.TemporaryDirectory() as folder:
            for date, p in (("2026-12-20", (0.5, 0.2)), ("2026-12-21", (0.5, 0.8))):
                Path(folder, f"panel_{date}.csv").write_text(
                    f"selection,p_panel\nFred,{p[0]}\nHåb/-et,{p[1]}\n", encoding="utf-8")
            table = postmortem.panel_rounds(Path(folder), ["med", "håbet", "om"])
        self.assertEqual([line[0] for line in table], ["listed"] * 3)     # no added rounds in the folder
        self.assertEqual(table[0][2:6], [2, 1, "0.7", "0.4450"])          # (0.25 + 0.64) / 2
        self.assertEqual(table[1][5], "0.1450")                           # (0.25 + 0.04) / 2
        self.assertEqual(table[2][5], "0.2500")                           # 0.2 and 0.8 average to 0.5


if __name__ == "__main__":
    unittest.main()
