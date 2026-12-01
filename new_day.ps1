param([Parameter(Mandatory)][int]$Day)
$d = "day{0:D2}" -f $Day
New-Item -ItemType Directory -Force $d | Out-Null
$py = @'
import sys

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().splitlines()

print(lines)
'@
foreach ($f in "p1.py","p2.py") { if (-not (Test-Path "$d/$f")) { Set-Content "$d/$f" $py } }
foreach ($f in "example.txt","input.txt") { if (-not (Test-Path "$d/$f")) { New-Item -ItemType File "$d/$f" | Out-Null } }
if (-not (Test-Path "$d/README.md")) {
@"
https://adventofcode.com/2026/day/$Day

## Summary
(plain-language explanation of the puzzle)

## Requirements
- Input:
- Output:
- Part 2: (locked until part 1 is solved)

## Scoping hints
- (basic hints on problem shape and edge cases; no algorithms or solutions)

## Example
- Expected answer:
"@ | Set-Content "$d/README.md"
}
