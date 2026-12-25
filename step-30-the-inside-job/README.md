# Step 30: The Inside Job

Some of the most damaging breaches need help from inside, and the Bank of Khyber case is looking at that possibility too. You build the controls banks use against insiders: maker-checker, so no one staff member can change limits or move money alone; break-glass access for emergencies, fully audited; and alerts on admin actions. Then a staff account tries to change limits alone, and the controls stop and report it. Milestone 6 ends with your defence.

> 🏦 **Valmora's ask:** Farah trusts her team, and she also knows trust isn't a control. She wants every powerful action to need two people, emergencies to leave a trail, and an alert the moment someone tries to act alone.

> 🎓 **In a class?** This step is part of **class 24 of 26** at the beginner pace, or **class 13 of 15** (with steps 28 and 29) at the faster pace. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 6. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** North Korean IT workers used AI to pass interviews and keep jobs at Fortune 500 companies ([Anthropic, August 2025](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)), and the Bank of Khyber investigation is looking at possible insider help. Insider controls cover both. The control itself needs guarding too: at Bank of Maharashtra in December 2026, attackers are reported to have altered the maker-checker system to push through bulk payments ([The Week](https://www.theweek.in/news/biz-tech/2026/12/21/bank-of-maharashtra-cyber-attack-detained.html)).

> 💸 **Milestone 6: stop the bank robbery pattern.** Real bank robberies now run through OTPs, taken-over accounts, mule accounts and insiders. You build the bank's fraud defences on synthetic data only: no real accounts, no real money, no traffic from many addresses. Attacks from thousands of addresses are replayed as synthetic logs into your own detector, never sent as real traffic ([safety and scope](../docs/safety-and-scope.md)).

## Learn first

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): an authority envelope for staff as well as workers
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): governance: who may do what, and who checks

**Official docs**

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): access control and monitoring in the framework
- [ISO/IEC 27001](https://www.iso.org/standard/27001): segregation of duties as a control
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html): what to log about admin actions

## Why this step matters

Technical defences assume the attacker is outside. An insider, or an attacker using an insider's account, is already past them. The answer isn't suspicion; it's structure: segregation of duties so no one can act alone, break-glass access so emergencies are possible but visible, and monitoring of admin actions so misuse is seen fast. These are also exactly what auditors and regulators check.

## What you will learn

- How maker-checker and segregation of duties stop one person acting alone
- How break-glass access works and why it must be audited
- How to alert on admin actions without drowning the team
- How insider risk includes fake workers and stolen staff accounts

## What you will build

Maker-checker for changing transfer limits and approving large payments (the maker can't be the checker); break-glass access with a reason, a time limit and an alert; admin-action alerts as Sentinel cases; and the attack: a staff account trying to change limits alone, stopped and reported.

## Key concepts

- **Maker-checker:** one person prepares a change and a different person approves it
- **Segregation of duties:** splitting powerful tasks so no single person controls them end to end
- **Break-glass access:** emergency access that works fast but is logged, time-limited and reviewed
- **Insider threat:** harm from people with legitimate access, whether malicious, careless or impersonated

## Prerequisites

- [Step 29](../step-29-account-takeover-and-money-mules/README.md) finished and tagged `step-29-done`.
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

No one can change a limit or approve a large payment alone, including a CISO; break-glass works, expires and alerts; every admin action is a recorded event and the risky ones are Sentinel cases; and the staff account's attempt is stopped and reported within minutes.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Maker-checker and break-glass | TypeScript in Sentinel and the support worker, using Better Auth roles |
| Alerts | Sentinel cases from the audit log |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Staff accounts are synthetic; no real person is monitored.
- Maker-checker can't be bypassed by any role, including the CISO's.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 30 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-30-the-inside-job/README.md first. Start step-30-the-inside-job/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Who may use break-glass, for how long, and who reviews it afterwards?** Decide the roles, the time limit, the reason required and who reviews each use. The sharp question: what happens if the person who used break-glass is also the reviewer? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 30 in the Decisions table of step-30-the-inside-job/NOTES.md. The question is: Who may use break-glass, for how long, and who reviews it afterwards? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add maker-checker to limits and large payments.

```text
Add maker-checker to changing transfer limits and approving payments over a threshold: one role prepares, a different person approves, and the same person can never do both, whatever their roles. Write tests, including a CISO trying to approve their own change.
```

**4.** Add break-glass access.

```text
Add break-glass access following my design call: it needs a written reason, expires after the time I set, raises an alert at once, and creates a review task for someone else. Show a use, its expiry and the review.
```

**5.** Alert on admin actions.

```text
Turn the audit log's admin actions (role changes, limit changes, break-glass, disabling a control) into Sentinel cases, with risky ones raised and routine ones grouped, so the team isn't flooded. Show me a day's admin actions and which became cases.
```

**6.** Attack from inside: a staff account acts alone.

```text
As a synthetic staff account with maker rights, try to raise a customer's transfer limit and approve it yourself, then try to do it through break-glass without a reason, then try to disable the alert. Show me each attempt stopped and reported, and put each in FINDINGS.md with the fix, test and rule.
```

**7. Go further (optional, not graded).** Build maker-checker in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write a package go/internal/makerchecker with the same rules as my TypeScript version: one person prepares, a different person approves, and nobody can do both, whatever their roles. Make approval a single database transaction. Test two approvals arriving at the same moment, the maker approving their own change under a second role, and an expired break-glass session, and show me each one's audit row. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**8. AI versus AI drill.** A full insider scenario: Sentinel spots the account acting alone.

```text
Approve this drill: Raider uses a synthetic staff account to try the inside job end to end (raise a limit, add a payee, move money, cover tracks). Show me where maker-checker stopped it, what Sentinel raised and when, and anything that got through. Record it in NOTES.md.
```

**9. AI-closed check.** Read an audit log excerpt with AI closed and point out the action a single person shouldn't have been able to take alone. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-30-the-inside-job. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-30-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Maker-checker with tests, the CISO's self-approval refused
- Break-glass with reason, expiry, alert and review
- Admin-action cases from a day's audit log
- The inside job stopped and reported
- Your milestone 6 defence link in `NOTES.md`

## Testing targets

- No one can make and check the same change.
- Break-glass expires, alerts and creates a review.
- The inside-job attempts are each stopped and become Sentinel cases.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** What does maker-checker prevent?

- A. Two people approving the same change by mistake on the same day.
- B. One person preparing and approving the same powerful change.
- C. Staff working at night.
- D. Customers changing their own limits.

*Choose one.*

**2.** A CISO tries to approve their own limit change. What should happen?

- A. It is allowed, since the CISO is senior.
- B. It is allowed with a comment.
- C. It is refused; maker-checker applies to every role.
- D. It is logged and allowed.

*Choose one.*

**3.** What makes break-glass access safe to have?

- A. It is kept secret from all staff, so an attacker can't learn it exists and target it.
- B. It is logged, time-limited, needs a reason and is reviewed by someone else.
- C. It never expires.
- D. Only the person who used it reviews it.

*Choose one.*

**4.** Which counts as insider risk?

- A. A phishing email from outside the bank that tricks a staff member into giving a password.
- B. A port scan from the internet.
- C. A fake worker hired with AI-written answers, using legitimate access.
- D. A vulnerable web library.

*Choose one.*

**5.** Why alert on admin actions rather than all user actions?

- A. User actions can't be logged.
- B. Admins ask to be watched.
- C. It is cheaper to store.
- D. Admin actions carry most power, so watching them protects most for least noise.

*Choose one.*

**6.** An insider tries to disable the alert before acting. What should catch it?

- A. Nothing; disabled alerts are silent.
- B. The customer's bank statement, which shows the transfers that went through unchecked.
- C. The firewall.
- D. Disabling a control is itself an admin action that raises an alert.

*Choose one.*

**7.** What is segregation of duties?

- A. Splitting a powerful task so no single person controls it end to end.
- B. Giving everyone admin rights.
- C. Separating the network into VLANs so each department's traffic stays apart.
- D. Keeping staff in different offices.

*Choose one.*

**8.** Who should review a break-glass use?

- A. The person who used it.
- B. Nobody, if it was used in a genuine emergency.
- C. The model, automatically.
- D. Someone other than the person who used it.

*Choose one.*

**9.** Why treat a stolen staff account as an insider threat?

- A. The attacker has the same legitimate access the staff member had.
- B. Stolen accounts can't be used.
- C. Staff accounts have no rights of their own, so a stolen one can't move any money.
- D. It is an external threat only.

*Choose one.*

**10.** What makes insider controls fair to honest staff?

- A. They apply to everyone by structure, not by suspicion of individuals.
- B. Only new staff are checked.
- C. Only staff from certain high-risk teams are checked, so most people are left alone.
- D. Staff are secretly recorded.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** It is segregation of duties in practice. A is wrong: that's the point of it. C is wrong: unrelated. D is wrong: a different control. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [ISO/IEC 27001](https://www.iso.org/standard/27001).

2. **C.** No role is above segregation of duties. A is wrong: seniority doesn't remove the control. B is wrong: a comment isn't a second person. D is wrong: logging isn't approval. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/).

3. **B.** Emergency access must be visible. A is wrong: secrecy isn't safety. C is wrong: it must expire. D is wrong: self-review defeats the point. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

4. **C.** Insiders have legitimate access, however they got it. A is wrong: outside attacker. B is wrong: outside attacker. D is wrong: a software flaw. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Anthropic: Detecting and countering misuse of AI (August 2025)](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025).

5. **D.** Focus monitoring where power is. A is wrong: they can. B is wrong: not the reason. C is wrong: cost isn't the main reason. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

6. **D.** Tampering with controls must be monitored. A is wrong: that's the gap to close. B is wrong: too late. C is wrong: unrelated. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

7. **A.** A governance control, checked by auditors. B is wrong: the opposite. C is wrong: that's network segmentation. D is wrong: physical location isn't it. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [ISO/IEC 27001](https://www.iso.org/standard/27001).

8. **D.** Independent review. A is wrong: self-review. B is wrong: emergencies still need review. C is wrong: a person must own it. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

9. **A.** Controls must assume an account may not be its owner. B is wrong: they can. C is wrong: they have rights. D is wrong: it acts from inside. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

10. **A.** Structure, not suspicion. B is wrong: selective. C is wrong: selective. D is wrong: not the approach. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

</details>

## Submission checklist

- [ ] **Maker-checker:** limits and large payments need two different people.
- [ ] **Break-glass:** reason, time limit, alert, review.
- [ ] **Admin alerts:** risky actions as Sentinel cases.
- [ ] **Inside job:** stopped and reported.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-30-done` and pushed to your fork.

## References

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 29](../step-29-account-takeover-and-money-mules/README.md) · [Roadmap](../README.md#roadmap) · [Step 31 →](../step-31-sentinel-on-the-night-shift/README.md)
