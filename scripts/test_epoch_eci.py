"""Tests for scripts/epoch_eci.py: which rows a newer Epoch file adds, and that nothing is edited.

Run: python3 scripts/test_epoch_eci.py
"""

import csv
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import epoch_eci as E  # noqa: E402

HEADER = "Model,Display name,eci,eci_ci_low,eci_ci_high,date,Organization,Country (of organization),Model accessibility,Accessibility group,model_versions\n"


def epoch_file(folder, filed, rows):
    path = Path(folder) / f"eci-scores-{filed}.csv"
    path.write_text(HEADER + "".join(f"{m},{m},{v},{v - 2},{v + 2},{d},X,X,API access,Closed weights,\n" for m, v, d in rows))
    return path


class EpochRows(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.world = Path(self.tmp) / "world_measures.csv"
        self.world.write_text("aggregate_id,speaker_id,date,measure,value,unit,n,source_url,notes\n")
        self._world = E.WORLD
        E.WORLD = self.world

    def tearDown(self):
        E.WORLD = self._world
        shutil.rmtree(self.tmp)

    def run_update(self, path):
        filed, new, revised, self.problems = E.plan(path)
        E.append(new + revised)
        return new, revised

    def test_only_the_best_at_the_time_are_added(self):
        new, revised = self.run_update(epoch_file(self.tmp, "2026-12-20", [
            ("A", 100.0, "2025-01-01"), ("B", 99.0, "2025-02-01"), ("C", 105.0, "2025-03-01")]))
        self.assertEqual([r[0] for r in new], ["epoch-eci-a", "epoch-eci-c"])
        self.assertEqual(revised, [])

    def test_a_move_of_half_a_point_adds_a_revision_and_edits_nothing(self):
        self.run_update(epoch_file(self.tmp, "2026-12-20", [("A", 100.0, "2025-01-01"), ("C", 105.0, "2025-03-01")]))
        before = self.world.read_text()
        new, revised = self.run_update(epoch_file(self.tmp, "2026-12-27", [
            ("A", 100.4, "2025-01-01"), ("C", 104.5, "2025-03-01"), ("D", 106.0, "2025-04-01")]))
        self.assertEqual([r[0] for r in new], ["epoch-eci-d"])
        self.assertEqual([r[0] for r in revised], ["epoch-eci-c-rev-2026-12-27"])
        self.assertTrue(self.world.read_text().startswith(before))
        latest = E.recorded()
        self.assertEqual(latest["C"]["value"], 104.5)
        self.assertEqual(latest["A"]["value"], 100.0)

    def test_an_older_file_never_revises_a_newer_row(self):
        self.run_update(epoch_file(self.tmp, "2026-12-20", [("A", 100.0, "2025-01-01")]))
        new, revised = self.run_update(epoch_file(self.tmp, "2026-11-11", [("A", 102.0, "2025-01-01")]))
        self.assertEqual((new, revised), ([], []))

    def test_a_system_no_longer_best_is_still_revised(self):
        self.run_update(epoch_file(self.tmp, "2026-12-20", [("A", 100.0, "2025-01-01"), ("C", 105.0, "2025-03-01")]))
        new, revised = self.run_update(epoch_file(self.tmp, "2026-12-27", [("A", 106.0, "2025-01-01"), ("C", 104.0, "2025-03-01")]))
        self.assertEqual(sorted(r[0] for r in revised), ["epoch-eci-a-rev-2026-12-27", "epoch-eci-c-rev-2026-12-27"])

    def test_a_missing_system_is_named_and_nothing_is_appended_for_it(self):
        self.run_update(epoch_file(self.tmp, "2026-12-20", [("A", 100.0, "2025-01-01")]))
        new, revised = self.run_update(epoch_file(self.tmp, "2026-12-27", [("B", 99.0, "2025-02-01")]))
        self.assertEqual([r[0] for r in new], ["epoch-eci-b"])
        self.assertEqual(revised, [])
        self.assertEqual(len(self.problems), 1)
        self.assertIn("not in Epoch's file", self.problems[0])

    def test_rows_read_back_as_the_site_reads_them(self):
        self.run_update(epoch_file(self.tmp, "2026-12-20", [("Some Model 1.5", 100.0, "2025-01-01")]))
        with self.world.open(newline="") as f:
            row = next(csv.DictReader(f))
        self.assertEqual(row["speaker_id"], "epoch_ai")
        self.assertEqual(row["unit"], "index")
        self.assertIn("System in the file: Some Model 1.5. ", row["notes"])
        self.assertIn("Epoch's file of 2026-12-20", row["notes"])
        self.assertIn("CC BY 4.0", row["notes"])


if __name__ == "__main__":
    unittest.main()
