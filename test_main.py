"""Tests for the self-incriminating bug line entry."""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class EntryLineTest(unittest.TestCase):
    def test_line_is_one_breath_and_under_cap(self):
        line = main.validate(main.ENTRY)
        self.assertLessEqual(len(line), 200)
        self.assertGreaterEqual(len(line), 1)
        self.assertNotIn("\n", line)

    def test_line_reads_as_bug_subject_and_blames_reporter(self):
        self.assertTrue(main.ENTRY.startswith("Bug:"))
        self.assertIn("I deleted them", main.ENTRY)
        self.assertTrue(main.ENTRY.endswith("screenshots of them"))

    def test_validate_rejects_blank_and_overlong(self):
        with self.assertRaises(ValueError):
            main.validate("   ")
        with self.assertRaises(ValueError):
            main.validate("x" * 201)
        with self.assertRaises(ValueError):
            main.validate("two\nlines")

    def test_main_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "nested", "entry.txt")
            old = os.environ.get("ENTRY_OUTPUT")
            os.environ["ENTRY_OUTPUT"] = target
            try:
                self.assertEqual(main.main(), 0)
            finally:
                if old is None:
                    os.environ.pop("ENTRY_OUTPUT", None)
                else:
                    os.environ["ENTRY_OUTPUT"] = old
            with open(target, encoding="utf-8") as handle:
                written = handle.read()
            self.assertEqual(written.strip(), main.ENTRY)
            self.assertEqual(len(written.strip()), 85)


if __name__ == "__main__":
    unittest.main()
