param([Parameter(Mandatory)][int]$Day)
$d = "day{0:D2}" -f $Day
New-Item -ItemType Directory -Force $d | Out-Null
$py = @'
import sys

EXPECTED_EXAMPLE = None  # answer the puzzle gives for example.txt
EXPECTED_DETAIL = None  # optional extra the puzzle shows, e.g. "IDs 76, 57, 43"

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().splitlines()


def solve(lines):
    # TODO: your logic here
    # return answer, or (answer, detail) to also show the intermediate result
    return None


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
'@
foreach ($f in "p1.py","p2.py") { if (-not (Test-Path "$d/$f")) { Set-Content "$d/$f" $py } }
foreach ($f in "example.txt","input.txt") { if (-not (Test-Path "$d/$f")) { New-Item -ItemType File "$d/$f" | Out-Null } }
if (-not (Test-Path "$d/puzzle.md")) {
@"
https://adventofcode.com/2026/day/$Day

## Summary

## Requirements
- Input:
- Output:
- Part 2:

## Mild hints

## Example
"@ | Set-Content "$d/puzzle.md"
}
if (-not (Test-Path "$d/puzzle_raw.md")) { New-Item -ItemType File "$d/puzzle_raw.md" | Out-Null }
