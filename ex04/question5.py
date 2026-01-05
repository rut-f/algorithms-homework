class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.parent = None

    def print_mermaid(self, id: str):
        if self.parent is None:
            id = "t"
            print(f"\t{id}(({self.value}))")

        if self.left is None and self.right is None:
            return

        if self.left:
            print(f"\t{id} --> {id+'l'}(({self.left.value}))")
            self.left.print_mermaid(id+"l")
        else:
            print(f"\t{id} ~~~ {id+'l'}(( ))")
            print(f"\tstyle {id+'l'} fill:#fff,stroke-width:0px")

        if self.right:
            print(f"\t{id} --> {id+'r'}(({self.right.value}))")
            self.right.print_mermaid(id+"r")
        else:
            print(f"\t{id} ~~~ {id+'r'}(( ))")
            print(f"\tstyle {id+'r'} fill:#fff,stroke-width:0px")


class Tree:
    def __init__(self, key=lambda x: x):
        self.root = None
        self.key = key

    def print_mermaid(self):
        if not self.root:
            return
        print("flowchart TD")
        self.root.print_mermaid("")