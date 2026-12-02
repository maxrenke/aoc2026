# Day 2 part 1 - review

Files: `p1.py` (yours), `p1_optimized.py` (your code with the optimization applied).

## What changed (and only this)
```
yours:      if current_pos == map[line[c]]:
                traveled += len(cycle)
                continue
            while( current_pos != map[line[c]]):
                current_pos = (current_pos + 1) % len(cycle)
                traveled += 1
optimized:  target = map[line[c]]
            distance = (target - current_pos) % len(cycle)
            if distance == 0:
                distance = len(cycle)
            traveled += distance
            current_pos = target
```
- Same variables, same loops over lines and instructions, same totals. The inner `while` that walks one waypoint at a time is replaced by one modulo.
- The same-color branch becomes `distance == 0` becoming a full lap, so there is no special `continue`.

## Complexity
- n = program length, k = number of colors (cycle length).
- Yours: up to k steps per instruction, O(n*k). With k fixed at 6 that is O(n).
- Optimized: O(1) per instruction, O(n) for any k. Space O(1) beyond the input.
- At 1073 characters and k = 6 both are instant. The difference only matters if k grows.

## Critique of your solution
What works:
- Correct, accepted 3930.
- You tested the extra examples as a set and traced the per-instruction distances, which is how you found the same-color bug.
- Resetting `current_pos` per line is right: each line is its own program starting at red.

What to improve:
- `map` shadows the Python builtin `map`; `cycle_index` or `color_pos` is safer.
- `c` is an index in the loop but also the character in the dict comprehension; `for ch in line` would remove both the index and the `line[c]` repeats.
- `start_pos` is a module-level global used only to seed `current_pos`; a constant or literal 0 is fine.
- The same-color special case and the `while` both do the same job; one formula covers both (the change above).
- Leftover commented debug prints (one has a typo, `travefdsafdasled`).

## Takeaways
- Moving around a cycle: distance is `(target - pos) % k`, with 0 meaning a full lap when the move must be nonzero.
- Walking step by step is fine to prove correctness; replace it with arithmetic once the traces match the puzzle.
