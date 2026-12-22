# Step 13: Valmora HQ: Start It, Map It, Harden It

Now the bank gets its servers. You start the ready-made Valmora HQ lab (a Samba directory, file, web and mail servers, Linux staff desktops and the Kali machine), map every machine and every door into it, and harden it: Linux baselines, least privilege, multi-factor sign-in for admins and a patch plan. Your first attack is the oldest one there is: a default password, which you find and then remove.

> 🏦 **Valmora's ask:** Farah inherited servers nobody has a list of. Before any testing, she wants to know what Valmora owns, what each machine exposes, and that the obvious doors are shut.

> 🎓 **In a class?** This step is part of **class 13 of 26** at the beginner pace, or **class 7 of 15** (with steps 11 and 12) at the faster pace. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity), CCNA 2 (Switching and network access), CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks): the hardening benchmarks you check against
- [Lynis](https://cisofy.com/lynis/): a free audit tool your agent runs on each server
- [Samba as an Active Directory domain controller](https://wiki.samba.org/index.php/Setting_up_Samba_as_an_Active_Directory_Domain_Controller): the directory server in the lab
- [Kali Linux in Docker](https://www.kali.org/docs/containers/official-kalilinux-docker-images/): the attacker machine
- [containerlab documentation](https://containerlab.dev/): the lab's topology file

## Why this step matters

You can't defend what you haven't listed. Most real breaches use something the owner forgot: an old server, a default password, a service nobody needed. Mapping first and hardening second is the order every security team works in, and the default password, found and removed, is the first finding in your `FINDINGS.md` and the first trip around the loop.

## What you will learn

- How to start, inspect and stop a multi-server lab
- How to build an asset list and map each machine's open services
- How to harden Linux servers against a CIS benchmark, with least privilege and admin MFA
- How the loop works: find, attack, fix, prove, detect

## What you will build

Valmora HQ's servers running beside your network; `assets.md` listing every machine, owner, purpose and exposed service; Lynis reports before and after hardening; a default password found and removed, with a test and a log rule that would catch its use; admin sign-in with MFA; and a patch plan.

## Key concepts

- **Asset inventory:** the list of everything you own and are responsible for
- **Attack surface:** every service, account and path an attacker could use to get in
- **Least privilege:** each account and service gets only the access it needs
- **Hardening:** removing what isn't needed and tightening what is, against a benchmark

## Prerequisites

- [Step 12](../step-12-a-worker-that-wakes/README.md) finished and tagged `step-12-done`.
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

Every machine is on the asset list with its services; each server's Lynis score has risen; the default password is gone, a test proves it, and a log rule would flag a login attempt with it; and admin sign-in needs a second factor.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Docker and containerlab | command line, through `lab/up.sh` and `lab/status.sh` |
| nmap | command line inside Kali only, output to XML |
| Lynis | command line inside each server, report to a file |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 13 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-13-valmora-hq-start-map-harden/README.md first. Start step-13-valmora-hq-start-map-harden/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which three hardening changes come first, and why those?** You can't do everything today. Pick three from the Lynis and CIS findings and say what risk each removes. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 13 in the Decisions table of step-13-valmora-hq-start-map-harden/NOTES.md. The question is: Which three hardening changes come first, and why those? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start the servers and see what is there.

```text
Start Valmora HQ's servers with lab/up.sh --servers. Then, from the lab's admin desktop, list every container, its networks, its addresses and what it is for, and start step-13-valmora-hq-start-map-harden/assets.md as a table: name, address, zone, purpose, owner (a synthetic name), and services.
```

**4.** Map the doors from the attacker's side.

```text
From the Kali container only, run an nmap service scan of the lab's server VLAN, written to step-13-valmora-hq-start-map-harden/evidence/servers.xml. Read the XML and add each open port and service to assets.md. Mark any service no one asked for.
```

**5.** Find the default password, then remove it: your first trip around the loop.

```text
One lab service still has a default password. Without trying passwords against anything outside the lab, check each service's documented defaults against the lab only, and tell me which one works. Then start FINDINGS.md with this finding: change it to a generated password in lab/secrets/, write a test in tests/ that fails if the default works, and write a log rule that flags any login attempt with a default user name.
```

**6.** Harden each server against a baseline.

```text
Run Lynis on each server and save the reports to evidence/. Apply the three changes from my design call, plus SSH key-only login and no root login on every server. Rerun Lynis and show me the score before and after for each one.
```

**7.** Least privilege and MFA for admins.

```text
List every account with admin rights on each server and in the Samba directory. Remove any that isn't needed. Add a second factor for SSH admin sign-in on the servers (for example TOTP through PAM) using a synthetic admin account. Show me a sign-in with and without the second factor.
```

**8.** Write the patch plan.

```text
List the packages with known security updates on each server, rank them by exposure using assets.md, and write patch-plan.md: what to patch first, how to test it, and how to roll back. Don't patch the deliberately vulnerable services yet; step 15 uses them.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-13-valmora-hq-start-map-harden. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-13-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `assets.md` and `evidence/servers.xml`
- `FINDINGS.md` with the default-password finding, test and rule
- Lynis reports before and after
- MFA sign-in shown
- `patch-plan.md`

## Testing targets

- No default password works on any lab service (`tests/default-passwords.sh`).
- Lynis scores are higher after hardening.
- Admin SSH needs a key and a second factor.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why build the asset list before testing anything?

- A. You can't defend, or scope a test of, what you don't know you own.
- B. Scanners refuse to run unless an asset list is loaded into them first.
- C. It makes the scan faster.
- D. Auditors ask for it only at year end.

*Choose one.*

**2.** An nmap scan finds a database port open on the web server's address. What is the first question?

- A. Which exploit fits it?
- B. How fast is the database?
- C. Is nmap's result wrong?
- D. Does anything need it open there?

*Choose one.*

**3.** Which change best applies least privilege to a file server's service account?

- A. Make it a domain admin so it never fails on a share it hasn't been given.
- B. Let it log in interactively for debugging.
- C. Give it access only to the shares it serves.
- D. Share its password with the help desk.

*Choose one.*

**4.** What does `PermitRootLogin no` in SSH's configuration prevent?

- A. Using sudo after signing in.
- B. Any SSH sign-in at all.
- C. Copying files over SSH.
- D. Signing in directly as root over SSH.

*Choose one.*

**5.** A default password is removed. What completes the loop for this finding?

- A. A note in the asset list that the default password is still set, for the next audit.
- B. An email to the vendor.
- C. A test that fails if the default works, and a rule that flags its use.
- D. Changing the server's hostname.

*Choose one.*

**6.** Why use SSH keys instead of passwords for admins?

- A. Keys can't be guessed or sprayed like passwords.
- B. Keys never need to be protected.
- C. Keys make each SSH session faster, because no password has to be typed.
- D. Keys remove the need for sudo.

*Choose one.*

**7.** Lynis reports 40 warnings. How should a team start?

- A. Fix them in the order the report lists them, so nothing is skipped.
- B. Fix the few that remove the most risk first, then work down.
- C. Ignore them until there's a breach.
- D. Reinstall every server.

*Choose one.*

**8.** What makes MFA effective against stolen passwords?

- A. It makes passwords longer.
- B. It encrypts the password before it leaves the user's device.
- C. It blocks all remote sign-in.
- D. The attacker also needs a second factor they don't have.

*Choose one.*

**9.** Which belongs in a patch plan?

- A. Only the list of packages.
- B. Order by exposure, a test, and a way to roll back.
- C. Only the date of the last patch.
- D. A promise to patch everything at once, on one weekend, to save effort.

*Choose one.*

**10.** A server appears in a scan but isn't on the asset list. What is it called, and why does it matter?

- A. A honeypot: it is a trap set to catch attackers.
- B. A backup: it is safe.
- C. Shadow IT: nobody patches or watches it.
- D. A DMZ: it is isolated.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Inventory comes first in every framework. B is wrong: they don't. C is wrong: not the reason. D is wrong: it's needed all the time. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

2. **D.** Unneeded services are attack surface; close what nobody needs. A is wrong: defenders first ask whether it should exist. B is wrong: irrelevant. C is wrong: verify, but the question is need. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Nmap reference guide](https://nmap.org/book/man.html).

3. **C.** Only the access it needs. A is wrong: far too much. B is wrong: service accounts shouldn't log in. D is wrong: shared passwords break accountability. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

4. **D.** Admins sign in as themselves and escalate with an audit trail. A is wrong: sudo still works. B is wrong: other users can sign in. C is wrong: file copy still works. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

5. **C.** Fix, prove, detect. A is wrong: notes don't prove anything. B is wrong: not part of the loop. D is wrong: irrelevant. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

6. **A.** Password guessing is one of the commonest attacks. B is wrong: private keys must be protected. C is wrong: speed isn't the point. D is wrong: unrelated. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

7. **B.** Prioritise by risk; hardening is never finished in one go. A is wrong: order isn't risk. C is wrong: too late. D is wrong: costly and loses evidence. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Lynis](https://cisofy.com/lynis/).

8. **D.** Something you have or are, beside something you know. A is wrong: not what it does. B is wrong: not what it does. C is wrong: remote sign-in still works with both factors. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html).

9. **B.** Patching safely needs priority, proof and recovery. A is wrong: incomplete. C is wrong: incomplete. D is wrong: risky and unplanned. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

10. **C.** Unknown machines go unpatched and unmonitored. A is wrong: it may be anything; assume nothing. B is wrong: unknown isn't safe. D is wrong: nothing says so. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).

</details>

## Submission checklist

- [ ] **Assets:** every machine and service listed.
- [ ] **Hardening:** three changes from your design call plus SSH hardening, Lynis before and after.
- [ ] **MFA:** admin sign-in needs a second factor.
- [ ] **Patch plan:** ranked by exposure.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-13-done` and pushed to your fork.

## References

- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- [Lynis](https://cisofy.com/lynis/)
- [The loop](../docs/the-loop.md)

---

[← Step 12](../step-12-a-worker-that-wakes/README.md) · [Roadmap](../README.md#roadmap) · [Step 14 →](../step-14-see-everything-think-like-an-attacker/README.md)
