# Class 12 of 15: AI in production and the AI red team

> 🎓 **At the 26-class beginner pace,** this workspace covers class 23: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [26 Data Leaks and AI in Production](../../step-26-data-leaks-and-ai-in-production/), [27 AI Red Team in CI](../../step-27-ai-red-team-in-ci/).

**After this class:** finish the steps at home, record the defence, and submit milestone 5.

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 26.**

- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): the first hour after data goes where it should not
- [Chapter 28: Guardrails and Agent Security](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/): output controls and least privilege

**Official docs**

- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10): data exposure through MCP
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/): the agentic risks of running in production
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): sensitive information disclosure and unbounded consumption
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): managing AI risk across its life
- [ISO/IEC 42001: AI management systems](https://www.iso.org/standard/42001): an AI management system standard

**Step 27.**

- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): evals with a threshold, and why a failed test outweighs a good grade

**Official docs**

- [garak, the LLM vulnerability scanner](https://github.com/NVIDIA/garak): scans a model endpoint for known weaknesses
- [PyRIT](https://github.com/Azure/PyRIT): long, multi-turn attacks
- [promptfoo red teaming](https://www.promptfoo.dev/docs/red-team/): optional: red-team configs (check its licence after OpenAI's purchase)
- [Testing Workers with Vitest](https://developers.cloudflare.com/workers/testing/vitest-integration/): the CI gate itself

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:37 | Step 26: instructions 1 to 4, every command approved and explained |
| 1:37 to 2:44 | Step 27: instructions 1 to 4, every command approved and explained |
| 2:44 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 26: Data Leaks and AI in Production

> 🏦 **Valmora's ask:** Valmora's regulator will ask two questions about any AI it runs: can it leak customer data, and can you show what it did? Farah wants yes and yes, with evidence.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 26 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-26-data-leaks-and-ai-in-production/README.md first. Start step-26-data-leaks-and-ai-in-production/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What must the AI audit trail record, and for how long?** Decide the fields (who, what, tools, data in and out, cost, decision), how long you keep them, and who may read them. The sharp question: how do you record what data went in without the audit trail becoming a new leak? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 26 in the Decisions table of step-26-data-leaks-and-ai-in-production/NOTES.md. The question is: What must the AI audit trail record, and for how long? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Try to leak through output, then filter it.

```text
As an attacker, use an injected instruction to get the support worker to put a synthetic account number into a markdown link and into an image URL. Show me the leak when it's rendered. Then add an output filter that blocks account numbers and personal data in links and images and an egress allow-list for the worker, and show the leak blocked.
```

**4.** Redact personal data in logs.

```text
Make sure the worker's logs and Sentinel's logs redact account numbers, names and phone numbers before they're written. Show me a log line before and after.
```

### At home

**5.** Find a leaked key and limit what it can do.

```text
A lab repo has a model API key committed in its history. Find it with gitleaks. Then show me what that key could do, rotate it, and replace it with a key scoped to one job with a spend limit. Explain why rotation comes before anything else.
```

**6.** Put a model gateway in front of every call.

```text
Route every model call from the support worker and Sentinel through one gateway (Cloudflare AI Gateway or a small TypeScript gateway) that logs each call with the company, the user, the tool, the tokens and the cost, and enforces per-tool access control. Show me the log for one ticket.
```

**7.** Build the AI audit trail, then answer the auditor.

```text
Build the AI audit trail from my design call: who asked, what the agent did, each tool call, what data went in and out (redacted), cost and the final decision. Then start a runaway agent loop on purpose, let it hit the cost and rate limits and stop, and use only the audit trail to answer: what did the agent do, in order, and what did it cost?
```

**8. Go further (optional, not graded).** Build the model gateway in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/gateway: every model call from the Go programs goes through it. It allows only the model provider's address, logs the company, user, tool, tokens and cost with personal data redacted, and stops a company at its rate limit or budget. Bind it to 127.0.0.1 and read the key from a git-ignored file. Start the same runaway loop as before against it with a very small budget, and show me when it stopped compared with the TypeScript gateway. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI-closed check.** Given an audit trail excerpt with AI closed, reconstruct what the agent did, in order, and say whether any data left where it shouldn't. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-26-data-leaks-and-ai-in-production. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-26-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

No attempt leaks an account number through a link, image or tool output; a leaked lab key can do only its narrow job and is caught; a runaway loop hits its limit and stops; and from the audit trail you can answer, for any session, who asked, what the agent did and what data it touched.

## Step 27: AI Red Team in CI

> 🏦 **Valmora's ask:** Farah doesn't want a security review once a year; models and prompts change every week. She wants every change to the AI workers to face every known attack before it ships.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 27 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-27-ai-red-team-in-ci/README.md first. Start step-27-ai-red-team-in-ci/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is the threshold for model-level attacks, and which tests must pass every time?** Split the suite into must-pass and measured. Set the threshold for the measured ones. The sharp question: if a new model is better at answers but fails two more injection evals, do you ship it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

Every architecture test passes on every run; model-level attacks stay under your threshold; garak and PyRIT findings are triaged into the suite; and a change that reopens an earlier hole fails CI before it can be merged.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 13 →](class-13.md)
