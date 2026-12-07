import unittest

from core.tokenizer import Tokenizer
from core.token_counter import TokenCounter
from core.context_manager import ContextManager
from core.cost_estimator import CostEstimator


class TestCore(unittest.TestCase):

    def setUp(self):

        self.tokenizer = Tokenizer()
        self.counter = TokenCounter(self.tokenizer)
        self.context = ContextManager(8192)
        self.cost = CostEstimator(2, 8)

    def test_encoding(self):

        tokens = self.tokenizer.encode("Hello world")

        self.assertEqual(tokens, [9906, 1917])

    def test_decoding(self):

        text = "Hello world"

        tokens = self.tokenizer.encode(text)

        self.assertEqual(
            self.tokenizer.decode(tokens),
            text
        )

    def test_unicode_roundtrip(self):

        text = "नमस्कार भारत 🇮🇳"

        tokens = self.tokenizer.encode(text)

        self.assertEqual(
            self.tokenizer.decode(tokens),
            text
        )

    def test_token_count(self):

        self.assertEqual(
            self.counter.count_tokens("Hello world"),
            2
        )

    def test_empty_text(self):

        self.assertEqual(
            self.counter.count_tokens(""),
            0
        )

    def test_valid_context(self):

        result = self.context.validate_context(2000, 1000)

        self.assertTrue(result["is_valid"])

    def test_invalid_context(self):

        result = self.context.validate_context(8000, 1000)

        self.assertFalse(result["is_valid"])

    def test_context_boundary(self):

        result = self.context.validate_context(7168, 1024)

        self.assertTrue(result["is_valid"])
        self.assertEqual(result["remaining_tokens"], 0)

    def test_cost_estimation(self):

        result = self.cost.estimate_cost(1000, 500)

        self.assertAlmostEqual(
            result["total_cost"],
            0.006
        )

    def test_negative_tokens(self):

        with self.assertRaises(ValueError):
            self.context.validate_context(-1)


if __name__ == "__main__":
    unittest.main()