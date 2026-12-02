# Day 1 part 1 - review

Files: `p1.py` (yours), `p1_optimized.py` (your code with the optimization applied).

## What changed (and only this)
```
yours:      hashmap = sorted(hashmap.items(), key=lambda x: x[1], reverse=True)
            top_ids = sorted((item[0] for item in hashmap[:3]), reverse=True)
optimized:  hashmap = heapq.nlargest(3, hashmap.items(), key=lambda x: x[1])
            top_ids = sorted((item[0] for item in hashmap), reverse=True)
```
- Everything else is your code: `numbers`, the `.get` counting loop, `top_ids`, the return line. The debug print is commented out instead of removed.
- `heapq.nlargest(k, ...)` returns the same items as `sorted(..., reverse=True)[:k]`, including tie order, so the answer is identical.

## Complexity
- n = number of lines, m = number of distinct IDs (m <= n).
- Yours: O(n) counting + O(m log m) sorting every distinct ID to keep 3.
- Optimized: O(n) counting + O(m log k) with k = 3, effectively O(m).
- Here IDs are 3-digit, so m <= 900 and both run instantly. The gain only shows when m is large.

## Critique of your solution
What works:
- Correct, accepted 43206436.
- `reverse=True` keeps equal-count items in first-seen order (stable), so ties resolve deterministically.
- Sorting the three IDs descending matches the puzzle's detail format.
- Clear pipeline: parse, count, rank, pick.

What to improve:
- Sorting every distinct ID just to take 3 (the change above).
- Ties at the cutoff are not detected. If the 3rd and 4th counts were equal you would silently pick the first seen.
- `top_ids[0] * top_ids[1] * top_ids[2]` is hard-coded to 3; `math.prod(top_ids)` generalizes.
- `item[0]` / `x[1]` are cryptic; unpacking reads better.
- Leftover `# TODO` comments and the debug print.

## Other options not applied (they change your style)
- `collections.Counter(lines)` replaces the manual `.get` loop and skips the `int()` pass; `most_common(3)` does the top-3. Assumes no "07" vs "7" variants.
- `math.prod` for the product.

## Takeaways
- For "top k", prefer `heapq.nlargest` over a full sort.
- Check tie behavior whenever a puzzle says "most" or "least".
