import re
from enum import Enum

from markdown_logic.markdown_actions import text_to_textnodes
from nodes.htmlnode import HTMLNode
from nodes.parentnode import ParentNode
from nodes.textnode import TextNode, TextType, text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    if block.startswith("```") and block.endswith("```") and len(block) >= 6:
        return BlockType.CODE

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines) or all(line.startswith("* ") for line in lines):
        return BlockType.UNORDERED_LIST

    if all(line.startswith(f"{i}. ") for i, line in enumerate(lines, start=1)):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")

    return [stripped for block in blocks if (stripped := block.strip()) != ""]


def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)

    return [text_node_to_html_node(tn) for tn in text_nodes]


def paragraph_to_html_node(block: str) -> HTMLNode:
    text = " ".join(block.split("\n"))

    return ParentNode("p", text_to_children(text))


def heading_to_html_node(block: str) -> HTMLNode:
    level = 0

    # genius btw
    while block[level] == "#":
        level += 1

    # skip the '#'s and the following space
    text = block[level + 1:]

    return ParentNode(f"h{level}", text_to_children(text))


def code_to_html_node(block: str) -> HTMLNode:
    # strip the opening ``` line and closing ```
    text = block[3:-3]

    if text.startswith("\n"):
        text = text[1:]

    code_node = text_node_to_html_node(TextNode(text, TextType.CODE))

    return ParentNode("pre", [code_node])


def quote_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")

    stripped = [line.lstrip(">").strip() for line in lines]

    text = " ".join(stripped)

    return ParentNode("blockquote", text_to_children(text))


def unordered_list_to_html_node(block: str) -> HTMLNode:
    items = []

    for line in block.split("\n"):
        # strip "- " or "* "
        text = line[2:]
        items.append(ParentNode("li", text_to_children(text)))

    return ParentNode("ul", items)


def ordered_list_to_html_node(block: str) -> HTMLNode:
    items = []

    for i, line in enumerate(block.split("\n"), start=1):
        # strip "N. "
        text = line[len(f"{i}. "):]
        items.append(ParentNode("li", text_to_children(text)))
    return ParentNode("ol", items)


def block_to_html_node(block: str) -> HTMLNode:
    block_type = block_to_block_type(block)
    match block_type:
        case BlockType.PARAGRAPH:
            return paragraph_to_html_node(block)
        case BlockType.HEADING:
            return heading_to_html_node(block)
        case BlockType.CODE:
            return code_to_html_node(block)
        case BlockType.QUOTE:
            return quote_to_html_node(block)
        case BlockType.UNORDERED_LIST:
            return unordered_list_to_html_node(block)
        case BlockType.ORDERED_LIST:
            return ordered_list_to_html_node(block)


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = [block_to_html_node(block) for block in blocks]
    return ParentNode("div", children)

