import sys

EXPECTED_EXAMPLE = 193050  # answer the puzzle gives for example.txt
EXPECTED_DETAIL = "IDs 45, 78, 55"  # optional extra the puzzle shows, e.g. "IDs 76, 57, 43"

file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(file_name) as f:
    lines = f.read().splitlines()


def solve(lines):
    # reused from p1: parse and count occurrences
    numbers = [int(line) for line in lines]
    hashmap = {}
    for number in numbers:
        hashmap[number] = hashmap.get(number, 0) + 1
    # TODO: your logic here (what differs from p1)
    # return answer, or (answer, detail) to also show the intermediate result
    hashmap = sorted(hashmap.items(), key=lambda x: x[1], reverse=False) #other ordering
    print(f"debug hashmap: {hashmap}")
    top_ids = sorted((item[0] for item in hashmap[:3]), reverse=True)
    return top_ids[0] * top_ids[1] * top_ids[2], f"IDs {top_ids[0]}, {top_ids[1]}, {top_ids[2]}"
    return None


result = solve(lines)
answer, detail = result if isinstance(result, tuple) else (result, None)
print(f"answer: {answer}" + (f" ({detail})" if detail else ""))
if file_name.endswith("example.txt") and EXPECTED_EXAMPLE is not None:
    exp = f"{EXPECTED_EXAMPLE}" + (f" ({EXPECTED_DETAIL})" if EXPECTED_DETAIL else "")
    print(f"expected: {exp}")
    print("example OK" if answer == EXPECTED_EXAMPLE and (EXPECTED_DETAIL is None or detail == EXPECTED_DETAIL) else "example MISMATCH")
