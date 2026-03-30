### Python Binary Search Tree

A recursive Python Binary Search Tree that works like a Key-Value Store. It organizes data by unique keys, allowing you to find, add, or remove items quickly without having to look through every single entry.

#### Using The BinarySearchTree Class:

```python
from bst.tree import BinarySearchTree

tree = BinarySearchTree()

# Insert: (Key, Value)
tree.insert(10, "Root Node")
tree.insert(5, "Left Child")
tree.insert(15, "Right Child")

# Retrieve
val = tree.get(5)
print(val) # Output: Left Child

# Print all values in sorted order
tree.inorder_traversal_print()

# Remove
tree.remove(15)
```

#### Create and activate a virtual environment:

```bash
python -m venv .venv

# Windows:
.\.venv\Scripts\activate

# Mac/Linux:
source .venv/bin/activate
```

#### Install dependencies and package in editable mode:

```bash
pip install -r requirements.txt

pip install -e .
```

#### Run Demo:

```bash
python main.py
```

#### Run Tests:

```bash
pytest
```
