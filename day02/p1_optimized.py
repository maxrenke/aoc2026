import sys

EXPECTED_EXAMPLE = 16  # answer the puzzle gives for example.txt
EXPECTED_DETAIL = None  # optional extra the puzzle shows, e.g. "IDs 76, 57, 43"

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().splitlines()

cycle = "roygbv"
map = {c: i for i, c in enumerate(cycle)}
#print(f"cycle: {cycle}, map: {map}")

start_pos = 0

def solve(lines):
    total_traveled = 0
    #print("lines:", lines)
    for line in lines:
        current_pos = start_pos
        traveled = 0
        for c in range(len(line)):
            # go from current to c
            target = map[line[c]]
            # distance is the gap around the cycle; same color is a full lap
            distance = (target - current_pos) % len(cycle)
            if distance == 0:
                distance = len(cycle)
            traveled += distance
            current_pos = target
        #print(f"line: {line}, traveled: {traveled}")
        total_traveled += traveled
    return total_traveled


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
