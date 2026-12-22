# Step 12: A Worker That Wakes

Sentinel stops being something you ask and becomes something that watches. Alerts arrive on a queue and wake it; a watch desk per company keeps its open cases and limits; a sweep every 15 minutes looks for what no single alert shows; and a Pi Durable harness runs each investigation so it survives a crash. You give it a recorded day of alerts, and it explains and files them as cases. You also choose its model.

> 🏦 **Valmora's ask:** Farah's team goes home at six. She wants something that reads every alert all night, files what matters, and wakes a person only when it should.

> 🎓 **In a class?** This step is part of **class 12 of 26** at the beginner pace, or **class 7 of 15** (with steps 11 and 13) at the faster pace. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🛡️ **Sentinel starts here.** Steps 9 to 12 build Sentinel, Valmora's security AI Worker, on the Agent Factory Stack, and are time-boxed at about 20 hours together. Each starts from the stack's official scaffold plus the bootcamp's [Sentinel setup checklist](../sentinel/SETUP.md) (configuration, not solution code): Sentinel's tools, schemas and harness are yours ([Sentinel's architecture](../docs/sentinel-architecture.md)).

> 🚦 **Stack checkpoint.** To go on to step 13, show three things: Sentinel files a case from a recorded alert, its tools refuse a caller who isn't signed in, and the cross-tenant suite passes. If you stall, take the slower path: an extra week on steps 9 to 12 with the weekly help session, then rejoin ([fast track and slower path](../docs/fast-track.md)).

## Learn first

- [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/): agent harnesses, and how a worker runs a loop with tools

**Official docs**

- [Cloudflare Queues](https://developers.cloudflare.com/queues/): alerts arrive on a queue
- [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/): one watch desk per company
- [Cloudflare cron triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/): the 15-minute sweep
- [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md): the Pi Durable harness
- [Earendil: Pi Durable announcement](https://earendil.com/posts/pi-durable/): why a durable harness

## Why this step matters

Attacks happen at night, at machine speed. A worker that only answers questions can't defend anything. Queues give at-least-once delivery, so Sentinel must handle duplicates; a Durable Object gives each company one consistent place for its state; a durable harness lets an investigation survive a restart. Flooding it with duplicates in the same step teaches the rule that matters most for a watcher: never act twice, and never wake forever.

## What you will learn

- How a queue wakes a worker, and why every consumer must be idempotent
- How a Durable Object per company keeps open cases, rate limits and who is on call
- How a scheduled sweep finds patterns single alerts miss
- How a durable harness runs an investigation that survives a crash, and how to choose a model for it

## What you will build

An alert queue with a dead-letter queue, a consumer that files each alert once; a `WatchDesk` Durable Object per company named from the verified company; a 15-minute cron sweep that groups related alerts; Sentinel's investigation loop on Pi Durable, using its MCP tools to explain each alert and file a case; and a recorded day of 500 synthetic alerts replayed through it.

## Key concepts

- **At-least-once delivery:** a queue may deliver the same message twice, so processing it twice must change nothing
- **Idempotency key:** an id recorded before acting, so a repeat is recognised and skipped
- **Durable Object:** a single, strongly consistent object per key, here one per company
- **Durable harness:** an agent loop whose progress is saved, so a crash resumes instead of restarting

## Prerequisites

- [Step 11](../step-11-companies-people-and-records/README.md) finished and tagged `step-11-done`.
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

The recorded day replays into Sentinel and every alert is filed or grouped exactly once, explained in plain words, in the right company; replaying it a second time files nothing new; and a run killed halfway resumes and finishes.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Cloudflare Queues, Durable Objects, cron, Workflows | through Sentinel's code and the Cloudflare CLI |
| Pi Durable | library, in Sentinel's TypeScript |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Every queue message carries the company, user and request id, and the consumer re-checks it before touching data.
- No action that changes a system yet: Sentinel only reads, explains and files.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 12 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-12-a-worker-that-wakes/README.md first. Start step-12-a-worker-that-wakes/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which model runs Sentinel, and what may it do without a person?** Choose the model (Claude by default; a free or local one if you can show it holds up) and write what Sentinel may do alone in this step. The sharp question: what does your choice cost per thousand alerts? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 12 in the Decisions table of step-12-a-worker-that-wakes/NOTES.md. The question is: Which model runs Sentinel, and what may it do without a person? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add the alert queue and a consumer that files each alert once.

```text
Add a Cloudflare Queue for alerts, with a dead-letter queue after three failures, to sentinel/. The ingest endpoint from step 9 sends each normalised alert with the tenant envelope (orgId, requestId). The consumer re-checks the company and files a case using an idempotency key from the alert id, so a duplicate changes nothing. Write tests that send the same alert five times and show one case.
```

**4.** Give each company a watch desk.

```text
Add a WatchDesk Durable Object named org:<orgId> from the verified company, never from input. It holds open cases, a per-company rate limit for how many investigations run at once, and who is on call. Show me why one object per company keeps this consistent.
```

**5.** Run investigations on Pi Durable.

```text
Add Sentinel's investigation loop on Pi Durable: for each new case, it calls Sentinel's own MCP tools to look up the asset and explain the alert, writes a plain-words summary and a severity to the case, and stops. Use the model from my design call, named in one config line. Show me how a run that is killed halfway resumes.
```

**6.** Add the 15-minute sweep.

```text
Add a cron trigger every 15 minutes that, per company, groups alerts from the same source or against the same asset in the last hour into one case, and notes the pattern. Test it with a burst of 40 failed logins from one synthetic address.
```

**7.** Replay a recorded day, then flood it.

```text
Replay sentinel/test/samples/recorded-day.jsonl (500 synthetic alerts for Valmora and 50 for Northwind Test) through ingest. Show me how many cases were filed, grouped and refused, and three explanations. Then replay the same day again and show that nothing new is filed. Then send 5,000 duplicates in a minute and show the queue, the dead-letter queue and the cost.
```

**8. Go further (optional, not graded).** Build a worker that wakes, in Go. For learning only, never deployed: Sentinel itself stays in TypeScript. The Go Sentinel stops here; only the TypeScript one gets approvals and the night shift in step 31.

```text
Read docs/building-in-go.md first and follow its rules. Add a worker to the Go Sentinel: a fixed number of goroutines take alerts from a Neon table used as a queue, file each alert once even when it arrives twice, and give up after three failures into a dead-letter table. Add the 15-minute sweep with a ticker, and a small investigation loop with the official Anthropic Go SDK, with a limit on steps and a daily budget. Replay the recorded day, stop the process halfway and start it again, and show me that nothing was lost or filed twice. Then list what Queues, Durable Objects and Pi Durable did for us that we now had to write. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Sentinel explains a recorded day of alerts (milestone 2 has no attacker yet).

```text
Compare Sentinel's explanations of the recorded day with the answer file in sentinel/test/samples/recorded-day-key.md. Score each case right, partly right or wrong, list every wrong one with why, and record the score and the model cost in NOTES.md.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-12-a-worker-that-wakes. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-12-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Queue, dead-letter queue and consumer with idempotency tests
- `WatchDesk` Durable Object
- The Pi Durable investigation loop and a resumed run
- Replay results, duplicate flood results and the drill score

## Testing targets

- Duplicates file nothing new; a replayed day files nothing new.
- A killed run resumes and finishes.
- The cross-tenant suite still passes with the queue and the watch desk.
- The stack checkpoint: a case filed from a recorded alert, tools refuse an unsigned caller, cross-tenant suite passes.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A queue delivers the same alert twice. What stops Sentinel filing two cases?

- A. An idempotency key recorded before the case is filed.
- B. The queue never delivers a message twice, so nothing extra is needed.
- C. The model notices the duplicate.
- D. The analyst deletes the second case.

*Choose one.*

**2.** Why is the watch desk named from the verified company and never from tool input?

- A. Because names typed as input are too long to use as an object name.
- B. Because Durable Objects can't take strings.
- C. Because the model forgets names.
- D. So a caller can't open another company's desk by typing its name.

*Choose one.*

**3.** What does a durable harness give an investigation?

- A. It makes the model more accurate by giving it a longer memory of each case.
- B. It resumes after a crash instead of starting over or being lost.
- C. It removes the need for tests.
- D. It stores alerts forever.

*Choose one.*

**4.** Forty failed logins arrive from one address over ten minutes, each as a separate low alert. What catches the pattern?

- A. Each alert on its own, read by the model.
- B. The dead-letter queue.
- C. The scheduled sweep grouping related alerts.
- D. The audit log.

*Choose one.*

**5.** Why does each queue message carry the company, user and request id?

- A. So the queue can sort messages.
- B. So the handler can re-check who it acts for, later.
- C. So messages are encrypted.
- D. So the model can greet the user.

*Choose one.*

**6.** What goes to the dead-letter queue?

- A. Every alert marked high severity.
- B. Alerts from unknown companies only.
- C. Messages that failed processing several times.
- D. Messages older than a day.

*Choose one.*

**7.** Sentinel's model is swapped for a cheaper one. What must still hold?

- A. Nothing; the cheaper model sets new rules.
- B. Only the wording of the explanations, since the rules come from the model's prompt.
- C. Every rule, limit and isolation test, because none of them live in the model.
- D. Only the cost limit.

*Choose one.*

**8.** Why is Sentinel limited to reading, explaining and filing in this step?

- A. Because Pi Durable can't call tools that change other systems at all.
- B. Because Queues can't carry actions.
- C. Because it is night.
- D. Acting on systems needs approvals and an audit path that come later.

*Choose one.*

**9.** 5,000 duplicate alerts arrive in a minute. Which is the main cost risk?

- A. Waking the model for each one.
- B. Storing 5,000 rows in Neon for the day
- C. Deploying a new Worker.
- D. Neon branching.

*Choose one.*

**10.** What is the stack checkpoint at the end of step 12 for?

- A. Grading TypeScript style.
- B. Proving Sentinel's base works before building on it.
- C. Choosing the capstone sector early so the stack can be tuned for it
- D. Booking the CCNA exam.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** At-least-once delivery means duplicates happen; the consumer must handle them. B is wrong: it can and does. C is wrong: a model might miss it. D is wrong: people shouldn't clean up after code. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Cloudflare Queues](https://developers.cloudflare.com/queues/).

2. **D.** Identity comes from the token, not from input. A is wrong: length isn't the issue. B is wrong: they take string names. C is wrong: memory isn't the issue. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/).

3. **B.** Saved progress means long work survives restarts. A is wrong: accuracy is the model's. C is wrong: tests are still needed. D is wrong: storage is separate. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md).

4. **C.** Patterns live across alerts, so something must look across them. A is wrong: one alert looks harmless. B is wrong: that holds failed messages. D is wrong: that records actions, not patterns. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Cloudflare cron triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/).

5. **B.** Background work must re-check authority before it acts. A is wrong: sorting isn't the purpose. C is wrong: the envelope isn't encryption. D is wrong: not the purpose. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Cloudflare Queues](https://developers.cloudflare.com/queues/).

6. **C.** It holds repeated failures for a person to inspect. A is wrong: severity doesn't route there. B is wrong: those are refused at ingest. D is wrong: age isn't the rule. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Cloudflare Queues](https://developers.cloudflare.com/queues/).

7. **C.** Rules live in code and the database, so changing the model can't break them. A is wrong: rules don't move with the model. B is wrong: wording may change; rules must not. D is wrong: every rule must hold. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/).

8. **D.** Authority grows only as controls are built. A is wrong: it can call tools. B is wrong: they can carry anything. C is wrong: not the reason. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/).

9. **A.** Model calls are the running cost; dedupe before the model. B is wrong: storage is cheap. C is wrong: no deploy happens. D is wrong: unrelated. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/).

10. **B.** Later steps rely on filing, refusing unsigned callers and isolation. A is wrong: style isn't the gate. C is wrong: that's step 33. D is wrong: that's after PCCD-F. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/).

</details>

## Submission checklist

- [ ] **Queue:** idempotent consumer, dead-letter queue, tenant envelope re-checked.
- [ ] **Watch desk:** one Durable Object per company, named from the verified company.
- [ ] **Harness:** investigations on Pi Durable, surviving a crash.
- [ ] **Sweep:** grouping every 15 minutes.
- [ ] **Recorded day:** replayed, scored against the key, cost recorded.
- [ ] **Checkpoint:** the three stack-checkpoint proofs in `NOTES.md`.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-12-done` and pushed to your fork.

## References

- [Cloudflare Queues](https://developers.cloudflare.com/queues/)
- [Durable Objects](https://developers.cloudflare.com/durable-objects/)
- [Sentinel's architecture](../docs/sentinel-architecture.md)

---

[← Step 11](../step-11-companies-people-and-records/README.md) · [Roadmap](../README.md#roadmap) · [Step 13 →](../step-13-valmora-hq-start-map-harden/README.md)
