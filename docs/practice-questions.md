# The practice-questions skill

The **practice-questions** skill (in [`skills/practice-questions/`](../skills/practice-questions/)) comes with your fork, in `.claude/skills/`. Ask for it by step:

```text
Practice questions for step 11.
```

## How it works

1. It finds the step's ten practice questions, each tagged with its PCCD-F paper and domain.
2. It asks them one at a time, exactly as written, and waits for your letter.
3. It says whether you are right, why, why each other option is wrong, and which paper and domain it practises.
4. It never shows the next question, or any answer, before you have answered.
5. At the end you get your score by paper and domain, and two lines for the step's `NOTES.md` ([the layout](notes-template.md)): what you scored and what you missed.

The practice questions aren't graded. Answer each on your own first: the point is to find what you don't know yet. Step 35 uses your Missed lines to plan your revision.

**In the chat tab.** If you aren't at your clone, upload `skills/practice-questions-skill.zip` in **Settings → Capabilities**, turn on code execution, and start a new chat; it works the same way with the step's README attached.

## More questions, and a new mock

- **New questions.** Ask for more ("write 10 more questions for step 7") and your agent writes a set on that step's content only, with its key written first and checked by code before you see a question. They are Claude-written, and their keys aren't checked by an expert.
- **A new mock.** Ask for one ("write a new Paper S mock") and it writes a full paper in the right domain counts, saved in `step-36-timed-practice-and-booking/work/mock-s-c/` (or `mock-n-c/`), and runs it timed. A Claude-written mock never counts toward step 36's readiness gate.

## The AI basics bank

Step 35 has [40 extra questions](../step-35-revise-weak-domains/ai-basics/questions.md) on SecAI+ Domain 1, *Basic AI concepts related to cybersecurity*. Say "Use the practice-questions skill on step-35-revise-weak-domains/ai-basics". If AI itself is new to you, start them as early as step 23, when you begin securing AI systems. They aren't timed or graded.

## The four mocks, timed

It runs step 36's mocks as timed sittings: **Paper N** Mock A and B (100 questions, 120 minutes each) and **Paper S** Mock A and B (60 questions, 60 minutes each). Say "Sit Paper N Mock A now" when you are ready. It shows no question before the sitting starts, gives no verdict or help until it ends, and writes your answers to `step-36-timed-practice-and-booking/work/mock-n-a/my-answers.md` (and the same for each mock) for your scorer. You may sit them on paper instead.

---

[Back to the README](../README.md) · [PCCD-F exam guide](pccd-f-exam-guide.md)
