# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Score a practice exam from the book by domain.

    uv run grade.py 1 "D B C C A A B D D A ..."     (65 answers, in order)
    uv run grade.py 2                               (asks for the answers)

Write two-letter answers (Select TWO) together, e.g. AE. Leave a blank as "-".
"""
import json
import sys
from pathlib import Path

DOMAINS = {
    "1": "Fundamentals of AI and ML (20%)",
    "2": "Fundamentals of Generative AI (24%)",
    "3": "Applications of Foundation Models (28%)",
    "4": "Guidelines for Responsible AI (14%)",
    "5": "Security, Compliance and Governance (14%)",
}
KEYS = json.loads((Path(__file__).parent.parent / "data" / "answer-keys.json").read_text())


def parse(text: str) -> list[str]:
    text = text.upper().replace(",", " ")
    return ["".join(sorted(a)) if a != "-" else "" for a in text.split()]


def main() -> None:
    exam = sys.argv[1] if len(sys.argv) > 1 else input("Which practice exam (1-4)? ").strip()
    if exam not in KEYS:
        sys.exit("Choose exam 1, 2, 3 or 4.")
    raw = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else input("Your 65 answers, separated by spaces: ")
    mine = parse(raw)
    if len(mine) != 65:
        sys.exit(f"Found {len(mine)} answers; there must be 65 (use - for a blank).")
    key = KEYS[exam]["answers"]
    wrong = [q for q in range(1, 66) if mine[q - 1] != "".join(sorted(key[str(q)]))]
    print(f"\nPractice Exam {exam}\n")
    ready = True
    for d, qs in KEYS[exam]["domains"].items():
        right = sum(1 for q in qs if q not in wrong)
        pct = round(100 * right / len(qs))
        ready &= pct >= 80
        print(f"  {DOMAINS[d]:<45} {right:>2}/{len(qs):<2}  {pct:>3}%")
    total = 65 - len(wrong)
    print(f"\n  {'All domains':<45} {total:>2}/65  {round(100 * total / 65):>3}%")
    print("\n  Review these questions:", ", ".join(map(str, wrong)) or "none - perfect score!")
    print("\n  " + ("All five domains are at 80% or higher. Do it on two exams in a row and you are ready to book."
                   if ready else "Under 80% in a domain? Reread that domain's review chapter before the next exam."))


if __name__ == "__main__":
    main()
