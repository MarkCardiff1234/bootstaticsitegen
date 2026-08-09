import unittest

from block_markdown import *
from markdown_to_html import *

class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            (
                "<div>"
                "<p>This is <b>bolded</b> paragraph text in a p tag here</p>"
                "<p>This is another paragraph with "
                "<i>italic</i> text and <code>code</code> here</p>"
                "</div>"
            ),
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = """
# Heading one

### Heading three with **bold**
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            (
                "<div>"
                "<h1>Heading one</h1>"
                "<h3>Heading three with <b>bold</b></h3>"
                "</div>"
            ),
        )

    def test_quote(self):
        md = """
> This is a quote
> with _italic_ text
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            (
                "<div><blockquote>"
                "This is a quote with <i>italic</i> text"
                "</blockquote></div>"
            ),
        )

    def test_unordered_list(self):
        md = """
- First item
- Second **bold** item
- Third item
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            (
                "<div><ul>"
                "<li>First item</li>"
                "<li>Second <b>bold</b> item</li>"
                "<li>Third item</li>"
                "</ul></div>"
            ),
        )

    def test_ordered_list(self):
        md = """
1. First item
2. Second `code` item
3. Third item
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            (
                "<div><ol>"
                "<li>First item</li>"
                "<li>Second <code>code</code> item</li>"
                "<li>Third item</li>"
                "</ol></div>"
            ),
        )

    def test_links_and_images(self):
        md = """
A [link](https://boot.dev) and an ![image](image.png)
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            (
                '<div><p>A <a href="https://boot.dev">link</a> '
                'and an <img src="image.png" alt="image"></img>'
                "</p></div>"
            ),
        )


if __name__ == "__main__":
    unittest.main()
