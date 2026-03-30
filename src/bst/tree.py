from bst.node import Node

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key, value):
        if self.root is None:
            self.root = Node(key, value)
        else:
            self._insert(key, value, self.root)

    @staticmethod
    def _insert(key, value, node):
        if key < node:
            if node.has_left_child():
                BinarySearchTree._insert(key, value, node.left)
            else:
                node.left = Node(key, value, node)
        elif key > node:
            if node.has_right_child():
                BinarySearchTree._insert(key, value, node.right)
            else:
                node.right = Node(key, value, node)
        else:
            node.value = value

    def inorder_traversal_print(self):
        self._print(self.root)

    @staticmethod
    def _print(node):
        if node is None:
            return
        if node.has_left_child():
            BinarySearchTree._print(node.left)
        print(node.value)
        if node.has_right_child():
            BinarySearchTree._print(node.right)

    def get(self, key):
        if self.root is None:
            raise KeyError
        else:
            return self._get(key, self.root)

    @staticmethod
    def _get(key, node):
        if key < node:
            if node.has_left_child():
                return BinarySearchTree._get(key, node.left)
            else:
                raise KeyError
        elif key > node:
            if node.has_right_child():
                return BinarySearchTree._get(key, node.right)
            else:
                raise KeyError
        else:
            return node.value

    def remove(self, key):
        if self.root is None:
            raise KeyError
        elif key == self.root.key:
            val = self.root.value
            if self.root.is_leaf():
                self.root = None
            elif not self.root.has_right_child():
                temp = self.root.left
                self.root.left = None
                self.root = temp
                self.root.parent = None
            elif not self.root.has_left_child():
                temp = self.root.right
                self.root.right = None
                self.root = temp
                self.root.parent = None
            elif self.root.has_both_children():
                self.root = BinarySearchTree._remove_and_organize(self.root)
            return val
        else:
            return self._remove_get(key, self.root)

    @staticmethod
    def _remove_get(key, node):
        if key < node:
            if node.has_left_child():
                return BinarySearchTree._remove_get(key, node.left)
            else:
                raise KeyError
        elif key > node:
            if node.has_right_child():
                return BinarySearchTree._remove_get(key, node.right)
            else:
                raise KeyError
        else:
            val = node.value
            BinarySearchTree._remove_and_organize(node)
            return val

    @staticmethod
    def _remove_and_organize(node):
        val = node.value

        if node.parent is None:
            if node.is_leaf():
                return None
            elif not node.has_right_child():
                node.left.parent = None
                return node.left
            elif not node.has_left_child():
                node.right.parent = None
                return node.right
            temp = node.right
            while temp.left:
                temp = temp.left
            node.key = temp.key
            node.value = temp.value
            BinarySearchTree._remove_and_organize(temp)
            return node
        elif node.is_leaf():
            if node.is_left_child():
                node.parent.left = None
            elif node.is_right_child():
                node.parent.right = None
            return None
        elif not node.has_right_child():
            node.left.parent = node.parent
            if node.is_right_child():
                node.parent.right = node.left
            else:
                node.parent.left = node.left
            return None
        elif not node.has_left_child():
            node.right.parent = node.parent
            if node.is_left_child():
                node.parent.left = node.right
            else:
                node.parent.right = node.right
            return None
        elif node.has_both_children():
            temp = node.right
            while temp.left is not None:
                temp = temp.left
            temp_key = temp.key
            temp_val = temp.value
            BinarySearchTree._remove_and_organize(temp)
            node.key = temp_key
            node.value = temp_val
            return None
