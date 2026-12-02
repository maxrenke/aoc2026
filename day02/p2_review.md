# Day 2 part 2 - review

Files: `p2.py` (yours, with a Claude fix to the build loop), `p2_optimized.py`.

Note: the first working version of the build loop was fixed by Claude at your request. Your structure (build `rebuilt` one letter at a time, remove used letters) was kept.

## What changed
```
before:    copy = line
           for color in copy:                      # scans every unused letter
           copy = copy.replace(best_color, "", 1)  # rebuilds the string
optimized: copy = {color: line.count(color) for color in cycle}
           for color in cycle:                     # at most 6 candidates
               if copy[color] == 0: continue
           copy[best_color] -= 1
```
- The distance walk (`while`) is replaced by the same modulo formula as part 1.

## Complexity
- n = program length, k = number of colors.
- `p2.py`: each step scans and copies the remaining letters, O(n) per step, O(n^2) total.
- Optimized: O(k) per step, O(n*k) total, which is O(n) for k = 6.
- Space: O(n) for the rebuilt string in both.

## Critique of your attempts and solution
What works:
- Greedy build, one letter at a time, is the right shape.
- Reusing the part 1 distance code to total the result.

What went wrong on the way:
- Sorting the whole line once ignores that the order depends on the current position.
- Candidates came from all of `cycle`, so unused-letter limits were ignored.
- Distance was measured from the original line's letter, not the robot's position.
- Same color gave 0 instead of a full lap.

What to improve:
- `copy` is a vague name (and now holds counts); `remaining` is clearer.
- `c` is only a step counter in the build loop; `_` says that.
- `best_color = c` is a fallback that never applies and can hide bugs.
- `map` shadows the builtin.
- The detail prints the whole rearranged string on the real input.

## Takeaways
- When a choice depends on current state, recompute it after every move.
- Many identical items and few distinct values: track counts, not the items.
