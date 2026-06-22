import unittest

from markdown_logic.markdown_blocks import markdown_to_html_node


class TestMarkdownToHtml(unittest.TestCase):
    def test_headings(self):
        md = "# Heading 1\n\n### Heading 3 with **bold**"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h1>Heading 1</h1><h3>Heading 3 with <b>bold</b></h3></div>",
        )

    def test_unordered_list(self):
        md = "- one\n- two with _italic_\n- three"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul><li>one</li><li>two with <i>italic</i></li><li>three</li></ul></div>",
        )

    def test_ordered_list(self):
        md = "1. first\n2. second\n3. third"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol><li>first</li><li>second</li><li>third</li></ol></div>",
        )

    def test_quote(self):
        md = "> To be\n> or not to be"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>To be or not to be</blockquote></div>",
        )


if __name__ == "__main__":
    unittest.main()
