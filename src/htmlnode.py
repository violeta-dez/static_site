class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self): # replace in children
        raise NotImplementedError()
    
    def props_to_html(self):
        if self.props == None:
            return ""
        
        converted = [] # a list to store props
        for prop in self.props: # loops over the props to add, formats them
            converted.append(f"{prop}=\"{self.props[prop]}\"")
        
        return " " + " ".join(converted) # returns a string of all the props, formatted correctly

    def __repr__(self):
        return f"HTMLNode({self.tag}, \"{self.value}\", {self.children}, {None if self.props_to_html() == "" else self.props_to_html()})"

class ParentNode(HTMLNode): # an HTML node that cannot have a Value and must have at least 1 Child.
    def __init__(self, tag:str, children:list[LeafNode], props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("Tag cannot be None")
        if self.children == None or len(self.children) < 1:
            raise ValueError("ParentNode cannot have less than 1 child")

        html = f"<{self.tag}>" # starts a string to return
        for child in self.children: # adds each child as html
            html = f"{html}{child.to_html()}"
        return html + f"</{self.tag}>" # adds the trailing tag and returns everything
    
    def __repr__(self):
        return f"ParentNode({self.tag}, {self.children}, {None if self.props_to_html() == "" else self.props_to_html()})"
        

class LeafNode(HTMLNode): # an HTML node that must have a Value and cannot have children.
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.value == None:
            raise ValueError("Value cannot be None")
        if self.tag == None:
            return self.value
        
        match self.tag: # Checks tag and responds accordingly
            case None: # If there is no tag, then it is raw text. Push the value
                return self.value
            case "img": # For images, Value is an empty string and the props do the magic
                return f"<{self.tag} {self.props_to_html()} />"
            case _: # For everything else, regular html formatting is good
                return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode({self.tag}, \"{self.value}\", {None if self.props_to_html() == "" else self.props_to_html()})"