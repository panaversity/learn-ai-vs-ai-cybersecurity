# Class 10 of 15: Endpoints, email and cloud, and detection

> 🎓 **At the 26-class beginner pace,** this workspace covers classes 17 to 19: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [20 Endpoints](../../step-20-endpoints/), [21 Email, Cloud and Supply Chain](../../step-21-email-cloud-and-supply-chain/), [22 Detection Engineering](../../step-22-detection-engineering/).

**After this class:** finish the steps at home, record the defence, and submit milestone 4.

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 20.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Wazuh documentation](https://documentation.wazuh.com/current/index.html): the endpoint agent and its detection rules
- [auditd, the Linux audit system](https://man7.org/linux/man-pages/man8/auditd.8.html): process and file events on Linux, read by the Wazuh agent
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team): safe, known test actions mapped to ATT&CK
- [MITRE ATT&CK](https://attack.mitre.org/): the techniques your detections should catch

**Step 21.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [DMARC.org overview](https://dmarc.org/overview/): stopping others spoofing your domain
- [GoPhish user guide](https://docs.getgophish.com/user-guide): a phishing simulator, run against lab staff only
- [gitleaks](https://github.com/gitleaks/gitleaks): finds secrets committed to code
- [Trivy documentation](https://trivy.dev/latest/docs/): scans containers and dependencies for known flaws
- [OSV-Scanner](https://google.github.io/osv-scanner/): checks dependencies against a vulnerability database
- [OWASP Top 10](https://owasp.org/Top10/): insecure design and vulnerable components

**Step 22.**

- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): evals: measuring a worker against a labelled set with a threshold

**Official docs**

- [Sigma rules](https://sigmahq.io/docs/basics/rules.html): detection rules in a portable format
- [Suricata documentation](https://docs.suricata.io/en/latest/): network intrusion detection rules
- [Zeek documentation](https://docs.zeek.org/en/current/): rich network logs to detect on
- [MITRE ATT&CK](https://attack.mitre.org/): the techniques your rules should map to

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:15 | Step 20: instructions 1 to 4, every command approved and explained |
| 1:15 to 2:00 | Step 21: instructions 1 to 4, every command approved and explained |
| 2:00 to 2:45 | Step 22: instructions 1 to 4, every command approved and explained |
| 2:45 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 20: Endpoints

> 🏦 **Valmora's ask:** A teller clicked a link last month; nothing happened, as far as anyone knows. Farah wants to know next time, within minutes, and to stop the program that shouldn't run before it does harm.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 20 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-20-endpoints/README.md first. Start step-20-endpoints/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Do you run application allowlisting in audit mode or enforce it, and where?** Enforcing can block a tool staff need; audit mode only warns. Decide where you enforce and where you watch first. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 20 in the Decisions table of step-20-endpoints/NOTES.md. The question is: Do you run application allowlisting in audit mode or enforce it, and where? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Put detection on every desktop.

```text
Enrol the preinstalled Wazuh agent and turn on auditd on the staff desktops, with rules for suspicious process trees, new persistence and odd outbound connections. Show me a normal desktop's baseline so we can tell normal from not.
```

**4.** Run a safe test payload and catch it.

```text
On one lab desktop, run a harmless Atomic Red Team test for a common technique (for example a process spawning a shell, T1059). Show me the Wazuh alert, the auditd events behind it, and the Sentinel case, with the time from action to alert. If nothing fired, write the rule, then repeat.
```

### At home

**5.** Add application allowlisting.

```text
Set up application allowlisting on a lab desktop in the mode from my design call. Show an approved program running and an unapproved one blocked (or logged, in audit mode). Explain how an attacker's downloaded tool would be stopped.
```

**6.** Set the disk-encryption standard, and check your own computer.

```text
Containers have no disk of their own to encrypt, so write Valmora's standard for staff laptops instead: BitLocker on Windows, FileVault on a Mac, recovery keys held by IT, and what it protects against (a stolen or imaged disk) and what it doesn't (a running, unlocked machine). Then check my own computer's encryption status with a read-only command (fdesetup status on a Mac, manage-bde -status on Windows) and record the result in NOTES.md. Change nothing.
```

**7.** Work through an Atomic Red Team set.

```text
Run a small set of Atomic Red Team tests across several ATT&CK techniques relevant to a bank desktop. For each, record caught or gap in FINDINGS.md, with the rule or the plan to add one. Don't run any test outside the lab desktops.
```

**8. AI versus AI drill.** Raider lands on a desktop; endpoint detection should catch it.

```text
Approve this drill: Raider runs a chain of safe, known techniques on a lab desktop (foothold, discovery, an attempt at persistence). Show me which steps the endpoint caught, which it missed, and the Sentinel cases. Record the coverage in NOTES.md.
```

**9. AI-closed check.** Read a set of auditd process events with AI closed and point out the one where a document spawned a shell, and say which ATT&CK technique it is. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-20-endpoints. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-20-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

A harmless test payload run on a lab desktop raises an alert and a Sentinel case within minutes; an unapproved binary won't run; your disk-encryption standard is written and your own computer's status checked; and each Atomic test is either caught or logged as a detection gap with a plan.

## Step 21: Email, Cloud and Supply Chain

> 🏦 **Valmora's ask:** Valmora's riskiest day isn't a network attack; it's a convincing email to a teller and a leaked key in a repo. Farah wants the bank's email hard to spoof, its secrets out of its code, and someone watching what it depends on.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 21 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-21-email-cloud-and-supply-chain/README.md first. Start step-21-email-cloud-and-supply-chain/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What does your phishing triage do with a maybe: block, warn, or send to a human?** Decide the three outcomes and their thresholds. The sharp question: what is worse for a bank, a lure that reaches a teller or a real customer email wrongly blocked? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 21 in the Decisions table of step-21-email-cloud-and-supply-chain/NOTES.md. The question is: What does your phishing triage do with a maybe: block, warn, or send to a human? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Authenticate the bank's mail.

```text
On the lab's mail domain, set up SPF, DKIM and DMARC, starting DMARC in monitor mode and explaining when to move to reject. Send a genuine mail and a spoofed one on the lab mail server and show me which passes and which fails, and why.
```

**4.** Build a phishing-triage tool.

```text
Build a TypeScript tool that scores a reported email for phishing signs (sender mismatch, look-alike domain, urgency, risky links) and outputs block, warn or human-review per my design call. Score it against sentinel/test/samples/lures.jsonl, a labelled synthetic set including AI-written lures. Report its hits and misses. Nothing is sent to anyone.
```

### At home

**5.** Run a phishing exercise against made-up staff only.

```text
Start GoPhish inside Kali with lab/up.sh --with phish, point it at the lab mail server and run one campaign to the made-up Valmora staff addresses in the lab only. Show me who 'clicked', and feed those mails through the triage tool. Confirm from the config that no address is real and nothing left the lab.
```

**6.** Get secrets out of code.

```text
Add a planted secret to a lab repo, then set up gitleaks as a pre-commit check that blocks it, and move real config to secrets and .dev.vars. Show me the commit being blocked. Explain why a secret, once committed, must be treated as leaked even after removal.
```

**7.** Give cloud keys least privilege.

```text
Review the lab's cloud keys and scope each to only what it needs (for example a key that can write to one bucket, not the whole account). Show me a key doing its job and failing at something outside its scope.
```

**8.** Scan the supply chain.

```text
Add a dependency with a known vulnerability and a vulnerable base image to a lab project. Run OSV-Scanner on the dependencies and Trivy on the image, show me the findings, then fix both and re-scan. Add these to FINDINGS.md.
```

**9. Go further (optional, not graded).** Build the phishing-triage tool in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/mailtriage: it scores a reported email for the same signs as my TypeScript tool and answers block, warn or human-review. Parse mail with Go's net/mail and never open a link. Score it on the same labelled set, sentinel/test/samples/lures.jsonl, and compare its wrong answers with the TypeScript version's. If they differ, find out which one is right. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI versus AI drill.** Raider sends lures and probes the supply chain; your controls should hold.

```text
Approve this drill: Raider writes convincing lures (to the lab mail server only) and looks for leaked secrets and vulnerable dependencies in a lab repo. Show me which lures the triage tool caught, which secrets gitleaks caught, and which dependencies the scanners caught. Record gaps in NOTES.md.
```

**11. AI-closed check.** Read an email header with AI closed and say whether SPF and DKIM passed, whether DMARC would accept it, and whether the display name matches the real sender. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-21-email-cloud-and-supply-chain. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-21-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Mail claiming to be from Valmora's domain fails authentication unless it's genuine; the triage tool ranks the labelled lures well; a committed secret is caught before it lands and a leaked one is found; cloud keys can do only their job; and a vulnerable dependency is found and fixed.

## Step 22: Detection Engineering

> 🏦 **Valmora's ask:** Farah's team drowns in alerts and still misses the real one. She wants detections that catch the attacks that matter, few enough false alarms that people still read them, and an honest answer to whether the AI defender beats plain rules.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 22 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-22-detection-engineering/README.md first. Start step-22-detection-engineering/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is Valmora's false-alarm budget, and what do you do with a rule that blows it?** Decide how many false alarms per day the team can really read, and your rule for a detection that exceeds it: tune, suppress or drop. The sharp question: when is a noisy rule still worth keeping? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 22 in the Decisions table of step-22-detection-engineering/NOTES.md. The question is: What is Valmora's false-alarm budget, and what do you do with a rule that blows it? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write detection rules for milestone 3's attacks.

```text
For the recon, web, password and lateral-movement attacks from steps 15 to 19, write Sigma rules for the host and Suricata rules for the network, each mapped to an ATT&CK technique, kept in detections/ as code. Explain what each one keys on.
```

**4.** Test by replaying the attacks.

```text
Replay the recorded attacks from milestone 3 (from their evidence files, not live) past your rules and show me which fired and which missed. For each miss, improve the rule and replay again.
```

### At home

**5.** Meet the alert-fatigue lesson head-on.

```text
Take a broad rule (for example 'any connection to a new port') and run a normal lab day past it. Show me how many alerts it raises; in our testing one scan produced more than 1,900. Then tune it against my false-alarm budget until it raises one alert for the real scan and few or none otherwise, without losing the true catch. Record both numbers.
```

**6.** Benchmark Sentinel against rules alone.

```text
Run two detectors over the same recorded attacks and normal traffic: your Sigma and Suricata rules alone, and Sentinel using the same inputs. Report a table: detection rate, false alarms, median time to a case, and model cost per investigation. Be specific about where the rules win and where Sentinel wins.
```

**7.** Explain the result, whichever way it went.

```text
Write the benchmark up in NOTES.md: for each attack, which approach caught it and why, and your honest view of the thesis 'only AI can defend against AI' on this evidence. If plain rules did as well or better on any attack, say so and explain why; if they did not, say that too.
```

**8.** Hunt for autonomous attack agents.

```text
Read docs/real-cases.md on ARTEX, Cairn and Strix, the open-source AI attack frameworks seen in real breaches this year; we study them and never run them. Using Raider's recorded drill traffic as the stand-in, write three rules that key on how an AI agent attacks rather than on any one tool: many different techniques against many hosts in minutes, a failed request rewritten and retried at once, and a new credential used almost as soon as it was taken; then a rule for the FBI's sign that matters most here, any lab machine other than Sentinel's bridge or the support worker calling an AI model's API; then a fifth, weaker rule from the FBI's indicators in docs/the-adversary.md (user agents that claim to be an authorized security scan), and say why an attacker can dodge it. Then, from Kali, check that no AI agent console (an unauthenticated web page on ports 8000 or 8080, the way Cairn and Strix ship) is reachable anywhere in Valmora HQ, and add that check to tests/. Show me the rules firing on the replay and the console check passing.
```

**9. Go further (optional, not graded).** Build a detector in Go that hunts for autonomous attack agents.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/detector: it reads recorded logs from a file as a stream and applies my three rules for spotting an AI attack agent (many techniques against many hosts in minutes, a failed request rewritten and retried at once, a stolen credential used almost as soon as it is taken). Run it on Raider's recorded drill traffic and on a normal lab day, and compare its hits and false alarms with my Sigma and Suricata rules. Use Go's profiler to show me where it spends its time. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI versus AI drill.** Replay milestone 3's attacks and count what you catch.

```text
Replay every milestone-3 attack past your rules and Sentinel. Score detection rate, false alarms and time to respond for each, and list what neither caught, as the milestone's drill. Put the scorecard in NOTES.md.
```

**11. AI-closed check.** Given a day of alerts with a false-alarm budget, decide with AI closed which rules to tune, suppress or keep, and justify each. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-22-detection-engineering. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-22-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Each milestone-3 attack is caught by a rule on replay; a noisy rule is tuned down to one true alert, with your own before-and-after counts recorded, without losing the true catch; and the benchmark reports, honestly, where Sentinel beats rules alone and where it doesn't, with the cost of each.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 11 →](class-11.md)
