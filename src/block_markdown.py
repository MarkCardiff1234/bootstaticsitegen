from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    result = []

    for block in blocks:
        stripped_block = block.strip()

        if stripped_block != "":
            result.append(stripped_block)

    return result


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if block.startswith("#"):
        heading_parts = block.split(" ", 1)

        if len(heading_parts) == 2:
            hashes = heading_parts[0]

            if (
                1 <= len(hashes) <= 6
                and hashes == "#" * len(hashes)
                and heading_parts[1] != ""
            ):
                return BlockType.HEADING

    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    is_ordered_list = True

    for index, line in enumerate(lines, start=1):
        expected_prefix = f"{index}. "

        if not line.startswith(expected_prefix):
            is_ordered_list = False
            break

    if is_ordered_list:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH