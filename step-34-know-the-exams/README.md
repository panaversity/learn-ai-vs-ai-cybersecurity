# Step 34: Know the Exams

You learn the three exams the way you learned Valmora's network: by mapping them. You read PCCD-F's guide and the official CCNA v2.0 exam topics and SecAI+ objectives, map every domain to the steps and files in your own fork, and find where your evidence is thin. You build a small TypeScript scorer that marks your practice answers by paper and domain, and you sit a first timed practice set to see where you stand.

> 🏦 **Valmora's ask:** Farah will sponsor your CCNA and SecAI+ exams, but only once you've passed Panaversity's PCCD-F first. She wants a plan, not a hope.

> 🎓 **In a class?** The exam steps 34 to 36 are done at home after the last class. Studying on your own? Do them after the capstone ([semester edition](../docs/semester-edition.md)).

> ⏱️ **Exam preparation, at home after the last class.** Steps 34 to 36 deploy nothing and add nothing to Sentinel. They are graded pass or fail on the evidence in each step's `work/` folder. PCCD-F is your first exam; its two papers mirror Cisco's CCNA 200-301 v2.0 and CompTIA's SecAI+ (CY0-001), and passing a paper is your signal to book the exam it mirrors ([PCCD-F exam guide](../docs/pccd-f-exam-guide.md)). This bootcamp prepares you for these exams; it isn't endorsed by Cisco or CompTIA.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): Cisco's official CCNA 200-301 v2.0 exam topics
- [Cisco CCNA certification](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html): CCNA's format and booking
- [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/): CompTIA SecAI+ (CY0-001): objectives, format and booking

## Why this step matters

Exams reward people who know what is being tested and where their gaps are. Mapping each domain to your own work turns a long syllabus into a short list of things to revise, and a scorer that splits your results by domain tells you which ones. The first timed sitting is a measurement, not a test: it sets the baseline the next two steps improve.

## What you will learn

- How PCCD-F, CCNA v2.0 and SecAI+ are built: domains, weights, timing
- How to map each exam domain to evidence in your own fork
- How to score practice by domain and find your weak spots
- How to plan revision from a measured baseline

## What you will build

`work/exam-map.md`: every PCCD-F domain (and the CCNA and SecAI+ domain it mirrors) mapped to the steps and files in your fork, with thin spots marked; `tools/scorer/`, a TypeScript scorer with tests that reads your answers and the step answer keys and reports a score per paper and domain; and `work/baseline.md`, your first timed practice set's results.

## Key concepts

- **Domain weight:** the share of an exam's questions from one domain, such as CCNA domain 1's 25%
- **Paper N and Paper S:** PCCD-F's two papers: N mirrors CCNA, S mirrors SecAI+
- **Baseline:** your first measured score, the point later revision is compared with
- **Readiness gate:** the score you must reach on both mocks of a paper before sitting it

## Prerequisites

- [Step 33](../step-33-capstone-secure-another-company/README.md) finished and tagged `step-33-done`.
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

You can say, for each of the nine PCCD-F domains, which steps cover it and how strong your evidence is; the scorer's tests pass; and your baseline shows your score per domain, so step 35 has a list.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Your scorer | TypeScript with Vitest, `npm test` |
| The practice-questions skill | asks the questions one at a time and records your answers |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- No question from a real CCNA or SecAI+ exam is used, shared or asked for. Brain dumps break both vendors' rules and the bootcamp's.
- The mocks in step 36 stay closed until their timed sitting.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 34 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-34-know-the-exams/README.md first. Start step-34-know-the-exams/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which paper will you sit first, and when?** Paper N, Paper S, or both in one booking? Pick dates. The sharp question: which paper does your baseline say you'd fail today, and what does that do to your dates? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 34 in the Decisions table of step-34-know-the-exams/NOTES.md. The question is: Which paper will you sit first, and when? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Read the three exams and map them to your fork.

```text
Read docs/pccd-f-exam-guide.md and the official CCNA 200-301 v2.0 exam topics and SecAI+ objectives from their owners' sites. Create step-34-know-the-exams/work/exam-map.md: for each PCCD-F domain, the CCNA or SecAI+ domain it mirrors, its weight, the steps that cover it, and the files in my fork that show it. Mark any domain where my evidence is thin. Don't open the step 36 mocks.
```

**4.** Build a scorer for your practice answers.

```text
Create tools/scorer/ in TypeScript with Vitest. It reads a file of my answers (step and question number, my letter) and the answer sections of the step READMEs, parses each answer's PCCD-F tag (Paper N or S and the domain), and reports my score per paper and per domain. Write tests with a small made-up answer file.
```

**5.** Sit a first timed practice set.

```text
Use the practice-questions skill to give me a timed set of 40 questions from the step practice questions: 25 from Paper N's domains and 15 from Paper S's, in their weights, without telling me which step each came from. Record my answers in work/baseline-answers.txt, then run my scorer on them and write work/baseline.md.
```

**6. AI-closed check.** Without AI, write the five CCNA v2.0 domains and the four SecAI+ domains with their weights from memory, then check them. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**7. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-34-know-the-exams. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**8. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-34-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `work/exam-map.md`
- `tools/scorer/` with passing tests
- `work/baseline.md` with scores per paper and domain

## Testing targets

- The scorer's tests pass.
- The baseline covers both papers in their weights.

## Practice questions

> 📝 Ten scenario questions in the PCCD-F style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Which PCCD-F paper mirrors Cisco's CCNA 200-301 v2.0?

- A. Paper S
- B. Both papers equally
- C. Paper N
- D. Neither; PCCD-F is its own syllabus

*Choose one.*

**2.** What is the largest domain of CompTIA SecAI+ (CY0-001)?

- A. Basic AI concepts, at 17%.
- B. Securing AI systems, at 40%.
- C. AI-assisted security, at 24%.
- D. AI governance, risk and compliance, at 19%.

*Choose one.*

**3.** Which two CCNA v2.0 domains carry 25% each?

- A. Network infrastructure and connectivity, and switching and network access.
- B. IP routing, and network services and security.
- C. AI and network operations, and IP routing.
- D. Switching, and AI and network operations.

*Choose one.*

**4.** What must you score on both step-36 mocks of a paper before sitting that paper?

- A. 80% or better on each.
- B. 75% on either one.
- C. 60% on both.
- D. 90% on the harder one.

*Choose one.*

**5.** Why score practice answers by domain, not just overall?

- A. An overall score hides a weak domain that could fail you on its own.
- B. Domain scores are faster to compute, so they're the only figures worth checking.
- C. Exams only report domain scores.
- D. Overall scores are always wrong.

*Choose one.*

**6.** A friend offers you a file of 'real CCNA questions'. What should you do?

- A. Use it only for the last week, after you've already learned the material properly.
- B. Use it if it is free.
- C. Refuse it: brain dumps break the exam rules and prove nothing.
- D. Share it with your class.

*Choose one.*

**7.** When should you book CCNA in this bootcamp's exam path?

- A. Before step 1, to set a deadline.
- B. After milestone 1, without PCCD-F.
- C. Only after passing SecAI+.
- D. After passing PCCD-F's Paper N.

*Choose one.*

**8.** How many questions does SecAI+ have, at most, and how long is it?

- A. 100 questions in 120 minutes.
- B. 70 questions in 120 minutes.
- C. 90 questions in 90 minutes.
- D. Up to 60 questions in 60 minutes.

*Choose one.*

**9.** What is a baseline score for?

- A. To decide your final grade for the bootcamp, which the mocks then adjust up or down.
- B. To book the exam.
- C. To replace the mocks.
- D. To measure later revision against your starting point.

*Choose one.*

**10.** CompTIA recommends 3 to 4 years in IT before SecAI+. What does the bootcamp say about that?

- A. The bootcamp replaces it completely.
- B. Its labs stand in for some of that experience, but not all.
- C. It doesn't matter at all, since the exam tests knowledge and not working experience.
- D. You can't sit SecAI+ without it.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** N for network: same five domains and weights as CCNA v2.0. A is wrong: S mirrors SecAI+. B is wrong: each paper mirrors one exam. D is wrong: it mirrors both exams, paper by paper. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

2. **B.** Domain 2 is the biggest, which is why milestone 5 has five steps. A is wrong: smallest domain. C is wrong: second largest. D is wrong: third. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

3. **A.** Domains 1 and 2 are 25% each; 3 and 4 are 20%; 5 is 10%. B is wrong: those are 20% each. C is wrong: 10% and 20%. D is wrong: 25% and 10%. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **A.** The readiness gate sits above the 75% pass mark on purpose. B is wrong: the pass mark, and on one mock only. C is wrong: too low. D is wrong: not the rule. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

5. **A.** PCCD-F also needs no domain below 60%. B is wrong: speed isn't it. C is wrong: they report both. D is wrong: they're just incomplete. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

6. **C.** Exam agreements forbid it, and it would void the certificate's value. A is wrong: still a breach. B is wrong: price doesn't matter. D is wrong: spreads the breach. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Cisco CCNA certification](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html).

7. **D.** PCCD-F first; each paper signals its exam. A is wrong: too early. B is wrong: the path is PCCD-F first. C is wrong: the two are independent. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

8. **D.** Paper S matches those limits. A is wrong: that's Paper N's design. B is wrong: that's another exam's format. C is wrong: not SecAI+. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

9. **D.** Revision is planned from it. A is wrong: it isn't graded. B is wrong: too early. C is wrong: mocks come later. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

10. **B.** Honest about what a bootcamp can and can't give. A is wrong: overclaims. C is wrong: it's guidance worth heeding. D is wrong: it's a recommendation, not a requirement. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

</details>

## Submission checklist

- [ ] **Map:** every PCCD-F domain mapped to steps and files, thin spots marked.
- [ ] **Scorer:** scores by paper and domain, tests pass.
- [ ] **Baseline:** a timed practice set, scored.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-34-done` and pushed to your fork.

## References

- [PCCD-F exam guide](../docs/pccd-f-exam-guide.md)
- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [CompTIA SecAI+](https://www.comptia.org/en-us/certifications/secai/)

---

[← Step 33](../step-33-capstone-secure-another-company/README.md) · [Roadmap](../README.md#roadmap) · [Step 35 →](../step-35-revise-weak-domains/README.md)
