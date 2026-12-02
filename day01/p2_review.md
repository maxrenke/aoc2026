# Day 1 part 2 - review

Files: `p2.py` (yours), `p2_optimized.py` (rewrite). See `p1_review.md` for the shared points.

## Optimizations in p2_optimized.py
- `Counter(lines)` replaces the manual count loop and skips the `int()` pass; only the 3 winners are converted. Same caveat as p1: assumes no "07" vs "7" variants.
- `heapq.nsmallest(3, counts, key=counts.get)` replaces sorting all distinct IDs. O(n log k) vs O(n log n), and ties go to first-seen, same as your stable sort.
- `math.prod` and `", ".join(...)` replace the hard-coded index multiply and string.
- Debug print and dead code removed.
- At 1988 lines, all versions run instantly. The gain is clarity.

## Critique of your solution
What works:
- Correct, accepted answer 69086280.
- Reusing the p1 pipeline (parse, count, sort, take 3) and changing only the sort direction is exactly the right diff between parts.
- Ties are safe on this input: the lowest counts are 1, 1, 2, 3, 3, so the three smallest are unambiguous (the third-place count 2 is unique).

What to improve:
- Example check mismatches: your detail prints `IDs 78, 55, 45` (descending value) but the puzzle shows `IDs 45, 78, 55`. The answer is right, only the order differs. Either match the puzzle's order or compare the IDs as a set.
- `reverse=False` is the default, so the argument is redundant. The `#other ordering` comment is the only signal of what changed; a clearer comment ("ascending: least common first") would help.
- Dead code: the second `return None` after your real return never runs.
- Leftover `# TODO` comment and the debug print of the whole sorted dict.
- Same style notes as p1: sorting every distinct ID to take 3, `x[1]`/`item[0]` indexing, hard-coded `top_ids[0] * top_ids[1] * top_ids[2]`.
- The variable name `top_ids` is misleading in part 2, since these are the least common IDs. `bottom_ids` or `rare_ids` reads better.
- p1 and p2 now duplicate the whole parse/count/sort block. Not worth abstracting for AoC, but a shared `rank(lines)` helper would remove the copy if you want.

## Takeaways
- The only change between parts was which end of the ranking. If the two parts differ by one flag, one function with a parameter (`most` / `least`) is a fair design.
- When the puzzle shows detail in a specific order, either match it or compare as sets so the example check does not fail on formatting.
- Clean up debug prints and dead returns before committing.
