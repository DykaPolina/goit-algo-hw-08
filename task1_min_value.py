# task1_min_value.py
# Find the smallest value in a Binary Search Tree (BST) or AVL tree.
# Both BST and AVL share the same property: the minimum is at the leftmost node.
# Provides both iterative (default) and recursive implementations.

from typing import Optional, List
import argparse
import sys

class Node:
    def __init__(self, key: int):
        # Basic binary tree node: value + left/right children
        self.val: int = key
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None


def insert(root: Optional[Node], key: int) -> Node:
    """Simple BST insert helper (for demos/tests)."""
    if root is None:
        return Node(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def find_min_iterative(root: Optional[Node]) -> Optional[int]:
    """Iterative search: go left until there is no left child."""
    if root is None:
        return None
    cur = root
    while cur.left is not None:
        cur = cur.left
    return cur.val


def find_min_recursive(root: Optional[Node]) -> Optional[int]:
    """Recursive search: if no left child, return this value; else go left."""
    if root is None:
        return None
    if root.left is None:
        return root.val
    return find_min_recursive(root.left)


def find_min_value(root: Optional[Node], use_recursive: bool = False) -> Optional[int]:
    """Public API: choose iterative (default) or recursive implementation."""
    return find_min_recursive(root) if use_recursive else find_min_iterative(root)


HELP_TEXT = """
Usage examples:

1) Build a BST from values (space-separated) and print the minimum:
   python task1_min_value.py --values 8 3 10 1 6 14 4 7 13     # iterative (default)
   python task1_min_value.py --values 5 2 9 1 3 --recursive    # recursive

2) Open Python console and build the tree manually:
   >>> from task1_min_value import Node, insert, find_min_value
   >>> root = None
   >>> for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
   ...     root = insert(root, v)
   ...
   >>> find_min_value(root)                     # iterative (default)
   1
   >>> find_min_value(root, use_recursive=True) # recursive
   1

Tree shape for the sample above:

        8
      /   \\
     3     10
    / \\      \\
   1   6      14
      / \\     /
     4   7   13
"""

def build_bst(values: List[int]) -> Optional[Node]:
    """Build a BST from a list of integers."""
    root: Optional[Node] = None
    for x in values:
        root = insert(root, x)
    return root


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Find the minimum value in a BST (Example 1: class-based nodes).",
        add_help=True
    )
    parser.add_argument(
        "--values",
        nargs="*",
        type=int,
        help="Space-separated integers to insert into the BST."
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Use the recursive implementation instead of iterative."
    )
    args = parser.parse_args(argv)

    if not args.values:
        # No input provided -> print concise help/how-to
        print(HELP_TEXT)
        return 0

    root = build_bst(args.values)
    result = find_min_value(root, use_recursive=args.recursive)
    print(result if result is not None else "Tree is empty")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
