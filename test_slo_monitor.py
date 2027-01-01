import unittest

from slo_monitor import SLOResult, evaluate_slo


class EvaluateSLOTests(unittest.TestCase):
    def test_returns_expected_availability(self):
        result = evaluate_slo(10_000, 5)

        self.assertIsInstance(result, SLOResult)
        self.assertEqual(result.availability, 99.95)
        self.assertTrue(result.met)

    def test_reports_remaining_error_budget(self):
        result = evaluate_slo(10_000, 5, 99.9)

        self.assertEqual(result.error_budget_remaining, 50.0)

    def test_marks_breached_objective(self):
        result = evaluate_slo(10_000, 20, 99.9)

        self.assertFalse(result.met)
        self.assertEqual(result.error_budget_remaining, 0.0)

    def test_handles_perfect_availability_target(self):
        result = evaluate_slo(100, 0, 100)

        self.assertTrue(result.met)
        self.assertEqual(result.error_budget_remaining, 100.0)

    def test_zero_budget_is_exhausted_after_any_failure(self):
        result = evaluate_slo(100, 1, 100)

        self.assertFalse(result.met)
        self.assertEqual(result.error_budget_remaining, 0.0)

    def test_rejects_invalid_request_counts(self):
        with self.assertRaises(ValueError):
            evaluate_slo(0, 0)
        with self.assertRaises(ValueError):
            evaluate_slo(10, 11)
        with self.assertRaises(ValueError):
            evaluate_slo(10, -1)

    def test_rejects_invalid_targets(self):
        for target in (0, -1, 100.1):
            with self.subTest(target=target):
                with self.assertRaises(ValueError):
                    evaluate_slo(100, 1, target)


if __name__ == "__main__":
    unittest.main()
