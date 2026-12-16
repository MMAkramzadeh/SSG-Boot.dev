def markdown_to_blocks(markdown: str) -> list[str]:
    pre_cleanup = markdown.split("\n\n")
    return [block.strip() for block in pre_cleanup if block != ""]
