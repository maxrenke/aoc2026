import sys

EXPECTED_EXAMPLE = 196  # answer the puzzle gives for example_p2.txt
EXPECTED_DETAIL = None  # optional extra the puzzle shows, e.g. "IDs 76, 57, 43"

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().split(chr(10) * 2)[0].splitlines()  # first map only if blank-separated


EXTRA_EXPECTED = [1, 1, 1, 1, 6, 6, 5]  # per map in examples_extra_p2.txt

def solve(lines):
    total_squares = 0
    rows = len(lines)
    cols = len(lines[0])
    print(f"rows: {rows}, cols: {cols}")
    #for line in lines:
        #print(" ".join(line))
    # reused from p1: collect trees, now across the whole grid as (row, col)
    trees = []
    for r in range(rows):
        for c in range(cols):
            if lines[r][c] == '#':
                trees.append((r, c))
    #print(f"trees: {trees}")
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            r1, c1 = trees[i]
            r2, c2 = trees[j]
            dr = r2 - r1
            dc = c2 - c1
            if dc <= 0:
                continue  # the other edge that finds this square; count it only once
            #print(f"edge: {trees[i]} -> {trees[j]}, dr: {dr}, dc: {dc}")
            # quarter turn of (dr, dc) is (dc, -dr): same step from both ends
            r3, c3 = r1 + dc, c1 - dr  # next to (r1, c1)
            r4, c4 = r2 + dc, c2 - dr  # next to (r2, c2)
            # check both corners are inside the grid and are trees
            if 0 <= r3 < rows and 0 <= c3 < cols and 0 <= r4 < rows and 0 <= c4 < cols:
                if lines[r3][c3] == '#' and lines[r4][c4] == '#':
                    #print(f"square: {trees[i]}, {trees[j]}, {(r3, c3)}, {(r4, c4)}")
                    total_squares += 1
    print(f"total_squares: {total_squares}")
    return total_squares


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example_p2.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
if file_name.endswith("examples_extra_p2.txt"):
    with open(file_name) as f:
        blocks = f.read().strip().split(chr(10) * 2)
    for i, (block, expected) in enumerate(zip(blocks, EXTRA_EXPECTED), 1):
        got = solve(block.splitlines())
        print(f"map {i}: {got} (expected {expected}) {'OK' if got == expected else 'MISMATCH'}")
