# Day 3 part 2 review

Accepted answer: 1929. Both versions give 196 on the example, match all seven extra maps and give 1929 on the input.

## What changed
Before:
```python
dc = c2 - c1
...
    total_squares += 1
total_squares //= 2  # each square is found from two of its edges
```
After:
```python
dc = c2 - c1
if dc <= 0:
    continue  # the other edge that finds this square; count it only once
...
    total_squares += 1
```
The grid, tree list and per-square prints are also commented out.

Why it works: of the two edges that find a square, exactly one heads rightward (`dc > 0`).

## Complexity
T = number of trees (1524 in the input), N = grid side.

| Version | Time | Extra space | Run on input |
|---------|------|-------------|--------------|
| p2.py | O(N^2 + T^2) | O(T) | 0.26 s |
| p2_optimized.py | O(N^2 + T^2) | O(T) | 0.19 s |

Same complexity; the gain is a constant factor. Timings are single runs with captured output, including Python startup.

## What works
- Treating any pair as an edge and deriving the other corners avoids searching for them.
- Integer-only math, so no rounding or distance comparisons.
- The bounds check covers all four sides, so negative indexes cannot wrap.
- `//=` keeps the result an integer.

## To improve
- `non_squares` counted every pair and subtracted something that was never added. Check what a counter actually counts from its indentation.
- Dividing at the end works; skipping the duplicate edge saves the work instead.
- Per-square debug prints scale with the answer.

## Takeaways
- A quarter turn of (dr, dc) swaps the two and negates one.
- Compare wrong results against expected: an exact 2x ratio points to double counting.
