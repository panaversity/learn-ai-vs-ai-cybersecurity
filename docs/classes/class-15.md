# Class 15 of 15: Capstone defences

> 🎓 **At the 26-class beginner pace,** this workspace covers class 26: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [33 Capstone: Secure Another Company](../../step-33-capstone-secure-another-company/).

**After this class:** finish the steps at home, record the defence, and submit milestone 7.

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 33.**

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): the authority envelope you set for a new client
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): governance and data protection for the client
- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): the evidence that Sentinel works for them

**Official docs**

- [MITRE ATT&CK](https://attack.mitre.org/): the new sector's likely attacks
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): the client's control map
- [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final): the report
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): the AI risk section of your assessment

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 2:45 | Step 33: instructions 1 to 4, every command approved and explained |
| 2:45 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 33: Capstone: Secure Another Company

> 🏦 **Valmora's ask:** Farah has referred you to a friend who runs a hospital group. The hospital wants what Valmora has: a network that holds, a 24/7 AI defender, and a proposal it can take to its board.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 33 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-33-capstone-secure-another-company/README.md first. Start step-33-capstone-secure-another-company/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which sector does your capstone serve, and what is its crown jewel?** Choose the sector (a hospital by default) and name the one thing an attacker would most want there. Everything else in your capstone is ranked against it. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

The new company's lab runs; its top attacks were found and fixed with tests and detections; Sentinel serves it with the cross-tenant suite passing; the timed drill ran end to end; and a non-technical board member could read the proposal and decide.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md)
