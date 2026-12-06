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

class ParentNode(HTMLNode):
    def __init__(self, tag:str, children:list[LeafNode], props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("Tag cannot be None")
        if self.children == None or len(self.children) < 1:
            raise ValueError("ParentNode cannot have less than 1 child")

        html = f"<{self.tag}>"
        for child in self.children:
            html = f"{html}{child.to_html()}"
        return html + f"</{self.tag}>"
    
    def __repr__(self):
        return f"ParentNode({self.tag}, {self.children}, {None if self.props_to_html() == "" else self.props_to_html()})"
        

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.value == None:
            raise ValueError("Value cannot be None")
        if self.tag == None:
            return self.value
        
        match self.tag:
            case "img": # For images, the Value is the path to the file.
                return f"<{self.tag} src=\"{self.value}\"{self.props_to_html()} />"
            case _: # For everything else, it is the text.
                return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode({self.tag}, \"{self.value}\", {None if self.props_to_html() == "" else self.props_to_html()})"