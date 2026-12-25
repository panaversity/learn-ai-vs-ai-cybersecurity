# Step 32: Incident Response and Governance

You run a live incident on Valmora HQ from the first alert to the last report: the kill switch that turns off the app while branches keep working, isolating machines, capturing memory and disk with a chain of custody, notifying the regulator, the police and customers, and the post-mortem. Then you face the auditor: Valmora's controls mapped to ISO 27001, NIST CSF 2.0 and your country's banking regulator (the State Bank of Pakistan's framework as the worked example), a risk register, and a questionnaire answered with evidence.

> 🏦 **Valmora's ask:** When the rival bank was robbed, it took them three days to say what happened. Farah wants Valmora to know in an hour, tell the regulator on time, and show any auditor, with evidence, that the bank's controls work.

> 🎓 **In a class?** This step is part of **class 25 of 26** at the beginner pace, or **class 14 of 15** (with step 31) at the faster pace. Open the [class 14 workspace](../docs/classes/class-14.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security), SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🌙 **Milestone 7: respond, govern and prove it.** Sentinel works the night shift, you run an incident end to end and answer an auditor, and the capstone takes everything to a second company. Every case in the bootcamp ends in a response; this milestone is where you prove yours ([Sentinel's scorecard](../docs/sentinel-architecture.md#the-scorecard)).

## Learn first

- [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/): handling an incident and running the post-mortem
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): the first hour after data goes where it should not

**Official docs**

- [NIST SP 800-61r3: incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final): incident response, NIST SP 800-61r3
- [Velociraptor documentation](https://docs.velociraptor.app/): capturing evidence from machines
- [TheHive documentation](https://docs.strangebee.com/): Go further: a dedicated case-management server
- [MISP documentation](https://www.misp-project.org/documentation/): its JSON event format, which you export indicators in
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): the framework you map controls to
- [ISO/IEC 27001](https://www.iso.org/standard/27001): the security management standard
- [State Bank of Pakistan: Enterprise Technology Governance and Risk Management Framework](https://www.sbp.org.pk/bprd/2017/C5.htm): the worked example: the State Bank of Pakistan's technology risk framework

## Why this step matters

Every case in this bootcamp ends with a response, and the response is where reputations are won or lost. A good one stops the harm fast, keeps evidence usable, tells the right people on time and learns without blame. Stopping early can be right even before you know everything: in December 2026, Bank of India suspended online transfers as a precaution while it investigated an attempted attack ([real cases](../docs/real-cases.md#the-december-2026-attacks-on-indias-banks)). Governance is the same discipline on a calendar: controls mapped to standards, risks in a register, and evidence ready before the auditor asks. Regulators judge banks on both.

## What you will learn

- How to run an incident: contain, preserve evidence, eradicate, recover, report
- How to capture memory and disk with a chain of custody
- Who must be told, when, and how: regulator, police, customers
- How to map controls to ISO 27001, NIST CSF 2.0 and a regulator's rules, and answer an audit with evidence

## What you will build

An incident runbook with a kill switch (app off, branches on); a timed live drill on Valmora HQ run from Sentinel's incident case, with evidence captured by Velociraptor under a chain of custody; draft notifications to the regulator, the police and customers; a blameless post-mortem; and `governance/`: a control map to ISO 27001, NIST CSF 2.0 and your regulator's framework, a risk register, and an auditor's questionnaire answered with links to evidence in your fork.

## Key concepts

- **Containment:** stopping an incident spreading while keeping evidence
- **Chain of custody:** a record of who handled evidence, when and how, so it stays usable
- **Kill switch:** a prepared way to turn off one service (the app) while the rest of the bank keeps running
- **Blameless post-mortem:** a review that finds causes in systems and processes, not in people
- **Control map:** each control linked to the standard clauses it satisfies and the evidence that proves it

## Prerequisites

- [Step 31](../step-31-sentinel-on-the-night-shift/README.md) finished and tagged `step-31-done`.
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

The drill runs from first alert to closure inside its time box, with the kill switch used, evidence captured with a chain of custody, notifications drafted on time and a post-mortem written; and every answer in the auditor's questionnaire links to real evidence in your fork.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Velociraptor | its API and command line, on lab machines only |
| MISP format | indicators exported as a MISP JSON event file; TheHive and a MISP server are a Go further |
| Sentinel | the first hour of the drill |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Notifications are drafts sent to no one.
- Evidence is captured only from lab machines.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 32 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-32-incident-response-and-governance/README.md first. Start step-32-incident-response-and-governance/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Who may press the kill switch, and when?** Name the roles and the conditions. The sharp question: what does it cost Valmora per hour if the app is off, and who carries that decision at 2 a.m.? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 32 in the Decisions table of step-32-incident-response-and-governance/NOTES.md. The question is: Who may press the kill switch, and when? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the runbook and the kill switch.

```text
Write governance/incident-runbook.md: roles, the first hour minute by minute, the kill switch from my design call (turn off the mobile app and internet banking in the lab while branches and ATMs keep working), containment options, evidence rules and who is told when. Build the kill switch in the lab and show it working.
```

**4.** Run a timed live drill.

```text
Approve this drill plan: Raider runs an attack on Valmora HQ that reaches a server. Sentinel works the first hour; I lead the response from Sentinel's incident case. Start Velociraptor with lab/up.sh --with ir. Isolate the machine, capture its memory and disk with Velociraptor, record the chain of custody, and use the kill switch if my design call says so. Keep the timeline in the incident case and export it to timeline.md.
```

**5.** Draft the notifications.

```text
Read the Hargreaves Lansdown section of docs/real-cases.md first, and docs/reading-the-wave.md on telling confirmed facts from claims, forecasts and misframings, so each notification says only what the evidence supports and never overstates what is known. Then draft the notifications this incident needs: to the regulator (my country's, with the State Bank of Pakistan as the example), to the police cybercrime unit, and to affected (synthetic) customers, each with what to say and the deadline. Mark them as drafts sent to no one.
```

**6.** Write the blameless post-mortem.

```text
Help me structure the post-mortem: timeline, what went well, what didn't, causes in systems and processes (never people), and actions with owners. I'll write the conclusions myself.
```

**7.** Map the controls and answer the auditor.

```text
Create governance/control-map.md linking each control built in this bootcamp to ISO 27001 Annex A, NIST CSF 2.0 functions and my regulator's framework, with the evidence file in my fork for each. Add a risk register. Then answer governance/auditor-questionnaire.md question by question, each answer linking to evidence. Mark any question where we have no evidence.
```

**8. AI-closed check.** Given an incident timeline with AI closed, say what should have happened in the first fifteen minutes that didn't, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-32-incident-response-and-governance. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-32-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The runbook and the kill switch shown working
- The drill timeline exported from the incident case
- Evidence captured with a chain of custody
- Draft notifications
- The post-mortem
- `governance/` with the control map, risk register and answered questionnaire

## Testing targets

- The drill closes inside its time box, with every step recorded.
- Every questionnaire answer links to evidence, or says there is none.
- The kill switch turns off the app and leaves branches working.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** During an incident, why capture a machine's memory before shutting it down?

- A. Shutting down is never allowed.
- B. Memory holds evidence (processes, keys, connections) that a shutdown destroys.
- C. Memory is faster to copy than disk.
- D. The regulator requires memory only.

*Choose one.*

**2.** What is a chain of custody?

- A. A list of attackers.
- B. The order of firewall rules.
- C. A record of who handled evidence, when and how.
- D. The approval chain for payments, showing who signed off each transfer and when.

*Choose one.*

**3.** Valmora's app is being attacked; branches are fine. What does the kill switch do?

- A. Shuts down the whole bank.
- B. Deletes the app's data.
- C. Blocks all customers' cards until the incident is over and every card is reissued.
- D. Turns off the app and internet banking while branches and ATMs keep running.

*Choose one.*

**4.** What makes a post-mortem blameless?

- A. It names no causes at all, so the report can be published without upsetting anyone.
- B. It looks for causes in systems and processes, not in individuals.
- C. It is written by the attacker.
- D. It hides mistakes.

*Choose one.*

**5.** Which framework organises security into Govern, Identify, Protect, Detect, Respond and Recover?

- A. ISO/IEC 42001
- B. MITRE ATT&CK
- C. CVSS 4.0
- D. NIST CSF 2.0

*Choose one.*

**6.** An auditor asks whether admin access is reviewed. What is the best answer?

- A. Yes, with a link to the review records as evidence.
- B. Yes, we always do that.
- C. The policy says so.
- D. Our staff are trusted.

*Choose one.*

**7.** What is a risk register?

- A. A list of employees.
- B. A log of every firewall change, with who made it, when and the ticket behind it.
- C. A list of risks with their likelihood, impact, owner and treatment.
- D. A register of insurance policies.

*Choose one.*

**8.** Why are regulator notifications drafted in advance in the runbook?

- A. Deadlines are short, and a template avoids mistakes under pressure.
- B. Regulators require identical text.
- C. So they can be sent quickly before any facts are known, and corrected later if needed.
- D. To avoid telling the regulator.

*Choose one.*

**9.** What is MISP used for?

- A. Scanning ports.
- B. Sharing threat intelligence, such as indicators of compromise.
- C. Cracking passwords.
- D. Encrypting disks across member organisations so stolen data can't be read.

*Choose one.*

**10.** In incident response, what does eradication mean?

- A. Deleting all the logs from the affected servers so the attacker's tools are gone.
- B. Turning off monitoring.
- C. Removing the attacker's access and tools from the environment.
- D. Firing the analyst.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Volatile evidence goes first. A is wrong: shutdown can be right after capture. C is wrong: speed isn't the reason. D is wrong: not the reason. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Velociraptor documentation](https://docs.velociraptor.app/).

2. **C.** It keeps evidence usable in court or review. A is wrong: unrelated. B is wrong: unrelated. D is wrong: that's maker-checker. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-61r3: incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final).

3. **D.** Contain the attacked service, keep the rest working. A is wrong: too broad. B is wrong: destroys evidence. C is wrong: unnecessary harm. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Times of Islamabad: Bank of Khyber hit by AI-driven cyberattack (18 Dec 2026)](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/).

4. **B.** Blame hides truth; systems can be fixed. A is wrong: causes are the point. C is wrong: no. D is wrong: the opposite. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/).

5. **D.** CSF 2.0 added Govern to the five earlier functions. A is wrong: that's AI management. B is wrong: that's attacker techniques. C is wrong: that's severity scoring. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

6. **A.** Answers need evidence, not assertions. B is wrong: an assertion isn't evidence. C is wrong: a policy isn't proof it happens. D is wrong: trust isn't a control. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [ISO/IEC 27001](https://www.iso.org/standard/27001).

7. **C.** It's how risk is tracked and owned. A is wrong: unrelated. B is wrong: that's a change log. D is wrong: insurance is one treatment, not the register. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [ISO/IEC 27001](https://www.iso.org/standard/27001).

8. **A.** Preparation meets deadlines accurately. B is wrong: not identical; prepared. C is wrong: facts are filled in. D is wrong: the opposite. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [State Bank of Pakistan: Enterprise Technology Governance and Risk Management Framework](https://www.sbp.org.pk/bprd/2017/C5.htm).

9. **B.** Intelligence sharing between defenders. A is wrong: that's nmap. C is wrong: that's hashcat. D is wrong: unrelated. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MISP documentation](https://www.misp-project.org/documentation/).

10. **C.** After containment comes removal, then recovery. A is wrong: destroys evidence. B is wrong: the opposite. D is wrong: blame, not eradication. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-61r3: incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final).

</details>

## Submission checklist

- [ ] **Runbook and kill switch:** written and shown working.
- [ ] **Drill:** timed, from the incident case, evidence with chain of custody.
- [ ] **Notifications:** drafts with deadlines, sent to no one.
- [ ] **Post-mortem:** blameless, with actions and owners.
- [ ] **Governance:** control map, risk register, questionnaire answered with evidence.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-32-done` and pushed to your fork.

## References

- [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [Velociraptor](https://docs.velociraptor.app/)
- [NIST CSF 2.0](https://www.nist.gov/cyberframework)
- [Reading the wave: confirmed, claimed, misframed](../docs/reading-the-wave.md)

---

[← Step 31](../step-31-sentinel-on-the-night-shift/README.md) · [Roadmap](../README.md#roadmap) · [Step 33 →](../step-33-capstone-secure-another-company/README.md)
