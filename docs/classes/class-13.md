# Class 13 of 15: The bank robbery pattern

> 🎓 **At the 26-class beginner pace,** this workspace covers class 24: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [28 OTP Done Right](../../step-28-otp-done-right/), [29 Account Takeover and Money Mules](../../step-29-account-takeover-and-money-mules/), [30 The Inside Job](../../step-30-the-inside-job/).

**After this class:** finish the steps at home, record the defence, and submit milestone 6.

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 28.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html): how one-time codes should be generated, bound and limited
- [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html): what counts as a strong second factor
- [Passkeys (FIDO Alliance)](https://fidoalliance.org/passkeys/): a sign-in that can't be read out over the phone

**Step 29.**

- [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/): queries over business data, here the money-mule query

**Official docs**

- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html): signals for account takeover
- [Neon documentation](https://neon.com/docs): where the transfers live for the query
- [MITRE ATT&CK](https://attack.mitre.org/): valid-account abuse and its traces

**Step 30.**

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): an authority envelope for staff as well as workers
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): governance: who may do what, and who checks

**Official docs**

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): access control and monitoring in the framework
- [ISO/IEC 27001](https://www.iso.org/standard/27001): segregation of duties as a control
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html): what to log about admin actions

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:15 | Step 28: instructions 1 to 4, every command approved and explained |
| 1:15 to 2:00 | Step 29: instructions 1 to 4, every command approved and explained |
| 2:00 to 2:45 | Step 30: instructions 1 to 4, every command approved and explained |
| 2:45 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 28: OTP Done Right

> 🏦 **Valmora's ask:** A customer at another bank read an OTP to a "support agent" who called about a blocked card, and lost her savings. Farah wants Valmora's OTP to be useless to anyone who gets it by tricking a customer.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 28 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-28-otp-done-right/README.md first. Start step-28-otp-done-right/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How long should the cooling-off be after a SIM or device change, and what does it block?** Decide the length and which actions it pauses (new payees, raised limits, large transfers). The sharp question: what does a real customer who just bought a new phone experience? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 28 in the Decisions table of step-28-otp-done-right/NOTES.md. The question is: How long should the cooling-off be after a SIM or device change, and what does it block? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build an OTP that is bound to amount and payee.

```text
Build an OTP service in TypeScript for synthetic Valmora transfers: generate a code bound to the transfer's amount and payee, store only its hash, show the amount and the payee's last four digits in the message, and accept it only for that exact transfer. Write tests: right code and transfer accepted; right code, different payee refused; right code, different amount refused.
```

**4.** Add expiry and attempt limits.

```text
Make codes expire after a few minutes and lock the transfer after a small number of wrong attempts, with the numbers in a config. Write tests for an expired code and for the lock.
```

### At home

**5.** Add the cooling-off after a SIM or device change.

```text
Add the cooling-off from my design call: after a (synthetic) SIM or device change event, new payees and large transfers are paused for the period I chose, with a message the customer can understand. Write tests for a transfer during and after the pause.
```

**6.** Try the relay through a fake support bot, in the lab.

```text
In the lab only, write a fake support bot that starts a transfer to an attacker payee and asks a scripted synthetic customer for the code. Run it against the old OTP (code not bound to payee) and the new one. Show me the old one succeeding and the new one failing because the customer's message names the attacker's payee and the code won't work for anyone else.
```

**7.** Detect both attacks.

```text
Write detection rules for an OTP tried against a different payee than it was issued for, and for a new payee added right after a SIM or device change. Show each firing as a Sentinel case. Add both attacks to FINDINGS.md with the fix, test and rule.
```

**8. Go further (optional, not graded).** Build the OTP service in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/otp with the same rules as my TypeScript service: codes from crypto/rand, bound to the amount and payee, only a hash stored, compared in constant time, a short expiry and an attempt limit. Synthetic transfers only, and no real message is ever sent. Run the same tests against it, then have fifty goroutines try the same right code at once and show me that exactly one is accepted. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI-closed check.** Read an OTP message with AI closed and say whether it lets the customer spot a relay, and what is missing if not. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-28-otp-done-right. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-28-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

An OTP issued for one payee and amount is refused for any other; codes expire within minutes and lock after a few wrong tries; a new device or SIM pauses high-risk actions; the relay attempt fails because the message shows what the code approves; and each attack raises an alert.

## Step 29: Account Takeover and Money Mules

> 🏦 **Valmora's ask:** Farah reads the Bank of Khyber report every morning. She wants Valmora to notice a takeover in minutes, hold the money before it leaves, and find the mule accounts it was heading for.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 29 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-29-account-takeover-and-money-mules/README.md first. Start step-29-account-takeover-and-money-mules/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How long does a new payee wait, and which transfers go to hold-and-review?** Decide the new-payee wait and the rules that send a transfer to review (amount, new device, new payee, velocity). The sharp question: how many honest customers does your rule delay each day, and is that acceptable? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 29 in the Decisions table of step-29-account-takeover-and-money-mules/NOTES.md. The question is: How long does a new payee wait, and which transfers go to hold-and-review? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Score every login with risk signals.

```text
Build risk signals in TypeScript for synthetic logins: attempts per account and per device in a window, new device, and impossible travel from synthetic locations. Give each login a score and a reason. Test it on sentinel/test/samples/logins-normal.jsonl and show me the highest-scoring normal logins, so we can tune before the attack.
```

**4.** Limit new payees and hold risky transfers.

```text
Add the new-payee wait from my design call and a hold-and-review queue: transfers that match my rules wait for an approver, who releases or blocks them, with the reason shown. Write tests for a normal transfer passing, a risky one held, and a block.
```

### At home

**5.** Write the money-mule query.

```text
Write a Neon query, run under row-level security, that finds money moving from a few accounts to many new payees or wallets in a short window, and returns the receiving accounts ranked. Test it on the synthetic transfers and explain each part.
```

**6.** Replay a takeover from thousands of addresses.

```text
Replay sentinel/test/samples/takeover-replay.jsonl (a synthetic log of logins from thousands of addresses followed by fast transfers) into Sentinel. Show me, with times: when the first case was raised, how many transfers were held before leaving, and which mule accounts the query found. Then show how many normal customers in the replay were held by mistake.
```

**7.** Tune and detect.

```text
Tune the thresholds to cut the honest customers held without missing the takeover, within my design call. Add detection rules for the takeover pattern and the fan-out, each mapped to ATT&CK, and record the before-and-after in FINDINGS.md.
```

**8. Go further (optional, not graded).** Build the login risk scorer in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/risk: it reads the synthetic login log as a stream and scores each login with the same signals as my TypeScript code (velocity per account and device, new device, impossible travel), giving a reason for each score. Run both on sentinel/test/samples/takeover-replay.jsonl. Show me that the scores match, and compare time and memory. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Raider replays a takeover from thousands of addresses; Sentinel holds the money.

```text
Approve this drill: Raider generates a new synthetic takeover log that the test set doesn't have, with different timings and amounts, and replays it into Sentinel. Show me time to detect, time to hold, money held versus money that would have left, and the mules found. Record it in NOTES.md.
```

**10. AI-closed check.** Read a page of synthetic login and transfer events with AI closed and point out the takeover and the first mule account. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-29-account-takeover-and-money-mules. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-29-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Replaying the synthetic takeover, Sentinel raises a case within minutes, the risky transfers land in the hold queue before any money leaves, and the fan-out query names the synthetic mule accounts; and normal customers in the same replay aren't blocked.

## Step 30: The Inside Job

> 🏦 **Valmora's ask:** Farah trusts her team, and she also knows trust isn't a control. She wants every powerful action to need two people, emergencies to leave a trail, and an alert the moment someone tries to act alone.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 30 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-30-the-inside-job/README.md first. Start step-30-the-inside-job/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Who may use break-glass, for how long, and who reviews it afterwards?** Decide the roles, the time limit, the reason required and who reviews each use. The sharp question: what happens if the person who used break-glass is also the reviewer? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

No one can change a limit or approve a large payment alone, including a CISO; break-glass works, expires and alerts; every admin action is a recorded event and the risky ones are Sentinel cases; and the staff account's attempt is stopped and reported within minutes.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 14 →](class-14.md)
