# AWS Certified AI Practitioner (AIF-C01) Practice Tests — Free Companion Tools

Free tools for readers of *AWS Certified AI Practitioner (AIF-C01) Practice Tests: 260 Original Exam-Style Questions with Explanations, Domain Review and a 14-Day Study Plan* (2027 Edition) by **Riham Chowdhury & Fahim Azmol**.

**Website (quiz + auto-grader):** https://chowdhuryriham.github.io/aif-c01-practice-tests/
**Get the book:** [search on Amazon](https://www.amazon.com/s?k=AWS+Certified+AI+Practitioner+AIF-C01+Practice+Tests+Riham+Chowdhury)

---

## What's here

| | What it does |
|---|---|
| **Free 10-question quiz** | A free sample of 10 questions from Practice Exam 1, one from every domain, with explanations. Try it [in your browser](https://chowdhuryriham.github.io/aif-c01-practice-tests/#quiz) or run [`tools/quiz.py`](tools/quiz.py). |
| **Auto-grader** | Took a practice exam from the book? Type your 65 answers and get your score for each of the 5 domains, plus the list of questions to review. Use it [in your browser](https://chowdhuryriham.github.io/aif-c01-practice-tests/#grader) or run [`tools/grade.py`](tools/grade.py). It does the same work as the Score Tracker at the back of the book. |
| **Exam updates** | [UPDATES.md](UPDATES.md) lists any change AWS makes to the AIF-C01 exam guide after the book was printed. Check it before exam day. |

The answer keys in [`data/answer-keys.json`](data/answer-keys.json) only make sense with the questions in the book.

## Run the tools on your computer

Install [uv](https://docs.astral.sh/uv/), download this repository (green **Code** button → **Download ZIP**), then in the `tools` folder:

```
uv run quiz.py
uv run grade.py 1 "D B C C A ..."
```

Both tools use only the Python standard library.

## Official resources

- AIF-C01 exam guide: https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html
- Exam page (format, cost, booking): https://aws.amazon.com/certification/certified-ai-practitioner/
- Amazon Bedrock User Guide: https://docs.aws.amazon.com/bedrock/
- Amazon Bedrock AgentCore Developer Guide: https://docs.aws.amazon.com/bedrock-agentcore/

## Found a mistake?

[Open an issue](https://github.com/chowdhuryriham/aif-c01-practice-tests/issues) with the exam and question number. We check every report.

---

**Not affiliated with AWS.** This is an independent study aid. It is not written, endorsed, sponsored or approved by Amazon Web Services, Inc. or its affiliates. All practice questions are original; they are not real exam questions. AWS and the AWS service names are trademarks of Amazon.com, Inc. or its affiliates.

Code: MIT License (see [LICENSE](LICENSE)). Questions, explanations and answer keys are © 2026 Riham Chowdhury & Fahim Azmol, all rights reserved, and shared here as a free sample for readers.
