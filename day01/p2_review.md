# Day 1 part 2 - review

Files: `p2.py` (yours), `p2_optimized.py` (your code with the optimization applied). See `p1_review.md` for the shared points.

## What changed (and only this)
```
yours:      hashmap = sorted(hashmap.items(), key=lambda x: x[1], reverse=False)
            top_ids = sorted((item[0] for item in hashmap[:3]), reverse=True)
optimized:  hashmap = heapq.nsmallest(3, hashmap.items(), key=lambda x: x[1])
            top_ids = sorted((item[0] for item in hashmap), reverse=True)
```
- `heapq.nsmallest(k, ...)` equals `sorted(...)[:k]`, including tie order (first-seen wins), so the answer is identical.
- Leftover TODO comments, the dead second `return None`, and the debug print are cleaned up. The example's `EXPECTED_DETAIL` is `"IDs 78, 55, 45"` (same IDs as the puzzle, in descending order).

## Complexity
- Same as part 1: O(n + m log m) for yours, O(n + m) for the optimized one. IDs are 3-digit, so it is instant either way.

## Critique of your solution
What works:
- Correct, accepted 69086280.
- Reusing the p1 pipeline and changing only the sort direction is exactly the right diff between parts.
- Ties are safe on this input: the lowest counts are 1, 1, 2, 3, 3, so the three smallest are unambiguous.

What to improve:
- Example check mismatch: your detail prints `IDs 78, 55, 45` but the puzzle shows `IDs 45, 78, 55`. The answer is right, only the order differs.
- `reverse=False` is the default; `#other ordering` is the only hint of what changed. A clearer comment ("ascending: least common first") helps.
- Dead code: the second `return None` never runs.
- `top_ids` is a misleading name in part 2 (these are the least common).
- p1 and p2 duplicate the parse/count block. Not worth abstracting for AoC.

## Takeaways
- If two parts differ by one flag, one function with a parameter is a fair design.
- When the puzzle shows detail in a specific order, match it or compare as sets.
