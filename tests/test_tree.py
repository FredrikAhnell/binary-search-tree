import pytest
from bst.tree import BinarySearchTree

@pytest.fixture
def tree():
    return BinarySearchTree()

def test_insert_and_get(tree):
    tree.insert(10, "a")
    tree.insert(5, "b")
    tree.insert(15, "c")

    assert tree.get(10) == "a"
    assert tree.get(5) == "b"
    assert tree.get(15) == "c"

def test_insert_duplicate_key_overwrite(tree):
    tree.insert(10, "a")
    tree.insert(10, "b")

    assert tree.get(10) == "b"

def test_remove_leaf(tree):
    tree.insert(10, "a")
    tree.insert(5, "b")

    tree.remove(5)

    with pytest.raises(KeyError):
        tree.get(5)

def test_remove_root_with_children(tree):
    tree.insert(10, "a")
    tree.insert(5, "b")
    tree.insert(15, "c")

    tree.remove(10)

    assert tree.get(5) == "b"
    assert tree.get(15) == "c"

def test_remove_node_with_two_children(tree):
    tree.insert(10, "a")
    tree.insert(20, "b")
    tree.insert(15, "c")
    tree.insert(25, "d")

    tree.remove(20)

    assert tree.get(15) == "c"
    assert tree.get(25) == "d"
    with pytest.raises(KeyError):
        tree.get(20)


def test_remove_node_with_left_child(tree):
    tree.insert(10, "a")
    tree.insert(20, "b")
    tree.insert(15, "c")

    tree.remove(20)

    assert tree.get(15) == "c"
    with pytest.raises(KeyError):
        tree.get(20)


def test_remove_node_with_right_child(tree):
    tree.insert(10, "a")
    tree.insert(15, "b")
    tree.insert(20, "c")

    tree.remove(15)
    
    assert tree.get(20) == "c"
    with pytest.raises(KeyError):
        tree.get(15)


def test_get_key_not_exists(tree):
    tree.insert(10, "a")
    
    with pytest.raises(KeyError):
        tree.get(5)


def test_remove_key_not_exists(tree):
    tree.insert(10, "a")
    
    with pytest.raises(KeyError):
        tree.remove(5)
