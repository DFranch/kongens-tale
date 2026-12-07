import sys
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


if __name__ == "__main__":
    unittest.main()
