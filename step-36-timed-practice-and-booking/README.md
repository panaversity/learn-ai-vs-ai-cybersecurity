# Step 36: Timed Practice and Booking

You sit the mocks under exam conditions: two timed mocks of each PCCD-F paper, written for this bootcamp and never copied from real exams. Paper N's mocks are 100 questions in 120 minutes; Paper S's are 60 questions in 60 minutes. When both mocks of a paper reach 80% or better with no domain below 60%, you've met the readiness gate: you sit that PCCD-F paper, and after passing it, you book the exam it mirrors.

> 🏦 **Valmora's ask:** Farah has the exam budget approved. She'll release it for each exam the day you show her the two mock scores that pass the gate.

> 🎓 **In a class?** The exam steps 34 to 36 are done at home after the last class. Studying on your own? Do them after the capstone ([semester edition](../docs/semester-edition.md)).

> ⏱️ **Exam preparation, at home after the last class.** Steps 34 to 36 deploy nothing and add nothing to Sentinel. They are graded pass or fail on the evidence in each step's `work/` folder. PCCD-F is your first exam; its two papers mirror Cisco's CCNA 200-301 v2.0 and CompTIA's SecAI+ (CY0-001), and passing a paper is your signal to book the exam it mirrors ([PCCD-F exam guide](../docs/pccd-f-exam-guide.md)). This bootcamp prepares you for these exams; it isn't endorsed by Cisco or CompTIA.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA certification](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html): booking CCNA
- [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/): booking SecAI+

## Why this step matters

Timed practice under exam conditions is the last skill: pacing, flagging and moving on, and not panicking at a hard question. Two mocks per paper make the gate reliable rather than lucky. And a gate set above the pass mark means that when you sit the real thing, a bad day still passes.

## What you will learn

- How to sit a timed paper: pacing, flagging, returning
- How to read a mock's results by domain
- How to decide whether you're ready, from evidence
- How to book PCCD-F, then CCNA and SecAI+

## What you will build

Four timed sittings, each scored by your scorer and recorded: Paper N Mock A and Mock B (100 questions, 120 minutes each, in `mock-n-a/` and `mock-n-b/`) and Paper S Mock A and Mock B (60 questions, 60 minutes each, in `mock-s-a/` and `mock-s-b/`); `work/readiness.md` with the gate result per paper; and `work/booking.md` with your PCCD-F booking and, after passing, your CCNA and SecAI+ dates.

## Key concepts

- **Timed sitting:** a mock taken in one go, in the exam's time, with no notes, no AI and no breaks to look things up
- **Flag and return:** marking a hard question, moving on, and coming back at the end
- **Readiness gate:** both mocks of a paper at 80% or better, no domain below 60%

## Prerequisites

- [Step 35](../step-35-revise-weak-domains/README.md) finished and tagged `step-35-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Both mocks of each paper are sat under exam conditions and scored; the gate is met (or the revision plan for any paper that missed it is written); and your bookings are recorded.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The practice-questions skill | runs each mock only as a timed sitting: no question shown before it starts, no help before it ends |
| Your scorer | scores each sitting by domain |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Mocks are sat only as timed sittings, with AI closed: no question is opened before the sitting starts.
- No real exam question is used or shared, before or after your exams.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 36 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-36-timed-practice-and-booking/README.md first. Start step-36-timed-practice-and-booking/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: If you meet the gate on one paper but not the other, what do you do?** Sit the ready paper now, or wait and sit both together? The sharp question: what does each choice do to your momentum and to your chance on the weaker paper? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 36 in the Decisions table of step-36-timed-practice-and-booking/NOTES.md. The question is: If you meet the gate on one paper but not the other, what do you do? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Sit Paper N Mock A under exam conditions.

```text
Use the practice-questions skill to run Paper N Mock A as a timed sitting: 100 questions, 120 minutes, from step-36-timed-practice-and-booking/mock-n-a/questions.md. Show no question before I say begin, give no help or verdict until I say finish or time runs out, then score my answers with my scorer by domain and write work/mock-n-a.md.
```

**4.** Sit Paper S Mock A.

```text
Run Paper S Mock A the same way: 60 questions, 60 minutes, from mock-s-a/. Score it by domain and write work/mock-s-a.md.
```

**5.** Revise from the A mocks, then sit both B mocks.

```text
From my two A mock results, list my three weakest domains and give me a short drill for each, like step 35's. Then, on a later day, run Paper N Mock B and Paper S Mock B the same way, and score them.
```

**6.** Check the readiness gate and book.

```text
Write work/readiness.md: for each paper, both mock scores, each domain's score, and whether the gate (both mocks at 80% or better, no domain below 60%) is met. Then help me write work/booking.md with my PCCD-F booking following my design call, and the CCNA and SecAI+ dates I'll book after passing each paper.
```

**7. AI-closed check.** The four timed mocks are the AI-closed check. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**8. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-36-timed-practice-and-booking. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**9. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-36-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Four scored sittings in `work/`
- `work/readiness.md` with the gate per paper
- `work/booking.md`

## Testing targets

- Each mock was sat as one timed sitting and scored by domain.
- The gate is checked per paper from both mocks.

## Practice questions

> 📝 Ten scenario questions in the PCCD-F style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** You meet a hard question 10 minutes into a 120-minute paper. What is the best move?

- A. Flag it, answer your best guess, move on and return at the end.
- B. Spend as long as it takes on it, since leaving it unanswered loses the mark.
- C. Leave it blank and never return.
- D. Restart the paper.

*Choose one.*

**2.** Your Paper N mocks score 84% and 78%. Have you met the gate?

- A. Yes, because the average is over 80%.
- B. No: both mocks must be 80% or better.
- C. Yes, because one is over 80%.
- D. Yes, because both pass 75%.

*Choose one.*

**3.** A mock scores 88% overall but 55% in IP routing. Is the gate met?

- A. Yes: the overall score is well above 80%.
- B. Yes, if the other mock is better.
- C. No: no domain may be below 60%.
- D. Yes, routing is only 20%.

*Choose one.*

**4.** Why does the gate sit at 80% when the pass mark is 75%?

- A. Because mocks are easier.
- B. So a bad day on the real paper still passes.
- C. To make the bootcamp longer, so learners spend more time revising before booking.
- D. Because CompTIA requires it.

*Choose one.*

**5.** Why are there two mocks per paper, not one?

- A. One mock is too short.
- B. To use more of the question bank, so every question is seen at least once.
- C. The vendors require two.
- D. One good result could be luck; two make the gate reliable.

*Choose one.*

**6.** What should you do if you meet the gate on Paper S but not Paper N?

- A. Sit both now anyway.
- B. Give up on Paper N.
- C. Retake Paper S's mocks until Paper N also passes, then book both papers together.
- D. Decide by your design call: sit Paper S now or wait, and plan revision for Paper N.

*Choose one.*

**7.** Why can't the practice-questions skill show a mock question before the sitting begins?

- A. Seeing questions early would make the score meaningless.
- B. The file is encrypted.
- C. It is too slow.
- D. Graders forbid reading files in the mock folders, and the skill reports anyone who does.

*Choose one.*

**8.** How long is each Paper S mock?

- A. 100 questions in 120 minutes.
- B. 60 questions in 60 minutes.
- C. 70 questions in 120 minutes.
- D. 40 questions in 30 minutes.

*Choose one.*

**9.** After passing PCCD-F Paper N, what is the next step in the exam path?

- A. Retake Paper N for a higher score.
- B. Book SecAI+ first.
- C. Book CCNA, the exam it mirrors.
- D. Start the bootcamp again.

*Choose one.*

**10.** A mock result shows one domain at 95% and another at 61%. Where should the last week go?

- A. Mostly to the 95% domain, to keep it strong.
- B. Split evenly.
- C. Mostly to the 61% domain.
- D. Nowhere; both pass.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Pacing protects the easy marks later. B is wrong: it costs easier questions later. C is wrong: a blank scores nothing; guess and flag. D is wrong: not possible. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

2. **B.** Both mocks, each at 80%. A is wrong: the rule isn't an average. C is wrong: both are needed. D is wrong: 75% is the paper's pass mark, not the gate. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

3. **C.** A weak domain can fail the real paper. A is wrong: domains count too. B is wrong: each mock must meet it. D is wrong: 20% is a lot of questions. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **B.** A margin above the pass mark. A is wrong: they aren't meant to be easier. C is wrong: not the reason. D is wrong: not CompTIA's rule. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

5. **D.** Repeatability. A is wrong: length isn't it. B is wrong: not the reason. C is wrong: they don't. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

6. **D.** Each paper's gate is separate. A is wrong: Paper N isn't ready. B is wrong: revise and retry. C is wrong: unrelated. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

7. **A.** A mock must measure, not rehearse. B is wrong: it isn't. C is wrong: not the reason. D is wrong: not the reason. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

8. **B.** Paper S mirrors SecAI+'s limits. A is wrong: that's Paper N. C is wrong: not PCCD-F. D is wrong: not PCCD-F. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

9. **C.** Passing a paper signals its exam. A is wrong: no need. B is wrong: Paper S signals SecAI+. D is wrong: no. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

10. **C.** Revision goes where the risk is. A is wrong: it's already strong. B is wrong: even ignores the risk. D is wrong: 61% is one bad day from failing. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

</details>

## Submission checklist

- [ ] **Paper N:** Mock A and Mock B sat in 120 minutes each, scored.
- [ ] **Paper S:** Mock A and Mock B sat in 60 minutes each, scored.
- [ ] **Gate:** checked per paper, or a revision plan for any paper not yet ready.
- [ ] **Booking:** PCCD-F booked; CCNA and SecAI+ planned for after each paper passes.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-36-done` and pushed to your fork.

## References

- [PCCD-F exam guide](../docs/pccd-f-exam-guide.md)
- [Cisco CCNA](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html)
- [CompTIA SecAI+](https://www.comptia.org/en-us/certifications/secai/)

---

[← Step 35](../step-35-revise-weak-domains/README.md) · [Roadmap](../README.md#roadmap)
