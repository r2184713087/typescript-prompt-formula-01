#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to /output/entry.txt.

One-Shot TypeScript Prompt Formula ($2, 10 places, ends 2026-12-09 08:05 CST):
the reusable prompt formula a developer pastes to an AI coding agent to ship
a clean, zero-bug TypeScript app in a single pass. Gate: 1-1000 characters,
UTF-8. Judge: a senior staff engineer comparing formulas head to head, asking
which one they would hand their own team before a sprint. Strong formulas set
the role, spell out concrete engineering constraints, say how the agent
verifies its own work and what proof it must show before calling the app
shipped, and stay adaptable across projects.
"""

import os

FORMULA = (
    "ONE-SHOT TYPESCRIPT PROMPT - paste, then ship. ROLE: 'You are a senior "
    "TypeScript engineer. Build <APP> in one pass; no placeholders, no TODOs.' "
    "CONTRACT: strict mode on; no `any`, no `as` casts, no ts-ignore; every "
    "function typed; errors handled with Result types, never swallowed; no "
    "console.log in shipped code; one file per module, under 300 lines each. "
    "PROOF: `npm run build` clean, `npm run lint` zero warnings, `npm test` "
    "green, with a test for every public function and one unhappy-path test "
    "per error branch. VERIFY: run the app end to end once yourself; paste "
    "the failing output back and fix it - never declare done while a check is "
    "red. SHIP: list the commands you ran and their exit codes. ADAPT: "
    "replace <APP>, <DATA>, <STYLE> per project; keep the gates identical."
)

def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    assert FORMULA.strip() == FORMULA
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")

if __name__ == "__main__":
    main()
