import sys
from collections import Counter
from heapq import nsmallest
from math import prod

EXPECTED_EXAMPLE = 193050  # answer the puzzle gives for example.txt
EXPECTED_DETAIL = "IDs 78, 55, 45"  # same IDs as the puzzle (45, 78, 55), printed in descending order

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().splitlines()


def solve(lines):
    counts = Counter(lines)
    # 3 smallest counts; ties go to first-seen, same as a stable sort
    bottom = nsmallest(3, counts, key=counts.get)
    ids = sorted(map(int, bottom), reverse=True)
    return prod(ids), "IDs " + ", ".join(map(str, ids))


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
