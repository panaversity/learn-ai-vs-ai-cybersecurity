# Student Guide

For learners taking **AI vs. AI** in a class. Two pages, two jobs: this page, once, at the start of the semester; then [Your class, week by week](classes/README.md), every week.

## Start here, at the start of the semester

1. **Read the [README](../README.md),** [ETHICS.md](../ETHICS.md) and [Safety and scope](safety-and-scope.md). This bootcamp teaches attacks; the rails are what make that legal and safe.
2. **Set up your computer** before class 1 ([Set up your computer](set-up-your-computer.md)): Docker, WSL2 on Windows, your fork cloned, and your agent opened on your fork's folder. Claude Code and OpenCode are equal partners, and you set up both in Step 00 (without a paid Claude plan, OpenCode alone is enough). Step 00's instructions 1 to 5 download several gigabytes, so do them at home on a good connection.
   ⚠️ Read [Claude may switch models while you work](when-claude-switches-models.md) too: its safety checks sometimes flag allowed security work, and this page says what to do. [Set up OpenCode](set-up-opencode.md) too: you may use it for every step, and we recommend it as the best agent for the security work ([why](set-up-opencode.md#why-opencode-is-our-pick-for-security-work)).
3. **Bring to every class:** your laptop charged, the lab images already pulled, and your fork synced (**Sync fork**, then **Pull origin**).
4. **Know how a class runs:** 15 minutes of explanation with AI closed, then you build: each step in its own thread, every command approved and explained, your design call committed first. You finish at home ([semester edition](semester-edition.md)).
5. **Know how you are graded:** per step out of 10 against the public rubric, seven recorded defences, an AI-closed check each milestone, and the rails, which fail the bootcamp if broken ([SUBMITTING.md](../SUBMITTING.md)).
6. **Get help** in an [issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues), never with a secret or anything from a real system.

## Choose your pace

**Most learners should take the [26-class beginner pace](semester-edition.md#which-pace-to-choose).** The 15-class pace is for people who already work with networks or write software. The steps, the grading and the exams are the same. The list below uses the 15-class numbers; the [beginner timetable](semester-edition.md#the-beginner-pace-26-classes) shows which workspace to open for each of the 26 classes.

## The classes

### Class 1: Networks, packets and Cisco IOS

Steps 00, 01. [Workspace](classes/class-01.md).

### Class 2: Address plan, subnetting and switching

Steps 02, 03. [Workspace](classes/class-02.md).

### Class 3: Wireless, network access and routing

Steps 04, 05. [Workspace](classes/class-03.md).

### Class 4: Network services and security, and the network as code

Steps 06, 07. [Workspace](classes/class-04.md).

### Class 5: Troubleshooting lab: Milestone 1 defence

Steps 08. [Workspace](classes/class-05.md). Submit milestone 1 after it.

### Class 6: TypeScript, Zod and Sentinel's MCP server

Steps 09, 10. [Workspace](classes/class-06.md).

### Class 7: Companies and records, a worker that wakes, and the bank's lab started

Steps 11, 12, 13. [Workspace](classes/class-07.md).

### Class 8: Sentinel goes live, the threat model, recon and web attacks

Steps 14, 15, 16. [Workspace](classes/class-08.md). Submit milestone 2 after it.

### Class 9: Passwords and the directory, the report, and segmentation

Steps 17, 18, 19. [Workspace](classes/class-09.md). Submit milestone 3 after it.

### Class 10: Endpoints, email and cloud, and detection

Steps 20, 21, 22. [Workspace](classes/class-10.md). Submit milestone 4 after it.

### Class 11: Valmora's AI worker, prompt injection and poisoning

Steps 23, 24, 25. [Workspace](classes/class-11.md).

### Class 12: AI in production and the AI red team

Steps 26, 27. [Workspace](classes/class-12.md). Submit milestone 5 after it.

### Class 13: The bank robbery pattern

Steps 28, 29, 30. [Workspace](classes/class-13.md). Submit milestone 6 after it.

### Class 14: Sentinel's night shift, incident response and governance

Steps 31, 32. [Workspace](classes/class-14.md).

### Class 15: Capstone defences

Steps 33. [Workspace](classes/class-15.md). Submit milestone 7 after it.

### After the last class

Steps 34 to 36 at home: know the exams, revise your weak domains, sit the timed mocks, then PCCD-F. A pass on Paper N is your signal to book CCNA, and on Paper S to book SecAI+ ([PCCD-F exam guide](pccd-f-exam-guide.md)).

## Words you'll hear

| Word | Meaning |
| --- | --- |
| Scope | The written list of what you may test: only your own lab ([SCOPE.md](../SCOPE.md)) |
| Rail | A rule that is fixed: you explain it, never change it |
| The loop | Find, attack, fix, prove with a test, detect with a rule ([the loop](the-loop.md)) |
| Sentinel | The security AI Worker you build, which watches Valmora around the clock |
| Raider | An AI agent you build, playing a fast attacker against your own lab, held by the scope guard |
| AI-closed | You name each command and read each result yourself; your agent only runs the command |
| Design call | A decision that is yours: you choose first and commit it, then your agent argues against it |
| Tenant | One company served by Sentinel; one company's data must never reach another's |
| SOC | Security Operations Center: the team that watches a company's systems around the clock ([the SOC](the-soc.md)) |
| Red team, blue team, purple team | The attackers (with permission), the defenders, and both working together to improve the defence ([more](the-soc.md#red-blue-and-purple-teams)) |
| SIEM | A system that gathers logs and alerts from every machine in one place (Wazuh here) |
| Detection rule | A rule that spots an attack in logs or traffic (Sigma, Suricata) |

---

[Back to the README](../README.md)
