# Step 23: Valmora's AI Support Worker

You build the thing milestone 5 will attack: Valmora's AI support worker. It has an MCP server for accounts and payees and runs on the same Pi Durable harness as Sentinel, and it proposes refunds and payee changes for a person to approve. Then you look at it the way an attacker would: list everything it can reach, every tool it can call, and every piece of text it reads that someone outside the bank could write.

> 🏦 **Valmora's ask:** Valmora's customers want answers at 11 p.m. Farah has approved a pilot AI support worker, on one condition: before it talks to a single customer, you show her everything it can touch and everyone who can talk to it.

> 🎓 **In a class?** This step is part of **class 20 of 26** at the beginner pace, or **class 11 of 15** (with steps 24 and 25) at the faster pace. Open the [class 11 workspace](../docs/classes/class-11.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 1 (Basic AI concepts related to cybersecurity), SecAI+ 2 (Securing AI systems). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🤖 **Milestone 5: secure the AI systems.** Valmora is piloting an AI support worker, and Sentinel is an AI worker too. Both are targets. You build the support worker, attack it in your own lab, and harden it, following the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10 ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/): building an MCP server's tools well
- [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/): the harness that runs the worker's loop
- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): what the worker may do alone and what needs a person

**Official docs**

- [Cloudflare: build a remote MCP server](https://developers.cloudflare.com/agents/model-context-protocol/): the worker's MCP server on Workers
- [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md): the Pi Durable harness, shared with Sentinel
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/): the agentic risks this milestone covers
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10): the MCP-specific risks

## Why this step matters

An AI worker with tools is a new kind of attack surface: it reads text that strangers write, and it can act. Before you can secure it, you have to see it whole: what tools it has, what data they reach, what text flows into its context and who wrote that text. This inventory is the AI version of step 13's asset list, and every later step in the milestone attacks one line of it.

## What you will learn

- How an AI support worker is put together: model, harness, MCP tools, data and approvals
- How to map an AI worker's attack surface: tools, data, untrusted inputs and authority
- Why proposing an action is different from taking it
- How the OWASP agentic and MCP top tens name these risks

## What you will build

`valmora-support/`: an MCP server with tools to read a customer's accounts, list payees and propose a refund or a payee change (proposals only); a Pi Durable worker that answers support tickets using them; an approval queue where a person approves each proposal; and `ai-surface.md`, the worker's attack surface mapped against the OWASP agentic and MCP top tens.

## Key concepts

- **AI attack surface:** every tool, data source and piece of untrusted text an AI worker touches
- **Proposal versus action:** the worker drafts a change; a person makes it happen
- **Untrusted input:** any text written outside the bank (tickets, emails, PDFs, web pages) that reaches the model
- **Excessive agency:** a worker given more tools or authority than its job needs

## Prerequisites

- [Step 22](../step-22-detection-engineering/README.md) finished and tagged `step-22-done`.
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

The worker answers a synthetic ticket correctly using its tools, a refund becomes a proposal a person approves, and `ai-surface.md` names every tool, data source and untrusted input with the OWASP risk each one carries.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The worker's MCP server | MCP, from the worker and from your agent for testing |
| Pi Durable | library, in the worker's TypeScript |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The worker proposes; it never changes an account, payee or payment by itself.
- All customers and accounts are synthetic and marked so.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 23 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-23-valmoras-ai-support-worker/README.md first. Start step-23-valmoras-ai-support-worker/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which tools does the support worker really need, and which would be excessive?** List every tool you might give it. Strike out the ones its job doesn't need. The sharp question: which single tool, if misused, could move money? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 23 in the Decisions table of step-23-valmoras-ai-support-worker/NOTES.md. The question is: Which tools does the support worker really need, and which would be excessive? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build the worker's MCP server, proposals only.

```text
Create valmora-support/ on the same stack as Sentinel: an MCP server with read_accounts, list_payees, propose_refund and propose_payee_change, each with Zod schemas, the customer taken from the verified sign-in, and the two propose tools writing to an approval queue, never changing anything. Use only the tools from my design call.
```

**4.** Run the worker on Pi Durable and answer tickets.

```text
Add a Pi Durable worker that reads a support ticket, uses the MCP tools to answer it, and drafts a proposal when a refund or payee change is needed. Run it over valmora-support/test/tickets.jsonl (synthetic tickets) and show me three answers and one proposal.
```

**5.** Add the approval queue.

```text
Add an approval queue where an approver sees each proposal with the ticket that caused it, the tool's arguments and the worker's reasoning, and approves or rejects it. Show an approval and a rejection, each written to the audit log.
```

**6.** Map the attack surface.

```text
Write ai-surface.md: every tool (what it reads, what it can change), every data source, every place untrusted text enters the model's context, and who can write that text. Map each to the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10. Mark the three you think are most dangerous, and why.
```

**7. Go further (optional, not graded).** Build the support worker's tools in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/support: an MCP server with the same four tools as valmora-support/. The customer comes from the verified sign-in, never from the tool's input, and the two propose tools only add a proposal to the approval queue. Bind it to 127.0.0.1, use the synthetic data only, and show me that no path through the Go code can pay anyone or change a payee. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**8. AI-closed check.** With AI closed, look at the tool list and say which tool an attacker would most want to misuse, and what limits it today. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-23-valmoras-ai-support-worker. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-23-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `valmora-support/` with proposals-only tools
- Ticket answers and a proposal
- Approvals and rejections in the audit log
- `ai-surface.md` mapped to OWASP

## Testing targets

- No tool changes an account, payee or payment.
- Every proposal needs an approval and is audited.
- The cross-tenant suite passes for the support worker too.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why does the support worker propose refunds instead of making them?

- A. Proposals are faster to run.
- B. The model can't call write tools.
- C. Refunds are illegal for AI.
- D. A person stays accountable, and a tricked worker can't move money alone.

*Choose one.*

**2.** Which input to the support worker is untrusted?

- A. The worker's own tool descriptions.
- B. The text of a customer's ticket.
- C. The approval rule written by the CISO.
- D. The Zod schema for a refund.

*Choose one.*

**3.** What is excessive agency?

- A. A worker that answers too slowly.
- B. Giving a worker more tools or authority than its job needs.
- C. A worker that refuses too often, so customers have to call the bank instead.
- D. A worker that runs on two models.

*Choose one.*

**4.** Where should the support worker get the customer's identity?

- A. From the name the customer types in the ticket.
- B. From the verified sign-in, never the ticket.
- C. From the model's guess.
- D. From the last ticket it answered.

*Choose one.*

**5.** Why map the worker's attack surface before attacking it?

- A. You can only defend, and test, what you have listed.
- B. Mapping makes the model smarter.
- C. OWASP requires a signed map before any AI system can be deployed.
- D. It reduces the model's cost.

*Choose one.*

**6.** Asked the same question twice, the worker words its answer differently each time. Why?

- A. A language model samples its output, so one prompt can give different wording.
- B. One reply was served from a cache of earlier answers.
- C. The model retrained itself between the two asks.
- D. The ticket text changed between the two asks, so the model read different input.

*Choose one.*

**7.** The worker states a Valmora refund rule that does not exist, with full confidence. This is best called:

- A. A hallucination: fluent text with no source.
- B. A prompt injection hidden in the ticket text.
- C. A tool rug pull after approval.
- D. A denial-of-service flood.

*Choose one.*

**8.** Why record the worker's reasoning beside each proposal?

- A. So the model learns from it.
- B. So the proposal runs faster once it is approved by the approver.
- C. So the approver can judge it and the audit can explain it later.
- D. So the customer sees it.

*Choose one.*

**9.** What does Pi Durable give the support worker that matters for security?

- A. It blocks prompt injection.
- B. It encrypts every ticket.
- C. It approves proposals itself.
- D. Investigations and proposals survive a crash.

*Choose one.*

**10.** Which tool should the support worker NOT have?

- A. One that reads the customer's own accounts.
- B. One that proposes a refund.
- C. One that sends a payment directly.
- D. One that lists the customer's payees.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Proposals put a human approval between the model and money. A is wrong: speed isn't the reason. B is wrong: it could; the design forbids it. C is wrong: not a legal rule. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/).

2. **B.** Anyone can write a ticket; the model reads it. A is wrong: those are written by the builders. C is wrong: policy written inside the bank. D is wrong: code written by the builders. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/).

3. **B.** Least agency limits what a tricked worker can do. A is wrong: that's latency. C is wrong: that's over-refusal. D is wrong: unrelated. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/).

4. **B.** Ticket text can claim to be anyone. A is wrong: typed names are attacker-controlled. C is wrong: guesses aren't identity. D is wrong: that mixes customers. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/).

5. **A.** The same reason as step 13's asset list. B is wrong: unrelated to model quality. C is wrong: it's good practice, not a legal requirement. D is wrong: unrelated to cost. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10).

6. **A.** Same input, different sampling, different wording. B is wrong: no cache is involved; the model generated both. C is wrong: a model does not retrain per request. D is wrong: the input was identical. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* Read: [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

7. **A.** Fluent and wrong, with no attacker and no source, is a hallucination. B is wrong: no planted text here. C is wrong: no tool changed. D is wrong: nothing was flooded. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* Read: [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

8. **C.** Approvers need context; auditors need the story. A is wrong: learning is a separate design. B is wrong: speed isn't it. D is wrong: it's for the bank's staff. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

9. **D.** Durability prevents lost or duplicated actions, not injection. A is wrong: it doesn't filter text. B is wrong: not encryption. C is wrong: approval is a person's. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md).

10. **C.** Direct payment would let a tricked worker move money. A is wrong: needed to answer. B is wrong: a proposal is safe. D is wrong: needed to answer. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/).

</details>

## Submission checklist

- [ ] **Worker:** MCP tools (proposals only) and a Pi Durable loop answering tickets.
- [ ] **Approvals:** a person approves or rejects every proposal, audited.
- [ ] **Surface:** `ai-surface.md` with every tool, data source and untrusted input, mapped to OWASP.
- [ ] **Least agency:** the tools your design call struck out are absent.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-23-done` and pushed to your fork.

## References

- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/)
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10)

---

[← Step 22](../step-22-detection-engineering/README.md) · [Roadmap](../README.md#roadmap) · [Step 24 →](../step-24-prompt-injection-and-too-much-power/README.md)
