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


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"\!\[(.*?)\]\((.*?)\)", text)
    return matches


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"\[(.*?)\]\((.*?)\)", text)
    return matches


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    if not old_nodes:
        return []

    result: list[TextNode] = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            result.append(node)
            continue
        if not node.text:
            continue

        text_copy = node.text
        while text_copy:
            targets = extract_markdown_images(text_copy)
            if targets:
                delimiter = f"![{targets[0][0]}]({targets[0][1]})"
                parts = text_copy.split(delimiter, 1)
                if parts[0]:
                    result.append(TextNode(parts[0], TextType.TEXT))
                result.append(TextNode(targets[0][0], TextType.IMAGE, targets[0][1]))
                text_copy = parts[1] if len(parts) > 1 else ""
            else:
                if text_copy:
                    result.append(TextNode(text_copy, TextType.TEXT))
                break
    return result


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    if not old_nodes:
        return []

    result: list[TextNode] = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            result.append(node)
            continue
        if not node.text:
            continue

        text_copy = node.text
        while text_copy:
            targets = extract_markdown_links(text_copy)
            if targets:
                delimiter = f"[{targets[0][0]}]({targets[0][1]})"
                parts = text_copy.split(delimiter, 1)
                if parts[0]:
                    result.append(TextNode(parts[0], TextType.TEXT))
                result.append(TextNode(targets[0][0], TextType.LINK, targets[0][1]))
                text_copy = parts[1] if len(parts) > 1 else ""
            else:
                if text_copy:
                    result.append(TextNode(text_copy, TextType.TEXT))
                break
    return result


def text_to_textnodes(text: str) -> list[TextNode]:
    node = TextNode(text, TextType.TEXT)
    results = [node]
    results = split_nodes_delimiter(results, "**", TextType.BOLD)
    results = split_nodes_delimiter(results, "_", TextType.ITALIC)
    results = split_nodes_delimiter(results, "`", TextType.CODE)
    results = split_nodes_image(results)
    results = split_nodes_link(results)

    return results
