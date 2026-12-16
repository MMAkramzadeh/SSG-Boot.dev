from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered"
    ORDERED_LIST = "ordered"


def markdown_to_blocks(markdown: str) -> list[str]:
    pre_cleanup = markdown.split("\n\n")
    return [block.strip() for block in pre_cleanup if block != ""]


def block_to_block_type(block: str) -> BlockType:
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if block.startswith("```") and block.endswith("```") and len(block) > 3:
        return BlockType.CODE

    block_lines = block.split("\n")
    line_counter_quote = 0
    line_counter_unor = 0
    line_counter_inor = 0
    num_of_lines = len(block_lines)
    for index, line in enumerate(block_lines, 1):
        if line.startswith(">"):
            line_counter_quote += 1
        if line.startswith("- "):
            line_counter_unor += 1
        if line.startswith(f"{index}. "):
            line_counter_inor += 1

    if line_counter_quote == num_of_lines:
        return BlockType.QUOTE
    if line_counter_unor == num_of_lines:
        return BlockType.UNORDERED_LIST
    if line_counter_inor == num_of_lines:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
