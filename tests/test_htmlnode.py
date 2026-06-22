import unittest

from nodes.htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            "a",
            "Click me",
            None,
            {"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_to_html_none(self):
        node = HTMLNode("p", "Hello")
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_empty(self):
        node = HTMLNode("p", "Hello", None, {})
        self.assertEqual(node.props_to_html(), "")

    def test_values(self):
        node = HTMLNode("div", "text", None, {"class": "box"})
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "text")
        self.assertIsNone(node.children)
        self.assertEqual(node.props, {"class": "box"})

    def test_repr(self):
        node = HTMLNode("p", "Hi", None, {"class": "x"})
        self.assertEqual(repr(node), "HTMLNode(p, Hi, None, {'class': 'x'})")


if __name__ == "__main__":
    unittest.main()
