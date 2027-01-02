"""A misspelled backend name must not fall back to the mock."""

import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, ".")

from llm.client import MockLLM, get_llm


class TestBackendName(unittest.TestCase):
    def test_unknown_name_is_rejected(self):
        for name in ("antropic", "claude", "openai"):
            with self.subTest(name=name), mock.patch.dict(os.environ, {"AGENT_LLM_BACKEND": name}):
                with self.assertRaisesRegex(ValueError, "AGENT_LLM_BACKEND"):
                    get_llm()

    def test_empty_and_padded_mock_still_select_the_mock(self):
        for name in ("", "  ", "mock", " Mock "):
            with self.subTest(name=name), mock.patch.dict(os.environ, {"AGENT_LLM_BACKEND": name}):
                self.assertIsInstance(get_llm(), MockLLM)


if __name__ == "__main__":
    unittest.main()
