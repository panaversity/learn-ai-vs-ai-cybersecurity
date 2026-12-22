# Step 22: Detection Engineering

You turn defence into something measured. You write detection rules and network intrusion detection, test them by replaying milestone 3's attacks, and hold yourself to a false-alarm budget. Then you put the thesis to the test: Sentinel is benchmarked against rules alone on the same data, and you report where each wins. The step's hard lesson is alert fatigue: in one test a scan raised more than 1,900 alerts before a rule was tuned, and one after. Milestone 4 ends with your defence.

> 🏦 **Valmora's ask:** Farah's team drowns in alerts and still misses the real one. She wants detections that catch the attacks that matter, few enough false alarms that people still read them, and an honest answer to whether the AI defender beats plain rules.

> 🎓 **In a class?** This step is part of **class 19 of 26** at the beginner pace, or **class 10 of 15** (with steps 20 and 21) at the faster pace. Open the [class 10 workspace](../docs/classes/class-10.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 4. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** The bootcamp's thesis, 'only AI can defend against AI', is tested here, not assumed. You test whether the AI defender beats plain rules on this evidence, and you earn credit for an honest verdict whichever way it falls.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): evals: measuring a worker against a labelled set with a threshold

**Official docs**

- [Sigma rules](https://sigmahq.io/docs/basics/rules.html): detection rules in a portable format
- [Suricata documentation](https://docs.suricata.io/en/latest/): network intrusion detection rules
- [Zeek documentation](https://docs.zeek.org/en/current/): rich network logs to detect on
- [MITRE ATT&CK](https://attack.mitre.org/): the techniques your rules should map to

## Why this step matters

Anyone can write a rule that fires; the craft is writing rules that catch real attacks without burying the team in noise. A detection that fires thousands of times is worse than none, because people stop reading. Replaying real attacks measures a rule honestly, and benchmarking Sentinel against rules alone turns the bootcamp's slogan into a number you can defend either way.

## What you will learn

- How to write detection rules in Sigma and Suricata that map to ATT&CK
- How to test detections by replaying recorded attacks
- How to set and keep a false-alarm budget, and why alert fatigue is dangerous
- How to benchmark the AI defender against rules alone and report both honestly

## What you will build

A set of Sigma and Suricata rules for the attacks from milestone 3, each mapped to ATT&CK and tested by replay; a false-alarm budget with a tuned rule shown before and after, reported with your own alert counts; and a benchmark of Sentinel against the rules-only baseline on the same replayed data, reporting detection rate, false alarms, time to respond and cost.

## Key concepts

- **Detection rule:** a pattern over logs or traffic that raises an alert, ideally mapped to a known technique
- **True and false positives:** a real detection versus a false alarm; the balance decides whether alerts get read
- **Alert fatigue:** so many alerts that people stop reading them, so the real one is missed
- **Baseline:** a simple comparison (here, rules alone) that any smarter system must beat to be worth it
- **Detection as code:** rules kept in files, version-controlled and tested like code

## Prerequisites

- [Step 21](../step-21-email-cloud-and-supply-chain/README.md) finished and tagged `step-21-done`.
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

Each milestone-3 attack is caught by a rule on replay; a noisy rule is tuned down to one true alert, with your own before-and-after counts recorded, without losing the true catch; and the benchmark reports, honestly, where Sentinel beats rules alone and where it doesn't, with the cost of each.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Sigma, Suricata, Zeek | rules in files; replays driven by your agent |
| Sentinel and the baseline | both run over the same recorded attacks; you compare the numbers |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Detections are tested by replaying recorded, synthetic attacks, never by generating live attack traffic.
- The benchmark reports the measured result honestly, whichever approach wins.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 22 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-22-detection-engineering/README.md first. Start step-22-detection-engineering/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is Valmora's false-alarm budget, and what do you do with a rule that blows it?** Decide how many false alarms per day the team can really read, and your rule for a detection that exceeds it: tune, suppress or drop. The sharp question: when is a noisy rule still worth keeping? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 22 in the Decisions table of step-22-detection-engineering/NOTES.md. The question is: What is Valmora's false-alarm budget, and what do you do with a rule that blows it? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write detection rules for milestone 3's attacks.

```text
For the recon, web, password and lateral-movement attacks from steps 15 to 19, write Sigma rules for the host and Suricata rules for the network, each mapped to an ATT&CK technique, kept in detections/ as code. Explain what each one keys on.
```

**4.** Test by replaying the attacks.

```text
Replay the recorded attacks from milestone 3 (from their evidence files, not live) past your rules and show me which fired and which missed. For each miss, improve the rule and replay again.
```

**5.** Meet the alert-fatigue lesson head-on.

```text
Take a broad rule (for example 'any connection to a new port') and run a normal lab day past it. Show me how many alerts it raises; in our testing one scan produced more than 1,900. Then tune it against my false-alarm budget until it raises one alert for the real scan and few or none otherwise, without losing the true catch. Record both numbers.
```

**6.** Benchmark Sentinel against rules alone.

```text
Run two detectors over the same recorded attacks and normal traffic: your Sigma and Suricata rules alone, and Sentinel using the same inputs. Report a table: detection rate, false alarms, median time to a case, and model cost per investigation. Be specific about where the rules win and where Sentinel wins.
```

**7.** Explain the result, whichever way it went.

```text
Write the benchmark up in NOTES.md: for each attack, which approach caught it and why, and your honest view of the thesis 'only AI can defend against AI' on this evidence. If plain rules did as well or better on any attack, say so and explain why; if they did not, say that too.
```

**8.** Hunt for autonomous attack agents.

```text
Read docs/real-cases.md on ARTEX, Cairn and Strix, the open-source AI attack frameworks seen in real breaches this year; we study them and never run them. Using Raider's recorded drill traffic as the stand-in, write three rules that key on how an AI agent attacks rather than on any one tool: many different techniques against many hosts in minutes, a failed request rewritten and retried at once, and a new credential used almost as soon as it was taken; then a rule for the FBI's sign that matters most here, any lab machine other than Sentinel's bridge or the support worker calling an AI model's API; then a fifth, weaker rule from the FBI's indicators in docs/the-adversary.md (user agents that claim to be an authorized security scan), and say why an attacker can dodge it. Then, from Kali, check that no AI agent console (an unauthenticated web page on ports 8000 or 8080, the way Cairn and Strix ship) is reachable anywhere in Valmora HQ, and add that check to tests/. Show me the rules firing on the replay and the console check passing.
```

**9. Go further (optional, not graded).** Build a detector in Go that hunts for autonomous attack agents.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/detector: it reads recorded logs from a file as a stream and applies my three rules for spotting an AI attack agent (many techniques against many hosts in minutes, a failed request rewritten and retried at once, a stolen credential used almost as soon as it is taken). Run it on Raider's recorded drill traffic and on a normal lab day, and compare its hits and false alarms with my Sigma and Suricata rules. Use Go's profiler to show me where it spends its time. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI versus AI drill.** Replay milestone 3's attacks and count what you catch.

```text
Replay every milestone-3 attack past your rules and Sentinel. Score detection rate, false alarms and time to respond for each, and list what neither caught, as the milestone's drill. Put the scorecard in NOTES.md.
```

**11. AI-closed check.** Given a day of alerts with a false-alarm budget, decide with AI closed which rules to tune, suppress or keep, and justify each. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-22-detection-engineering. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-22-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `detections/` with Sigma and Suricata rules mapped to ATT&CK
- Replay results, misses improved
- The tuned rule, with its before and after alert counts shown
- The Sentinel-versus-rules benchmark table
- Your milestone 4 defence link in `NOTES.md`

## Testing targets

- Every milestone-3 attack is caught on replay.
- The tuned rule stays within the false-alarm budget and keeps the true catch.
- The benchmark reports both systems' numbers on the same data.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why is a detection rule that fires 1,953 times a day a problem, even if it catches the real attack?

- A. It uses too much disk space for the logs, so older evidence is deleted sooner.
- B. People stop reading its alerts, so the real one is missed in the noise.
- C. It slows the network.
- D. It is against the rules to have many alerts.

*Choose one.*

**2.** What makes replaying recorded attacks a good way to test a detection?

- A. It measures the rule against real attack data safely and repeatably.
- B. It generates fresh live attacks against production each time it runs.
- C. It needs no rules at all.
- D. It only works on the internet.

*Choose one.*

**3.** Why benchmark Sentinel against rules alone?

- A. To prove that AI is always better than rules, so the rules can go.
- B. To replace all the rules.
- C. To raise the model's cost.
- D. To find honestly where AI adds value and where it doesn't.

*Choose one.*

**4.** A rule catches the real scan but also fires on normal backups. What should you do first?

- A. Delete the rule.
- B. Tune it to exclude the known-normal backups without losing the catch.
- C. Ignore the false alarms, since the analysts already know the backups cause them.
- D. Stop the backups.

*Choose one.*

**5.** What does it mean to keep detections as code?

- A. Rules are typed into the SIEM by hand each time.
- B. Rules are kept secret from the team.
- C. Rules are written only in the model's prompt.
- D. Rules live in version-controlled files, tested like software.

*Choose one.*

**6.** A false positive and a false negative, which is which?

- A. False positive: a false alarm. False negative: a missed real attack.
- B. False positive: a missed attack. False negative: a false alarm.
- C. Both mean the rule didn't fire.
- D. Both mean the rule fired.

*Choose one.*

**7.** The benchmark shows plain rules beat Sentinel on a simple port scan. How should you report it?

- A. Hide it to protect the thesis.
- B. Retune the test until Sentinel wins, since the thesis says it should.
- C. State it plainly and explain why rules suffice for that case.
- D. Remove the port-scan test.

*Choose one.*

**8.** The rules for AI agents key on behaviour, not on one tool's name. Why?

- A. The agent can switch tools while the behaviour stays the same.
- B. Tool names are never written to logs by any endpoint or network sensor.
- C. MITRE ATT&CK forbids naming a specific tool in any detection rule.
- D. Behaviour rules never raise a false alarm.

*Choose one.*

**9.** What is a false-alarm budget?

- A. A budget for buying detection tools, set by the CISO at the start of each year.
- B. The time allowed to write a rule.
- C. The number of real attacks per day.
- D. A limit on false alarms the team can handle, used to keep or tune rules.

*Choose one.*

**10.** Median time to respond is part of the benchmark. Why measure it, not just detection rate?

- A. Speed is the only thing that matters.
- B. Detection rate can't be measured on a replay, so speed is all we have.
- C. A detection that comes too late to act on is worth little.
- D. It makes the report longer.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Alert fatigue is the danger; a buried true positive is a miss. A is wrong: disk isn't the main issue. C is wrong: logging doesn't slow the network much. D is wrong: no such rule; the problem is human attention. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

2. **A.** Replay is safe, repeatable and honest. B is wrong: replay uses recorded data, not live attacks. C is wrong: you're testing rules. D is wrong: it runs in the lab. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Suricata documentation](https://docs.suricata.io/en/latest/).

3. **D.** A baseline keeps the thesis honest. A is wrong: the point is to test, not assume. B is wrong: rules and AI work together. C is wrong: cost is measured, not raised for its own sake. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

4. **B.** Tuning removes known-good triggers while keeping the true positive. A is wrong: that loses the catch. C is wrong: ignoring leads to fatigue. D is wrong: don't break the business. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Sigma rules](https://sigmahq.io/docs/basics/rules.html).

5. **D.** Detection as code gives history, review and tests. A is wrong: hand entry has no history. B is wrong: the team shares them. C is wrong: a prompt isn't a tested rule. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Sigma rules](https://sigmahq.io/docs/basics/rules.html).

6. **A.** Positive means it fired; false means it was wrong to. B is wrong: reversed. C is wrong: a false negative is a silent miss. D is wrong: a false negative didn't fire. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

7. **C.** Honesty earns credit; a known case where rules win is expected. A is wrong: hiding it is dishonest. B is wrong: gaming the result is dishonest. D is wrong: removing the test hides the truth. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

8. **A.** The behaviour stays the same when the tool changes, so behaviour rules still catch it. B is wrong: tools are often named in logs, though an attacker can rename one. C is wrong: ATT&CK tags techniques; it doesn't ban tool names. D is wrong: behaviour rules can false-alarm too, which is what the budget is for. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

9. **D.** It keeps alerting within what people can actually read. A is wrong: not money. B is wrong: not time to write. C is wrong: not the attack rate. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

10. **C.** Both catching and catching in time matter. A is wrong: detection rate matters too. B is wrong: it can be measured. D is wrong: it's a real metric, not padding. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

</details>

## Submission checklist

- [ ] **Rules:** Sigma and Suricata for milestone 3's attacks, mapped to ATT&CK, as code.
- [ ] **Replay:** every attack caught, misses fixed.
- [ ] **Alert fatigue:** a noisy rule tuned down, with its before and after alert counts recorded.
- [ ] **Benchmark:** Sentinel against rules alone, detection, false alarms, time and cost, all measured the same way.
- [ ] **Honest result:** your reading of each attack recorded, including where rules did as well as or better than Sentinel and where they did not.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-22-done` and pushed to your fork.

## References

- [The SOC](../docs/the-soc.md)
- [Sigma rules](https://sigmahq.io/docs/basics/rules.html)
- [Suricata documentation](https://docs.suricata.io/en/latest/)
- [The loop](../docs/the-loop.md)

---

[← Step 21](../step-21-email-cloud-and-supply-chain/README.md) · [Roadmap](../README.md#roadmap) · [Step 23 →](../step-23-valmoras-ai-support-worker/README.md)
