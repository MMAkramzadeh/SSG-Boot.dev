import re
from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(
        self, text: str, text_type: TextType | str, url: str | None = None
    ) -> None:
        self.text = text
        if isinstance(text_type, TextType):
            self.text_type = text_type
        else:
            self.text_type = TextType(str(text_type))
        self.url = url

    def __eq__(self, other) -> bool:
        if not isinstance(other, TextNode):
            return NotImplemented
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )

    def __repr__(self) -> str:
        return f"TextNode({self.text!r}, {self.text_type.value!r}, {self.url!r})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(None, text_node.text, None)
        case TextType.BOLD:
            return LeafNode("b", text_node.text, None)
        case TextType.ITALIC:
            return LeafNode("i", text_node.text, None)
        case TextType.CODE:
            return LeafNode("code", text_node.text, None)
        case TextType.LINK:
            if text_node.url:
                return LeafNode("a", text_node.text, {"href": text_node.url})
            else:
                raise ValueError("Text node of type Link must have a URL")
        case TextType.IMAGE:
            if text_node.url:
                return LeafNode(
                    "img", "", {"src": text_node.url, "alt": text_node.text}
                )
            else:
                raise ValueError("Text node of type IMAGE must have a URL")

        case _:
            raise ValueError("Wrong Text Type")


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    splited_list = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            splited_list.append(node)
            continue

        parts = node.text.split(delimiter)

        if len(parts) % 2 == 0:
            raise ValueError("Invalid Markdown Syntax")

        for index, part in enumerate(parts):
            if part == "":
                continue

            if index % 2 == 0:
                splited_list.append(TextNode(part, TextType.TEXT))
            else:
                splited_list.append(TextNode(part, text_type))

    return splited_list


def extract_markdown_images(text: str) -> list[tuple[str]]:
    matches = re.findall(r"\!\[(.*?)\]\((.*?)\)", text)
    return matches


def extract_markdown_links(text: str) -> list[tuple[str]]:
    matches = re.findall(r"\[(.*?)\]\((.*?)\)", text)
    return matches
