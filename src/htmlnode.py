
class HTMLNode():
    def __init__(self, tag=None, value=None, children=[], props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        return NotImplementedError()
    
    def props_to_html(self):
        converted = []
        for prop in self.props:
            converted.append(f"{prop}=\"{self.props[prop]}\"")
        
        return " ".join(converted)

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props_to_html()})"