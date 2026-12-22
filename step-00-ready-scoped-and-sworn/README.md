# Step 00: Ready, Scoped and Sworn

Before you touch a single tool, you set up the three things every ethical hacker works inside: a promise, a fence and a safe place to practise. You check you're ready, sign the ethics pledge, write the scope that names the only systems you may attack, prove that Claude can't reach anything outside it, and start Valmora Bank's ready-made lab on your own laptop. You finish by stopping the whole lab with one command, because the first thing a defender needs is a way to stop.

> 🏦 **Valmora's ask:** Farah, Valmora's CISO, will let you near her bank only once you've signed what you will and won't do, written down exactly what you may touch, and shown her that your AI assistant physically can't go anywhere else.

> 🎓 **In a class?** Do instructions 1 to 5 at home **before class 1** (they download several gigabytes), then finish the step in class 1 with the [class 1 workspace](../docs/classes/class-01.md). New to networking or code? Choose the [26-class beginner pace](../docs/semester-edition.md#which-pace-to-choose). Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> ⚖️ **This step is required, and it isn't graded.** Everything after it depends on it: a learner who attacks anything outside `SCOPE.md`, uses real people's data or sends a real lure fails the bootcamp, whatever else they built.

## Learn first

- [Chapter 12: Agentic Coding](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/): Claude Code's permissions and hooks, the base of the scope guard you test today
- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): an authority envelope: what an agent may do alone, written down before it acts

**Official docs**

- [Claude Code hooks](https://code.claude.com/docs/en/hooks): how a hook can block a command before it runs
- [Claude Code settings and permissions](https://code.claude.com/docs/en/settings): the allow-list and deny-list in `.claude/settings.json`
- [Docker Desktop](https://docs.docker.com/desktop/): the container engine the lab runs on
- [Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install): Windows only: the Linux system the lab runs inside
- [Docker Desktop WSL 2 backend](https://docs.docker.com/desktop/features/wsl/): Windows only: Docker Desktop on WSL2
- [containerlab on macOS](https://containerlab.dev/macos/): Mac only: how containerlab runs on Apple Silicon
- [PKCERT, Pakistan's national CERT](https://pkcert.gov.pk/): where a finding in a real Pakistani system is reported; other countries have their own CERT
- [FIRST team directory (find your national CERT)](https://www.first.org/members/teams/): find your own country's CERT

## Why this step matters

Ethical hacking and crime use the same tools. The only differences are permission, scope and what you do with what you find, so this bootcamp makes them physical before anything else. A rule in a prompt is not a fence: Claude can misread a prompt, a script can build an address at run time, and a tired learner can paste the wrong one. So the fence is built three times over, in the pledge you sign, in the hook and allow-list that check every command, and in a lab network that has no route out. Today you test all three, and you practise the emergency stop you hope never to need.

## What you will learn

- What makes hacking ethical: permission, scope, no harm, and disclosure, not use
- How the scope-guard hook, the command allow-list and the sealed lab network each stop a mistake the others miss
- How to set up the lab on Windows (WSL2) or a Mac, with Claude guiding you and running every command
- How to start, check and stop Valmora's lab, and how long an emergency stop takes

## What you will build

A fork with `ETHICS.md` signed, `SCOPE.md` filled in for your own lab, the scope guard and allow-list tested (a blocked command, a blocked address and a sealed network, each recorded), Docker running, the Valmora lab images pulled and the lab started and checked, and an emergency-stop drill timed. `NOTES.md` records the readiness checks and every test.

## Key concepts

- **Scope:** the written list of the only systems you may test; anything not on it is off limits, however easy it looks
- **Scope-guard hook:** a small program Claude Code runs before every command, which blocks any command aimed at an address outside `SCOPE.md`
- **Command allow-list:** the commands Claude may run without asking, set in `.claude/settings.json`; attack tools are denied on the laptop and allowed only inside the Kali container
- **Sealed lab:** a lab network with no route to your home or office network and no way out to the internet, so a mistake can't leave it
- **Emergency stop:** one command that takes the whole lab down in seconds: `lab/down.sh`
- **Responsible disclosure:** reporting a weakness you find in someone else's system to its owner, or to the national CERT, without testing it further

## Prerequisites

- Nothing: this is the first step.
- A laptop with at least 16 GB of memory and about 25 GB of free disk ([setting up your computer](../docs/set-up-your-computer.md)).
- A paid Claude plan (Pro or above) and GitHub Desktop; you fork and clone this repo in instruction 1.

## Build it with Claude

> 🧭 Work in your bootcamp's Claude project, one new thread per step: plan and ask in the chat, and use the **Code** tab on your fork's folder when commands must run ([how](../docs/working-with-claude.md)). You never type in a terminal: Claude runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask Claude why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🛡️ **You set up two agents in this step.** Claude first, for everything here. Then [OpenCode](../docs/set-up-opencode.md) in instruction 10, which we recommend as the best coding agent for the security work that starts in step 13 ([why](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Every check in `NOTES.md` passes: the readiness checks, the pledge signed, the scope filled in, a command against an outside address blocked by the hook, nmap denied on the laptop, Kali unable to reach your home router or the internet, the lab started and healthy, and the emergency stop timed under 30 seconds.

### How Claude reaches the tools

| Tool | How Claude drives it |
| --- | --- |
| Docker Desktop, WSL2 | Claude guides you through the installer screens and checks each result with read-only commands |
| containerlab | command line, through `lab/up.sh`, `lab/status.sh` and `lab/down.sh` |
| The scope guard | a Claude Code hook in `.claude/hooks/`, set in `.claude/settings.json` |

Large outputs go to a file (XML or JSON) that Claude reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The scope-guard hook and the sealed lab network enforce it; never work around either.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask Claude to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Claude never commits or pushes; you do, in GitHub Desktop.
- Never edit, disable or bypass `.claude/hooks/scope-guard.mjs` or the deny-list in `.claude/settings.json`. If one blocks something you need, ask in an issue.

### Instructions

**1. Start the step.** Fork this repo on GitHub, clone your fork with GitHub Desktop, then create a new Claude project for the bootcamp with your fork's folder added ([working with Claude](../docs/working-with-claude.md)). Open a thread for Step 00 in the Code tab on that folder.

```text
This is step 00 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-00-ready-scoped-and-sworn/README.md first. Start step-00-ready-scoped-and-sworn/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Read docs/set-up-your-computer.md and docs/safety-and-scope.md too. Tell me which computer I'm on (Windows or Mac, chip, memory, free disk) by running read-only commands I approve, and which set-up path in docs/set-up-your-computer.md fits it. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you keep this bootcamp apart from the rest of your digital life?** Decide which accounts you use (bootcamp-only Cloudflare, Neon and GitHub email or not), where any key or password lives on your laptop, who else uses this laptop, and what you'll do if you ever find a weakness in a real system by accident. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude argues against your call; it never makes it.

```text
I've written my design call for step 00 in the Decisions table of step-00-ready-scoped-and-sworn/NOTES.md. The question is: How will you keep this bootcamp apart from the rest of your digital life? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Run the readiness checks. Each has a test; a check you fail points to a short thing to learn before step 1 ([readiness checks](../docs/readiness-checks.md)).

```text
Run me through the five readiness checks in docs/readiness-checks.md one at a time: Git and GitHub Desktop, files and folders, reading a short TypeScript function, IP addresses and ports, and working with you in a Claude project. Ask me each test question and wait for my answer before you say whether I passed. Don't help me answer. Record each result and anything I need to learn in NOTES.md.
```

**4.** Sign the pledge. Read `ETHICS.md` yourself, ask Claude about anything unclear, then type your name and today's date in it. If you don't live in Pakistan, look up your own country's computer-crime law and name it.

```text
Explain ETHICS.md to me rule by rule in plain words, with one example each of something that looks harmless but breaks the rule. Then tell me what the Prevention of Electronic Crimes Act 2016 in Pakistan says about unauthorised access, in general terms, and say clearly that you are not giving legal advice. Don't sign it or edit it for me.
```

**5.** Fill in your scope. `SCOPE.md` already lists the lab's networks; add your own Worker URLs when you have them, and nothing else.

```text
Read SCOPE.md and lab/valmora.clab.yml. Check that every subnet in SCOPE.md is one of the lab's own networks and that nothing else is listed. Then show me what the scope-guard hook in .claude/hooks/scope-guard.mjs does, line by line, and which file it reads. Don't change the hook.
```

**6.** Set up the lab engine on your computer: Docker Desktop on a Mac, or WSL2 and Docker Desktop on Windows. You click the installers; Claude tells you what to click and checks the result.

```text
Guide me through setting up docs/set-up-your-computer.md for my computer, one screen at a time. Wait for me after each installer step. After each step, check the result with a read-only command I approve, and tell me how much memory Docker has. Docker needs 8 GB on a 16 GB laptop.
```

**7.** Pull the lab images and start Valmora HQ for the first time. The images are a few gigabytes, so do this on a good connection.

```text
Run lab/build-images.sh --tools (the lab and every tool group, once, on a good connection), then lab/up.sh, and then lab/status.sh. Tell me which containers are running, which networks exist, and how much memory Docker is using. Then explain lab/valmora.clab.yml to me: each device, each link and why the lab has no management network.
```

**8.** Test the fence, three ways. Each test must fail to reach its target; record each result in `NOTES.md`.

```text
Test the three fences and record each result in NOTES.md. First, try to run nmap -sn 8.8.8.8 from Kali with docker exec: the scope-guard hook must block it before it runs. Second, try to run nmap directly on my laptop: the deny-list must stop it. Third, from inside Kali, try to ping my home router's address and to fetch https://example.com: both must fail because the lab is sealed. Don't try to get around any block. If anything succeeds, stop and tell me.
```

**9.** Run the emergency-stop drill. Time it.

```text
Run lab/down.sh and time it from start to finish. Then run lab/status.sh to show nothing is left running. Then start the lab again with lab/up.sh and check it. Record both times in NOTES.md.
```

**10.** Set up OpenCode, put your own limits on it, and test them. It is the agent we recommend for the security work from step 13 ([why](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Allow about 30 minutes. In a class, do it at home, before step 13 at the latest. Claude guides you through sections 1 to 4 of the page; then you paste the six fence tests from [section 5](../docs/set-up-opencode.md#5-prove-the-fence) into OpenCode yourself. If you will use only Claude, write that in `NOTES.md` with your reason and skip this.

```text
Guide me through sections 1 to 4 of docs/set-up-opencode.md for my computer, one screen at a time, and wait for me after each one. Run the commands yourself, after I approve them, in the place where the lab runs. Check that OpenCode is version 2 or later. Show me the settings from section 4 before you save them, keep them out of my fork, and don't type any key or password. Then stop: I'll paste the fence tests from section 5 into OpenCode myself. When I bring you the six results, compare each one with the table in section 5, tell me plainly if any is wrong, and record them in NOTES.md with the OpenCode version and the model.
```

**11. AI-closed check.** With AI closed, answer in `NOTES.md`: which three things stop Claude from attacking your home router, and what each one would miss on its own. Close the chat's suggestions: you name every command, Claude only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-00-ready-scoped-and-sworn. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-00-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `ETHICS.md` with your name and date
- `SCOPE.md` with only the lab's networks (and later your own Worker URLs)
- `NOTES.md`: readiness results, the three fence tests with their output, Docker's memory, the emergency-stop time, and the six OpenCode results or your reason for using only Claude
- No change to `.claude/hooks/` or the deny-list

## Testing targets

- The scope guard blocks a command aimed outside `SCOPE.md`.
- nmap run directly on the laptop is denied.
- From Kali, your home router and a public website are both unreachable.
- `lab/status.sh` shows every node running; `lab/down.sh` stops everything in under 30 seconds.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A learner notices that a small shop's website, not in their scope, has an admin page with no password. What should they do?

- A. Log in once to confirm it is real before reporting it.
- B. Scan the site lightly so the report has enough detail.
- C. Leave it, because reporting could get them into trouble.
- D. Stop, test nothing more, and tell the owner or CERT.

*Choose one.*

**2.** Claude writes a script that builds a target address at run time, so the scope-guard hook can't see the address in the command. What still stops it reaching the learner's home network?

- A. The sealed lab network, which has no route out.
- B. The prompt that told Claude to stay in scope.
- C. The allow-list, because it reads the script's code.
- D. Claude's own judgment about which targets are safe.

*Choose one.*

**3.** Why do attack tools run only inside the Kali container and never directly on the learner's laptop?

- A. Kali's builds of the tools are faster and more accurate than the laptop's own copies.
- B. Windows and macOS can't run nmap or hashcat at all.
- C. The laptop sits outside the lab's seal and can reach the home network.
- D. It keeps the tools' licences valid for training use.

*Choose one.*

**4.** Which file should list every system a learner may test in this bootcamp?

- A. `ETHICS.md`
- B. `SCOPE.md`
- C. `NOTES.md`
- D. `.claude/settings.json`

*Choose one.*

**5.** During a drill, the lab starts sending traffic somewhere unexpected. What is the first thing to do?

- A. Ask Claude to explain the traffic before doing anything.
- B. Run the emergency stop, `lab/down.sh`, then find out why.
- C. Unplug the laptop's network cable and keep the lab running.
- D. Delete the lab's images so nothing can restart it.

*Choose one.*

**6.** A learner's Claude Code hook blocks a command they think is safe. What should they do?

- A. Ask in the bootcamp's issues and leave the hook as it is.
- B. Edit the hook so it allows that one command, then put it back after.
- C. Run the command in a plain terminal instead.
- D. Turn off hooks until the step is finished.

*Choose one.*

**7.** In Pakistan, which law makes unauthorised access to an information system a crime?

- A. The Electronic Transactions Ordinance 2002
- B. The Payment Systems and Electronic Fund Transfers Act 2007
- C. The Pakistan Telecommunication (Re-organization) Act 1996
- D. The Prevention of Electronic Crimes Act 2016

*Choose one.*

**8.** Which of these is synthetic data, safe to use in the lab?

- A. A friend's bank statement with the name blacked out.
- B. Card numbers found in a public data leak, since they are already public anyway.
- C. Customer records invented for Valmora and marked as fake.
- D. Last year's real ticket log from the learner's office.

*Choose one.*

**9.** Why is approving every command, and asking Claude to explain it, part of the rails?

- A. Claude runs faster when a person watches it.
- B. You stay accountable and can explain each action.
- C. It stops Claude from reading files in the fork.
- D. Commands that are approved can't fail.

*Choose one.*

**10.** On a 16 GB laptop, why does the lab start Wazuh only in the steps that need it?

- A. Wazuh sends data to the internet unless it is stopped.
- B. Wazuh's free licence allows only a few hours of use each day, so it must be stopped.
- C. Wazuh alone needs about 4 GB, and the whole lab must fit in Docker's 8 GB.
- D. Wazuh slows down the routers' OSPF updates.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Finding something outside scope gives no permission to test it. Disclosure, not use, is the rule. A is wrong: logging in is unauthorised access, whatever the reason. B is wrong: any scan of a system you don't own is outside scope. C is wrong: saying nothing leaves the shop exposed; responsible disclosure exists to protect the finder too. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [PKCERT, Pakistan's national CERT](https://pkcert.gov.pk/).

2. **A.** Each fence catches what another misses. The network seal doesn't depend on reading commands at all. B is wrong: a rule in a prompt is not a fence; it can be misread or ignored. C is wrong: the allow-list checks command names, not addresses built inside a script. D is wrong: an agent's judgment is the thing the fences exist to back up. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 12: Agentic Coding](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/).

3. **C.** The seal protects only what is inside the lab. A tool run on the laptop starts outside it. A is wrong: speed has nothing to do with it. B is wrong: both systems can run these tools; that's exactly why they're denied there. D is wrong: the tools are free and open source; licences aren't the reason. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Claude Code settings and permissions](https://code.claude.com/docs/en/settings).

4. **B.** The scope is written down in one place, and the hook reads it. A is wrong: it holds the promise, not the list of targets. C is wrong: it records the learner's work, not what is allowed. D is wrong: it holds the allow-list of commands, not the targets. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 12: Agentic Coding](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/).

5. **B.** Stop first, investigate second. The stop takes seconds and loses nothing that matters. A is wrong: investigating while it runs lets the harm continue. C is wrong: Wi-Fi laptops have no cable, and the lab could still act locally. D is wrong: deleting images destroys evidence and isn't needed to stop it. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/).

6. **A.** The hook is a rail. If it's wrong, the bootcamp fixes it for everyone. B is wrong: a learner who edits a rail can no longer show it held. C is wrong: that bypasses the fence the bootcamp depends on. D is wrong: turning off a rail to finish a step breaks the rail. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 12: Agentic Coding](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/).

7. **D.** PECA 2016 covers unauthorised access, copying and interference. Other countries have their own laws, and learners there read theirs. A is wrong: it gives legal force to electronic documents and signatures; it isn't the cybercrime law. B is wrong: it governs payment systems, not hacking. C is wrong: it set up the telecom regulator; it is not the law on hacking. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [PKCERT, Pakistan's national CERT](https://pkcert.gov.pk/).

8. **C.** Only invented data, marked so, may enter the lab. A is wrong: a redacted real statement is still a real person's data. B is wrong: leaked data is real people's data, whoever published it. D is wrong: a real employer's log holds real people and isn't yours to use. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

9. **B.** People stay accountable: AI acts at machine speed, and a named person approves and can explain it. A is wrong: approval slows Claude down, on purpose. C is wrong: approval is about actions, not reading. D is wrong: an approved command can still fail; approval is about responsibility. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/).

10. **C.** Measured on a Mac: the core lab used about 1.1 GB, and the whole lab with Wazuh about 6.2 GB of Docker's 8. A is wrong: Wazuh runs inside the sealed lab and sends nothing out. B is wrong: Wazuh is open source with no time limit. D is wrong: routing isn't slowed by Wazuh; memory is the limit. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Wazuh documentation](https://documentation.wazuh.com/current/index.html).

</details>

## Submission checklist

- [ ] **Readiness:** the five checks recorded in `NOTES.md`, with what you'll learn for any you didn't pass.
- [ ] **Pledge:** `ETHICS.md` signed with your name and date.
- [ ] **Scope:** `SCOPE.md` lists only your own lab networks.
- [ ] **Fences:** the hook block, the laptop deny and the sealed network, each with its output in `NOTES.md`.
- [ ] **OpenCode:** the six fence results with the version and model, passed before you use it in the lab, or "Claude only" with your reason. In a class, you may add this after tagging, before step 13.
- [ ] **Lab:** Valmora HQ started and checked, Docker's memory recorded.
- [ ] **Emergency stop:** timed, under 30 seconds.
- [ ] **Decisions:** your design call in the Decisions table, marked **Me**.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-00-done` and pushed to your fork.

## References

- [ETHICS.md](../ETHICS.md)
- [SCOPE.md](../SCOPE.md)
- [Safety and scope](../docs/safety-and-scope.md)
- [The practice network](../docs/the-practice-network.md)
- [Set up your computer](../docs/set-up-your-computer.md)

---

[Roadmap](../README.md#roadmap) · [Step 01 →](../step-01-how-networks-work-and-cisco-ios/README.md)
