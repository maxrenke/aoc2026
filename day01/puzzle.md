https://adventofcode.com/2026/day/1

## Summary
Day 1: Dusty Shed. The input is a list of container ID numbers, one per line, with many repeats. Part 1 asks about the three IDs that appear most often. Part 2 asks about the three that appear least often. Both parts use the same input and the same kind of answer: multiply the three IDs together.

## Part 1
- Task: find the three IDs with the highest counts, multiply them.
- Input: one integer ID per line.
- Output: one number.
- Example: 186276 (IDs 76, 57, 43).

## Part 2
- Task: same input and same steps as part 1, but pick the three IDs with the LOWEST counts.
- What changes: only which end of the ranking you take.
- What stays the same: parsing, counting, multiplying, the output format.
- Output: one number.
- Example: 193050 (IDs 45, 78, 55).

## Example counts (example.txt)
| ID | Count |
|----|-------|
| 55 | 1 |
| 45 | 2 |
| 78 | 3 |
| 76 | 4 |
| 43 | 5 |
| 57 | 6 |

- Part 1 takes the three largest counts: 57, 43, 76 (puzzle lists them as 76, 57, 43).
- Part 2 takes the three smallest counts: 55, 45, 78.

## Mild hints
- You are ranking IDs by how often they appear, not by their value.
- Check whether your input has ties at the cutoff. Part 2's bottom of the ranking is where ties are most likely.
- Python ints do not overflow, so a large product is fine.
- Ignore blank trailing lines when parsing.
- Detail order: p1's expected detail is IDs in descending value (76, 57, 43). p2's "IDs 45, 78, 55" is neither sorted by value nor by count, so the example check may mismatch on order alone; compare the answer first.

## Reference write-up
- https://advent-of-code.xavd.id/writeups/2026/day/1/ (contains solution spoilers)
