# task3_heap_cables.py
# Connect cables with minimal total cost using a min-heap (optimal merge pattern).
# At each step, always connect the two shortest cables.
# Time complexity: O(n log n) due to heap operations.

from typing import List, Tuple, Optional
import argparse
import sys
import heapq

# ---------- Core algorithms ----------

def min_total_cost(cables: List[int]) -> int:
    """
    Compute minimal total cost to connect all cables.
    Each merge cost is the sum of the two shortest cables picked at that step.
    """
    if not cables:
        return 0
    if len(cables) == 1:
        return 0

    heap = list(cables)
    heapq.heapify(heap)

    total = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total += cost
        heapq.heappush(heap, cost)
    return total


def min_total_cost_with_plan(cables: List[int]) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    Same as min_total_cost, but also returns the merge plan:
    a list of steps (a, b, a+b) in the order they were connected.
    """
    if not cables:
        return 0, []
    if len(cables) == 1:
        return 0, []

    heap = list(cables)
    heapq.heapify(heap)

    total = 0
    steps: List[Tuple[int, int, int]] = []
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total += cost
        steps.append((a, b, cost))
        heapq.heappush(heap, cost)
    return total, steps


# ---------- CLI helpers ----------

HELP_TEXT = """\
Usage examples (heap-based minimal total cost):

1) Compute minimal total cost:
   python task3_heap_cables.py --cables 8 4 6 12
   # Expected total: 58

2) Show the merge plan as well:
   python task3_heap_cables.py --cables 8 4 6 12 --plan
   # Example output:
   # total=58
   # steps:
   #   4 + 6 -> 10
   #   8 + 10 -> 18
   #   12 + 18 -> 30

3) Edge cases:
   python task3_heap_cables.py --cables
   # -> prints help
   python task3_heap_cables.py --cables 1
   # -> 0 (nothing to connect)
"""


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Connect cables with minimal total cost using a min-heap.",
        add_help=True
    )
    parser.add_argument(
        "--cables",
        nargs="*",
        type=int,
        help="Space-separated cable lengths (positive integers)."
    )
    parser.add_argument(
        "--plan",
        action="store_true",
        help="Print the merge plan (sequence of pairwise connections)."
    )
    args = parser.parse_args(argv)

    if not args.cables:
        print(HELP_TEXT)
        return 0

    # Validate inputs (non-negative lengths)
    for x in args.cables:
        if x < 0:
            print("Cable lengths must be non-negative integers.", file=sys.stderr)
            return 2

    if args.plan:
        total, steps = min_total_cost_with_plan(args.cables)
        print(f"total={total}")
        print("steps:")
        for a, b, c in steps:
            print(f"  {a} + {b} -> {c}")
    else:
        total = min_total_cost(args.cables)
        print(total)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
