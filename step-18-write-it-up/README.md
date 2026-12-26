# Step 18: Write It Up

A test nobody can read is worth nothing. You turn milestone 3's findings into a professional penetration-test report and a responsible-disclosure letter: an executive summary a board can act on, findings with evidence and severity, clear fixes, and a retest of every one. This is the deliverable an FDE hands a client, and milestone 3 ends with your defence of it.

> 🏦 **Valmora's ask:** Farah has to take your findings to the board and to the regulator. She needs a report that a non-technical director understands in the first page and a fixer can act on in the rest, with proof that what you reported is really fixed.

> 🎓 **In a class?** This step is part of **class 16 of 26** at the beginner pace, or **class 9 of 15** (with steps 17 and 19) at the faster pace. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 3. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Published write-ups from Anthropic, AWS and Microsoft on the 2025 to 2026 AI-driven attacks are models of clear reporting; you follow their shape for your own.

> ⚔️ **Milestone 3: ethical hacking on your own lab.** In step 15 you build **Raider**, your own Agentic Offensive Framework: an agent loop you give one goal, that then plans, drives trusted tools and retries on its own, the mirror of the Sentinel you built in Milestone 2 ([the adversary](../docs/the-adversary.md#build-your-own-aof-meet-raider)). You approve the goal and the plan, then let Raider run autonomously at machine speed; the sealed network keeps every attack inside the lab, Raider checks each command against the scope guard before it runs, and you only study the real ARTEX, never run it. Every drill ends in the loop: find, attack, fix, prove, detect ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final): a standard shape for a security test report
- [ISO/IEC 29147: vulnerability disclosure](https://www.iso.org/standard/72311.html): how to disclose a vulnerability responsibly
- [CVSS v4.0 specification (FIRST)](https://www.first.org/cvss/v4-0/): scoring each finding consistently

## Why this step matters

The work of an FDE and a security consultant is judged by the report, not the exploit. A good report ranks findings by business risk, explains each so the right person can fix it, and proves the fix with a retest. Responsible disclosure is the other half: finding a hole in someone else's system carries a duty to report it well and not misuse it. Both are skills you practise here on your own lab's findings.

## What you will learn

- How to structure a penetration-test report: summary, scope, findings, evidence, fixes, retest
- How to write for two readers at once: a board and an engineer
- How to disclose a vulnerability responsibly to an owner or a CERT
- How to retest and prove every finding is closed

## What you will build

`REPORT.md` for milestone 3: an executive summary, the scope and rules of engagement, each finding with evidence, CVSS 4.0 severity, business impact and a fix, and a retest result for every one; and `disclosure-letter.md`, a responsible-disclosure letter for a finding in a system you don't own.

## Key concepts

- **Executive summary:** the first page a leader reads: what was tested, what was found, what to do
- **Rules of engagement:** the agreed scope, timing and limits of a test, written down before it starts
- **Business impact:** what a finding means in money, data or trust, not just its technical score
- **Retest:** checking, after fixes, that each finding is truly closed
- **Responsible disclosure:** reporting a flaw to its owner or a CERT, privately, with time to fix

## Prerequisites

- [Step 17](../step-17-passwords-and-the-directory/README.md) finished and tagged `step-17-done`.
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

The report's first page would let Farah brief the board, every finding has evidence and a fix an engineer could follow, each one is retested and marked closed or open, and the disclosure letter is one a real owner could act on without needing to chase you.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Your report | Markdown you write with your agent; evidence pulled from earlier steps' folders |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Every finding in the report comes from your own lab; the disclosure letter is a template about a hypothetical third-party system, sent to no one.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 18 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-18-write-it-up/README.md first. Start step-18-write-it-up/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How do you rank findings for a board: by technical severity or by business impact?** A high-severity flaw on a low-value system versus a medium on the payments path: which leads your report? Decide and apply it. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 18 in the Decisions table of step-18-write-it-up/NOTES.md. The question is: How do you rank findings for a board: by technical severity or by business impact? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Gather the evidence from milestone 3.

```text
Collect the findings from steps 13 to 17 (the FINDINGS.md files, scan outputs, the exploit proof, the BloodHound paths) and list them with their evidence files. Flag any finding whose evidence is thin, so I can strengthen it before it goes in the report.
```

**4.** Write the executive summary.

```text
Draft an executive summary for REPORT.md following my design-call ranking: in plain language, what was tested, the three things that matter most, and what Valmora should do first. No jargon. I'll edit it; show me where you've assumed a technical reader and fix it.
```

**5.** Write the findings.

```text
For each finding, write a section: title, CVSS 4.0 severity, where it is, business impact, evidence (with the file), how to reproduce it in the lab, and the fix. Keep attacker detail to what a fixer needs. Order them by my ranking.
```

**6.** Retest every finding.

```text
Rerun the check for each finding and mark it closed or still open in the report, with the evidence of the retest. For anything still open, say why and what the risk is meanwhile.
```

**7.** Write a responsible-disclosure letter.

```text
Write disclosure-letter.md: a template letter reporting a hypothetical flaw found in a system Valmora doesn't own, to its owner and to the national CERT (PKCERT in Pakistan, or the learner's own). Include what to say, what not to say, and how long to wait. Make clear it is a template and is sent to no one.
```

**8. Go further (optional, not graded).** Test again after every change. A fix can come undone when somebody changes a firewall rule or rebuilds a server, and a yearly test won't notice. So big companies are starting to test all the time. You do the same in your lab, on demand.

```text
Build a retest that I can run again after every lab change. In raider/retest/, keep a list of the findings I have closed in steps 13 to 17, each with the exact check that proved it closed. This is not a new attack: Raider runs only the checks on that list, plans nothing and tries nothing else. Every check goes through the one function in raider/ that starts tools, with its scope check, limits and stop switch. If a check needs a tool that function doesn't allow, put the finding on a retest-by-hand list; don't add the tool. One command runs the whole list and gives each finding one of three results: still closed, reopened, or couldn't check. A check that failed to run is never still closed. Write a drill plan in NOTES.md with every command and wait for my approval; a new or changed check needs my approval again. Then prove that it works: with my approval, undo one fix in the lab, run the list and show me that finding reopened, put the fix back, and show me it closed. I start every run myself; don't schedule it and don't put it in GitHub's CI, which can't reach my lab.
```

**9. AI-closed check.** Given one finding's evidence, write its executive-summary line and its business-impact sentence yourself, with AI closed, then compare. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-18-write-it-up. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-18-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `REPORT.md`: summary, scope, findings with evidence and CVSS, fixes, retests
- `disclosure-letter.md`
- Your milestone 3 defence link in `NOTES.md`

## Testing targets

- Every finding in the report links to real evidence in the fork.
- Every finding is marked closed (with a retest) or open (with a reason).
- The report reads clearly to both a board and an engineer (checked in your defence).

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** What belongs on the first page of a penetration-test report?

- A. The raw scanner output.
- B. A list of every command run during the test, in order, with its full output.
- C. The tester's tool versions.
- D. An executive summary: what was tested, what matters most, what to do.

*Choose one.*

**2.** A finding is technically high but on a system with no real data. How should the report rank it?

- A. Always at the top, because it is high.
- B. Leave it out, since the data is low value.
- C. By business impact, which may put it below a medium.
- D. Let the scanner's order decide.

*Choose one.*

**3.** What is the purpose of a retest?

- A. To prove each reported finding is actually fixed.
- B. To find new findings.
- C. To re-run the whole scan from scratch and see whether anything new has appeared.
- D. To bill the client again.

*Choose one.*

**4.** Responsible disclosure of a flaw in someone else's system means what?

- A. Report it privately to the owner or a CERT and give time to fix.
- B. Publish it at once so everyone can defend.
- C. Exploit it first to measure the real impact, then report it with the evidence.
- D. Sell it to the highest bidder.

*Choose one.*

**5.** Why write a finding for two readers?

- A. To make the report longer.
- B. Boards set priorities and engineers make fixes; each needs their part.
- C. To hide the technical detail.
- D. Because the regulator requires exactly two sections.

*Choose one.*

**6.** What are rules of engagement in a test report?

- A. The firewall rules in place on the day the test begins and ends
- B. The order findings are fixed.
- C. The tester's pay.
- D. The agreed scope, timing and limits, written before the test.

*Choose one.*

**7.** A finding's evidence is a single unlabelled screenshot. What should you do before it goes in the report?

- A. Remove the finding.
- B. Raise its severity so the missing proof matters less to the reader.
- C. Trust it and move on.
- D. Strengthen it: add the request, response and steps to reproduce.

*Choose one.*

**8.** Which sentence is a business-impact statement, not a technical one?

- A. The login endpoint is vulnerable to SQL injection.
- B. An attacker could transfer funds from any customer account.
- C. The query concatenates user input.
- D. The CVSS base score is 9.8.

*Choose one.*

**9.** When should a finding be marked 'open' in the final report?

- A. When the client dislikes the fix.
- B. When it is low severity, since low findings can be left in the report as accepted.
- C. When the retest shows it isn't fixed, with the reason and interim risk.
- D. When there wasn't time to test it.

*Choose one.*

**10.** Why follow published write-ups like Anthropic's or AWS's as models?

- A. They show how to explain a real attack clearly to a mixed audience.
- B. They reveal working exploit code that testers can copy for their own reports.
- C. They are legally required reading.
- D. They set the CVSS scores.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Leaders read the summary; detail comes later. A is wrong: raw output is an appendix. B is wrong: commands are evidence, not the summary. C is wrong: versions go in scope or appendices. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final).

2. **C.** Business impact leads the ranking for a board. A is wrong: severity isn't impact. B is wrong: it still belongs, ranked honestly. D is wrong: scanner order isn't risk. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [CVSS v4.0 specification (FIRST)](https://www.first.org/cvss/v4-0/).

3. **A.** A report without retests claims fixes it hasn't checked. B is wrong: that's a new engagement. C is wrong: a retest targets the findings. D is wrong: not the purpose. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final).

4. **A.** Private report, reasonable time, no misuse. B is wrong: immediate full disclosure can cause harm. C is wrong: exploiting it is a crime. D is wrong: selling it is a crime. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [ISO/IEC 29147: vulnerability disclosure](https://www.iso.org/standard/72311.html).

5. **B.** Each reader needs a different level of detail. A is wrong: length isn't the goal. C is wrong: detail is included, placed well. D is wrong: no such rule. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final).

6. **D.** They define what was in and out of bounds. A is wrong: those are controls. B is wrong: that's remediation. C is wrong: not that. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final).

7. **D.** Evidence must let someone reproduce and verify. A is wrong: a real finding deserves good evidence. B is wrong: severity isn't a cover. C is wrong: thin evidence undermines the report. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final).

8. **B.** Impact speaks in money, data and trust. A is wrong: that's the technical finding. C is wrong: that's the cause. D is wrong: that's the score. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [CVSS v4.0 specification (FIRST)](https://www.first.org/cvss/v4-0/).

9. **C.** Honesty about what's still open is part of the report. A is wrong: preference isn't the test. B is wrong: severity doesn't decide open or closed. D is wrong: then say it's untested, not closed. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final).

10. **A.** Good public reports are templates for clarity. B is wrong: they don't hand out exploits. C is wrong: not required. D is wrong: they don't set scores. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Anthropic: Disrupting the first reported AI-orchestrated cyber espionage campaign](https://www.anthropic.com/news/disrupting-AI-espionage).

</details>

## Submission checklist

- [ ] **Report:** summary, scope, findings, evidence, fixes, retests.
- [ ] **Two readers:** a board-level first page and engineer-level fixes.
- [ ] **Retest:** every finding closed or open with a reason.
- [ ] **Disclosure:** a responsible-disclosure letter template.
- [ ] **Milestone 3:** findings traced to steps 13 to 17.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-18-done` and pushed to your fork.

## References

- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final)
- [ISO/IEC 29147 vulnerability disclosure](https://www.iso.org/standard/72311.html)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 17](../step-17-passwords-and-the-directory/README.md) · [Roadmap](../README.md#roadmap) · [Step 19 →](../step-19-segmentation-and-zero-trust/README.md)
