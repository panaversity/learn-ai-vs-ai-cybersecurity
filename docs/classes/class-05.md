# Class 5 of 15: Troubleshooting lab: Milestone 1 defence

> 🎓 **At the 26-class beginner pace,** this workspace covers class 9: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [08 Troubleshoot the Whole Network](../../step-08-troubleshoot-the-whole-network/).

**After this class:** finish the steps at home, record the defence, and submit milestone 1.

> 🧭 **Use Claude for this step.** The security work starts in step 13, and for that we recommend [OpenCode](../set-up-opencode.md) as the best coding agent ([why](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 08.**

- [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/): how to work through something that has gone wrong, calmly and in order

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): all five domains: this step is the whole exam in one lab
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): the show commands you'll name
- [tshark manual](https://www.wireshark.org/docs/man-pages/tshark.html): packets, when show commands aren't enough

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 2:45 | Step 08: instructions 1 to 4, every command approved and explained |
| 2:45 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 08: Troubleshoot the Whole Network

> 🏦 **Valmora's ask:** Before Farah trusts the network to the security work, she wants proof that you can fix it at 2 a.m. without help: five faults, one hour, and an explanation of each that her team could follow.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step in your bootcamp Claude project, in the Code tab on your fork folder.

```text
This is step 08 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-08-troubleshoot-the-whole-network/README.md first. Start step-08-troubleshoot-the-whole-network/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is your troubleshooting method, and when do you switch from one approach to another?** Write your own one-page method before the lab: where you start for "nothing works", for "one site is slow" and for "one user can't reach one server". Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../design-calls.md)). Claude argues against your call; it never makes it.

```text
I've written my design call for step 08 in the Decisions table of step-08-troubleshoot-the-whole-network/NOTES.md. The question is: What is your troubleshooting method, and when do you switch from one approach to another? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write your method, then ask Claude to attack it.

```text
Read my troubleshooting-method.md. Don't rewrite it. Tell me three faults it would be slow to find, and why, so I can improve it myself.
```

**4.** Practise one fault per domain with Claude as coach.

```text
Plant one fault from CCNA domain 1 (for example a wrong mask or an MTU mismatch). Coach me: after each command I name, ask me what I expect to see before you run it, then run it. Don't tell me the answer. Do the same for one fault from each of domains 2 to 5.
```

### At home

**5.** Run the timed lab: five faults, one hour, AI closed.

```text
Start the timed lab. Plant five faults, one from each CCNA domain, and record what you planted in a sealed file, step-08-troubleshoot-the-whole-network/evidence/planted.md, that you don't show me. Then run only the exact commands I name, show me their output, and say nothing else until I say "done" or the hour ends. Record each command I named and the time.
```

**6.** Compare your diagnosis with Claude's.

```text
Now open evidence/planted.md. For each fault, compare what I found with what you planted. Then diagnose the same five faults yourself from scratch on a fresh copy of the lab, and show me your commands. Tell me where you were faster than me, and where I was right and you weren't.
```

**7. AI-closed check.** The timed lab is the AI-closed check: five faults, one hour, you name every command. Close the chat's suggestions: you name every command, Claude only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**8. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-08-troubleshoot-the-whole-network. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**9. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-08-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Five faults found and fixed inside an hour, with AI closed: for each one, the symptom, the commands you named in order and why, the cause, the fix and the proof it works. Your comparison with Claude's diagnosis is honest about where it was faster and where it was wrong.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 6 →](class-06.md)
