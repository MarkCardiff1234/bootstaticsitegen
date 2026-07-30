import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )

        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_none(self):
        node = HTMLNode()

        self.assertEqual(node.props_to_html(), "")

    def test_props_empty_dictionary(self):
        node = HTMLNode(props={})

        self.assertEqual(node.props_to_html(), "")

    def test_single_prop(self):
        node = HTMLNode(props={"class": "heading"})

        self.assertEqual(node.props_to_html(), ' class="heading"')

    def test_constructor_values(self):
        child = HTMLNode(tag=None, value="Child text")
        node = HTMLNode(
            tag="p",
            value=None,
            children=[child],
            props={"class": "paragraph"},
        )

        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, None)
        self.assertEqual(node.children, [child])
        self.assertEqual(node.props, {"class": "paragraph"})

    def test_to_html_not_implemented(self):
        node = HTMLNode(tag="p", value="Hello")

        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link(self):
        node = LeafNode(
            "a",
            "Click me!",
            {"href": "https://www.google.com"},
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_to_html_raw_text(self):
        node = LeafNode(None, "This is raw text")
        self.assertEqual(node.to_html(), "This is raw text")

    def test_leaf_to_html_bold(self):
        node = LeafNode("b", "Bold text")
        self.assertEqual(node.to_html(), "<b>Bold text</b>")

    def test_leaf_to_html_multiple_props(self):
        node = LeafNode(
            "a",
            "Example",
            {
                "href": "https://example.com",
                "target": "_blank",
            },
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://example.com" target="_blank">Example</a>',
        )

    def test_leaf_without_value_raises_error(self):
        node = LeafNode("p", None)

        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child</span></div>",
        )


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )


    def test_to_html_with_multiple_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )

        self.assertEqual(
            node.to_html(),
            (
                "<p><b>Bold text</b>Normal text"
                "<i>italic text</i>Normal text</p>"
            ),
        )


    def test_to_html_with_props(self):
        child_node = LeafNode(None, "Page content")
        parent_node = ParentNode(
            "div",
            [child_node],
            {
                "class": "container",
                "id": "main",
            },
        )

        self.assertEqual(
            parent_node.to_html(),
            '<div class="container" id="main">Page content</div>',
        )


    def test_parent_without_tag_raises_error(self):
        node = ParentNode(None, [LeafNode("p", "Text")])

        with self.assertRaises(ValueError):
            node.to_html()


    def test_parent_with_none_children_raises_error(self):
        node = ParentNode("div", None)

        with self.assertRaises(ValueError):
            node.to_html()

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("ParentNode must have a tag")

        if not self.children:
            raise ValueError("ParentNode must have children")

        children_html = ""
        for child in self.children:
            children_html += child.to_html()

        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"

if __name__ == "__main__":
    unittest.main()
