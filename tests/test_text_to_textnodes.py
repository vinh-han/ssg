import unittest

from markdown_logic.markdown_actions import (extract_markdown_images,
                                                 extract_markdown_links,
                                                 split_nodes_delimiter,
                                                 split_nodes_image,
                                                 split_nodes_link,
                                                 text_to_textnodes)
from nodes.textnode import TextNode, TextType


class TestInlineMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_multiple_images(self):
        matches = extract_markdown_images(
            "![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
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
            "This is text with a [link](https://boot.dev) and [another](https://blog.boot.dev)"
        )
        self.assertListEqual(
            [
                ("link", "https://boot.dev"),
                ("another", "https://blog.boot.dev"),
            ],
            matches,
        )

    def test_links_not_images(self):
        self.assertListEqual([], extract_markdown_links("![img](https://x.com/a.png)"))

    def test_images_not_links(self):
        self.assertListEqual([], extract_markdown_images("[link](https://boot.dev)"))

    def test_split_delimiter_code(self):
        node = TextNode("This is `code` here", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" here", TextType.TEXT),
            ],
            split_nodes_delimiter([node], "`", TextType.CODE),
        )

    def test_split_delimiter_bold(self):
        node = TextNode("**bold** start", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" start", TextType.TEXT),
            ],
            split_nodes_delimiter([node], "**", TextType.BOLD),
        )

    def test_split_delimiter_no_closing(self):
        node = TextNode("This is `broken", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_split_delimiter_non_text_passthrough(self):
        node = TextNode("already bold", TextType.BOLD)
        self.assertListEqual([node], split_nodes_delimiter([node], "`", TextType.CODE))

    def test_split_images(self):
        node = TextNode(
            "Start ![rick](https://i.imgur.com/aKaOqIh.gif) and ![obi](https://i.imgur.com/fJRm4Vk.jpeg)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("Start ", TextType.TEXT),
                TextNode("rick", TextType.IMAGE, "https://i.imgur.com/aKaOqIh.gif"),
                TextNode(" and ", TextType.TEXT),
                TextNode("obi", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            split_nodes_image([node]),
        )

    def test_split_image_only(self):
        node = TextNode("![img](https://x.com/a.png)", TextType.TEXT)
        self.assertListEqual(
            [TextNode("img", TextType.IMAGE, "https://x.com/a.png")],
            split_nodes_image([node]),
        )

    def test_split_no_images(self):
        node = TextNode("plain text", TextType.TEXT)
        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_links(self):
        node = TextNode(
            "Go [here](https://boot.dev) and [there](https://blog.boot.dev)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("Go ", TextType.TEXT),
                TextNode("here", TextType.LINK, "https://boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("there", TextType.LINK, "https://blog.boot.dev"),
            ],
            split_nodes_link([node]),
        )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_strikethrough(self):
        self.assertListEqual(
            [
                TextNode("a ", TextType.TEXT),
                TextNode("gone", TextType.STRIKETHROUGH),
            ],
            text_to_textnodes("a ~gone~"),
        )


if __name__ == "__main__":
    unittest.main()
