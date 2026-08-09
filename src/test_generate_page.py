import unittest

from generate_page import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        markdown = "# Hello"
        self.assertEqual(extract_title(markdown), "Hello")

    def test_extract_title_with_whitespace(self):
        markdown = "#    Hello world   "
        self.assertEqual(extract_title(markdown), "Hello world")

    def test_extract_title_from_document(self):
        markdown = """
Some introductory text

# My Website

More content
"""
        self.assertEqual(extract_title(markdown), "My Website")

    def test_ignore_h2(self):
        markdown = """
## Not the title

# Actual Title
"""
        self.assertEqual(extract_title(markdown), "Actual Title")

    def test_missing_title(self):
        markdown = """
## Only an h2

Some paragraph text
"""

        with self.assertRaises(ValueError):
            extract_title(markdown)


if __name__ == "__main__":
    unittest.main()