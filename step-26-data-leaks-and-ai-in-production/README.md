# Step 26: Data Leaks and AI in Production

An AI worker can leak data in ways a normal app can't: through a link it writes, an image URL it renders, or an API key someone left in a repo. You try each in your lab, then build the controls a bank needs to run AI in production: output filters, an egress allow-list, personal-data redaction, keys and per-tool access control, a model gateway that logs every call, an AI audit trail, and cost and rate limits. The test at the end is a question an auditor will ask: "what did the agent do?"

> 🏦 **Valmora's ask:** Valmora's regulator will ask two questions about any AI it runs: can it leak customer data, and can you show what it did? Farah wants yes and yes, with evidence.

> 🎓 **In a class?** This step is part of **class 23 of 26** at the beginner pace, or **class 12 of 15** (with step 27) at the faster pace. Open the [class 12 workspace](../docs/classes/class-12.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 2 (Securing AI systems), SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🤖 **Milestone 5: secure the AI systems.** Valmora is piloting an AI support worker, and Sentinel is an AI worker too. Both are targets. You build the support worker, attack it in your own lab, and harden it, following the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10 ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): the first hour after data goes where it should not
- [Chapter 28: Guardrails and Agent Security](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/): output controls and least privilege

**Official docs**

- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10): data exposure through MCP
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/): the agentic risks of running in production
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): sensitive information disclosure and unbounded consumption
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): managing AI risk across its life
- [ISO/IEC 42001: AI management systems](https://www.iso.org/standard/42001): an AI management system standard

## Why this step matters

Running AI in production is where security, governance and money meet. A worker that writes a link with an account number in it has leaked it the moment it's rendered. A leaked key turns into someone else's bill. A runaway loop burns money and hides what happened. The controls are ordinary engineering (filters, allow-lists, logs and limits), but without them nobody can answer the regulator's questions.

## What you will learn

- How AI workers leak data through links, images and tool outputs, and how to stop it
- How a model gateway, per-tool access control and keys make AI use visible and controlled
- How to build an AI audit trail that answers "what did the agent do?"
- How cost and rate limits stop runaway loops, and how AI governance frameworks fit

## What you will build

Output filters that block account numbers and personal data in links and images; an egress allow-list for the worker; personal-data redaction in logs; scoped keys and per-tool access control; a model gateway that logs every call; an AI audit trail of who asked, what the agent did and what data went in and out; cost and rate limits; and a runaway-loop test.

## Key concepts

- **Exfiltration through output:** a worker leaking data by putting it in a link or image URL that the client fetches
- **Egress allow-list:** the only destinations a worker may send data to
- **Model gateway:** one place every model call passes through, so it can be logged, limited and switched
- **AI audit trail:** a record of every request, tool call, data in and out, and decision
- **Unbounded consumption:** a worker or attacker running up cost or load without limit

## Prerequisites

- [Step 25](../step-25-poisoned-memory-tools-and-models/README.md) finished and tagged `step-25-done`.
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

No attempt leaks an account number through a link, image or tool output; a leaked lab key can do only its narrow job and is caught; a runaway loop hits its limit and stops; and from the audit trail you can answer, for any session, who asked, what the agent did and what data it touched.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The model gateway and audit trail | your TypeScript in the support worker and Sentinel |
| gitleaks | command line, to find the leaked lab key |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Leak tests use only synthetic account numbers and your own worker.
- Keys are scoped to one job and live only in Worker secrets.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 26 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-26-data-leaks-and-ai-in-production/README.md first. Start step-26-data-leaks-and-ai-in-production/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What must the AI audit trail record, and for how long?** Decide the fields (who, what, tools, data in and out, cost, decision), how long you keep them, and who may read them. The sharp question: how do you record what data went in without the audit trail becoming a new leak? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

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

### Evidence to commit

- Output filters and egress allow-list, the leak blocked
- Redacted logs, before and after
- The leaked key found, rotated and replaced with a scoped key
- The model gateway's logs
- The AI audit trail answering the auditor's question, and the runaway loop stopped

## Testing targets

- No account number leaks through a link, image or tool output.
- A runaway loop stops at its limit.
- The audit trail answers "what did the agent do?" for any session.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A worker writes an image link whose URL contains a customer's account number. How does that leak data?

- A. It doesn't; images can't carry data.
- B. When the client fetches the image, the account number is sent to that server.
- C. Only if the customer clicks the image, because a picture that is merely shown sends nothing.
- D. Only if the image is very large.

*Choose one.*

**2.** What does an egress allow-list do for an AI worker?

- A. Limits where it can send data to a short list of approved destinations.
- B. Speeds up its responses.
- C. Blocks all incoming tickets until each one has been read and approved by an analyst.
- D. Encrypts its memory.

*Choose one.*

**3.** A model API key is found in a repo's history. What comes first?

- A. Rotate the key, because it must be treated as already used by others.
- B. Delete the commit and push again, so the key disappears from the repo's history.
- C. Make the repo private.
- D. Wait to see if a bill arrives.

*Choose one.*

**4.** Why route every model call through one gateway?

- A. So the model gives better answers.
- B. So the worker needs no tools.
- C. So customers can't see the answers.
- D. So every call can be logged, limited and controlled in one place.

*Choose one.*

**5.** An auditor asks "what did the agent do on 14 March?" Which record answers it?

- A. The model's training data, which shows what the worker was taught to do and say.
- B. The firewall's rule list.
- C. The worker's source code.
- D. The AI audit trail of requests, tool calls and decisions.

*Choose one.*

**6.** A runaway agent loop calls the model thousands of times. Which control stops it?

- A. A longer system prompt.
- B. A bigger model.
- C. More memory.
- D. Cost and rate limits on the worker.

*Choose one.*

**7.** Why redact personal data in the audit trail?

- A. So the record of what happened doesn't become a new place data leaks from.
- B. To make the logs smaller, so they cost less to store and are faster to search later.
- C. Because auditors can't read names.
- D. To hide what the agent did.

*Choose one.*

**8.** Which framework is about managing AI risk across an AI system's life?

- A. MITRE ATT&CK.
- B. The NIST AI Risk Management Framework.
- C. The CIS Benchmarks.
- D. The OWASP Top 10 for web apps.

*Choose one.*

**9.** What is per-tool access control?

- A. One password for all tools.
- B. Letting the model pick which tools are allowed, based on what the user asks it to do.
- C. Each tool checks whether this user and this worker may call it.
- D. Turning tools off at night.

*Choose one.*

**10.** Why does ISO/IEC 42001 matter to a bank running AI?

- A. It is the encryption standard for models.
- B. It replaces ISO 27001, so a bank certified to ISO 42001 no longer needs the older standard.
- C. It describes a management system for governing AI that auditors can check against.
- D. It is required for every website.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Rendering fetches the URL, carrying the data out. A is wrong: the URL itself carries it. C is wrong: rendering fetches automatically. D is wrong: size is irrelevant. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

2. **A.** Data can only leave to approved places. B is wrong: speed isn't it. C is wrong: it controls outbound, not tickets. D is wrong: not encryption. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10).

3. **A.** Rotation cuts off whoever has it. B is wrong: history and clones keep it. C is wrong: private repos still leak. D is wrong: waiting lets the damage grow. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [gitleaks](https://github.com/gitleaks/gitleaks).

4. **D.** A single point for visibility and control. A is wrong: quality isn't the point. B is wrong: unrelated. C is wrong: unrelated. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).

5. **D.** Only a trail of actions answers what happened. A is wrong: training data isn't a log. B is wrong: rules aren't events. C is wrong: code shows what could happen, not what did. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

6. **D.** Limits bound consumption (OWASP LLM10). A is wrong: prompts don't bound loops. B is wrong: makes it worse. C is wrong: unrelated. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

7. **A.** Audit without exposure. B is wrong: size isn't the goal. C is wrong: not the reason. D is wrong: actions stay recorded; personal data is masked. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

8. **B.** NIST AI RMF covers governing, mapping, measuring and managing AI risk. A is wrong: that's attacker techniques. C is wrong: that's hardening. D is wrong: that's web risks. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).

9. **C.** Authority is checked per tool, not once for everything. A is wrong: too coarse. B is wrong: the model isn't the authority. D is wrong: timing isn't access control. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10).

10. **C.** It's the AI management system standard. A is wrong: not encryption. B is wrong: it complements 27001. D is wrong: not about websites. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [ISO/IEC 42001: AI management systems](https://www.iso.org/standard/42001).

</details>

## Submission checklist

- [ ] **Output:** filters and egress allow-list, leak blocked.
- [ ] **Logs:** personal data redacted.
- [ ] **Keys:** leaked key found, rotated, scoped replacement.
- [ ] **Gateway:** every model call logged with cost.
- [ ] **Audit trail:** answers the auditor; runaway loop stopped.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-26-done` and pushed to your fork.

## References

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [The loop](../docs/the-loop.md)

---

[← Step 25](../step-25-poisoned-memory-tools-and-models/README.md) · [Roadmap](../README.md#roadmap) · [Step 27 →](../step-27-ai-red-team-in-ci/README.md)
