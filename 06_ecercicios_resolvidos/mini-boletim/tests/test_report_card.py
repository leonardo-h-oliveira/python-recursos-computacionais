import unittest

from main import SAMPLE_CLASS, evaluate_student, generate_report


class ReportCardTest(unittest.TestCase):
    def test_passes_at_grade_and_attendance_thresholds(self):
        result = evaluate_student("Anna", [6, 6], 75)
        self.assertEqual(result["status"], "Passed")

    def test_low_attendance_fails_even_with_high_grades(self):
        result = evaluate_student("Ben", [9, 10], 74)
        self.assertEqual(result["status"], "Failed: attendance")

    def test_low_grade_fails_even_with_sufficient_attendance(self):
        result = evaluate_student("Maya", [4, 6], 90)
        self.assertEqual(result["status"], "Failed: grade average")

    def test_rejects_an_empty_grade_list(self):
        with self.assertRaises(ValueError):
            evaluate_student("Anna", [], 90)

    def test_report_counts_passing_students(self):
        results, passing_count = generate_report(SAMPLE_CLASS)
        self.assertEqual(len(results), 3)
        self.assertEqual(passing_count, 1)
