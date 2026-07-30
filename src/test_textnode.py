import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_equal_text(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Goodbye", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_not_equal_text_type(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_not_equal_url(self):
        node = TextNode("Link", TextType.LINK, "https://example.com")
        node2 = TextNode("Link", TextType.LINK, "https://google.com")
        self.assertNotEqual(node, node2)

    def test_equal_none_url(self):
        node = TextNode("Hello", TextType.TEXT)
        node2 = TextNode("Hello", TextType.TEXT)
        self.assertEqual(node, node2)

    def test_not_equal_none_vs_url(self):
        node = TextNode("Link", TextType.LINK)
        node2 = TextNode("Link", TextType.LINK, "https://example.com")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.props, None)


    def test_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")
        self.assertEqual(html_node.to_html(), "<b>Bold text</b>")


    def test_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")
        self.assertEqual(html_node.to_html(), "<i>Italic text</i>")


    def test_code(self):
        node = TextNode("print('hello')", TextType.CODE)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('hello')")
        self.assertEqual(
            html_node.to_html(),
            "<code>print('hello')</code>",
        )


    def test_link(self):
        node = TextNode(
            "Click here",
            TextType.LINK,
            "https://example.com",
        )
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Click here")
        self.assertEqual(
            html_node.props,
            {"href": "https://example.com"},
        )
        self.assertEqual(
            html_node.to_html(),
            '<a href="https://example.com">Click here</a>',
        )


    def test_image(self):
        node = TextNode(
            "A picture of a cat",
            TextType.IMAGE,
            "https://example.com/cat.jpg",
        )
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {
                "src": "https://example.com/cat.jpg",
                "alt": "A picture of a cat",
            },
        )

    def test_image_to_html(self):
        node = TextNode(
            "A picture of a cat",
            TextType.IMAGE,
            "https://example.com/cat.jpg",
        )
        html_node = text_node_to_html_node(node)

        self.assertEqual(
            html_node.to_html(),
            (
                '<img src="https://example.com/cat.jpg" '
                'alt="A picture of a cat"></img>'
            ),
        )

    def test_invalid_text_type(self):
        node = TextNode("Invalid", TextType.TEXT)
        node.text_type = "invalid"

        with self.assertRaises(ValueError):
            text_node_to_html_node(node)
            
if __name__ == "__main__":
    unittest.main()
