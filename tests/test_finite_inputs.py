"""Unusable numbers must be rejected, not scored as low risk."""
import dataclasses
import unittest

from agents.evidence import TransactionStore
from tests.test_evidence import _alert

BAD = (float("nan"), float("inf"), float("-inf"))


class FiniteInputTests(unittest.TestCase):
    def test_alert_rejects_non_finite_amount_and_timestamp(self):
        for name in ("amount", "timestamp"):
            for bad in BAD:
                with self.subTest(name=name, bad=bad), self.assertRaisesRegex(ValueError, name):
                    dataclasses.replace(_alert(), **{name: bad})

    def test_bad_history_row_is_rejected_and_leaves_history_usable(self):
        store = TransactionStore()
        store.add("a", {"timestamp": 1.0, "amount": 20.0})
        for name in ("amount", "timestamp"):
            for bad in BAD:
                with self.subTest(name=name, bad=bad), self.assertRaisesRegex(ValueError, name):
                    store.add("a", {"timestamp": 2.0, "amount": 20.0, name: bad})
        self.assertEqual(store.history("a"), [{"timestamp": 1.0, "amount": 20.0}])


if __name__ == "__main__":
    unittest.main()
