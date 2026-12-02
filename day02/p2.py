import sys

EXPECTED_EXAMPLE = 32  # answer the puzzle gives for example.txt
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
    # reused from p1: distance counting
    #print("lines:", lines)
    for line in lines:
        # TODO: rearrange line here (what differs from p1)
        current_pos = start_pos
        traveled = 0
        for c in range(len(line)):
            # go from current to c
            if current_pos == map[line[c]]:
                #print(f"c: {line[c]}, travefdsafdasled: {traveled}")
                traveled += len(cycle)
                continue
            while( current_pos != map[line[c]]):
                current_pos = (current_pos + 1) % len(cycle)
                traveled += 1
                #print(f"current_pos: {current_pos}, current_color: {cycle[current_pos]}")
        #print(f"line: {line}, traveled: {traveled}")
        total_traveled += traveled
    return total_traveled


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example_p2.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
