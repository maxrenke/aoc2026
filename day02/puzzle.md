https://adventofcode.com/2026/day/2

## Summary
Day 2: Fulminating Farmland. A robot follows waypoints that repeat in a fixed cycle of six colors: r, o, y, g, b, v. It starts on a red waypoint. Each character of your input is an instruction naming the next color to visit, and the robot always goes to the very next waypoint of that color. Part 1 adds up the distance travelled across the whole program. Part 2 lets the Elves rearrange the letters of the program first, always giving the robot the instruction that moves it furthest, and asks for the total distance of that rearranged program.

## Part 1
- Task: total distance the robot travels for the full program.
- Input: one line of color letters (r, o, y, g, b, v), about 1073 characters.
- Output: one number.
- Start: on the red waypoint, position 0 of the cycle.
- Example: `obbvb` gives 16 (steps of 1, 3, 6, 1, 5).
- Extra examples in `examples_extra.txt` (one program per line): `roygbv` = 11, `vbgyor` = 30, `vvvvvv` = 35.

## Part 2
- Task: same robot and same distance rule, but you may rearrange the letters of the program first. Build the rearranged program step by step: at each move, pick (from the instructions still unused) the one that gives the longest distance from the robot's current position. Report the total distance of the rearranged program.
- Input: same single line; only its letter counts matter now.
- Output: one number.
- Example (`example_p2.txt`): `rybryb` becomes `rrbbyy` and gives 32.
- Extra examples in `examples_extra_p2.txt` (one per line): `vrvbvg` = 33, `groovyyoyo` = 55, `roygbvroygbvroygbv` = 103.

## Mild hints
- Each instruction's distance depends on where the robot is now and the target color.
- Asking for the color you are already on is a full lap of 6, not 0 (`vvvvvv` shows this).
- The robot's position after an instruction is the waypoint it just reached.
- Trailing newline in the input; strip it before processing.
- Part 2: when several instructions would give the same distance, they must be the same color, so the choice is never ambiguous.
- Part 2: the robot starts on red and is not forced to use the letters in the original order, only the original letter counts.

## Reference write-up
- Not available yet (the day 2 page returned 404 when checked).
