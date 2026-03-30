from bst.tree import BinarySearchTree

def main():
    tree = BinarySearchTree()

    tree.insert(10, "f")
    tree.insert(1, "a")
    tree.insert(5, "c")
    tree.insert(15, "g")
    tree.insert(2, "b")
    tree.insert(7, "e")
    tree.insert(19, "h")
    tree.insert(6, "d")

    print("Printed in order:")
    tree.inorder_traversal_print()

    print("\nRemoving nodes..")
    tree.remove(15)
    tree.remove(5)
    tree.remove(10)
    tree.remove(7)

    print("\nPrinted in order after removal:")
    tree.inorder_traversal_print()

if __name__ == "__main__":
    main()
    