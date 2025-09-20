# Algorithms: Trees and Heap

This repository contains three independent scripts:

1. **Find the minimum value in a BST/AVL tree**  
   Function returns the leftmost value. Both iterative (default) and recursive implementations are provided.

2. **Compute the sum of all values in a BST/AVL tree**  
   Function returns the sum of all nodes. Both iterative (default) and recursive implementations are provided.

3. **Minimize the total cost of connecting network cables**  
   Uses a min-heap (`heapq`). Always connects two shortest cables first. Returns the minimal possible total cost, and optionally the merge plan.

---

## Usage

### Task 1 – Minimum in BST/AVL
```bash
python task1_min_value.py --values 8 3 10 1 6 14 4 7 13     # iterative (default)
python task1_min_value.py --values 8 3 10 1 6 14 4 7 13 --recursive  # recursive
````

### Task 2 – Sum of values in BST/AVL

```bash
python task2_sum_values.py --values 5 2 9 1 3               # iterative (default)
python task2_sum_values.py --values 5 2 9 1 3 --recursive   # recursive
```

### Task 3 – Cables merging with min-heap

```bash
python task3_heap_cables.py --cables 8 4 6 12         # minimal total cost
python task3_heap_cables.py --cables 8 4 6 12 --plan  # total + merge plan
```

---

## Example Outputs

### Task 1

```
Iterative: 1
Recursive: 1
```

### Task 2

```
20
```

### Task 3

```
total=58
steps:
  4 + 6 -> 10
  8 + 10 -> 18
  12 + 18 -> 30
```

---

## Notes

* BST/AVL trees are built via helper `insert` function.
* Iterative implementations are default; recursive versions are available with `--recursive`.
* Heap-based cable merging is equivalent to the optimal merge pattern and guarantees minimal cost.