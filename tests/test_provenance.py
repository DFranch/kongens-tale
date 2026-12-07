import json
import tempfile
import unittest
from pathlib import Path

from kongens_tale import provenance


class RunRecord(unittest.TestCase):
    def test_fingerprint_is_stable(self):
        self.assertEqual(provenance.fingerprint(), provenance.fingerprint())
        self.assertEqual(len(provenance.fingerprint()), 64)

    def test_record_is_kept_when_outputs_are_identical(self):
        with tempfile.TemporaryDirectory(dir=provenance.ROOT) as tmp:
            out = Path(tmp) / "result.csv"
            out.write_text("a,b\n1,2\n", encoding="utf-8")
            record = Path(tmp) / "run.json"
            first = provenance.write_run_record(record, "test", [out])
            first["run_at_utc"] = "2000-01-01T00:00:00Z"
            record.write_text(json.dumps(first), encoding="utf-8")
            again = provenance.write_run_record(record, "test", [out])
            self.assertEqual(again["run_at_utc"], "2000-01-01T00:00:00Z")
            out.write_text("a,b\n1,3\n", encoding="utf-8")
            changed = provenance.write_run_record(record, "test", [out])
            self.assertNotEqual(changed["run_at_utc"], "2000-01-01T00:00:00Z")


if __name__ == "__main__":
    unittest.main()
