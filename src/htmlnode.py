class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()
    
    def props_to_html(self):
        if self.props == None:
            return ""
        
        converted = []
        for prop in self.props:
            converted.append(f"{prop}=\"{self.props[prop]}\"")
        
        return " " + " ".join(converted)

    def __repr__(self):
        return f"HTMLNode({self.tag}, \"{self.value}\", {self.children}, {None if self.props_to_html() == "" else self.props_to_html()})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.value == None:
            raise ValueError("Value cannot be None")
        if self.tag == None:
            return self.value
        
        match self.tag:
            case "img":
                return f"<{self.tag} src=\"{self.value}\"{self.props_to_html()} />"
            case _:
                return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode({self.tag}, \"{self.value}\", {None if self.props_to_html() == "" else self.props_to_html()})"