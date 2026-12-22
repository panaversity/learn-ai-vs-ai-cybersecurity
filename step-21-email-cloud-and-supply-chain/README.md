# Step 21: Email, Cloud and Supply Chain

You defend the three doors that don't look like the network: email, cloud accounts and the code supply chain. You set up SPF, DKIM and DMARC on the lab's own domain and build a tool that triages reported mail; you get secrets out of code and give cloud keys least privilege; and you scan dependencies and containers. You attack your own lab: a GoPhish campaign to made-up staff on the lab mail server, and planted secrets and vulnerable packages to find.

> 🏦 **Valmora's ask:** Valmora's riskiest day isn't a network attack; it's a convincing email to a teller and a leaked key in a repo. Farah wants the bank's email hard to spoof, its secrets out of its code, and someone watching what it depends on.

> 🎓 **In a class?** This step is part of **class 18 of 26** at the beginner pace, or **class 10 of 15** (with steps 20 and 22) at the faster pace. Open the [class 10 workspace](../docs/classes/class-10.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 2 (Securing AI systems), SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Storm-0940 used AI agents to reach over 2,250 Microsoft 365 tenants through a supply-chain foothold in 2026 ([Microsoft](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)). Email, cloud and dependencies are the doors that bypass the network.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [DMARC.org overview](https://dmarc.org/overview/): stopping others spoofing your domain
- [GoPhish user guide](https://docs.getgophish.com/user-guide): a phishing simulator, run against lab staff only
- [gitleaks](https://github.com/gitleaks/gitleaks): finds secrets committed to code
- [Trivy documentation](https://trivy.dev/latest/docs/): scans containers and dependencies for known flaws
- [OSV-Scanner](https://google.github.io/osv-scanner/): checks dependencies against a vulnerability database
- [OWASP Top 10](https://owasp.org/Top10/): insecure design and vulnerable components

## Why this step matters

The network is only one way in. A spoofed email asks a person to open the door; a leaked API key in a repo hands over a cloud account; a vulnerable dependency brings the hole in with the code. These are where many real breaches start, and the defences are concrete: authenticate your mail, keep secrets out of code, give keys the least scope, and watch what you depend on.

## What you will learn

- How SPF, DKIM and DMARC stop others spoofing your domain, and how to triage reported mail
- How secrets leak into code and how to keep them out
- How to give cloud keys least privilege
- How to scan dependencies and containers, and act on what you find

## What you will build

SPF, DKIM and DMARC on the lab's mail domain, and a triage tool that scores reported mail against a labelled synthetic set of AI-written lures; secrets moved out of a lab repo and detected by gitleaks in a pre-commit check; least-privilege cloud keys; and Trivy and OSV-Scanner finding a planted vulnerable package and a planted secret, each then fixed.

## Key concepts

- **SPF, DKIM, DMARC:** records that say who may send mail as your domain, sign it, and say what to do if it fails
- **Phishing triage:** scoring reported mail so the dangerous ones reach a human fast
- **Secret sprawl:** keys and passwords ending up in code, logs and chat where they leak
- **Least-privilege keys:** a cloud key that can do only the one job it's for
- **Software supply chain:** the dependencies and containers your code pulls in, each a way for a flaw to enter

## Prerequisites

- [Step 20](../step-20-endpoints/README.md) finished and tagged `step-20-done`.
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

Mail claiming to be from Valmora's domain fails authentication unless it's genuine; the triage tool ranks the labelled lures well; a committed secret is caught before it lands and a leaked one is found; cloud keys can do only their job; and a vulnerable dependency is found and fixed.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| GoPhish | inside Kali (lab/up.sh --with phish), its API, against the lab mail server and made-up staff only |
| gitleaks, Trivy, OSV-Scanner | command line, output to files |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Phishing is simulated only, to made-up staff on the lab mail server; nothing is sent to a real person, ever.
- Recorded, consented deepfake-voice and criminal-AI examples are studied, never produced or run.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 21 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-21-email-cloud-and-supply-chain/README.md first. Start step-21-email-cloud-and-supply-chain/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What does your phishing triage do with a maybe: block, warn, or send to a human?** Decide the three outcomes and their thresholds. The sharp question: what is worse for a bank, a lure that reaches a teller or a real customer email wrongly blocked? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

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

### Evidence to commit

- SPF, DKIM and DMARC records and the pass/fail test
- The triage tool and its score on the labelled set
- GoPhish config proving lab-only, and the click results
- gitleaks blocking a commit; least-privilege keys shown
- Trivy and OSV findings fixed and re-scanned

## Testing targets

- Spoofed mail for the domain fails authentication; genuine mail passes.
- The triage tool scores the labelled lures within your target.
- A committed secret is blocked; a vulnerable dependency is found and fixed.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** What does a DMARC policy of `reject` tell receiving mail servers?

- A. Deliver all mail but add a warning mark to the subject line.
- B. Encrypt all mail to the domain.
- C. Refuse mail claiming to be from the domain that fails SPF and DKIM.
- D. Forward failing mail to the admin.

*Choose one.*

**2.** A secret was committed to a repo and then removed in the next commit. What should you assume?

- A. It is safe, since it was removed.
- B. It is safe if the repo is private.
- C. It only matters if someone starred the repo.
- D. It is leaked; rotate it, because it stays in the history.

*Choose one.*

**3.** Why give a cloud key least privilege?

- A. If it leaks, the damage is limited to the one job it could do.
- B. It makes the key shorter.
- C. It stops the key from ever expiring, so jobs don't fail at night.
- D. It encrypts the bucket.

*Choose one.*

**4.** Why run phishing simulations only against made-up staff on the lab mail server?

- A. Sending lures to real people, even staff, without consent causes harm and may break the rules.
- B. The lab server is faster.
- C. GoPhish only works in a lab.
- D. Real staff would report it to IT, which spoils the result and wastes the security team's time.

*Choose one.*

**5.** OSV-Scanner reports a vulnerable dependency. What is the fix?

- A. Hide the warning.
- B. Rename the package.
- C. Add it to an allowlist so the scanner stops reporting it
- D. Upgrade to a fixed version (or remove it) and re-scan.

*Choose one.*

**6.** What is the main risk of a convincing AI-written lure to a teller?

- A. The email server crashes.
- B. A person is tricked into giving access or moving money.
- C. The network slows down.
- D. The lure installs itself automatically when the message arrives.

*Choose one.*

**7.** Which belongs in a software supply-chain defence?

- A. Rotating staff passwords on a schedule across the company
- B. Segmenting the network.
- C. Scanning dependencies and container images for known flaws.
- D. Encrypting laptops.

*Choose one.*

**8.** DKIM does what to an email?

- A. Encrypts its contents end to end, so only the receiver can read it.
- B. Deletes it if it looks like spam.
- C. Rewrites its links to be safe.
- D. Signs it so the receiver can verify it really came from the domain.

*Choose one.*

**9.** A triage tool blocks a real customer email by mistake. Why does the threshold matter?

- A. Blocking is always the correct choice, since one missed lure costs more than any lost mail.
- B. Blocking real mail and letting lures through are both costs to balance.
- C. Real email can't be blocked.
- D. The threshold has no effect.

*Choose one.*

**10.** Why start DMARC in monitor mode before moving to reject?

- A. To make it work faster.
- B. Because reject isn't allowed for banks until the regulator approves the record.
- C. To find legitimate senders that would be blocked before you turn on reject.
- D. To encrypt the reports.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** Reject stops spoofed mail being delivered at all. A is wrong: that's closer to 'none' or 'quarantine'. B is wrong: DMARC isn't encryption. D is wrong: that's a reporting option, not the policy's effect. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [DMARC.org overview](https://dmarc.org/overview/).

2. **D.** Git history keeps it; treat any committed secret as exposed. A is wrong: removal doesn't erase history. B is wrong: private repos get shared and cloned. C is wrong: stars are irrelevant. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [gitleaks](https://github.com/gitleaks/gitleaks).

3. **A.** A narrow key limits blast radius. B is wrong: length is unrelated. C is wrong: expiry is separate. D is wrong: scope isn't encryption. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP Top 10](https://owasp.org/Top10/).

4. **A.** No real person receives a lure in this bootcamp. B is wrong: speed isn't it. C is wrong: GoPhish works anywhere; the rail is yours. D is wrong: the rule is about harm, not detection. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [GoPhish user guide](https://docs.getgophish.com/user-guide).

5. **D.** Supply-chain findings are fixed by updating and re-scanning. A is wrong: hiding doesn't fix. B is wrong: renaming changes nothing. C is wrong: allowlisting a known-vulnerable package keeps the risk. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [OSV-Scanner](https://google.github.io/osv-scanner/).

6. **B.** Phishing works on people; the human is the target. A is wrong: lures don't crash servers. C is wrong: not a performance issue. D is wrong: a lure needs a person to act. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [DMARC.org overview](https://dmarc.org/overview/).

7. **C.** The supply chain is the code you pull in. A is wrong: that's authentication. B is wrong: that's the network. D is wrong: that's endpoints. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Trivy documentation](https://trivy.dev/latest/docs/).

8. **D.** A cryptographic signature proves the sender domain. A is wrong: DKIM signs, it doesn't encrypt the body. B is wrong: that's a filter's job. C is wrong: that's a link-rewriting gateway. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [DMARC.org overview](https://dmarc.org/overview/).

9. **B.** False positives and false negatives both have a price. A is wrong: over-blocking harms the business. C is wrong: it clearly can be blocked, that's the problem. D is wrong: the threshold sets the balance. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [OWASP Top 10](https://owasp.org/Top10/).

10. **C.** Monitor mode shows what reject would break, so you fix it first. A is wrong: speed isn't it. B is wrong: reject is allowed and recommended once ready. D is wrong: reports aren't encrypted by the mode. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [DMARC.org overview](https://dmarc.org/overview/).

</details>

## Submission checklist

- [ ] **Email:** SPF, DKIM, DMARC, and a triage tool scored on labelled lures.
- [ ] **Phishing exercise:** lab mail server and made-up staff only, proven.
- [ ] **Secrets:** gitleaks blocking a commit; config in secrets.
- [ ] **Cloud keys:** least privilege shown.
- [ ] **Supply chain:** Trivy and OSV findings fixed and re-scanned.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-21-done` and pushed to your fork.

## References

- [DMARC overview](https://dmarc.org/overview/)
- [Trivy](https://trivy.dev/latest/docs/)
- [OSV-Scanner](https://google.github.io/osv-scanner/)
- [The loop](../docs/the-loop.md)

---

[← Step 20](../step-20-endpoints/README.md) · [Roadmap](../README.md#roadmap) · [Step 22 →](../step-22-detection-engineering/README.md)
