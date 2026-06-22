import unittest

from markdown_logic.markdown_actions import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_whitespace(self):
        self.assertEqual(extract_title("#   Hello World   "), "Hello World")

    def test_header_not_first_line(self):
        self.assertEqual(extract_title("intro text\n# Title\nmore"), "Title")

    def test_first_match_wins(self):
        self.assertEqual(extract_title("# First\n# Second"), "First")

    def test_ignores_h2(self):
        self.assertEqual(extract_title("## Subhead\n# Real Title"), "Real Title")

    def test_hash_without_space(self):
        with self.assertRaises(Exception):
            extract_title("#NoSpace")

    def test_no_header_raises(self):
        with self.assertRaises(Exception):
            extract_title("just some text\nno header here")

    def test_empty_string_raises(self):
        with self.assertRaises(Exception):
            extract_title("")


if __name__ == "__main__":
    unittest.main()
