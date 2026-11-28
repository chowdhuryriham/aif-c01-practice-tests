# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""The two free 10-question AIF-C01 model tests in your terminal.

    uv run quiz.py        (asks which test)
    uv run quiz.py 2      (Model Test 2)
"""
import json
import sys
import textwrap
from pathlib import Path

TESTS = json.loads((Path(__file__).parent.parent / "data" / "model-tests.json").read_text())
DOMAINS = {1: "Fundamentals of AI and ML", 2: "Fundamentals of Generative AI", 3: "Applications of Foundation Models",
           4: "Guidelines for Responsible AI", 5: "Security, Compliance and Governance"}


def main() -> None:
    ids = [str(t["id"]) for t in TESTS]
    pick = sys.argv[1] if len(sys.argv) > 1 else ""
    while pick not in ids:
        pick = input(f"Which model test ({' or '.join(ids)})? ").strip()
    test = TESTS[ids.index(pick)]
    qs = test["questions"]
    right_by: dict[int, list[int]] = {}
    for i, q in enumerate(qs, 1):
        print(f"\n{test['title']} - Question {i} of {len(qs)}  (Domain {q['domain']}: {DOMAINS[q['domain']]})")
        print(textwrap.fill(q["q"], 78))
        for letter, text in q["options"].items():
            print(textwrap.fill(f"  {letter}. {text}", 78, subsequent_indent="     "))
        mine = ""
        while mine not in q["options"]:
            mine = input("Your answer: ").strip().upper()
        ok = mine == q["answer"]
        right_by.setdefault(q["domain"], []).append(ok)
        print("Correct!" if ok else f"Not quite. The answer is {q['answer']}.")
        print(textwrap.fill("Why: " + q["why"], 78))
    score = sum(sum(v) for v in right_by.values())
    print(f"\n{test['title']}: {score}/{len(qs)} ({round(100 * score / len(qs))}%)")
    for d in sorted(right_by):
        print(f"  {DOMAINS[d]:<38} {sum(right_by[d])}/{len(right_by[d])}")
    print("\nThe book has all 260 questions (these 20 come from it) in four full 65-question exams.")


if __name__ == "__main__":
    main()
