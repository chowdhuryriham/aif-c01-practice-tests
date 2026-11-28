# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""The free 10-question AIF-C01 sample quiz in your terminal.

    uv run quiz.py
"""
import json
import textwrap
from pathlib import Path

QS = json.loads((Path(__file__).parent.parent / "data" / "sample-questions.json").read_text())


def main() -> None:
    score = 0
    for i, q in enumerate(QS, 1):
        print(f"\nQuestion {i} of {len(QS)}  (Domain {q['domain']})")
        print(textwrap.fill(q["q"], 78))
        for letter, text in q["options"].items():
            print(textwrap.fill(f"  {letter}. {text}", 78, subsequent_indent="     "))
        mine = ""
        while mine not in q["options"]:
            mine = input("Your answer: ").strip().upper()
        if mine == q["answer"]:
            score += 1
            print("Correct!")
        else:
            print(f"Not quite. The answer is {q['answer']}.")
        print(textwrap.fill("Why: " + q["why"], 78))
    print(f"\nYou scored {score}/{len(QS)}. The book has all 260 questions (these 10 come from Practice Exam 1) in four full exams.")


if __name__ == "__main__":
    main()
