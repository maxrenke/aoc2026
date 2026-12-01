https://adventofcode.com/2026/day/1

## Summary
Day 1: Dusty Shed. The input is a list of container ID numbers, one per line. Find the three IDs that appear most often, then multiply those three IDs together. That product is the answer.

## Requirements
- Input: one integer ID per line, with many repeats.
- Output: one number, the product of the three most frequent IDs.
- Part 2: same input; multiply the three LEAST frequent IDs instead.

## Mild hints
- You are ranking IDs by how often they appear, not by their value.
- Check whether your input has ties at the third place.
- Python ints do not overflow, so a large product is fine.
- Ignore blank trailing lines when parsing.
- Part 2: the bottom of the ranking is where ties are most likely, so check your input.

## Example
- Part 1: example.txt gives 186276 (IDs 76, 57, 43).
- Part 2: example.txt gives 193050 (IDs 45, 78, 55).
