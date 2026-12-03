import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import EXAMPLE_CSV, load_events, summarize_by_machine


class MaintenanceTest(unittest.TestCase):
    def test_line_a_summary(self):
        summary = summarize_by_machine(load_events(EXAMPLE_CSV))
        line = summary.set_index("machine").loc["Line A"]
        self.assertEqual(line["events"], 4)
        self.assertEqual(line["failures"], 2)
        self.assertEqual(line["total_downtime_min"], 20)
        self.assertEqual(line["failure_rate_pct"], 50.0)

    def test_machine_without_failures(self):
        summary = summarize_by_machine(load_events(EXAMPLE_CSV))
        self.assertEqual(summary.set_index("machine").loc["Line C", "failure_rate_pct"], 0)

    def test_csv_missing_a_required_column(self):
        with TemporaryDirectory() as directory:
            csv_path = Path(directory) / "events.csv"
            csv_path.write_text("machine,outcome\nLine A,normal\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "downtime_min"):
                load_events(csv_path)

    def test_csv_with_negative_downtime(self):
        with TemporaryDirectory() as directory:
            csv_path = Path(directory) / "events.csv"
            csv_path.write_text("machine,outcome,downtime_min\nLine A,failure,-1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "downtime_min"):
                load_events(csv_path)
