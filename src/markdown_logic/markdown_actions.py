import re

from nodes.textnode import TextNode, TextType


def extract_title(markdown) -> str:
    for line in markdown.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()

    raise Exception("No h1 header found")


def extract_markdown_images(text) -> list[tuple]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\[\]]*)\)", text)


def extract_markdown_links(text) -> list[tuple]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\[\]]*)\)", text)


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    res: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            res.append(node)
            continue

        images = extract_markdown_images(node.text)

        if len(images) == 0:
            res.append(node)
            continue

        remaining = node.text
        for alt, url in images:
            before, remaining = remaining.split(f"![{alt}]({url})", 1)
            if before != "":
                res.append(TextNode(before, TextType.TEXT))
            res.append(TextNode(alt, TextType.IMAGE, url))

        if remaining != "":
            res.append(TextNode(remaining, TextType.TEXT))

    return res


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    res: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            res.append(node)
            continue

        images = extract_markdown_links(node.text)

        if len(images) == 0:
            res.append(node)
            continue

        remaining = node.text
        for alt, url in images:
            before, remaining = remaining.split(f"[{alt}]({url})", 1)
            if before != "":
                res.append(TextNode(before, TextType.TEXT))
            res.append(TextNode(alt, TextType.LINK, url))

        if remaining != "":
            res.append(TextNode(remaining, TextType.TEXT))

    return res

def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType,
) -> list[TextNode]:
    res: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            res.append(node)
            continue

        parts = node.text.split(delimiter)

        if len(parts) % 2 == 0:
            raise ValueError(
                f'Invalid markdown syntax, no closing "{delimiter}" found: {node.text}'
            )

        for i in range(len(parts)):
            if parts[i] == "":
                continue
            if i % 2 == 0:
                res.append(TextNode(text=parts[i], text_type=TextType.TEXT))
            else:
                res.append(TextNode(text=parts[i], text_type=text_type))

    return res

def text_to_textnodes(text: str) -> list[TextNode]:
    res: list[TextNode] = [TextNode(text=text, text_type=TextType.TEXT)]

    res = split_nodes_delimiter(res, delimiter="**", text_type=TextType.BOLD)
    res = split_nodes_delimiter(res, delimiter="_", text_type=TextType.ITALIC)
    res = split_nodes_delimiter(res, delimiter="`", text_type=TextType.CODE)
    res = split_nodes_delimiter(res, delimiter="~", text_type=TextType.STRIKETHROUGH)

    res = split_nodes_image(res)
    res = split_nodes_link(res)

    return res
