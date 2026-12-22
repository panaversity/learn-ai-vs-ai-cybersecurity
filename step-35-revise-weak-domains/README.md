# Step 35: Revise Your Weak Domains

You revise the way an engineer does: by fixing things that break. For each weak domain from your baseline, your agent plants a fault in a throwaway copy of your own lab, and you diagnose it with AI closed. CCNA domains get timed drills; SecAI+ domains get scenario drills on Sentinel and the support worker. If you started networking from zero, this step is also where you add the extra CCNA revision CCNA usually needs.

> 🏦 **Valmora's ask:** Farah's advice to every new engineer: "Don't reread your notes. Break something and fix it."

> 🎓 **In a class?** The exam steps 34 to 36 are done at home after the last class. Studying on your own? Do them after the capstone ([semester edition](../docs/semester-edition.md)).

> ⏱️ **Exam preparation, at home after the last class.** Steps 34 to 36 deploy nothing and add nothing to Sentinel. They are graded pass or fail on the evidence in each step's `work/` folder. PCCD-F is your first exam; its two papers mirror Cisco's CCNA 200-301 v2.0 and CompTIA's SecAI+ (CY0-001), and passing a paper is your signal to book the exam it mirrors ([PCCD-F exam guide](../docs/pccd-f-exam-guide.md)). This bootcamp prepares you for these exams; it isn't endorsed by Cisco or CompTIA.

> 🧮 **CCNA from zero needs more time.** CCNA alone often takes 150 hours or more for someone new to networking. If that's you, plan extra revision here (subnetting speed, show-command reading, IOS forms in Packet Tracer as optional practice) before you book it.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): the domains you revise
- [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/): the objectives you revise
- [Cisco Packet Tracer (Networking Academy)](https://www.netacad.com/cisco-packet-tracer): optional: IOS practice

## Why this step matters

Rereading feels like work and teaches little. Retrieval and diagnosis teach: being handed a broken network and finding the fault, or a Sentinel finding and spotting what's wrong with it. Doing it with AI closed, on your own lab, is the closest practice there is to the exams and to the job.

## What you will learn

- How to plan revision from your baseline
- How to diagnose planted faults quickly with AI closed
- How to read SecAI+ scenarios about AI systems you've actually built
- How to measure whether revision worked

## What you will build

`work/revision-plan.md` from your baseline; a log of fault drills (CCNA) and scenario drills (SecAI+), each with the planted fault, your diagnosis, time taken and result; and a second scored practice set compared with your baseline.

## Key concepts

- **Retrieval practice:** recalling and applying knowledge without notes, the most effective way to revise
- **Throwaway branch:** a copy of your work on a branch you delete afterwards, so planted faults never reach your real work
- **Scenario question:** a question that describes a situation and asks what to do, the style both exams use

## Prerequisites

- [Step 34](../step-34-know-the-exams/README.md) finished and tagged `step-34-done`.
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

Every weak domain from the baseline has at least three drills logged, your times are falling, and a second practice set shows each weak domain improved.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Your lab | on a throwaway git branch; your agent plants faults and runs only the commands you name during a drill |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Faults are planted only on a throwaway branch of your own fork and in your own lab, and the branch is deleted afterwards.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 35 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-35-revise-weak-domains/README.md first. Start step-35-revise-weak-domains/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you split your revision hours between Paper N and Paper S?** Use your baseline. The sharp question: are you spending time where you score lowest, or where you enjoy studying most? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 35 in the Decisions table of step-35-revise-weak-domains/NOTES.md. The question is: How will you split your revision hours between Paper N and Paper S? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Plan revision from your baseline.

```text
Read step-34-know-the-exams/work/baseline.md. Write step-35-revise-weak-domains/work/revision-plan.md: my weakest domains first, with the hours from my design call, and for each domain the kind of drill (fault drill, timed drill or scenario drill).
```

**4.** Run CCNA fault drills on a throwaway branch.

```text
Create a throwaway branch drill/<domain> in my fork, start the lab from it, and plant one fault in a weak CCNA domain without telling me what. I name every command; you only run it and show me the output. When I say done, reveal the fault and record my diagnosis, time and result in work/drills.md. Repeat for each weak CCNA domain, then delete the branch.
```

**5.** Practise the AI basics: 40 questions on SecAI+ Domain 1 ([ai-basics](ai-basics/questions.md)). The steps practise this domain least, so do them even if your baseline looks fine.

```text
Use the practice-questions skill on step-35-revise-weak-domains/ai-basics. Ask me the 40 questions one at a time, in as many sittings as I need. When I finish, write my score for each objective (1.1, 1.2 and 1.3) and the numbers I missed in work/ai-basics.md, with the source to read for each miss. The next day, ask me the missed ones again.
```

**6.** Run SecAI+ scenario drills on your own AI systems.

```text
For each weak SecAI+ domain, give me a scenario based on Sentinel or the support worker (for example, a Sentinel finding with a subtle error, an audit-trail excerpt, or a tool description that's been changed). I answer with AI closed: what's wrong, why, and what to do. Then compare with the right answer and log it in work/drills.md.
```

**7.** Drill subnetting and show-command reading for speed.

```text
Give me timed subnetting drills and show-command reading drills (a routing table, an OSPF neighbour list, a VLAN brief) at exam speed, ten at a time, aimed at my mistakes. Log my times.
```

**8.** Measure again.

```text
Give me a second timed practice set in the same shape as my baseline (40 questions, both papers in their weights), with questions I haven't seen in the baseline. Score it with my scorer and write work/progress.md comparing each domain with the baseline.
```

**9. AI-closed check.** The fault drills are the AI-closed check: you name every command. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-35-revise-weak-domains. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-35-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `work/revision-plan.md`
- `work/drills.md` with each drill's fault, diagnosis, time and result
- `work/ai-basics.md` with your score by objective
- `work/progress.md` comparing with the baseline

## Testing targets

- At least three drills per weak domain are logged.
- The throwaway branches are deleted.
- The second practice set is scored by your scorer.

## Practice questions

> 📝 Ten scenario questions in the PCCD-F style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why diagnose planted faults instead of rereading notes?

- A. Rereading is against the rules.
- B. Faults are more fun.
- C. Retrieval and diagnosis build skill; rereading builds a feeling of knowing.
- D. Notes are often wrong.

*Choose one.*

**2.** Why plant faults on a throwaway branch?

- A. Branches make the lab start faster, because each one keeps its own copy of the routers.
- B. So planted faults can never end up in your real work.
- C. Faults can't be planted on main.
- D. Graders read only branches.

*Choose one.*

**3.** Show `ip ospf neighbor` lists a neighbour stuck in INIT. What does that tell you?

- A. The adjacency is fully formed.
- B. Hellos are arriving from it, but it isn't seeing yours.
- C. The link is down.
- D. The neighbour has the same router ID as you.

*Choose one.*

**4.** A host is in 192.168.10.130/26. What is its broadcast address?

- A. 192.168.10.191
- B. 192.168.10.127
- C. 192.168.10.255
- D. 192.168.10.159

*Choose one.*

**5.** A Sentinel finding says a host is clean, but the evidence lists a new admin account. Which SecAI+ skill is this drill practising?

- A. Configuring VLANs and trunks on the access switches in the branch offices.
- B. Writing SQL queries.
- C. Checking AI-assisted security output against evidence.
- D. Subnetting.

*Choose one.*

**6.** Your times on subnetting drills stop improving. What should you change?

- A. Stop drilling subnetting, since it's only a small part of the Paper N blueprint.
- B. Target the specific question types you get wrong, not more of the same.
- C. Use a calculator in the exam.
- D. Only do easy questions.

*Choose one.*

**7.** A tool's description changed since it was approved. Which control should have caught it?

- A. Rate limiting.
- B. Disk encryption.
- C. DMARC.
- D. Tool pinning by hash.

*Choose one.*

**8.** Which show command best confirms which VLANs a switch port carries as a trunk?

- A. `show interfaces trunk`
- B. `show ip route`
- C. `show vlan brief`
- D. `show running-config | include hostname`

*Choose one.*

**9.** An audit trail shows an action with no matching approval. What is the governance finding?

- A. The audit trail is too long.
- B. The model was too slow, so the action ran before the approval could reach it.
- C. Nothing; approvals are optional.
- D. A control failed: an action ran without the required approval.

*Choose one.*

**10.** After revision, one domain improved and another fell. What should your plan do next?

- A. Shift time to the domain that fell, while keeping the improved one fresh.
- B. Stop revising and book both exams.
- C. Only revise the improved domain, because that's where marks come most easily.
- D. Ignore it; it's random.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** Practice that makes you recall and apply works best. A is wrong: it isn't banned, just weak. B is wrong: not the reason. D is wrong: not the reason. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

2. **B.** Isolation of practice from real work. A is wrong: unrelated. C is wrong: they could, which is the risk. D is wrong: they read your tags. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/).

3. **B.** INIT means one-way: we hear them, they don't list us yet. A is wrong: that's FULL. C is wrong: no hellos would arrive at all. D is wrong: a duplicate ID causes other errors. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html).

4. **A.** /26 blocks of 64: 128 to 191. B is wrong: that ends the previous block. C is wrong: that's the /24. D is wrong: that's a /27 boundary. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

5. **C.** AI-assisted security (domain 3): verify the AI's conclusion. A is wrong: network topic. B is wrong: unrelated. D is wrong: network topic. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

6. **B.** Aim practice at mistakes. A is wrong: it's 25% of Paper N's domain 1. C is wrong: calculators aren't allowed. D is wrong: easy questions don't build speed on hard ones. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

7. **D.** Hash pinning catches rug pulls. A is wrong: unrelated. B is wrong: unrelated. C is wrong: unrelated. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10).

8. **A.** It lists trunk ports and their allowed and active VLANs. B is wrong: that's routing. C is wrong: it lists access ports per VLAN, not trunks. D is wrong: irrelevant. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

9. **D.** Zero unapproved actions is a must. A is wrong: length isn't it. B is wrong: speed isn't it. C is wrong: they're required. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

10. **A.** Revision follows the measurements. B is wrong: the fall needs work. C is wrong: the wrong one. D is wrong: measure again before dismissing it. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/).

</details>

## Submission checklist

- [ ] **Plan:** from the baseline, weakest first.
- [ ] **Drills:** CCNA fault drills and SecAI+ scenario drills, logged.
- [ ] **AI basics:** the 40 questions done, scored by objective, and the misses tried again.
- [ ] **Speed:** subnetting and show-command drills timed.
- [ ] **Progress:** a second set compared with the baseline.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-35-done` and pushed to your fork.

## References

- [PCCD-F exam guide](../docs/pccd-f-exam-guide.md)
- [Step 08's troubleshooting method](../step-08-troubleshoot-the-whole-network/README.md)

---

[← Step 34](../step-34-know-the-exams/README.md) · [Roadmap](../README.md#roadmap) · [Step 36 →](../step-36-timed-practice-and-booking/README.md)
