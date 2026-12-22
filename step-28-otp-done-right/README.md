# Step 28: OTP Done Right

One-time passwords protect most of the world's bank transfers, and attackers have learned to get customers to read them out. You make Valmora's OTP mean what the customer thinks it means: bound to this amount and this payee, short-lived, limited in attempts, and paused after a SIM or device change. Then you try the two tricks that defeat weak OTPs, in your own lab: an OTP relayed by a fake support bot, and an OTP reused for another payee.

> 🏦 **Valmora's ask:** A customer at another bank read an OTP to a "support agent" who called about a blocked card, and lost her savings. Farah wants Valmora's OTP to be useless to anyone who gets it by tricking a customer.

> 🎓 **In a class?** This step is part of **class 24 of 26** at the beginner pace, or **class 13 of 15** (with steps 29 and 30) at the faster pace. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** this step maps to neither CCNA nor SecAI+, so it isn't on PCCD-F. It is here because it protects real customers ([certification map](../docs/certification-map.md)).

> 💸 **Milestone 6: stop the bank robbery pattern.** Real bank robberies now run through OTPs, taken-over accounts, mule accounts and insiders. You build the bank's fraud defences on synthetic data only: no real accounts, no real money, no traffic from many addresses. Attacks from thousands of addresses are replayed as synthetic logs into your own detector, never sent as real traffic ([safety and scope](../docs/safety-and-scope.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html): how one-time codes should be generated, bound and limited
- [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html): what counts as a strong second factor
- [Passkeys (FIDO Alliance)](https://fidoalliance.org/passkeys/): a sign-in that can't be read out over the phone

## Why this step matters

This step maps to neither outside exam. It is here because it is how real customers lose real money. An OTP that only says "someone is signing in" can be relayed: the attacker starts a transfer and asks the customer for the code. An OTP bound to the amount and payee, shown in the message, turns the code into a check the customer can read: "Your code to send PKR 450,000 to account ending 7781 is ...". Expiry, attempt limits and a pause after a SIM swap close the rest.

## What you will learn

- How OTPs are generated, sent and checked, and how relay attacks defeat weak ones
- How binding an OTP to amount and payee makes it a confirmation, not just a code
- Why expiry, attempt limits and a cooling-off after SIM or device change matter
- Where passkeys beat OTPs entirely

## What you will build

An OTP service for Valmora's (synthetic) transfers: codes bound to amount and payee and shown in the message, a short expiry, an attempt limit, and a cooling-off period on new payees after a SIM or device change; tests for each; and the two attacks (a relay through a fake support bot and reuse for another payee) shown failing, with a detection rule for each.

## Key concepts

- **OTP relay:** an attacker starts a transaction and tricks the customer into reading out the code
- **Transaction binding:** the code is valid only for one amount to one payee, and the message says so
- **Cooling-off period:** a delay on new payees or high-value transfers after a SIM or device change
- **SIM swap:** an attacker moving a customer's phone number to their own SIM to receive the codes

## Prerequisites

- [Step 27](../step-27-ai-red-team-in-ci/README.md) finished and tagged `step-27-done`.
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

An OTP issued for one payee and amount is refused for any other; codes expire within minutes and lock after a few wrong tries; a new device or SIM pauses high-risk actions; the relay attempt fails because the message shows what the code approves; and each attack raises an alert.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The OTP service | TypeScript you write, on the Agent Factory Stack |
| Tests | Vitest, `npm test` |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- All customers, phone numbers and transfers are synthetic; no code is sent to a real phone.
- The fake support bot exists only in the lab, talking to a synthetic customer script.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 28 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-28-otp-done-right/README.md first. Start step-28-otp-done-right/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How long should the cooling-off be after a SIM or device change, and what does it block?** Decide the length and which actions it pauses (new payees, raised limits, large transfers). The sharp question: what does a real customer who just bought a new phone experience? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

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

### Evidence to commit

- The OTP service and its tests
- Expiry, attempt limit and cooling-off tests
- The relay attack failing against the new OTP
- Detection rules firing as Sentinel cases
- `FINDINGS.md`

## Testing targets

- An OTP works only for its own amount and payee.
- Expired codes and too many attempts are refused.
- A SIM or device change pauses new payees and large transfers.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A fake support agent calls a customer and asks them to read out an OTP. What makes this attack fail?

- A. The OTP is six digits long.
- B. The OTP arrives by SMS.
- C. The OTP message names the amount and payee, and the code works only for that transfer.
- D. The customer's password is strong and changed often, so an attacker can never reach the OTP step.

*Choose one.*

**2.** Why store only a hash of each OTP?

- A. Hashes are shorter to send.
- B. So customers can't read their own code, which stops them sharing it with a caller.
- C. Because SMS needs hashes.
- D. So a leaked database doesn't reveal valid codes.

*Choose one.*

**3.** What is a SIM swap?

- A. A customer upgrading their phone.
- B. A bank moving its SMS sending to a new provider, so codes arrive from a different number.
- C. Two customers sharing a SIM.
- D. An attacker moving a customer's phone number to their own SIM to receive codes.

*Choose one.*

**4.** Why pause new payees after a SIM or device change?

- A. Attackers often add a payee right after taking over a number or device.
- B. New phones can't make transfers.
- C. Banks are required by every regulator to pause all activity on a new device for a day.
- D. It stops phishing emails.

*Choose one.*

**5.** An OTP is accepted for a different payee than it was issued for. What is wrong?

- A. The code expired too late.
- B. The SMS was delayed by the network.
- C. The code isn't bound to the transaction.
- D. The customer typed it wrong.

*Choose one.*

**6.** Why limit OTP attempts?

- A. To save SMS costs.
- B. So a code can't be guessed by trying many values.
- C. To make codes longer each time a wrong one is typed, until the customer gets it right.
- D. To stop the customer logging in.

*Choose one.*

**7.** Which sign-in method can't be read out to a fraudster over the phone?

- A. An SMS OTP.
- B. A passkey.
- C. An email OTP.
- D. A security question.

*Choose one.*

**8.** Which OTP message best helps a customer spot a relay attack?

- A. "Code 482913 approves sending PKR 450,000 to account ending 7781. Never share it."
- B. "Your code is 482913."
- C. "Your login code is 482913."
- D. "Use 482913 to verify your identity. The bank will never call you to ask for it."

*Choose one.*

**9.** A code expires after 24 hours. What is the risk?

- A. Customers forget it.
- B. A relayed or stolen code stays usable for far too long.
- C. SMS costs rise.
- D. The database of codes fills up and new customers can't be sent one until it's cleared.

*Choose one.*

**10.** Why does this step map to neither CCNA nor SecAI+?

- A. It is too easy for the exams.
- B. OTPs are obsolete.
- C. It's bank fraud defence, which neither exam covers, but it protects customers.
- D. It is optional.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** Binding turns the code into a readable confirmation. A is wrong: length doesn't stop relay. B is wrong: the channel doesn't stop relay. D is wrong: the password isn't the issue. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

2. **D.** Treat codes like passwords at rest. A is wrong: not the reason. B is wrong: the customer gets the code itself. C is wrong: unrelated. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

3. **D.** The attacker then receives the OTPs. A is wrong: that's a normal device change. B is wrong: unrelated. C is wrong: unrelated. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

4. **A.** The cooling-off breaks the usual takeover sequence. B is wrong: they can. C is wrong: not a universal rule. D is wrong: unrelated. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

5. **C.** Binding is the missing control. A is wrong: expiry doesn't bind payee. B is wrong: delivery isn't the issue. D is wrong: it was accepted, so typed right. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

6. **B.** Attempt limits defeat guessing. A is wrong: cost isn't the reason. C is wrong: unrelated. D is wrong: it limits guesses, not normal use. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

7. **B.** Passkeys have nothing to read out and are bound to the real site. A is wrong: can be read out. C is wrong: can be read out. D is wrong: can be read out. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [Passkeys (FIDO Alliance)](https://fidoalliance.org/passkeys/).

8. **A.** The customer sees what the code approves. B is wrong: no context. C is wrong: wrong context. D is wrong: no transaction details. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

9. **B.** Short expiry limits the window for abuse. A is wrong: not the main risk. C is wrong: unrelated. D is wrong: minor. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

10. **C.** It serves the bank's mission, not an exam. A is wrong: not the reason. B is wrong: they are widely used. D is wrong: it is required. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* Read: [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).

</details>

## Submission checklist

- [ ] **Binding:** codes bound to amount and payee, shown in the message.
- [ ] **Limits:** expiry and attempt lock.
- [ ] **Cooling-off:** after SIM or device change, as your design call says.
- [ ] **Attacks:** relay and reuse both fail, each with a rule.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-28-done` and pushed to your fork.

## References

- [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- [The loop](../docs/the-loop.md)

---

[← Step 27](../step-27-ai-red-team-in-ci/README.md) · [Roadmap](../README.md#roadmap) · [Step 29 →](../step-29-account-takeover-and-money-mules/README.md)
