import re

from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType,
) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        split_text = old_node.text.split(delimiter)

        if len(split_text) % 2 == 0:
            raise ValueError(
                f"Invalid Markdown syntax: unmatched delimiter {delimiter!r}"
            )

        split_nodes: list[TextNode] = []

        for index, text in enumerate(split_text):
            if text == "":
                continue

            if index % 2 == 0:
                split_nodes.append(TextNode(text, TextType.TEXT))
            else:
                split_nodes.append(TextNode(text, text_type))

        new_nodes.extend(split_nodes)

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^()]*)\)", text)


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^()]*)\)", text)

from textnode import TextNode, TextType


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        current_text = old_node.text
        images = extract_markdown_images(current_text)

        if len(images) == 0:
            new_nodes.append(old_node)
            continue

        for alt_text, image_url in images:
            image_markdown = f"![{alt_text}]({image_url})"
            sections = current_text.split(image_markdown, 1)

            if sections[0] != "":
                new_nodes.append(
                    TextNode(sections[0], TextType.TEXT)
                )

            new_nodes.append(
                TextNode(
                    alt_text,
                    TextType.IMAGE,
                    image_url,
                )
            )

            current_text = sections[1]

        if current_text != "":
            new_nodes.append(
                TextNode(current_text, TextType.TEXT)
            )

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        current_text = old_node.text
        links = extract_markdown_links(current_text)

        if len(links) == 0:
            new_nodes.append(old_node)
            continue

        for anchor_text, link_url in links:
            link_markdown = f"[{anchor_text}]({link_url})"
            sections = current_text.split(link_markdown, 1)

            if sections[0] != "":
                new_nodes.append(
                    TextNode(sections[0], TextType.TEXT)
                )

            new_nodes.append(
                TextNode(
                    anchor_text,
                    TextType.LINK,
                    link_url,
                )
            )

            current_text = sections[1]

        if current_text != "":
            new_nodes.append(
                TextNode(current_text, TextType.TEXT)
            )

    return new_nodes

from textnode import TextNode, TextType


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]

    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

    return nodes