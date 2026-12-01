https://adventofcode.com/2026/day/1

## Summary
Day 1: Dusty Shed. You get a list of container IDs, one per line. Find the three IDs that occur most often in the list, then multiply those three IDs together.

## Requirements
- Input: one integer ID per line, repeats expected.
- Output: a single number, the product of the three most frequent IDs.
- Part 2: locked until part 1 is solved.

## Scoping hints
- The answer depends on how often each ID appears, not on the ID values themselves, until the final multiply.
- The puzzle implies the top three counts are distinct enough to pick three IDs; check your input for ties at the cutoff.
- Product of three IDs may be large; Python ints are fine.
- Strip trailing blank lines when parsing.

## Example
- example.txt answer: 186276 (76, 57, 43)
