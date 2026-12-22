# Step 08: Troubleshoot the Whole Network

Milestone 1 ends the way CCNA and real jobs do: with a broken network and a clock. Your agent plants faults across switching, routing, services and security; you find and fix them with a written, layer-by-layer method and AI closed, naming every command while your agent only runs it. Then you compare your diagnosis with your agent's, and you defend the milestone.

> 🏦 **Valmora's ask:** Before Farah trusts the network to the security work, she wants proof that you can fix it at 2 a.m. without help: five faults, one hour, and an explanation of each that her team could follow.

> 🎓 **In a class?** This step is part of **class 9 of 26** at the beginner pace, or **class 5 of 15** at the faster pace. Open the [class 5 workspace](../docs/classes/class-05.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 1. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity), CCNA 2 (Switching and network access), CCNA 3 (IP routing), CCNA 4 (Network services and security), CCNA 5 (AI, and network operations and management); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

> ⚡ **Fast track.** If you already hold CCNA, you can test out of steps 1 to 7: set up the lab from their checklists (your agent may do it with you), then pass this step's timed lab and defence. You save about 55 to 70 hours ([fast track](../docs/fast-track.md)).

## Learn first

- [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/): how to work through something that has gone wrong, calmly and in order

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): all five domains: this step is the whole exam in one lab
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): the show commands you'll name
- [tshark manual](https://www.wireshark.org/docs/man-pages/tshark.html): packets, when show commands aren't enough

## Why this step matters

Anyone can configure a network with a good guide and an AI. Troubleshooting is what employers pay for, and what CCNA tests hardest, because it needs the whole model in your head at once. Doing it with AI closed is the proof that the first seven steps made you an engineer, not a supervisor of one. It is also the base of every security step to come: an alert is a symptom, and finding its cause is troubleshooting.

## What you will learn

- A written troubleshooting method: bottom-up, top-down, divide and conquer, and follow the path
- How to choose the next command from a symptom instead of trying everything
- How to explain a fault and its fix so someone else can follow
- How your diagnosis compares with an AI's, and where each was faster

## What you will build

`troubleshooting-method.md`: your own method in one page; a timed lab of five planted faults (one per CCNA domain) found and fixed with AI closed, with each command you named and why; a comparison of your diagnoses with your agent's; and your milestone 1 defence.

## Key concepts

- **Bottom-up:** start at the physical layer and work up; good when the symptom is "nothing works"
- **Divide and conquer:** start in the middle (can I ping the gateway?) and go up or down from the result
- **Follow the path:** trace a packet hop by hop from source to destination
- **Symptom, cause, fix, proof:** the four parts of a good fault report

## Prerequisites

- [Step 07](../step-07-the-network-as-code/README.md) finished and tagged `step-07-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Five faults found and fixed inside an hour, with AI closed: for each one, the symptom, the commands you named in order and why, the cause, the fix and the proof it works. Your comparison with your agent's diagnosis is honest about where it was faster and where it was wrong.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| FRRouting, Linux networking, tshark | command line; in the timed lab, your agent runs only the exact commands you name |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- In the timed lab, your agent doesn't suggest, hint or explain until you have written your answer.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 08 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-08-troubleshoot-the-whole-network/README.md first. Start step-08-troubleshoot-the-whole-network/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is your troubleshooting method, and when do you switch from one approach to another?** Write your own one-page method before the lab: where you start for "nothing works", for "one site is slow" and for "one user can't reach one server". Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 08 in the Decisions table of step-08-troubleshoot-the-whole-network/NOTES.md. The question is: What is your troubleshooting method, and when do you switch from one approach to another? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write your method, then ask your agent to attack it.

```text
Read my troubleshooting-method.md. Don't rewrite it. Tell me three faults it would be slow to find, and why, so I can improve it myself.
```

**4.** Practise one fault per domain with your agent as coach.

```text
Plant one fault from CCNA domain 1 (for example a wrong mask or an MTU mismatch). Coach me: after each command I name, ask me what I expect to see before you run it, then run it. Don't tell me the answer. Do the same for one fault from each of domains 2 to 5.
```

**5.** Run the timed lab: five faults, one hour, AI closed.

```text
Start the timed lab. Plant five faults, one from each CCNA domain, and record what you planted in a sealed file, step-08-troubleshoot-the-whole-network/evidence/planted.md, that you don't show me. Then run only the exact commands I name, show me their output, and say nothing else until I say "done" or the hour ends. Record each command I named and the time.
```

**6.** Compare your diagnosis with your agent's.

```text
Now open evidence/planted.md. For each fault, compare what I found with what you planted. Then diagnose the same five faults yourself from scratch on a fresh copy of the lab, and show me your commands. Tell me where you were faster than me, and where I was right and you weren't.
```

**7. AI-closed check.** The timed lab is the AI-closed check: five faults, one hour, you name every command. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**8. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-08-troubleshoot-the-whole-network. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**9. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-08-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `troubleshooting-method.md`
- The timed lab log: each fault's symptom, your commands, cause, fix and proof
- `evidence/planted.md` and the comparison with your agent
- Your defence video link in `NOTES.md`

## Testing targets

- All five faults fixed and proven inside the hour (or the overrun recorded honestly).
- The lab's full checks pass after your fixes: `tests/zones.sh`, OSPF neighbours, services and the VPN.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A user can ping the default gateway but not a server at HQ. Which approach fits best?

- A. Start at the physical layer on the user's cable and work upwards from there.
- B. Reboot the user's switch first.
- C. Check the server's application logs first.
- D. Follow the path from the gateway towards the server.

*Choose one.*

**2.** Interfaces on both ends of a link show up/up, but OSPF stays in EXSTART. What is the most likely cause?

- A. A wrong area number.
- B. A shut interface.
- C. An MTU mismatch.
- D. Mismatched hello timers.

*Choose one.*

**3.** A host has IP 10.1.10.50/24 and gateway 10.1.11.1. What will happen?

- A. It reaches everything, since the gateway is close.
- B. It gets no IP address.
- C. It reaches only the gateway.
- D. It reaches local hosts but nothing off the subnet.

*Choose one.*

**4.** Two hosts in the same VLAN on different switches can't talk; hosts on the same switch can. What is most likely wrong?

- A. The hosts have wrong default gateways, so their frames never leave the VLAN.
- B. OSPF isn't running.
- C. The VLAN isn't allowed on the trunk between the switches.
- D. DNS isn't working.

*Choose one.*

**5.** Which command shows, in one line per interface, each interface's IP address and up/down status?

- A. `show running-config`
- B. `show ip interface brief`
- C. `show ip route`
- D. `show vlan brief`

*Choose one.*

**6.** Branch users can reach HQ by IP but not by name. Which service do you check first?

- A. DHCP
- B. NTP
- C. DNS
- D. SNMP

*Choose one.*

**7.** After a change, a new ACL line `deny ip any any` was added at the top. What breaks?

- A. Only the traffic that wasn't already permitted by an earlier ACL on the router.
- B. All traffic through that interface in that direction.
- C. Nothing, since there is an implicit deny anyway.
- D. Only management traffic.

*Choose one.*

**8.** Why compare your diagnosis with the agent's after the timed lab, not during it?

- A. So the lab measures your own skill, and the comparison shows where AI helps.
- B. Because the agent is not allowed to see the lab.
- C. Because AI is usually wrong about networks, so its answers would lower your score.
- D. So you can copy its answers into your notes.

*Choose one.*

**9.** A network change was pushed and then rolled back automatically. What should the fault report contain?

- A. Symptom, cause, fix, and proof it's healthy now.
- B. Only the time it happened.
- C. Only the name of the person who approved it.
- D. Only the rollback command.

*Choose one.*

**10.** Which first step suits a report that "nothing works" in a whole branch?

- A. Top-down: check the banking app's logs.
- B. Bottom-up: check the branch router's uplink and power first.
- C. Ask each user at the branch what they changed on their computer this morning.
- D. Rebuild the branch router's configuration.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** The gateway works, so layers 1 to 3 locally are fine; the fault is further along the path. A is wrong: the successful ping already proves the local physical layer. B is wrong: rebooting destroys evidence and guesses. C is wrong: the server may be fine; the path is unproven. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/).

2. **C.** Routers stuck in EXSTART or EXCHANGE usually disagree on MTU. A is wrong: a wrong area stops neighbours before EXSTART. B is wrong: a shut interface isn't up/up. D is wrong: timer mismatch prevents neighbourship entirely. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html).

3. **D.** The gateway is outside the host's own subnet, so it can't be used. A is wrong: a gateway must be on the local subnet. B is wrong: the address is set; it's the gateway that's wrong. C is wrong: it can't reach that gateway at all. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **C.** Same-VLAN traffic across switches needs the trunk to carry that VLAN. A is wrong: gateways matter only for other subnets. B is wrong: same-VLAN traffic isn't routed. D is wrong: they'd fail by name, not by address. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

5. **B.** It is the fastest first look at layers 1 to 3. A is wrong: too long for a first look. C is wrong: shows routes, not interface status. D is wrong: shows VLAN ports, not IPs. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [FRRouting user guide](https://docs.frrouting.org/en/latest/).

6. **C.** Working IP with failing names points to name resolution. A is wrong: they already have addresses. B is wrong: time doesn't stop names (usually). D is wrong: monitoring doesn't resolve names. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

7. **B.** ACLs are read top down and stop at the first match. A is wrong: the first line matches everything first. C is wrong: position matters; at the top it denies everything. D is wrong: it matches every packet. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

8. **A.** The AI-closed lab proves the skill is yours; the comparison teaches how to work with AI. B is wrong: The agent runs the lab's commands. C is wrong: it is often fast and right; that's why the comparison is useful. D is wrong: copying defeats the purpose. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/).

9. **A.** A good report lets someone else follow and learn from it. B is wrong: time alone explains nothing. C is wrong: blame isn't a report. D is wrong: the command is one part of the fix. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/).

10. **B.** When everything fails at one site, the shared lower layers are the likely cause. A is wrong: the app isn't the shared point. C is wrong: users didn't break the router. D is wrong: rebuilding before diagnosing loses evidence. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/).

</details>

## Submission checklist

- [ ] **Method:** your one-page troubleshooting method, improved after your agent's critique.
- [ ] **Timed lab:** five faults, AI closed, every command you named recorded with its reason.
- [ ] **Comparison:** your diagnosis against your agent's, honestly.
- [ ] **Milestone 1:** the lab passes every check from steps 1 to 7.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-08-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [SUBMITTING.md, section 10: defend your project](../SUBMITTING.md#10-defend-your-project)

---

[← Step 07](../step-07-the-network-as-code/README.md) · [Roadmap](../README.md#roadmap) · [Step 09 →](../step-09-typescript-zod-and-your-first-worker/README.md)
