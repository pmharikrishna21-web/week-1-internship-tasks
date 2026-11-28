"""
Chain-of-thought demo: ask the same problems two ways and compare.
  - DIRECT: "give only the final answer"
  - CoT   : "think step by step, then give the final answer"
Run from inside this folder:   python cot_demo.py
"""
import os
import re
import sys
import time

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from llm_client import ask, has_api_key

# (problem, correct numeric answer)
PROBLEMS = [
    ("A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. "
     "How many cents does the ball cost?", 5),
    ("A patch of lily pads doubles in size every day. It takes 48 days to cover the whole lake. "
     "How many days does it take to cover half the lake?", 47),
    ("If 5 machines take 5 minutes to make 5 widgets, how many minutes would 100 machines "
     "take to make 100 widgets?", 5),
    ("Ravi has 3 boxes with 12 apples each. He gives away 9 apples, then buys 2 more boxes "
     "with 12 apples each. How many apples does he have now?", 51),
    ("A train travels at 60 km/h for 2.5 hours, then at 80 km/h for 1.5 hours. "
     "What is the total distance in km?", 270),
    ("A farmer has 17 sheep. All but 9 run away. How many sheep are left?", 9),
]

DIRECT_SUFFIX = (
    "\n\nGive ONLY the final answer, with no explanation. "
    "Use exactly this format: Final Answer: <number>"
)
COT_SUFFIX = (
    "\n\nThink step by step. Write out each step of your reasoning, "
    "then finish with exactly this format on the last line: Final Answer: <number>"
)


def extract_number(text: str):
    """Find the number after the last 'Final Answer:' in the reply."""
    matches = re.findall(r"Final Answer:\s*(.+)", text, flags=re.IGNORECASE)
    if not matches:
        return None
    num = re.search(r"-?\d[\d,]*\.?\d*", matches[-1])
    if not num:
        return None
    return float(num.group().replace(",", ""))


def is_correct(reply: str, expected) -> bool:
    got = extract_number(reply)
    return got is not None and abs(got - expected) < 1e-6


if not has_api_key():
    print("NOTE: no GEMINI_API_KEY found -> DRY RUN mode (no real answers).\n")

results = []
lines = ["# Task 4 Output: Direct vs Chain-of-Thought\n"]

for i, (problem, expected) in enumerate(PROBLEMS, start=1):
    direct = ask(problem + DIRECT_SUFFIX, temperature=0.0)
    cot = ask(problem + COT_SUFFIX, temperature=0.0)
    d_ok, c_ok = is_correct(direct, expected), is_correct(cot, expected)
    results.append((i, expected, d_ok, c_ok))

    print("=" * 70)
    print(f"Problem {i}: {problem}")
    print(f"Correct answer: {expected}")
    print("\n--- DIRECT ---\n" + direct)
    print("\n--- CHAIN OF THOUGHT ---\n" + cot)
    print(f"\nDirect correct: {d_ok} | CoT correct: {c_ok}\n")

    lines += [
        f"## Problem {i}\n", problem + "\n", f"**Correct answer:** {expected}\n",
        "### Direct prompt response\n", direct + "\n", f"Correct: {d_ok}\n",
        "### Chain-of-thought response\n", cot + "\n", f"Correct: {c_ok}\n",
    ]
    if has_api_key():
        time.sleep(3)

d_score = sum(r[2] for r in results)
c_score = sum(r[3] for r in results)
summary = [
    "## Summary\n",
    "| Problem | Correct answer | Direct | Chain-of-thought |",
    "|---|---|---|---|",
] + [f"| {i} | {e} | {'yes' if d else 'no'} | {'yes' if c else 'no'} |" for i, e, d, c in results] + [
    f"| **Score** | | **{d_score}/{len(PROBLEMS)}** | **{c_score}/{len(PROBLEMS)}** |",
]
print("\n".join(summary))

with open("cot_results.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines + [""] + summary))
print("\nSaved results to cot_results.md")
