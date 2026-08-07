import unittest

from textnode import TextNode, TextType
from inline_markdown import (
    split_nodes_delimiter,
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_image, 
    split_nodes_link,
    text_to_textnodes,
)



class TestSplitNodesDelimiter(unittest.TestCase):
    def test_split_code(self):
        node = TextNode(
            "This is text with a `code block` word",
            TextType.TEXT,
        )

        result = split_nodes_delimiter(
            [node],
            "`",
            TextType.CODE,
        )

        expected = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_split_bold(self):
        node = TextNode(
            "This is **bold text** here",
            TextType.TEXT,
        )

        result = split_nodes_delimiter(
            [node],
            "**",
            TextType.BOLD,
        )

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold text", TextType.BOLD),
            TextNode(" here", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_split_italic(self):
        node = TextNode(
            "This is _italic text_ here",
            TextType.TEXT,
        )

        result = split_nodes_delimiter(
            [node],
            "_",
            TextType.ITALIC,
        )

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic text", TextType.ITALIC),
            TextNode(" here", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_multiple_delimited_sections(self):
        node = TextNode(
            "Use `print()` and `input()` functions",
            TextType.TEXT,
        )

        result = split_nodes_delimiter(
            [node],
            "`",
            TextType.CODE,
        )

        expected = [
            TextNode("Use ", TextType.TEXT),
            TextNode("print()", TextType.CODE),
            TextNode(" and ", TextType.TEXT),
            TextNode("input()", TextType.CODE),
            TextNode(" functions", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_non_text_node_is_unchanged(self):
        node = TextNode("already bold", TextType.BOLD)

        result = split_nodes_delimiter(
            [node],
            "**",
            TextType.BOLD,
        )

        self.assertEqual(result, [node])

    def test_no_delimiter(self):
        node = TextNode(
            "This is ordinary text",
            TextType.TEXT,
        )

        result = split_nodes_delimiter(
            [node],
            "`",
            TextType.CODE,
        )

        self.assertEqual(
            result,
            [TextNode("This is ordinary text", TextType.TEXT)],
        )

    def test_unmatched_delimiter(self):
        node = TextNode(
            "This has an `unclosed code section",
            TextType.TEXT,
        )

        with self.assertRaises(ValueError):
            split_nodes_delimiter(
                [node],
                "`",
                TextType.CODE,
            )


class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )

        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches,
        )

    def test_extract_multiple_images(self):
        matches = extract_markdown_images(
            "This has ![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )

        self.assertListEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            matches,
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link "
            "[to boot dev](https://www.boot.dev)"
        )

        self.assertListEqual(
            [("to boot dev", "https://www.boot.dev")],
            matches,
        )

    def test_extract_multiple_links(self):
        matches = extract_markdown_links(
            "This has [Boot.dev](https://www.boot.dev) and "
            "[YouTube](https://www.youtube.com/@bootdotdev)"
        )

        self.assertListEqual(
            [
                ("Boot.dev", "https://www.boot.dev"),
                ("YouTube", "https://www.youtube.com/@bootdotdev"),
            ],
            matches,
        )

    def test_links_do_not_include_images(self):
        matches = extract_markdown_links(
            "An ![image](https://example.com/image.png) and "
            "a [link](https://example.com)"
        )

        self.assertListEqual(
            [("link", "https://example.com")],
            matches,
        )

    def test_no_images(self):
        matches = extract_markdown_images(
            "This text has no Markdown images."
        )

        self.assertListEqual([], matches)

    def test_no_links(self):
        matches = extract_markdown_links(
            "This text has no Markdown links."
        )

        self.assertListEqual([], matches)

    def test_empty_alt_text(self):
        matches = extract_markdown_images(
            "![](https://example.com/image.png)"
        )

        self.assertListEqual(
            [("", "https://example.com/image.png")],
            matches,
        )

    def test_empty_anchor_text(self):
        matches = extract_markdown_links(
            "[](https://example.com)"
        )

        self.assertListEqual(
            [("", "https://example.com")],
            matches,
        )

    def test_split_images(self):
        node = TextNode(
            (
                "This is text with an "
                "![image](https://i.imgur.com/zjjcJKZ.png) "
                "and another "
                "![second image](https://i.imgur.com/3elNhQu.png)"
            ),
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode(
                    "This is text with an ",
                    TextType.TEXT,
                ),
                TextNode(
                    "image",
                    TextType.IMAGE,
                    "https://i.imgur.com/zjjcJKZ.png",
                ),
                TextNode(
                    " and another ",
                    TextType.TEXT,
                ),
                TextNode(
                    "second image",
                    TextType.IMAGE,
                    "https://i.imgur.com/3elNhQu.png",
                ),
            ],
            new_nodes,
        )

    def test_split_single_image(self):
        node = TextNode(
            "An image: ![cat](https://example.com/cat.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("An image: ", TextType.TEXT),
                TextNode(
                    "cat",
                    TextType.IMAGE,
                    "https://example.com/cat.png",
                ),
            ],
            new_nodes,
        )

    def test_split_image_at_beginning(self):
        node = TextNode(
            "![cat](cat.png) after image",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" after image", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_image_at_end(self):
        node = TextNode(
            "Before image ![cat](cat.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("Before image ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ],
            new_nodes,
        )

    def test_split_no_images(self):
        node = TextNode(
            "This text has no images",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual([node], new_nodes)

    def test_split_links(self):
        node = TextNode(
            (
                "This is text with a link "
                "[to boot dev](https://www.boot.dev) "
                "and "
                "[to youtube](https://www.youtube.com/@bootdotdev)"
            ),
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode(
                    "This is text with a link ",
                    TextType.TEXT,
                ),
                TextNode(
                    "to boot dev",
                    TextType.LINK,
                    "https://www.boot.dev",
                ),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube",
                    TextType.LINK,
                    "https://www.youtube.com/@bootdotdev",
                ),
            ],
            new_nodes,
        )

    def test_split_single_link(self):
        node = TextNode(
            "Visit [Boot.dev](https://www.boot.dev) today",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode(
                    "Boot.dev",
                    TextType.LINK,
                    "https://www.boot.dev",
                ),
                TextNode(" today", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_link_at_beginning(self):
        node = TextNode(
            "[Boot.dev](https://www.boot.dev) is useful",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode(
                    "Boot.dev",
                    TextType.LINK,
                    "https://www.boot.dev",
                ),
                TextNode(" is useful", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_link_ignores_non_text_node(self):
        node = TextNode(
            "[Not processed](https://example.com)",
            TextType.BOLD,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual([node], new_nodes)

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word and a "
            "`code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        nodes = text_to_textnodes(text)

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode(
                "obi wan image",
                TextType.IMAGE,
                "https://i.imgur.com/fJRm4Vk.jpeg",
            ),
            TextNode(" and a ", TextType.TEXT),
            TextNode(
                "link",
                TextType.LINK,
                "https://boot.dev",
            ),
        ]

        self.assertListEqual(nodes, expected)

    def test_text_to_textnodes_plain_text(self):
        nodes = text_to_textnodes("Just ordinary text")

        self.assertListEqual(
            nodes,
            [
                TextNode("Just ordinary text", TextType.TEXT),
            ],
        )

    def test_text_to_textnodes_multiple_bold_sections(self):
        nodes = text_to_textnodes(
            "This is **bold** and this is **also bold**."
        )

        self.assertListEqual(
            nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" and this is ", TextType.TEXT),
                TextNode("also bold", TextType.BOLD),
                TextNode(".", TextType.TEXT),
            ],
        )

    def test_text_to_textnodes_link_and_image(self):
        nodes = text_to_textnodes(
            "See [Boot.dev](https://boot.dev) and "
            "![logo](https://example.com/logo.png)"
        )

        self.assertListEqual(
            nodes,
            [
                TextNode("See ", TextType.TEXT),
                TextNode(
                    "Boot.dev",
                    TextType.LINK,
                    "https://boot.dev",
                ),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "logo",
                    TextType.IMAGE,
                    "https://example.com/logo.png",
                ),
            ],
        )

    def test_text_to_textnodes_unmatched_delimiter(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This has **unclosed bold text")   

if __name__ == "__main__":
    unittest.main()