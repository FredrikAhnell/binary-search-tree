class Node:
    def __init__(self, key, value, parent=None):
        self.key = key
        self.value = value
        self.parent = parent
        self.left = None
        self.right = None

    def has_left_child(self):
        return self.left is not None

    def has_right_child(self):
        return self.right is not None

    def has_both_children(self):
        return self.left is not None and self.right is not None

    def has_parent(self):
        return self.parent is not None

    def is_left_child(self):
        return self.parent is not None and self.parent.left == self

    def is_right_child(self):
        return self.parent is not None and self.parent.right == self

    def is_leaf(self):
        return self.left is None and self.right is None

    def __lt__(self, other):
        if isinstance(other, Node):
            return self.key < other.key
        return self.key < other

    def __gt__(self, other):
        if isinstance(other, Node):
            return self.key > other.key
        return self.key > other

    def __eq__(self, other):
        if isinstance(other, Node):
            return self.key == other.key
        return self.key == other
