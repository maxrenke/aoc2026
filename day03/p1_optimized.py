import sys

EXPECTED_EXAMPLE = 30  # answer the puzzle gives for example.txt
EXPECTED_DETAIL = None  # optional extra the puzzle shows, e.g. "IDs 76, 57, 43"

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().split(chr(10) * 2)[0].splitlines()  # first map only if blank-separated


EXTRA_EXPECTED = [1, 1, 1, 1, 2, 2, 2, 2, 5]  # per map in examples_extra.txt

def solve(lines):
    total_squares = 0
    rows = len(lines)
    cols = len(lines[0])
    print(f"rows: {rows}, cols: {cols}")
    #for line in lines:
        #print(" ".join(line))
    for r in range(rows):
        # TODO: find the trees in this row
        trees = []
        for c in range(cols):
            if lines[r][c] == '#':
                trees.append(c)
        #print(f"row: {r}, trees: {trees}")
        for i in range(len(trees)):
            for j in range(i + 1, len(trees)):
                left = trees[i]
                right = trees[j]
                #print(f"pair: {left}, {right}")
                # TODO: check if a square exists below this pair
                k = r + (right - left)  # the only row that makes it a square
                if k < rows and lines[k][left] == '#' and lines[k][right] == '#':
                    #print(f"found square at row {k} with left {left} and right {right}")
                    total_squares += 1
                # add to total_squares
    print(f"total_squares: {total_squares}")
    return total_squares


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
if file_name.endswith("examples_extra.txt"):
    with open(file_name) as f:
        blocks = f.read().strip().split(chr(10) * 2)
    for i, (block, expected) in enumerate(zip(blocks, EXTRA_EXPECTED), 1):
        got = solve(block.splitlines())
        print(f"map {i}: {got} (expected {expected}) {'OK' if got == expected else 'MISMATCH'}")
