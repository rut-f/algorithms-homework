class Tree:
    def __init__(self, key=lambda x: x):
        self.root = None
        self.key = key

    def insert(self, value):
        x = self.root
        y = None
        value_key = self.key(value)

        while x is not None:
            y = x
            x_key = self.key(x.value)

            if value_key == x_key:
                return

            if value_key > x_key:
                x = x.right
            else:
                x = x.left

        new_node = Node(value)
        new_node.parent = y

        if y is None:
            self.root = new_node
        else:
            if value_key > self.key(y.value):
                y.right = new_node
            else:
                y.left = new_node