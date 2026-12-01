import sys
from collections import Counter
from math import prod

EXPECTED_EXAMPLE = 186276  # answer the puzzle gives for example.txt
EXPECTED_DETAIL = "IDs 76, 57, 43"  # optional extra the puzzle shows, e.g. "IDs 76, 57, 43"

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().splitlines()


def solve(lines):
    top = [i for i, _ in Counter(lines).most_common(3)]
    ids = sorted(map(int, top), reverse=True)
    return prod(ids), "IDs " + ", ".join(map(str, ids))


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
