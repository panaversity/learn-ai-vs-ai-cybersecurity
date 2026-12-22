# Step 02: Address Plan and Subnetting at Exam Speed

You design the addresses for a bank with a head office and forty branches, in IPv4 and IPv6, and keep the plan in NetBox as the single source of truth. Your agent drafts the plan and you find its mistake. Then you build speed: timed subnetting drills with AI closed, a subnet calculator in TypeScript checked against your own hand answers, and new drills your agent writes from the mistakes you made.

> 🏦 **Valmora's ask:** Valmora is opening forty branches over three years. Farah wants one address plan that never has to be redone, where a glance at an address tells her the branch and the zone, and that her auditors can read.

> 🎓 **In a class?** This step is part of **class 3 of 26** at the beginner pace, or **class 2 of 15** (with step 03) at the faster pace. Open the [class 2 workspace](../docs/classes/class-02.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 1's IPv4 and IPv6 addressing topics
- [NetBox documentation](https://netboxlabs.com/docs/netbox/): prefixes, VLANs and sites as the source of truth
- [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html): enough TypeScript for the calculator

## Why this step matters

Every firewall rule, route summary and detection in this bootcamp depends on a good address plan. A plan that hides the zone inside the address lets one rule cover forty branches; a bad one means forty rules and one forgotten. And CCNA tests subnetting against the clock, so speed matters too. Doing the drills with AI closed is the point: an engineer who can't subnet can't check an AI that subnets for them.

## What you will learn

- How to size IPv4 subnets with variable-length masks, and summarise them
- How to plan IPv6 with a /48 per site and /64 per subnet
- How to keep a plan in NetBox so tools and people read the same truth
- How to subnet fast and accurately without a calculator

## What you will build

An address plan for HQ and 40 branches (staff, servers, ATMs, guests, voice and management in each) in IPv4 and IPv6, with route summaries; the plan loaded into NetBox; a TypeScript subnet calculator in `tools/subnet/` with tests against your own hand answers; and a log of timed drills in `NOTES.md`.

## Key concepts

- **VLSM:** variable-length subnet masks: each subnet sized to what it needs rather than all the same
- **Summarisation:** one route that covers many subnets, possible only when they are contiguous and aligned
- **Usable hosts:** addresses in a subnet minus the network and broadcast addresses: 2^(32 − prefix) − 2 in IPv4
- **Source of truth:** the one system whose data every other tool and config is generated from

## Prerequisites

- [Step 01](../step-01-how-networks-work-and-cisco-ios/README.md) finished and tagged `step-01-done`.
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

The plan fits 40 branches with room to double, each branch summarises to one IPv4 route and one IPv6 /48, every subnet has a reason for its size, and you subnet a /27 question in under 30 seconds with AI closed, ten times in a row.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| NetBox | REST API (your agent loads the plan with a script you approve), later its MCP server |
| Your calculator | TypeScript, run with `npm test` |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 02 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-02-address-plan-and-subnetting/README.md first. Start step-02-address-plan-and-subnetting/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you split addresses across 40 branches, and what does an address tell you at a glance?** Decide the block for branches, how big each branch's block is, where each zone sits inside it, and whether the third octet should mean the branch. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 02 in the Decisions table of step-02-address-plan-and-subnetting/NOTES.md. The question is: How will you split addresses across 40 branches, and what does an address tell you at a glance? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Have your agent draft a plan. Then find its mistake: every draft has at least one (an overlap, a wrong broadcast address, a summary that doesn't summarise).

```text
Draft an IPv4 address plan for Valmora following my design call in step-02-address-plan-and-subnetting/NOTES.md: HQ plus 40 branches, each with staff, servers, ATMs, guests, voice and management subnets, inside 10.66.0.0/16, the lab's block in SCOPE.md (so every address in the plan stays in scope). Give each subnet its network address, mask, first and last usable host and broadcast address, and give the summary route for each branch and for all branches. Write it to step-02-address-plan-and-subnetting/plan-ipv4.md. I will check it myself, so don't tell me where you think it might be wrong.
```

**4.** Check the plan with AI closed. Pick ten subnets and work each one out by hand. Write any mistake you find in `NOTES.md`.

**5.** Plan IPv6 the same way.

```text
Add an IPv6 plan inside fd66::/32, the lab's unique local block in SCOPE.md, as a stand-in for Valmora's allocation: a /48 per site, a /64 per subnet, with the zone in the subnet ID the same way as the IPv4 plan. Show me how one branch's /48 summarises its subnets, and where link-local and unique local addresses fit.
```

**6.** Load the plan into NetBox, the lab's source of truth.

```text
Start NetBox with lab/up.sh --with netbox and load my plan into it through its REST API: sites, VLANs, prefixes and their roles. Write the loader as a TypeScript script in tools/netbox-load/ and show me it before you run it. Keep the API token in lab/secrets/. Then list branch 17's prefixes from NetBox.
```

**7.** Build a subnet calculator in TypeScript, tested against answers you worked out by hand.

```text
Create tools/subnet/ as a small TypeScript project with Vitest. Write a function that takes an IPv4 address with a prefix and returns the network, broadcast, first and last host and the number of usable hosts, and one that checks whether a list of subnets can be summarised. Use my ten hand answers from NOTES.md as the test cases. If a test fails, tell me whether the code or my answer is wrong and why.
```

**8.** Drill for speed with AI closed. Your agent writes ten questions at a time and times you; after each round it writes the next round from your mistakes.

```text
Give me a timed subnetting drill: ten questions, one at a time, mixing "which subnet is this host in", "how many hosts", "what mask fits N hosts" and "what is the summary". Don't show any working. Time each answer. After ten, show my score and times, then write the next ten aimed at the kinds of question I got wrong. Log each round in NOTES.md.
```

**9. Go further (optional, not graded).** Build the subnet calculator in Go. It is the best first Go program here: small, with answers you already know.

```text
Read docs/building-in-go.md first and follow its rules. Set up go/ in my fork as one Go module, then write go/cmd/subnet: a command that takes an IPv4 address with a prefix and prints the network, broadcast, first and last host and the number of usable hosts, using Go's net/netip package. Test it against the same worked answers as tools/subnet/. Then run both programs on the same twenty inputs and show me any answer that differs. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI-closed check.** Ten subnetting questions in a row, each in under 30 seconds, no calculator and no AI. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-02-address-plan-and-subnetting. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-02-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `plan-ipv4.md` and the IPv6 plan, with your corrections to your agent's draft
- The plan in NetBox (an export in `evidence/`)
- `tools/subnet/` with passing tests
- The drill log in `NOTES.md`

## Testing targets

- Your calculator's tests pass, using your own hand answers.
- No two prefixes in NetBox overlap.
- Every branch summarises to one IPv4 route and one IPv6 /48.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A branch's guest network needs 50 hosts. Which is the smallest IPv4 prefix that fits?

- A. /27
- B. /25
- C. /28
- D. /26

*Choose one.*

**2.** Which subnet does host 10.17.4.77/27 belong to?

- A. 10.17.4.32/27
- B. 10.17.4.64/27
- C. 10.17.4.96/27
- D. 10.17.4.72/27

*Choose one.*

**3.** What is the broadcast address of 172.16.20.0/22?

- A. 172.16.23.255
- B. 172.16.20.255
- C. 172.16.24.255
- D. 172.16.21.255

*Choose one.*

**4.** Which single route summarises 10.8.0.0/24, 10.8.1.0/24, 10.8.2.0/24 and 10.8.3.0/24?

- A. 10.8.0.0/22
- B. 10.8.0.0/23
- C. 10.8.0.0/21
- D. 10.8.0.0/16

*Choose one.*

**5.** A /48 per site and a /64 per subnet gives each site how many /64 subnets?

- A. 256
- B. 4,096
- C. 16
- D. 65,536

*Choose one.*

**6.** Which IPv6 address range is used for unique local addresses, private to an organisation?

- A. `fe80::/10`
- B. `2000::/3`
- C. `fc00::/7`
- D. `ff00::/8`

*Choose one.*

**7.** Why should every subnet in a branch come from one aligned block?

- A. So DHCP leases last longer.
- B. So the branch is one route and one rule.
- C. So IPv6 is not needed in the branch.
- D. So the router can use fewer interfaces.

*Choose one.*

**8.** The agent's plan gives two branches the prefixes 10.20.0.0/22 and 10.20.2.0/23. What is wrong?

- A. They overlap.
- B. A /23 can't be used for a branch.
- C. Both should be /24s.
- D. 10.20.0.0 is a reserved network.

*Choose one.*

**9.** How many usable hosts are in a /30, often used on point-to-point links?

- A. 4
- B. 1
- C. 2
- D. 6

*Choose one.*

**10.** What does using NetBox as the source of truth add over a plan kept in a spreadsheet?

- A. It assigns addresses to devices automatically over DHCP.
- B. It stops two engineers from ever editing the network at the same time, so changes never clash.
- C. It encrypts the addresses so attackers can't read them.
- D. Tools and configs are generated from one checked record that an API can read.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** A /26 has 64 addresses, 62 usable. A is wrong: a /27 has only 30 usable hosts. B is wrong: a /25 fits but wastes 64 addresses. C is wrong: a /28 has only 14 usable hosts. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

2. **B.** A /27 steps in 32s: 0, 32, 64, 96. 77 falls in 64 to 95. A is wrong: 32 to 63 doesn't include 77. C is wrong: 96 starts after 77. D is wrong: 72 isn't a /27 boundary. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

3. **A.** A /22 spans four third-octet values: 20, 21, 22 and 23. B is wrong: that is the end of the first /24 only. C is wrong: 24 starts the next /22. D is wrong: that ends the second /24, not the /22. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **A.** Four contiguous /24s starting on a multiple of four make exactly one /22. B is wrong: a /23 covers only two of them. C is wrong: a /21 also covers 10.8.4.0 to 10.8.7.255, which isn't theirs. D is wrong: a /16 is far too broad and hides errors. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

5. **D.** 64 − 48 = 16 bits for the subnet ID, so 2^16. A is wrong: that would be 8 bits. B is wrong: that would be 12 bits. C is wrong: that would be 4 bits. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

6. **C.** ULAs are in fc00::/7, used in practice as fd00::/8. A is wrong: that is link-local. B is wrong: that is global unicast. D is wrong: that is multicast. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

7. **B.** Aligned, contiguous blocks are what make summarisation and simple firewall rules possible. A is wrong: lease times are set in DHCP, not by the plan. C is wrong: the address plan has nothing to do with whether IPv6 is used. D is wrong: interfaces depend on the design, not on alignment. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [NetBox documentation](https://netboxlabs.com/docs/netbox/).

8. **A.** 10.20.2.0/23 sits inside 10.20.0.0/22 (10.20.0.0 to 10.20.3.255). B is wrong: any prefix that fits the need is fine. C is wrong: size depends on need; overlap is the error. D is wrong: it is a normal private network. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

9. **C.** Four addresses minus network and broadcast leaves two. A is wrong: that counts the network and broadcast. B is wrong: a /31 is the prefix that has no broadcast. D is wrong: a /29 has six usable hosts. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

10. **D.** A source of truth is useful because other systems read from it; step 7 builds on that. A is wrong: NetBox records addresses; DHCP servers assign them. B is wrong: it has no such lock. C is wrong: it doesn't encrypt the plan. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [NetBox documentation](https://netboxlabs.com/docs/netbox/).

</details>

## Submission checklist

- [ ] **Plan:** IPv4 and IPv6 for HQ and 40 branches, every subnet sized with a reason.
- [ ] **Your agent's mistake:** at least one found and fixed, recorded in `NOTES.md`.
- [ ] **NetBox:** the plan loaded and exported.
- [ ] **Calculator:** tests pass against your hand answers.
- [ ] **Speed:** ten in a row under 30 seconds each, AI closed, logged.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-02-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [NetBox documentation](https://netboxlabs.com/docs/netbox/)

---

[← Step 01](../step-01-how-networks-work-and-cisco-ios/README.md) · [Roadmap](../README.md#roadmap) · [Step 03 →](../step-03-switching/README.md)
