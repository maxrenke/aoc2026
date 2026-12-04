# Day 3 part 1 review

Accepted answer: 402. Both versions give 30 on the example and 402 on the input.

## What changed
Before:
```python
for k in range(r + 1, rows):
    if k - r == right - left and lines[k][left] == '#' and lines[k][right] == '#':
        total_squares += 1
```
After:
```python
k = r + (right - left)  # the only row that makes it a square
if k < rows and lines[k][left] == '#' and lines[k][right] == '#':
    total_squares += 1
```
The grid, row and pair debug prints are also commented out.

## Complexity
N = grid side, P = total same-row tree pairs.

| Version | Time | Extra space | Run on input |
|---------|------|-------------|--------------|
| p1.py | O(N^2 + P * N) | O(N) | 0.12 s |
| p1_optimized.py | O(N^2 + P) | O(N) | 0.08 s |

Timings are single runs with output discarded, including Python startup. Printing to a terminal would widen the gap.

## What works
- Collecting each row's trees means only real top edges are considered.
- `j` starting at `i + 1` gives `left < right`, so each square is counted once, from its top edge.
- Searching only downward avoids double counting.

## To improve
- The `k` loop scans every lower row when only one can match. The height condition already tells you which.
- The old parity check, `right - left % 2`, parsed as `right - (left % 2)`, and the rule itself was wrong.
- The TODO comments are stale.

## Takeaways
- If a loop's condition pins the loop variable to one value, compute the value and drop the loop.
- Remember the bounds check once the index is computed.
- `%` binds tighter than `-`.
