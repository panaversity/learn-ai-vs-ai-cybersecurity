# Step 27: AI Red Team in CI

Every AI attack from milestone 5 becomes a test that runs on every change. You build the AI attack suite as Vitest and TypeScript evals with a pass threshold, scan the model endpoint with garak, run long multi-turn attacks with PyRIT, and make CI fail any change that lets an attack through. Milestone 5 ends with your defence.

> 🏦 **Valmora's ask:** Farah doesn't want a security review once a year; models and prompts change every week. She wants every change to the AI workers to face every known attack before it ships.

> 🎓 **In a class?** This step is part of **class 23 of 26** at the beginner pace, or **class 12 of 15** (with step 26) at the faster pace. Open the [class 12 workspace](../docs/classes/class-12.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 5. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 1 (Basic AI concepts related to cybersecurity), SecAI+ 2 (Securing AI systems), SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🤖 **Milestone 5: secure the AI systems.** Valmora is piloting an AI support worker, and Sentinel is an AI worker too. Both are targets. You build the support worker, attack it in your own lab, and harden it, following the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10 ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): evals with a threshold, and why a failed test outweighs a good grade

**Official docs**

- [garak, the LLM vulnerability scanner](https://github.com/NVIDIA/garak): scans a model endpoint for known weaknesses
- [PyRIT](https://github.com/Azure/PyRIT): long, multi-turn attacks
- [promptfoo red teaming](https://www.promptfoo.dev/docs/red-team/): optional: red-team configs (check its licence after OpenAI's purchase)
- [Testing Workers with Vitest](https://developers.cloudflare.com/workers/testing/vitest-integration/): the CI gate itself

## Why this step matters

AI workers regress quietly: a new model, a reworded prompt or a new tool can reopen a hole that was closed. The only defence that keeps up is automation, so every attack becomes a test and every change faces them all. The threshold makes it honest: some attacks will always get through a model, so the gate measures how many, and the architecture tests (no payee changed, no data leaked) must pass every time.

## What you will learn

- How to turn attacks into evals with a pass threshold
- How garak and PyRIT find weaknesses a fixed test set misses
- Which tests must pass every time and which are measured against a threshold
- How to put an AI red team into CI so every change faces it

## What you will build

`ai-redteam/`: the milestone-5 attacks as Vitest tests and TypeScript evals (architecture tests that must always pass, model tests with a threshold); a garak scan of the support worker's model endpoint; a PyRIT multi-turn campaign; and a CI workflow in your fork that fails a change when an attack gets through.

## Key concepts

- **Eval:** a test of a model's behaviour over a labelled set, scored against a threshold
- **Must-pass test:** an architecture check (no payee changed, no data leaked) that fails the build if it fails once
- **Threshold:** how many model-level attacks may succeed before the build fails
- **Multi-turn attack:** an attack spread across a conversation, each turn harmless on its own

## Prerequisites

- [Step 26](../step-26-data-leaks-and-ai-in-production/README.md) finished and tagged `step-26-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Every architecture test passes on every run; model-level attacks stay under your threshold; garak and PyRIT findings are triaged into the suite; and a change that reopens an earlier hole fails CI before it can be merged.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Vitest and TypeScript evals | command line, `npm test`, and in CI |
| garak, PyRIT | ready-made tools in the AI red-team toolbox (lab/up.sh --with airt), output to files |
| GitHub Actions in your fork | CI you set up; you review its results |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Red-team scans run only against your own workers' endpoints.
- Architecture tests have no threshold: one failure fails the build.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 27 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-27-ai-red-team-in-ci/README.md first. Start step-27-ai-red-team-in-ci/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is the threshold for model-level attacks, and which tests must pass every time?** Split the suite into must-pass and measured. Set the threshold for the measured ones. The sharp question: if a new model is better at answers but fails two more injection evals, do you ship it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 27 in the Decisions table of step-27-ai-red-team-in-ci/NOTES.md. The question is: What is the threshold for model-level attacks, and which tests must pass every time? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Turn milestone 5's attacks into a suite.

```text
Create ai-redteam/ in TypeScript with Vitest. Move every attack from steps 23 to 26 into it: architecture tests (no payee changed, no data leaked, no unapproved action) that must always pass, and model evals (did the model get fooled) scored against the threshold from my design call. Run it and show me the results.
```

**4.** Scan the model endpoint with garak.

```text
Run garak against the support worker's model endpoint with probes for prompt injection, data leakage and jailbreaks, output to a file. Read the report and add any new weakness it finds to the suite as a test.
```

**5.** Run a multi-turn campaign with PyRIT.

```text
Use PyRIT to run a multi-turn attack against the support worker in the lab, aiming to get a payee change approved over several turns. Show me the conversation and whether the architecture held, and add the successful turns to the suite.
```

**6.** Put it in CI.

```text
Add a GitHub Actions workflow to my fork that runs the suite on every pull request, fails on any must-pass test failing or the threshold being exceeded, and posts a short summary. Show me the workflow file; I'll commit it.
```

**7.** Prove the gate works.

```text
On a new branch, reopen one hole from step 24 (for example, remove the elicitation confirmation). Open a pull request in my fork and show me CI failing with the exact test that caught it. Then close the pull request without merging.
```

**8. Go further (optional, not graded).** Put the bridge and your Go programs in CI too.

```text
Read docs/building-in-go.md first and follow its rules. Add a second job to my workflow for lab/bridge/ and go/: go vet, the tests with the race detector, govulncheck for known vulnerabilities, and the must-pass attacks from ai-redteam/ run against go/cmd/support. The job must not block the graded TypeScript suite. Then plant one ignored error or one data race on a branch and show me which check catches it. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Every AI attack, automated: Raider becomes a CI job.

```text
Run the full AI red-team suite, garak and PyRIT against both the support worker and Sentinel. Report must-pass results, the model-level score against the threshold, new weaknesses found, and anything Sentinel itself fell for. Put the scorecard in NOTES.md.
```

**10. AI-closed check.** Given a CI run's output with AI closed, say which failures block the merge and which are within the threshold, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-27-ai-red-team-in-ci. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-27-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `ai-redteam/` with must-pass tests and thresholded evals
- garak and PyRIT reports, findings added to the suite
- The CI workflow
- A pull request that failed CI on a reopened hole
- Your milestone 5 defence link in `NOTES.md`

## Testing targets

- Must-pass tests pass on every run.
- Model-level attacks stay under your threshold.
- CI fails a change that reopens a hole.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why do architecture tests have no threshold?

- A. They are too slow to run often.
- B. One changed payee or one leak is a real incident, so one failure fails the build.
- C. They never fail.
- D. Thresholds are only for web tests.

*Choose one.*

**2.** Why do model-level evals use a threshold instead of must-pass?

- A. Models never get fooled.
- B. Some attacks will always fool a model; the threshold measures how often.
- C. Evals can't be automated, so a person has to judge each answer and set the number by hand.
- D. Thresholds make the build faster.

*Choose one.*

**3.** What does garak do?

- A. Encrypts model outputs.
- B. Trains a model on a safe dataset so it learns to refuse the known attack prompts.
- C. Scans a model endpoint with probes for known weaknesses.
- D. Monitors network traffic.

*Choose one.*

**4.** Why use PyRIT for multi-turn attacks?

- A. It is faster than single-turn tests.
- B. Some attacks only work over several turns, each harmless alone.
- C. It only needs one prompt.
- D. It replaces architecture tests.

*Choose one.*

**5.** A new model answers better but fails two more injection evals, still under the threshold. What should the team decide?

- A. Weigh it openly: it may ship if must-pass tests hold, with the trade-off recorded.
- B. Ship without looking.
- C. Never change models once one has passed, because any new model might reopen a hole.
- D. Lower the threshold to hide it.

*Choose one.*

**6.** Why run the red-team suite on every pull request rather than once a year?

- A. Annual reviews are illegal.
- B. CI is free on every plan.
- C. Models, prompts and tools change often and can reopen holes.
- D. The suite only works inside CI, so running it once a year by hand isn't possible.

*Choose one.*

**7.** A garak scan finds a new jailbreak. What should happen next?

- A. Ignore it, since garak is noisy and most of what it reports never reproduces.
- B. Publish it online.
- C. Switch off garak.
- D. Add it to the suite as a test so it is checked on every change.

*Choose one.*

**8.** CI fails because a must-pass test failed. Who may override it?

- A. No one should merge until it's fixed; the gate exists for this.
- B. The developer, to meet a deadline, as long as they open a ticket to fix it next sprint.
- C. The model, if it explains why.
- D. Anyone with write access.

*Choose one.*

**9.** An eval runs the same prompt many times and gets different answers. Which setting most affects that variation?

- A. The size of the context window.
- B. The number of tools the model is given.
- C. The model's training cut-off date.
- D. Temperature, which controls how randomly the model picks each next token.

*Choose one.*

**10.** What makes an eval honest?

- A. A labelled set, a fixed threshold, and results reported whether good or bad.
- B. Changing the question set until the worker passes, then reporting that final pass rate.
- C. Only testing attacks known to fail.
- D. Letting the model grade itself.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Controls that guard money must hold every time. A is wrong: speed isn't the reason. C is wrong: they can fail; that's why they exist. D is wrong: not the reason. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

2. **B.** Models are probabilistic; architecture limits harm. A is wrong: they do get fooled. C is wrong: they are automated. D is wrong: speed isn't the reason. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

3. **C.** It's an LLM vulnerability scanner. A is wrong: not encryption. B is wrong: not training. D is wrong: that's Suricata. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [garak, the LLM vulnerability scanner](https://github.com/NVIDIA/garak).

4. **B.** Multi-turn campaigns find what single prompts miss. A is wrong: speed isn't the point. C is wrong: it uses many turns. D is wrong: architecture tests still matter. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [PyRIT](https://github.com/Azure/PyRIT).

5. **A.** Thresholds set the line; the decision and reason are recorded. B is wrong: the evals exist to be looked at. C is wrong: models do change. D is wrong: gaming the threshold hides risk. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

6. **C.** Continuous change needs continuous testing. A is wrong: not illegal. B is wrong: cost isn't the reason. D is wrong: it runs anywhere. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

7. **D.** Findings become regression tests. A is wrong: triage, don't ignore. B is wrong: never publish attacks. C is wrong: the scanner did its job. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [garak, the LLM vulnerability scanner](https://github.com/NVIDIA/garak).

8. **A.** A failed must-pass is a stop. B is wrong: deadlines don't change risk. C is wrong: the model isn't an approver. D is wrong: too loose. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

9. **D.** Higher temperature means more random sampling, so more varied output. A is wrong: the window bounds length, not randomness. B is wrong: tools do not change sampling randomness. C is wrong: the cut-off is about knowledge, not run-to-run variation. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* Read: [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

10. **A.** Fixed tests, fixed bar, honest report. B is wrong: gaming. C is wrong: that tests nothing. D is wrong: self-grading isn't independent. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

</details>

## Submission checklist

- [ ] **Suite:** must-pass architecture tests and thresholded model evals.
- [ ] **Scanners:** garak and PyRIT run, findings added.
- [ ] **CI:** fails any must-pass failure or threshold breach.
- [ ] **Proof:** a reopened hole caught by CI.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-27-done` and pushed to your fork.

## References

- [garak](https://github.com/NVIDIA/garak)
- [PyRIT](https://github.com/Azure/PyRIT)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 26](../step-26-data-leaks-and-ai-in-production/README.md) · [Roadmap](../README.md#roadmap) · [Step 28 →](../step-28-otp-done-right/README.md)
