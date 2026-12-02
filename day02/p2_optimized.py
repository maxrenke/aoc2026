import sys

EXPECTED_EXAMPLE = 32  # answer the puzzle gives for example_p2.txt
EXPECTED_DETAIL = "rrbbyy"  # optional extra the puzzle shows, e.g. "IDs 76, 57, 43"

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().splitlines()

cycle = "roygbv"
map = {c: i for i, c in enumerate(cycle)}
#print(f"cycle: {cycle}, map: {map}")

start_pos = 0
EXTRA_EXPECTED = [33, 55, 103]  # per line of examples_extra_p2.txt

def solve(lines):
    total_traveled = 0
    rearranged = ""
    # reused from p1: distance counting
    #print("lines:", lines)
    for line in lines:
        # build the rearranged program from line (what differs from p1)
        # how many of each color are left
        copy = {color: line.count(color) for color in cycle}
        rebuilt = ""
        pos = start_pos
        for c in line:
            max_dist = 0
            best_color = c
            for color in cycle:
                if copy[color] == 0:
                    continue
                # same color is a full lap, not 0
                dist = (map[color] - pos) % len(cycle) or len(cycle)
                if dist > max_dist:
                    max_dist = dist
                    best_color = color
        #print(f"line: {line}, rearranged: {rearranged}")  
            rebuilt = rebuilt + best_color
            copy[best_color] -= 1
            pos = map[best_color]

        rearranged = rebuilt
        current_pos = start_pos
        traveled = 0
        for c in range(len(rearranged)):
            # go from current to c
            target = map[rearranged[c]]
            # distance is the gap around the cycle; same color is a full lap
            distance = (target - current_pos) % len(cycle)
            if distance == 0:
                distance = len(cycle)
            traveled += distance
            current_pos = target
        #print(f"line: {line}, traveled: {traveled}")
        total_traveled += traveled
    # the rearranged program is only a useful detail for single-line files
    if len(lines) == 1:
        return total_traveled, rearranged
    return total_traveled


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example_p2.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
if file_name.endswith("examples_extra_p2.txt"):
    for line, expected in zip(lines, EXTRA_EXPECTED):
        got = solve([line])[0]
        print(f"{line}: {got} (expected {expected}) {'OK' if got == expected else 'MISMATCH'}")
