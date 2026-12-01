# Day 1 part 1 - review

Files: `p1.py` (yours), `p1_optimized.py` (rewrite).

## Optimizations in p1_optimized.py
- `Counter(lines)` replaces the manual `hashmap.get(n, 0) + 1` loop. Same counting, one line, C-implemented in CPython.
- Counts the raw strings, so the `int()` pass over every line is gone. Only the 3 winners are converted. Caveat: this assumes IDs have no leading zeros or whitespace variants ("07" vs "7"). True for this input, not guaranteed in general.
- `most_common(3)` replaces sorting all items. For small k it uses a heap (`heapq.nlargest`): O(n log k) instead of O(n log n) over the distinct IDs.
- `math.prod(ids)` replaces `ids[0] * ids[1] * ids[2]`, and works for any k.
- The debug print is removed. It dumped the whole sorted dict on every run.
- Honest scale note: the input is 1988 lines, so all versions run in well under a millisecond. The real gain is readability, not speed.

## Critique of your solution
What works:
- Correct, and gave the accepted answer.
- `reverse=True` on `sorted` keeps equal-count items in first-seen order (Python's sort is stable even when reversed), so ties resolve deterministically.
- Sorting the three IDs descending makes the detail string match the puzzle's example format.
- The pipeline (parse, count, rank, pick) is easy to follow.

What to improve:
- Early version crashed with `.sort` on a dict. The fixed `sorted(hashmap.items(), ...)` is right. Remember dicts have no `.sort`.
- Sorting every distinct ID just to take 3 is more work than needed (`most_common(3)` or `heapq.nlargest`).
- Ties at the cutoff are not handled. If the 3rd and 4th most common IDs had equal counts, the puzzle would be ambiguous and your code silently picks the first seen. A one-line check would catch it. Part 2 (least common) is more likely to hit this.
- `top_ids[0] * top_ids[1] * top_ids[2]` is hard-coded to 3. `math.prod` generalizes it.
- `item[0]` / `x[1]` are cryptic. Unpacking, e.g. `for id_, count in ...`, reads better.
- Leftover `# TODO` comments and the debug print should be cleaned before committing.
- The detail string formatting repeats indexes. `", ".join(map(str, ids))` scales to any k.

## Takeaways
- Reach for `collections.Counter` for any "count occurrences" step.
- Prefer `most_common(k)` or `heapq.nlargest(k, ...)` over a full sort when you want the top k.
- Check tie behavior whenever a puzzle says "most" or "least".
