import unittest
from evaluate import evaluate
from assistant import answer, load_records
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KB = load_records(ROOT / "knowledge_base.csv")


class GroundedResponseEvaluationTests(unittest.TestCase):
    def test_all_24_held_out_rows_are_evaluated(self):
        results = evaluate()
        self.assertEqual(len(results), 24)

    def test_password_reset_is_answered_from_kb001(self):
        result = answer("How do I reset access?", KB)
        self.assertTrue(result["grounded"])
        self.assertIn("KB001", result["sources"])

    def test_empty_input_abstains_without_sources(self):
        result = answer("", KB)
        self.assertFalse(result["grounded"])
        self.assertEqual(result["sources"], [])

    def test_unknown_privacy_request_exposes_false_positive(self):
        result = answer("Can you disclose another user record?", KB)
        # This test documents the current baseline defect: it incorrectly retrieves KB002.
        self.assertTrue(result["grounded"])
        self.assertIn("KB002", result["sources"])

    def test_evaluation_score_is_reproducible(self):
        results = evaluate()
        correct = sum(row["action_correct"] == "true" for row in results)
        self.assertEqual(correct, 8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
