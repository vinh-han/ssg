from typing import Optional

from nodes.htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(
        self,
        tag: str,
        children: list,
        props: Optional[dict] = None,
    ) -> None:
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode has no tag.")

        if self.children is None:
            raise ValueError("ParentNode has no children.")

        content = "".join(child.to_html() for child in self.children)
        return f"<{self.tag}{self.props_to_html()}>{content}</{self.tag}>"

    def __repr__(self):
        return f"ParentNode({self.tag}, {self.children}, {self.props})"
