class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: list | None = None,
        props: dict[str, str] | None = None,
    ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        if self.props is None or self.props == {}:
            return ""
        else:
            output = ""
            for key, value in self.props.items():
                output += f' {key}="{value}"'
            return output

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.tag!r}, {self.value!r}, {self.children!r}, {self.props!r})"


class LeafNode(HTMLNode):
    def __init__(
        self, tag: str | None, value: str, props: dict[str, str] | None = None
    ):
        children = None
        super().__init__(tag, value, children, props)

    def to_html(self):
        if self.value is None:
            raise ValueError
        if self.tag is None:
            self.tag = "p"
        htmled_props = self.props_to_html()
        return f"<{self.tag}{htmled_props}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.tag!r}, {self.value!r}, {self.props!r})"
