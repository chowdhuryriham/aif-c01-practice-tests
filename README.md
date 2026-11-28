# AWS Certified AI Practitioner (AIF-C01) Practice Tests — Free Companion Tools

Free tools for readers of *AWS Certified AI Practitioner (AIF-C01) Practice Tests: 260 Original Exam-Style Questions with Explanations, Domain Review and a 14-Day Study Plan* (2027 Edition) by **Riham Chowdhury & Fahim Azmol**.

**Website (model tests + score grader):** https://chowdhuryriham.github.io/aif-c01-practice-tests/
**Get the book:** [search on Amazon](https://www.amazon.com/s?k=AWS+Certified+AI+Practitioner+AIF-C01+Practice+Tests+Riham+Chowdhury)
**Free 3-page sample (PDF):** [samples/AIF-C01-Practice-Tests_free-3-page-sample.pdf](samples/AIF-C01-Practice-Tests_free-3-page-sample.pdf), free to print for personal, family and classroom use.

---

## What's here

| | What it does |
|---|---|
| **2 free model tests** | Two 10-question tests (questions from Practice Exams 1 and 2 in the book) covering all five domains, with an explanation after every answer and a results page with your score by domain. Take them [in your browser](https://chowdhuryriham.github.io/aif-c01-practice-tests/) or run [`tools/quiz.py`](tools/quiz.py). |
| **Score grader** | For the four full 65-question exams printed in the book (not the model tests). Took one? Type your 65 answers and get your score for each of the 5 domains, plus the list of questions to review. Use it [in your browser](https://chowdhuryriham.github.io/aif-c01-practice-tests/#grader) or run [`tools/grade.py`](tools/grade.py). It does the same work as the Score Tracker at the back of the book. |
| **Exam updates** | [UPDATES.md](UPDATES.md) lists any change AWS makes to the AIF-C01 exam guide after the book was printed. Check it before exam day. |

The answer keys in [`data/answer-keys.json`](data/answer-keys.json) only make sense with the questions in the book.

## Run the tools on your computer

Install [uv](https://docs.astral.sh/uv/), download this repository (green **Code** button → **Download ZIP**), then in the `tools` folder:

```
uv run quiz.py 1        # or 2
uv run grade.py 1 "D B C C A ..."
```

Both tools use only the Python standard library.

## Official resources

- AIF-C01 exam guide: https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html
- Exam page (format, cost, booking): https://aws.amazon.com/certification/certified-ai-practitioner/
- Amazon Bedrock User Guide: https://docs.aws.amazon.com/bedrock/
- Amazon Bedrock AgentCore Developer Guide: https://docs.aws.amazon.com/bedrock-agentcore/

## Support this project

Everything here is free and always will be. If it saved you time or helped you pass, you can leave a small **voluntary** gift to say thanks. It is never required.

<img src="support-qr.png" alt="QR code: scan with your bank's app to send a gift to Riham Chowdhury" width="180">

Scan the code with your bank's app. You can also help for free: **star this repository**, share it with a friend, or leave an honest review of the book on Amazon.

## Found a mistake?

[Open an issue](https://github.com/chowdhuryriham/aif-c01-practice-tests/issues) with the exam and question number. We check every report.

---

**Not affiliated with AWS.** This is an independent study aid. It is not written, endorsed, sponsored or approved by Amazon Web Services, Inc. or its affiliates. All practice questions are original; they are not real exam questions. AWS and the AWS service names are trademarks of Amazon.com, Inc. or its affiliates.

Code: MIT License (see [LICENSE](LICENSE)). Questions, explanations and answer keys are © 2026 Riham Chowdhury & Fahim Azmol, all rights reserved, and shared here as a free sample for readers.
