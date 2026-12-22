# Step 19: Segmentation and Zero Trust

You stop an attacker who is already inside from reaching the money. You turn the zones from step 3 into enforced firewall rules between them, then go further than a flat network allows: identity-aware access, where reaching the payments server depends on who you are and what device you're on, not just which network you sit in. Raider tries to move from a staff desktop to the payments server, and you make it fail.

> 🏦 **Valmora's ask:** In the rival bank's robbery, the attackers got onto a staff desktop and walked straight to the payments server. Farah wants a network where getting one desktop gets you almost nothing.

> 🎓 **In a class?** This step is part of **class 17 of 26** at the beginner pace, or **class 9 of 15** (with steps 17 and 18) at the faster pace. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** In early 2026, an AI-assisted attacker got in through exposed firewalls with weak passwords, then used stolen credentials to try to move deeper into each network ([AWS Security Blog](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale/)). AWS lists network segmentation among the most effective defences, and that is what you build here.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page): firewall rules between the zones, on the Linux routers
- [OPNsense documentation](https://docs.opnsense.org/): a full firewall option with a console
- [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/policies/access/): identity-aware access to a protected service
- [MITRE ATT&CK](https://attack.mitre.org/): lateral movement, the technique you block

## Why this step matters

Most of the damage in a breach comes after the first foothold, when an attacker moves sideways to something valuable. Segmentation and zero trust make each step cost something: a firewall between zones, and access that checks identity and device, not just network location. This is where step 3's VLANs and step 17's directory become a defence that holds.

## What you will learn

- How to turn zones into enforced firewall rules with a default-deny stance
- What lateral movement is and how segmentation breaks it
- What zero trust means in practice: identity- and device-aware access
- How to prove segmentation with a test that tries to cross it

## What you will build

Default-deny firewall rules between every pair of zones, allowing only what the business needs; identity-aware access to the payments server so only an approver on a managed device reaches it; a test that tries every cross-zone move; and a detection rule for an attempt to cross a boundary.

## Key concepts

- **Segmentation:** dividing a network so a breach in one part doesn't reach another
- **Default deny:** blocking everything except what is explicitly allowed
- **Lateral movement:** an attacker moving from the first machine to more valuable ones
- **Zero trust:** trusting no request by its network location; checking identity and device each time
- **Microsegmentation:** rules fine enough to control traffic between individual services, not just zones

## Prerequisites

- [Step 18](../step-18-write-it-up/README.md) finished and tagged `step-18-done`.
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

From a compromised staff desktop, no path reaches the payments server; every allowed flow has a business reason; the cross-zone test proves it; and an attempt to cross a boundary raises an alert.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| nftables | rules in files in `lab/configs/`, applied by your agent, reviewed by you |
| Cloudflare Access or a lab equivalent | policy as config for the protected service |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Firewall rules change only through reviewed files, never one-off commands.
- Default deny: a flow not listed is blocked.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 19 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-19-segmentation-and-zero-trust/README.md first. Start step-19-segmentation-and-zero-trust/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which flows between zones does Valmora actually need, and what is the default?** List the real flows (staff to web, ATM to controller, and so on). Everything else is denied. The sharp question: what breaks the day you turn on default deny, and how do you find out safely? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 19 in the Decisions table of step-19-segmentation-and-zero-trust/NOTES.md. The question is: Which flows between zones does Valmora actually need, and what is the default? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write default-deny rules between the zones.

```text
Turn my step 3 zones into nftables rules on the lab routers with a default-deny stance: list only the flows the business needs, each with a comment and a business reason, in lab/configs/firewall/. Apply them and show me what still works and what stopped. Roll back anything that broke a needed flow and add that flow explicitly.
```

**4.** Prove the segmentation with a test.

```text
Extend tests/zones.sh to try every cross-zone move an attacker might: staff to payments, guest to staff, ATM to directory, and so on. Each must be blocked unless it's a listed flow. Save the matrix to evidence/segmentation.txt.
```

**5.** Add identity-aware access to the payments server.

```text
Put the payments server behind identity-aware access so reaching it needs an approver's identity and a managed device, not just being on the staff VLAN. Use Cloudflare Access for its edge, or a lab reverse proxy that checks the Better Auth session and a device marker. Show me an approver reaching it and an analyst, on the same network, refused.
```

**6.** Let Raider try to move, and block it.

```text
Approve this drill plan: from a foothold on a staff desktop, Raider tries to reach the payments server by every route. Run it in the lab and show me each attempt blocked, and which control blocked it (firewall, identity-aware access or the directory fix from step 17).
```

**7.** Detect the attempt.

```text
Write a detection rule (Suricata or Wazuh) that fires when a host tries to open a connection across a zone boundary it shouldn't, mapped to ATT&CK lateral movement. Test it by repeating one blocked move and showing the alert and a Sentinel case.
```

**8. AI versus AI drill.** Raider tries to move from a staff desktop to the payments server.

```text
Run the full drill: Raider attempts lateral movement across Valmora HQ. Record time to reach any new zone (should be none), which controls held, which detection rules fired, and anything that got further than you expected. Put it in NOTES.md.
```

**9. AI-closed check.** Read a firewall ruleset with AI closed and say which of five flows it allows, and whether a staff desktop could reach the payments server. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-19-segmentation-and-zero-trust. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-19-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `lab/configs/firewall/` with a reason per rule
- `evidence/segmentation.txt`
- Identity-aware access shown allowing and refusing
- The lateral-movement detection rule and a Sentinel case
- The drill result

## Testing targets

- No path from a staff desktop to payments.
- Every allowed flow has a business reason; the test matrix passes.
- A cross-boundary attempt raises an alert.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** What does a default-deny firewall stance mean?

- A. Everything is blocked unless a rule explicitly allows it.
- B. Everything is allowed unless a rule blocks it by name or by port.
- C. Only inbound traffic is blocked.
- D. Traffic is allowed during work hours only.

*Choose one.*

**2.** Why does segmentation reduce the damage of a breach?

- A. It encrypts every file.
- B. It stops the first foothold.
- C. It makes passwords stronger.
- D. An attacker on one machine can't reach other zones.

*Choose one.*

**3.** What is the core idea of zero trust?

- A. Trust everything inside the firewall.
- B. Use one strong perimeter and trust the inside.
- C. Trust no request for its location; check identity and device.
- D. Remove all firewalls.

*Choose one.*

**4.** An analyst and an approver are on the same staff VLAN. Only the approver reaches the payments server. What made that possible?

- A. A faster switch.
- B. A separate VLAN for each person, so their traffic can be told apart by address.
- C. Identity-aware access that checks who they are, not just their network.
- D. A longer password for the approver.

*Choose one.*

**5.** You turn on default deny and a branch's payroll upload stops working. What is the right response?

- A. Turn default deny off.
- B. Add that specific flow with a business reason, then re-test.
- C. Allow the whole branch to reach everything until payroll is finished, then re-tighten.
- D. Ignore it; payroll can wait.

*Choose one.*

**6.** Which ATT&CK tactic does segmentation most directly hinder?

- A. Initial access.
- B. Lateral movement.
- C. Reconnaissance.
- D. Exfiltration over DNS.

*Choose one.*

**7.** What is microsegmentation?

- A. One firewall at the internet edge.
- B. Splitting the network by floor of the building, one subnet per floor
- C. Encrypting traffic between sites.
- D. Rules fine enough to control traffic between individual services.

*Choose one.*

**8.** How should firewall rule changes be made in this bootcamp?

- A. Through reviewed files, so each change has a reason and a history.
- B. By one-off commands for speed.
- C. Only by the most senior engineer, verbally, so nobody else can make a mistake.
- D. Automatically by Sentinel without review.

*Choose one.*

**9.** A cross-zone move is blocked but raises no alert. What is missing?

- A. A detection rule for attempts to cross a boundary.
- B. A faster firewall.
- C. A second VLAN.
- D. A stronger password policy.

*Choose one.*

**10.** Why test segmentation by trying to cross it, rather than reading the rules?

- A. Reading the rules is against policy, since it could reveal them to attackers.
- B. Rules can look right and still leave a path; a test proves behaviour.
- C. Tests are faster to write.
- D. The firewall hides its rules.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Default deny means you list what's allowed; the rest is blocked. B is wrong: that's default allow, the weaker stance. C is wrong: both directions are controlled. D is wrong: time isn't the basis. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page).

2. **D.** It breaks lateral movement, the step after the foothold. A is wrong: it isn't encryption. B is wrong: it limits movement after, not the first foothold. C is wrong: unrelated to passwords. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

3. **C.** Network location is not identity. A is wrong: that's the old perimeter model. B is wrong: that's the castle-and-moat model zero trust replaces. D is wrong: zero trust adds controls, not removes them. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/policies/access/).

4. **C.** Access depends on identity and device, not location. A is wrong: speed is unrelated. B is wrong: per-person VLANs don't scale and aren't the mechanism. D is wrong: password length isn't it. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/policies/access/).

5. **B.** Default deny surfaces real flows you then allow explicitly. A is wrong: that abandons the control. C is wrong: too broad. D is wrong: breaking the business isn't acceptable. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page).

6. **B.** Segmentation stops moving between systems. A is wrong: that's the first foothold. C is wrong: scanning happens before. D is wrong: that's a different control. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

7. **D.** It goes below zones to service-level control. A is wrong: that's a perimeter. B is wrong: physical layout isn't the point. C is wrong: that's a VPN. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page).

8. **A.** Rules as code give a reason, a diff and a rollback. B is wrong: one-off commands leave no record. C is wrong: verbal changes aren't auditable. D is wrong: changes need a person. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page).

9. **A.** Blocking and detecting are both needed; a blocked attempt is still a signal. B is wrong: speed isn't it. C is wrong: VLANs don't detect. D is wrong: passwords aren't it. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

10. **B.** Behaviour, not intent, is what matters. A is wrong: reading is fine, but not proof. C is wrong: not the reason. D is wrong: rules are readable. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page).

</details>

## Submission checklist

- [ ] **Default deny:** only needed flows allowed, each with a reason.
- [ ] **Test:** every cross-zone move tried, matrix committed.
- [ ] **Zero trust:** payments behind identity- and device-aware access.
- [ ] **Detection:** lateral movement caught, as a Sentinel case.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-19-done` and pushed to your fork.

## References

- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page)
- [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/policies/access/)
- [The loop](../docs/the-loop.md)

---

[← Step 18](../step-18-write-it-up/README.md) · [Roadmap](../README.md#roadmap) · [Step 20 →](../step-20-endpoints/README.md)
