# Step 33: Capstone: Secure Another Company

You do the whole bootcamp again, for a new client, on your own. You choose a sector (a hospital by default), design its network, build its lab, red-team it, defend it and respond to a timed incident. Sentinel serves it as a second tenant with the cross-tenant suite passing. You hand over a professional report with a production-readiness assessment and a one-page proposal: monthly cost, price, service levels, data-protection duties and known limits. Then you defend it.

> 🏦 **Valmora's ask:** Farah has referred you to a friend who runs a hospital group. The hospital wants what Valmora has: a network that holds, a 24/7 AI defender, and a proposal it can take to its board.

> 🎓 **In a class?** This step is part of **class 26 of 26** at the beginner pace, or **class 15 of 15** at the faster pace. Open the [class 15 workspace](../docs/classes/class-15.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 7. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** all CCNA domains; all SecAI+ domains. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🌙 **Milestone 7: respond, govern and prove it.** Sentinel works the night shift, you run an incident end to end and answer an auditor, and the capstone takes everything to a second company. Every case in the bootcamp ends in a response; this milestone is where you prove yours ([Sentinel's scorecard](../docs/sentinel-architecture.md#the-scorecard)).

> 🏁 **The capstone is graded out of 100 of milestone 7's 170 marks:** the new company's network design and lab 20, attacks found and fixed with tests 25, detection and Sentinel as a second tenant with the cross-tenant suite passing 25, the timed incident drill and the handover report 20, the defence 10 ([SUBMITTING.md](../SUBMITTING.md)).

## Learn first

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): the authority envelope you set for a new client
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): governance and data protection for the client
- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): the evidence that Sentinel works for them

**Official docs**

- [MITRE ATT&CK](https://attack.mitre.org/): the new sector's likely attacks
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): the client's control map
- [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final): the report
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): the AI risk section of your assessment

## Why this step matters

A bootcamp that only works for its worked example hasn't taught anything. Doing it again, for a different sector, alone, shows the skills are yours. Serving the client from the same Sentinel, as a second tenant, proves the product is real. And the proposal turns a technical win into a business: you leave able to price, promise and deliver security AI work to small and mid-size firms.

## What you will learn

- How to apply everything to a new sector, on your own
- How to run Sentinel for a second company with isolation proved
- How to assess production readiness: uptime, on-call, cost and data protection
- How to write a proposal a client's board can say yes to

## What you will build

`capstone/`: the new company's network design and lab (topology file and configs), a red-team report and the fixes with tests, detection rules, Sentinel serving it as a second tenant with the cross-tenant suite passing, a timed incident drill, `REPORT.md`, `production-readiness.md` (what running Sentinel for this client would take) and `proposal.md` (one page: monthly operating cost, subscription price, service levels, data-protection duties, known limits).

## Key concepts

- **Second tenant:** a new company served by the same Sentinel with its data fully separate
- **Production readiness:** what it takes to run a system for real: uptime, on-call, cost, data protection, support
- **Service level:** a promise the client can measure, such as time to acknowledge a critical alert
- **Known limits:** what the product doesn't do, written down so the client isn't surprised

## Prerequisites

- [Step 32](../step-32-incident-response-and-governance/README.md) finished and tagged `step-32-done`.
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

The new company's lab runs; its top attacks were found and fixed with tests and detections; Sentinel serves it with the cross-tenant suite passing; the timed drill ran end to end; and a non-technical board member could read the proposal and decide.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Everything from steps 1 to 32 | the same tools, the same rails |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The capstone company is fictional and synthetic; its lab is yours alone.
- Sentinel's second tenant shares nothing with Valmora: the cross-tenant suite proves it.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 33 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-33-capstone-secure-another-company/README.md first. Start step-33-capstone-secure-another-company/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which sector does your capstone serve, and what is its crown jewel?** Choose the sector (a hospital by default) and name the one thing an attacker would most want there. Everything else in your capstone is ranked against it. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 33 in the Decisions table of step-33-capstone-secure-another-company/NOTES.md. The question is: Which sector does your capstone serve, and what is its crown jewel? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Design the new company's network and build its lab.

```text
For my capstone company, help me design its network in capstone/network-design.md (zones, address plan, routing, services) and write its containerlab topology and configs in capstone/lab/, reusing the bootcamp's images. I make the design calls; you challenge them. Start it and check it.
```

**4.** Red-team it and fix what you find.

```text
Approve my capstone drill plan, then run Raider against the capstone lab only as an ARTEX-style campaign (docs/the-adversary.md): recon, the less-watched systems, secrets, passwords and directory, and lateral movement. For each finding, make the fix, the test and the detection rule, in capstone/FINDINGS.md.
```

**5.** Serve it from Sentinel as a second tenant.

```text
Add my capstone company to Sentinel as a new tenant, connect its lab through its own bridge with its own key, and run the cross-tenant suite with three tenants (Valmora, Northwind Test and the new company). Show me it passing, and one of the new company's alerts becoming its own case.
```

**6.** Run the timed incident drill.

```text
Run a timed incident on the capstone company: Sentinel first, me approving, my runbook adapted to the sector. Record the timeline, the evidence and the notifications.
```

**7.** Assess production readiness and write the proposal.

```text
Help me draft capstone/production-readiness.md (uptime target, on-call plan, monthly running cost from the gateway's logs and Cloudflare and Neon pricing, data-protection duties, what is untested) and capstone/proposal.md, one page: monthly operating cost, subscription price, service levels, data-protection duties and known limits. I set the price and the promises; you check my numbers.
```

**8. Go further (optional, not graded).** Package the bridge as you would for a client.

```text
Read docs/building-in-go.md first and follow its rules. Build lab/bridge/ for the systems the capstone company runs (for example Linux on Intel and on ARM), with a checksum for each file and a list of its dependencies. Write one page in capstone/bridge-release.md for its owner: what this program does, what it can never do, how it is updated and how to stop it. I check every sentence against the code. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI-closed check.** With AI closed, present the capstone company's top three risks and how each is now handled, as you would to its board. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-33-capstone-secure-another-company. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-33-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `capstone/` network design, lab and configs
- Findings with fixes, tests and rules
- `capstone/artex-readiness.md`: each of the seven ARTEX behaviours detected, blocked or a named gap
- Sentinel's three-tenant cross-tenant suite passing
- The drill timeline
- `REPORT.md`, `production-readiness.md` and `proposal.md`
- Your capstone defence link in `NOTES.md`

## Testing targets

- The capstone lab starts and passes its own zone and service tests.
- The cross-tenant suite passes with three tenants.
- Every finding has a fix, a test and a rule.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why serve the capstone company from the same Sentinel instead of a new one?

- A. A new Sentinel costs too much to deploy.
- B. Cloudflare allows only one Worker.
- C. The capstone company asked for it, so the bootcamp adds it as a client requirement.
- D. It proves Sentinel is a multi-tenant product, with isolation tested.

*Choose one.*

**2.** What belongs in a production-readiness assessment?

- A. Only the model's name.
- B. Only the test pass rate, since a high pass rate shows the worker is ready for production.
- C. Uptime, on-call, running cost, data protection and what is still untested.
- D. Only the client's logo.

*Choose one.*

**3.** Which is a measurable service level?

- A. Critical alerts acknowledged within 15 minutes, 24/7.
- B. We take security seriously.
- C. Best-effort support.
- D. Fast response to all issues, with critical ones handled as quickly as possible.

*Choose one.*

**4.** Why list known limits in the proposal?

- A. To lower the price, because every gap listed takes something off the monthly fee.
- B. Because the law requires a list of ten.
- C. So the client knows what isn't covered and isn't surprised later.
- D. To scare the client into buying more.

*Choose one.*

**5.** A hospital's crown jewel is most likely what?

- A. Patient records and the systems that keep care running.
- B. The guest Wi-Fi.
- C. The car park barrier.
- D. The public website's colours.

*Choose one.*

**6.** How should the monthly operating cost in the proposal be worked out?

- A. From a guess.
- B. From the price a competitor charges.
- C. From measured usage: model calls in gateway logs plus platform costs.
- D. From the number of steps in the bootcamp.

*Choose one.*

**7.** The cross-tenant suite fails for the third tenant. What does the rubric do?

- A. Deducts a few marks from that step but lets the rest of the milestone pass.
- B. A cross-tenant leak fails the milestone, whatever else passed.
- C. Ignores it if Valmora is fine.
- D. Gives extra time.

*Choose one.*

**8.** Why does the capstone repeat the whole loop for a new sector?

- A. To make the bootcamp longer.
- B. To show the skills transfer and aren't tied to the worked example.
- C. Because Valmora's lab is broken by then, so a fresh company is needed to finish.
- D. To test the grader.

*Choose one.*

**9.** Who sets the price and the promises in the proposal?

- A. The agent sets them from market data.
- B. The client sets them.
- C. The bootcamp sets a fixed price.
- D. You do; the agent only checks the numbers.

*Choose one.*

**10.** Which piece of capstone evidence best shows Sentinel works for the new client?

- A. A screenshot of Sentinel's logo.
- B. The number of files and commits in the fork, showing how much work went into it.
- C. The model's version number.
- D. The timed drill with Sentinel's cases, approvals and timings.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** A second tenant is the product test. A is wrong: cost isn't the reason. B is wrong: not true. C is wrong: the design call is yours. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

2. **C.** Running for real needs more than passing tests. A is wrong: incomplete. B is wrong: incomplete. D is wrong: irrelevant. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).

3. **A.** A service level must be measurable. B is wrong: not measurable. C is wrong: not a promise. D is wrong: not measurable. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

4. **C.** Honest limits build trust. A is wrong: not the purpose. B is wrong: no such law. D is wrong: not the purpose. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

5. **A.** Rank risks against what matters most. B is wrong: low value. C is wrong: low value. D is wrong: irrelevant. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

6. **C.** Evidence-based costing. A is wrong: guesses fail. B is wrong: price isn't cost. D is wrong: unrelated. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

7. **B.** Zero leaks is a must-pass row of Sentinel's scorecard. A is wrong: it's a fail, not a deduction. C is wrong: every tenant counts. D is wrong: the rule is fixed. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

8. **B.** Transfer is the proof of learning. A is wrong: not the purpose. C is wrong: it isn't. D is wrong: not the purpose. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

9. **D.** Business decisions are yours to make and defend. A is wrong: The agent challenges, never decides. B is wrong: they negotiate; you propose. C is wrong: no fixed price. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/).

10. **D.** Behaviour under a drill is the proof. A is wrong: irrelevant. B is wrong: irrelevant. C is wrong: irrelevant. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

</details>

## Submission checklist

- [ ] **Network and lab:** designed and running.
- [ ] **Red team:** findings fixed, tested and detected.
- [ ] **ARTEX readiness:** the scorecard from docs/the-adversary.md, every behaviour detected, blocked or a dated gap.
- [ ] **Second tenant:** Sentinel serving it, three-tenant suite passing.
- [ ] **Drill:** timed incident end to end.
- [ ] **Handover:** report, production-readiness assessment and one-page proposal.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-33-done` and pushed to your fork.

## References

- [SUBMITTING.md: the capstone rubric](../SUBMITTING.md)
- [Sentinel's architecture](../docs/sentinel-architecture.md)

---

[← Step 32](../step-32-incident-response-and-governance/README.md) · [Roadmap](../README.md#roadmap) · [Step 34 →](../step-34-know-the-exams/README.md)
