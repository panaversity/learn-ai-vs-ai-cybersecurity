# Step 20: Endpoints

Desktops and laptops are where staff click, where malware lands and where an attacker's foothold usually begins. You give Valmora's endpoints logging and response, limit what programs may run, and set the standard for encrypting their disks. Then you run a harmless, known test payload on a lab desktop and make sure it is caught, using Atomic Red Team, the standard safe way to test detections.

> 🏦 **Valmora's ask:** A teller clicked a link last month; nothing happened, as far as anyone knows. Farah wants to know next time, within minutes, and to stop the program that shouldn't run before it does harm.

> 🎓 **In a class?** This step is part of **class 17 of 26** at the beginner pace, or **class 10 of 15** (with steps 21 and 22) at the faster pace. Open the [class 10 workspace](../docs/classes/class-10.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** AI-built ransomware kits were sold to people with little skill in 2025 ([Anthropic](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)). The defence is on the endpoint: catch the behaviour, not the exact file.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Wazuh documentation](https://documentation.wazuh.com/current/index.html): the endpoint agent and its detection rules
- [auditd, the Linux audit system](https://man7.org/linux/man-pages/man8/auditd.8.html): process and file events on Linux, read by the Wazuh agent
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team): safe, known test actions mapped to ATT&CK
- [MITRE ATT&CK](https://attack.mitre.org/): the techniques your detections should catch

## Why this step matters

The endpoint is where most attacks begin and where behaviour gives an attacker away: a document spawning a shell, a program reaching out to an unknown address. Endpoint detection and response watches for the behaviour, not a known file, so it catches new attacks too. Application allowlisting stops what shouldn't run at all, and disk encryption protects a lost laptop. Atomic Red Team lets you test detections safely, without real malware.

## What you will learn

- How endpoint detection and response watches behaviour, not just known files
- How application allowlisting stops unapproved programs
- Why full-disk encryption matters for a lost or stolen device
- How to test detections safely with Atomic Red Team

## What you will build

Wazuh agents with endpoint rules and auditd on the staff desktops; application allowlisting that blocks an unapproved binary; a disk-encryption standard for staff laptops, checked on your own computer; and a set of Atomic Red Team tests mapped to ATT&CK, each either caught (with the rule) or noted as a gap to close.

## Key concepts

- **EDR:** endpoint detection and response: watching each device's behaviour and acting on it
- **Behaviour-based detection:** catching what a program does (spawning a shell, odd network calls) rather than a known file
- **Application allowlisting:** only approved programs may run; everything else is blocked
- **Atomic Red Team:** a library of small, safe, known test actions, each mapped to an ATT&CK technique

## Prerequisites

- [Step 19](../step-19-segmentation-and-zero-trust/README.md) finished and tagged `step-19-done`.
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

A harmless test payload run on a lab desktop raises an alert and a Sentinel case within minutes; an unapproved binary won't run; your disk-encryption standard is written and your own computer's status checked; and each Atomic test is either caught or logged as a detection gap with a plan.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Wazuh agent, auditd | on each desktop, preinstalled; rules in files |
| Atomic Red Team | its test definitions are in /opt/atomic-red-team on each desktop; your agent reads a test's YAML and runs its shell command, safe tests only |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Only Atomic Red Team's known-safe test actions are run, on lab desktops only; no real malware, ever.
- Every test maps to an ATT&CK technique and ends in a rule or a recorded gap.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 20 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-20-endpoints/README.md first. Start step-20-endpoints/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Do you run application allowlisting in audit mode or enforce it, and where?** Enforcing can block a tool staff need; audit mode only warns. Decide where you enforce and where you watch first. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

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

### Evidence to commit

- Agents and rules on the desktops, with a baseline
- The test payload caught, with timing and a Sentinel case
- Allowlisting shown blocking or logging
- The disk-encryption standard and your computer's status
- The Atomic Red Team results in `FINDINGS.md`

## Testing targets

- A safe test payload raises an alert within minutes.
- An unapproved binary is blocked or logged as your design call says.
- Each Atomic test is caught or recorded as a gap.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why does behaviour-based detection catch new malware that signature-based detection misses?

- A. It scans faster.
- B. It uses more memory.
- C. It watches what a program does, not whether the file is already known.
- D. It blocks every new file by default until someone approves it by hand.

*Choose one.*

**2.** What does Atomic Red Team let a defender do safely?

- A. Download real ransomware samples and run them on a test laptop to see what is caught.
- B. Run small, known-safe test actions mapped to ATT&CK to check detections.
- C. Attack another company's endpoints.
- D. Disable the antivirus to see what happens.

*Choose one.*

**3.** Application allowlisting in audit mode does what?

- A. Blocks everything that isn't listed immediately, and logs each block.
- B. Logs programs that would be blocked, without stopping them yet.
- C. Encrypts the disk.
- D. Scans files for signatures.

*Choose one.*

**4.** Full-disk encryption protects against which of these?

- A. Malware on a running, unlocked machine.
- B. A phishing email.
- C. A stolen or imaged disk.
- D. A weak web password.

*Choose one.*

**5.** A test payload runs but nothing alerts. What is the right next step?

- A. Call the endpoint secure.
- B. Delete the audit logs.
- C. Run a more dangerous payload until something raises an alert.
- D. Write the rule, then rerun the test to confirm it fires.

*Choose one.*

**6.** Which event is the clearest sign of trouble on a desktop?

- A. A browser opening a web page the user typed the address for.
- B. A document process spawning a command shell.
- C. A text editor saving a file.
- D. The clock syncing over NTP.

*Choose one.*

**7.** Why is the endpoint where most attacks begin?

- A. It's where people click, open documents and run programs.
- B. It has the fastest processor.
- C. It stores all of the company's data, so attackers go there first.
- D. It has no firewall.

*Choose one.*

**8.** What does EDR add over plain antivirus?

- A. It only scans on a schedule.
- B. It replaces the firewall.
- C. It records behaviour so responders can investigate and act.
- D. It encrypts the disk.

*Choose one.*

**9.** Why map each Atomic test to an ATT&CK technique?

- A. So you can see which attacker behaviours you can and can't detect.
- B. So the tests run faster.
- C. Because mapping to ATT&CK is legally required for banks in most countries.
- D. So the payload is more dangerous.

*Choose one.*

**10.** An attacker's downloaded tool is blocked before it runs. Which control did that?

- A. Disk encryption.
- B. The web firewall.
- C. The password policy.
- D. Application allowlisting.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** New files have no signature, but their behaviour still gives them away. A is wrong: speed isn't the point. B is wrong: memory isn't the point. D is wrong: that would block normal work. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

2. **B.** Safe, known tests exercise detections without real malware. A is wrong: never real malware. C is wrong: only your own lab. D is wrong: that's not a test, it's a risk. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team).

3. **B.** Audit mode warns first, so you find what staff legitimately run. A is wrong: that's enforce mode. C is wrong: unrelated. D is wrong: that's antivirus. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team).

4. **C.** Encryption protects data at rest, not a live unlocked session. A is wrong: once unlocked, the data is readable. B is wrong: unrelated. D is wrong: unrelated. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

5. **D.** A gap is closed by a rule and a re-test. A is wrong: silence isn't safety. B is wrong: never delete evidence. C is wrong: escalating risk isn't the lesson. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team).

6. **B.** Office documents don't normally launch shells; that's a known technique. A is wrong: normal. C is wrong: normal. D is wrong: normal. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

7. **A.** Human action on the endpoint is the common entry point. B is wrong: speed isn't it. C is wrong: servers hold the data. D is wrong: endpoints can have firewalls too. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

8. **C.** Detection and response, with the events to investigate. A is wrong: EDR watches continuously. B is wrong: it isn't a firewall. D is wrong: it isn't encryption. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Wazuh documentation](https://documentation.wazuh.com/current/index.html).

9. **A.** ATT&CK gives a coverage map of techniques. B is wrong: speed isn't it. C is wrong: not a legal requirement. D is wrong: tests stay safe. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

10. **D.** Allowlisting stops unapproved programs from running. A is wrong: encryption protects data at rest. B is wrong: the web firewall is for web traffic. C is wrong: passwords aren't it. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team).

</details>

## Submission checklist

- [ ] **Detection:** agents, auditd and rules on the desktops, with a baseline.
- [ ] **Caught:** a safe test payload alerts, as a Sentinel case.
- [ ] **Allowlisting:** unapproved programs blocked or logged.
- [ ] **Encryption:** a disk-encryption standard, with your own computer's status checked.
- [ ] **Coverage:** an Atomic Red Team set, each caught or a recorded gap.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-20-done` and pushed to your fork.

## References

- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team)
- [Wazuh documentation](https://documentation.wazuh.com/current/index.html)
- [The loop](../docs/the-loop.md)

---

[← Step 19](../step-19-segmentation-and-zero-trust/README.md) · [Roadmap](../README.md#roadmap) · [Step 21 →](../step-21-email-cloud-and-supply-chain/README.md)
