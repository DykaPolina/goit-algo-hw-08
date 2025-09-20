# task2_sum_values.py
# Compute the sum of all values in a Binary Search Tree (BST) or AVL tree.
# Works the same for BST and AVL; traversal covers every node once.
# Provides both iterative (default) and recursive implementations.

from typing import Optional, List
import argparse
import sys

class Node:
    def __init__(self, key: int):
        # Generic binary tree node for BST/AVL demos:
        self.val: int = key
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None


def insert(root: Optional[Node], key: int) -> Node:
    """BST insert helper for demos/tests."""
    if root is None:
        return Node(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root



def sum_values_iterative(root: Optional[Node]) -> int:
    """
    Iterative DFS using a stack.
    Time: O(n), Space: O(h), where h is tree height.
    """
    if root is None:
        return 0
    total = 0
    stack: List[Optional[Node]] = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        total += node.val
        # Push right/left to visit all nodes
        stack.append(node.right)
        stack.append(node.left)
    return total


def sum_values_recursive(root: Optional[Node]) -> int:
    """
    Recursive DFS (postorder-style accumulation).
    Time: O(n), Space: O(h) due to recursion stack.
    """
    if root is None:
        return 0
    return root.val + sum_values_recursive(root.left) + sum_values_recursive(root.right)


def sum_values(root: Optional[Node], use_recursive: bool = False) -> int:
    """
    Public API for BST/AVL sum.
    Default method is iterative; set use_recursive=True to use recursion.
    """
    return sum_values_recursive(root) if use_recursive else sum_values_iterative(root)



HELP_TEXT = """\
Usage examples (BST/AVL sum):

1) Build a BST from values (space-separated) and print the sum:
   python task2_sum_values.py --values 5 2 9 1 3        # iterative (default)
   python task2_sum_values.py --values 8 3 10 1 6 --recursive  # recursive

2) Open Python console and build the tree manually:
   >>> from task2_sum_values import Node, insert, sum_values
   >>> root = None
   >>> for v in [5, 2, 9, 1, 3]:
   ...     root = insert(root, v)
   ...
   >>> sum_values(root)                     # iterative (default)
   20
   >>> sum_values(root, use_recursive=True) # recursive
   20
"""


def build_bst(values: List[int]) -> Optional[Node]:
    """Build a BST from a list of integers (for quick demos)."""
    root: Optional[Node] = None
    for x in values:
        root = insert(root, x)
    return root


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Compute the sum of all values in a BST/AVL.",
        add_help=True
    )
    parser.add_argument(
        "--values",
        nargs="*",
        type=int,
        help="Space-separated integers to insert into a BST for demo/testing."
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Use the recursive implementation (iterative is default)."
    )
    args = parser.parse_args(argv)

    if not args.values:
        print(HELP_TEXT)
        return 0

    root = build_bst(args.values)
    result = sum_values(root, use_recursive=args.recursive)
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
