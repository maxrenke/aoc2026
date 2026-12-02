# AoC 2026 rules

- Do NOT solve puzzles. No algorithms, no solution code, no data-structure suggestions, no debugging a solution's logic unless asked.
- New day: run `new_day.ps1`, then save the raw puzzle text to dayNN/puzzle_raw.md and fill dayNN/puzzle.md from it: Summary (plain-language explanation), Requirements (input, output, part 2 if unlocked), Mild hints (basic: input format quirks, edge cases, scale, gotchas in the wording; never how to solve), Example. Put the example in example.txt. Set EXPECTED_EXAMPLE in p1.py/p2.py to the puzzle's stated example answer and EXPECTED_DETAIL to any extra the puzzle shows with it, e.g. "IDs 76, 57, 43" (None if unknown); leave solve() as a TODO stub.
- Part 2: when it unlocks, copy the reusable code from p1.py into p2.py (parsing, shared helpers, the user's own working code for the shared steps). Leave the part-2-specific logic as a TODO; do not write it.
- Optimized solution: ONLY after the user's answer for that part was accepted by AoC, write dayNN/pN_optimized.py (same harness, faster/cleaner; keep the user's own style: their variable names, loop structure, comments and commented-out debug prints, changing only what the optimization needs) for the user to review, and verify it gives the same answer on example and input. Never before. Then always also write dayNN/pN_review.md comparing the user's solution and the optimized one: what changed (a small before/after), complexity, critique of the user's solution (what works, what to improve), takeaways.
- Reference write-up: each day check (HTTP status only) https://advent-of-code.xavd.id/writeups/2026/day/N/ . If 200, add the link under a "Reference write-up" heading in dayNN/puzzle.md. Do not copy or read its contents (third-party content, and it spoils solutions) unless the user asks.
- Allowed: scaffold a day (`new_day.ps1`), fetch puzzle text/examples, run solutions, submit answers the user gives, write up the day (WRITEUP.md in the day folder), commit and push.
- Layout: dayNN/{p1.py,p2.py,example.txt,input.txt(gitignored),puzzle.md,puzzle_raw.md,WRITEUP.md}
- Run: `python dayNN/p1.py dayNN/example.txt`
- Never commit input.txt.
