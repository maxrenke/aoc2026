https://adventofcode.com/2026/day/3

## Summary
Day 3: Foggy Forest. The input is a grid map of trees (`#`) and ground (`.`). Count the squares that have a tree on all four corners. Part 1 counts only grid-aligned squares; part 2 counts squares at any rotation.

## Requirements
- Input: grid of `#` and `.`, one row per line.
- Output: one number, the count of squares.
- Part 1: sides are aligned with the grid.
- Only the four corners matter. Edges and interior can be anything.
- Squares of every size count, and they can overlap or share corners.

## Part 2
- Same input and output.
- What changes: squares may be rotated by any angle.
- What stays the same: parsing, only the four corners matter, each square counted once.
- Examples: `example_p2.txt` (7x7 all trees) = **196**; `examples_extra_p2.txt` = 1, 1, 1, 1, 6, 6, 5.

## Part 2 mild hints
- Rotation is not limited to 45 degrees.
- Grid-aligned squares still count.
- Corners sit exactly on grid cells.
- A rhombus with equal sides is not necessarily a square.
- A square has no "first" corner: watch for counting it more than once.

## Mild hints
- A 2x2 block of trees counts: the smallest square has adjacent corners.
- Width equals height. Rectangles do not count.
- Check the grid dimensions of your input; do not assume they match the example.
- Your input is much sparser and far larger than the examples. Think about scale.
- Each square must be counted exactly once.

## Example
`example.txt` is the 5x5 all-trees map: **30**.

`examples_extra.txt` holds the other nine maps (blank-line separated), expected 1, 1, 1, 1, 2, 2, 2, 2, 5.

## Reference write-up
Not available yet (404).
