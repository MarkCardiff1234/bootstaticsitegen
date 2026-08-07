from htmlnode import LeafNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node
from block_markdown import block_to_block_type, BlockType, markdown_to_blocks


def text_to_children(text: str) -> list[LeafNode]:
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]


def paragraph_to_html_node(block: str) -> ParentNode:
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))


def heading_to_html_node(block: str) -> ParentNode:
    heading_level = 0

    for character in block:
        if character == "#":
            heading_level += 1
        else:
            break

    if heading_level < 1 or heading_level > 6:
        raise ValueError("Invalid heading level")

    text = block[heading_level + 1 :]
    return ParentNode(
        f"h{heading_level}",
        text_to_children(text),
    )


def code_to_html_node(block: str) -> ParentNode:
    if not block.startswith("```\n") or not block.endswith("```"):
        raise ValueError("Invalid code block")

    code_text = block[4:-3]

    return ParentNode(
        "pre",
        [
            LeafNode("code", code_text),
        ],
    )


def quote_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    quote_lines = []

    for line in lines:
        if not line.startswith(">"):
            raise ValueError("Invalid quote block")

        line = line[1:]

        if line.startswith(" "):
            line = line[1:]

        quote_lines.append(line)

    text = " ".join(quote_lines)
    return ParentNode("blockquote", text_to_children(text))


def unordered_list_to_html_node(block: str) -> ParentNode:
    list_items = []

    for line in block.split("\n"):
        if not line.startswith("- "):
            raise ValueError("Invalid unordered list item")

        item_text = line[2:]
        list_items.append(
            ParentNode("li", text_to_children(item_text))
        )

    return ParentNode("ul", list_items)


def ordered_list_to_html_node(block: str) -> ParentNode:
    list_items = []

    for expected_number, line in enumerate(
        block.split("\n"),
        start=1,
    ):
        prefix = f"{expected_number}. "

        if not line.startswith(prefix):
            raise ValueError("Invalid ordered list item")

        item_text = line[len(prefix) :]
        list_items.append(
            ParentNode("li", text_to_children(item_text))
        )

    return ParentNode("ol", list_items)


def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            node = paragraph_to_html_node(block)

        elif block_type == BlockType.HEADING:
            node = heading_to_html_node(block)

        elif block_type == BlockType.CODE:
            node = code_to_html_node(block)

        elif block_type == BlockType.QUOTE:
            node = quote_to_html_node(block)

        elif block_type == BlockType.UNORDERED_LIST:
            node = unordered_list_to_html_node(block)

        elif block_type == BlockType.ORDERED_LIST:
            node = ordered_list_to_html_node(block)

        else:
            raise ValueError(f"Unsupported block type: {block_type}")

        block_nodes.append(node)

    return ParentNode("div", block_nodes)