# Step 29: Account Takeover and Money Mules

This is the pattern behind the Bank of Khyber case: logins from thousands of addresses, then money moved fast into dozens of accounts and wallets. You build the bank's defences: velocity limits per account and per device, new-device and impossible-travel signals, limits on new payees, a hold-and-review queue for risky transfers, and a query that finds money fanning out to many wallets. You test them by replaying synthetic logs of a takeover from thousands of addresses into your own detector, never by sending real traffic.

> 🏦 **Valmora's ask:** Farah reads the Bank of Khyber report every morning. She wants Valmora to notice a takeover in minutes, hold the money before it leaves, and find the mule accounts it was heading for.

> 🎓 **In a class?** This step is part of **class 24 of 26** at the beginner pace, or **class 13 of 15** (with steps 28 and 30) at the faster pace. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Bank of Khyber, December 2026: about PKR 320 million taken, says Pakistan's cyber crime agency ([Profit, 15 Dec 2026](https://profit.pakistantoday.com.pk/2026/12/15/bank-of-khyber-cyberattack-nccia-arrests-suspect-in-multan-recovers-rs47-million-in-rs320-million-fraud-probe)), using AI tools and more than 6,000 IP addresses, moved fast into dozens of accounts and wallets ([Times of Islamabad](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/)). The same month in Bangladesh, money from about 3,600 Krishi Bank accounts was moved to about 3,500 mobile money accounts and 100 bank accounts in two evenings ([The Daily Star](https://www.thedailystar.net/business/news/krishi-bank-customers-lose-about-tk-3cr-cyberattack-4366411)). On 24 December, Bank of India stopped online transfers and new beneficiaries while it investigated an attempted attack ([The Tribune](https://www.tribuneindia.com/news/business/bank-of-india-suspends-digital-fund-transfers-after-cyber-alert-sbi-life-spots-suspicious-activity/amp/)).

> 💸 **Milestone 6: stop the bank robbery pattern.** Real bank robberies now run through OTPs, taken-over accounts, mule accounts and insiders. You build the bank's fraud defences on synthetic data only: no real accounts, no real money, no traffic from many addresses. Attacks from thousands of addresses are replayed as synthetic logs into your own detector, never sent as real traffic ([safety and scope](../docs/safety-and-scope.md)).

## Learn first

- [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/): queries over business data, here the money-mule query

**Official docs**

- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html): signals for account takeover
- [Neon documentation](https://neon.com/docs): where the transfers live for the query
- [MITRE ATT&CK](https://attack.mitre.org/): valid-account abuse and its traces

## Why this step matters

Takeovers at scale defeat per-login checks: each address tries once, each login looks normal. The defence looks across accounts, devices and time, which is exactly what Sentinel's sweep and a good query do. And speed matters: once money reaches a mule account it moves again within minutes, so a hold-and-review queue that stops a risky transfer before it leaves is worth more than any report written after.

## What you will learn

- How large-scale account takeover works, and why per-login checks miss it
- How velocity, new-device and impossible-travel signals catch it
- How new-payee limits and hold-and-review queues stop the money
- How a query over transfers finds fan-out to mule accounts

## What you will build

Risk signals (velocity per account and device, new device, impossible travel) scored for each synthetic login; limits on new payees; a hold-and-review queue for risky transfers that an approver releases or blocks; a Neon query that finds fan-out to many wallets; Sentinel's sweep using all of these; and a replay of a synthetic takeover from thousands of addresses.

## Key concepts

- **Account takeover:** an attacker signing in as a real customer, often with stolen or guessed passwords
- **Velocity limit:** a cap on how many attempts or transfers happen in a time window
- **Impossible travel:** two sign-ins from places too far apart for the time between them
- **Money mule:** an account that receives stolen money and passes it on
- **Fan-out:** money from one or a few accounts spreading quickly to many

## Prerequisites

- [Step 28](../step-28-otp-done-right/README.md) finished and tagged `step-28-done`.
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

Replaying the synthetic takeover, Sentinel raises a case within minutes, the risky transfers land in the hold queue before any money leaves, and the fan-out query names the synthetic mule accounts; and normal customers in the same replay aren't blocked.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The risk signals and hold queue | TypeScript on the Agent Factory Stack |
| The fan-out query | SQL on Neon under row-level security |
| Replay | synthetic log files fed to your own detector |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- No traffic from many addresses is ever sent: the takeover is a synthetic log replayed into your own detector.
- All accounts, wallets and transfers are synthetic.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 29 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-29-account-takeover-and-money-mules/README.md first. Start step-29-account-takeover-and-money-mules/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How long does a new payee wait, and which transfers go to hold-and-review?** Decide the new-payee wait and the rules that send a transfer to review (amount, new device, new payee, velocity). The sharp question: how many honest customers does your rule delay each day, and is that acceptable? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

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

### Evidence to commit

- Risk signals with scores and reasons
- New-payee limits and the hold queue with tests
- The fan-out query and its results
- The takeover replay: time to case, transfers held, mules found, honest customers held
- Tuned thresholds and detection rules

## Testing targets

- The takeover replay raises a case within minutes and holds risky transfers before money leaves.
- The fan-out query names the synthetic mule accounts.
- Honest customers held stays within your design call.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Logins come from thousands of addresses, one attempt each. Why do per-login checks miss it?

- A. The addresses are encrypted.
- B. Each login looks normal on its own; the pattern is only visible across them.
- C. The logins happen too fast for the server to log each one, so the records are incomplete.
- D. Per-login checks only work at night.

*Choose one.*

**2.** What is impossible travel?

- A. Two sign-ins from places too far apart for the time between them.
- B. A customer travelling abroad.
- C. A sign-in through a VPN, which hides the customer's real location from the bank.
- D. A sign-in after midnight.

*Choose one.*

**3.** Why hold risky transfers before they leave instead of reporting them after?

- A. Reports are illegal.
- B. A hold costs the bank less than a report, so holding is always the cheaper first step.
- C. Mules always return money.
- D. Money at a mule account moves on within minutes and is hard to recover.

*Choose one.*

**4.** What pattern does the money-mule query look for?

- A. Large single transfers to old payees.
- B. Customers checking their balance often.
- C. Salary deposits on the first of the month.
- D. Money from a few accounts spreading to many new payees in a short time.

*Choose one.*

**5.** How is the takeover "from thousands of addresses" tested in this bootcamp?

- A. By sending real logins from many addresses.
- B. By renting a botnet to send real login attempts from many addresses.
- C. By replaying a synthetic log into your own detector.
- D. By testing another bank's login page.

*Choose one.*

**6.** Tuning cuts honest customers held from 300 to 20 a day but misses one takeover. What should you do?

- A. Keep the new tuning; 20 is better.
- B. Hold every transfer.
- C. Remove the hold queue.
- D. Retune until it catches the takeover again, then accept your chosen honest-customer cost.

*Choose one.*

**7.** Why does the fan-out query run under row-level security?

- A. To make it faster.
- B. So it only sees the bank's own transfers, never another tenant's.
- C. Because SQL requires a filter on every query, so a detector without one won't run.
- D. So customers can run it.

*Choose one.*

**8.** What is a velocity limit?

- A. A cap on attempts or transfers in a time window.
- B. The maximum speed of the network link to the bank.
- C. A limit on transfer size only.
- D. How fast a page loads.

*Choose one.*

**9.** What makes a money mule account hard to spot one transfer at a time?

- A. Mule accounts are encrypted, so the bank can't read where their money comes from.
- B. Mules use cash only.
- C. Each incoming transfer can look like ordinary money between people.
- D. Mule accounts don't exist in banks.

*Choose one.*

**10.** Which signal most strongly suggests a takeover?

- A. A password change a year ago.
- B. A balance check from the customer's usual phone, followed by a small bill payment.
- C. A new device, then a new payee, then a large transfer, within minutes.
- D. A salary deposit.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Detection must look across accounts and time. A is wrong: addresses are visible. C is wrong: they are logged. D is wrong: unrelated. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Times of Islamabad: Bank of Khyber hit by AI-driven cyberattack (18 Dec 2026)](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/).

2. **A.** The physics doesn't fit, so one sign-in is likely not the customer. B is wrong: normal travel is possible travel. C is wrong: a VPN alone isn't impossible travel. D is wrong: time of day isn't it. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

3. **D.** Speed decides recovery. A is wrong: they aren't. B is wrong: not the reason. C is wrong: they don't. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Times of Islamabad: Bank of Khyber hit by AI-driven cyberattack (18 Dec 2026)](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/).

4. **D.** Fan-out is the mule pattern. A is wrong: those are usually normal. B is wrong: normal. C is wrong: normal. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

5. **C.** No load or traffic from many addresses is ever sent. A is wrong: breaks the no-load rail. B is wrong: illegal. D is wrong: outside scope. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Times of Islamabad: Bank of Khyber hit by AI-driven cyberattack (18 Dec 2026)](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/).

6. **D.** Missing the attack isn't an acceptable trade. A is wrong: a missed takeover is the real failure. B is wrong: the business can't run. C is wrong: that removes the control. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

7. **B.** Isolation holds for analytics too. A is wrong: speed isn't the reason. C is wrong: not a SQL rule. D is wrong: it's for analysts. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

8. **A.** Velocity is about rate over time. B is wrong: unrelated. C is wrong: size is a different limit. D is wrong: unrelated. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

9. **C.** The pattern, not the single payment, gives it away. A is wrong: they aren't. B is wrong: they use transfers. D is wrong: they do. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

10. **C.** The sequence matches the takeover pattern. A is wrong: too old to matter. B is wrong: normal. D is wrong: normal. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

</details>

## Submission checklist

- [ ] **Signals:** velocity, new device, impossible travel, scored with reasons.
- [ ] **Money:** new-payee limits and a hold-and-review queue.
- [ ] **Mules:** the fan-out query.
- [ ] **Replay:** a synthetic takeover caught, money held, honest customers counted.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-29-done` and pushed to your fork.

## References

- [Times of Islamabad: Bank of Khyber](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/)
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

---

[← Step 28](../step-28-otp-done-right/README.md) · [Roadmap](../README.md#roadmap) · [Step 30 →](../step-30-the-inside-job/README.md)
