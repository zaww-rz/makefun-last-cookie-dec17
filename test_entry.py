"""Checks for the Last Cookie Excuse entry line."""

import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_within_120_characters(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 120)

    def test_uses_character_budget(self):
        # Champion gate: at least 70% of the 120-character budget.
        self.assertGreaterEqual(len(ENTRY), 84)

    def test_single_line(self):
        self.assertNotIn("\n", ENTRY)
        self.assertTrue(ENTRY.strip())

    def test_excuse_reads_first(self):
        # The line must work as an excuse for eating the last cookie:
        # it names the last Christmas cookie and why both halves went.
        self.assertIn("last Christmas cookie", ENTRY)
        self.assertIn("I ate his too", ENTRY)

    def test_punch_word_last(self):
        self.assertTrue(ENTRY.endswith("fairness."))

    def test_no_links(self):
        self.assertNotIn("http", ENTRY.lower())
        self.assertNotIn("www.", ENTRY.lower())


if __name__ == "__main__":
    unittest.main()
