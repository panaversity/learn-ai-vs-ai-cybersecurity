# Step 05: Routing Between Sites

You join head office and the branches into one network. You start with static routes so you see exactly what a routing table is, then move to OSPF, which learns the routes itself. You add gateway redundancy so a branch survives losing a router, and a backup path that takes over when a link drops. Your agent proposes the design; you break a link and watch the network heal.

> 🏦 **Valmora's ask:** When a branch's link to head office went down last year, its tellers sat idle for four hours. Farah wants every branch to find another path on its own, in seconds, and to know why each packet goes the way it does.

> 🎓 **In a class?** This step is part of **class 6 of 26** at the beginner pace, or **class 3 of 15** (with step 04) at the faster pace. Open the [class 3 workspace](../docs/classes/class-03.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 3 (IP routing); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 3's routing topics
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): FRRouting's routing table and `show` commands
- [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html): OSPF in FRRouting
- [FRRouting: VRRP](https://docs.frrouting.org/en/latest/vrrp.html): gateway redundancy with VRRP

## Why this step matters

Routing is where the network's shape becomes behaviour. Attackers who understand a routing table know where traffic will go and where it might be diverted; defenders who understand it know which path an alert's packets took. The skills are exactly CCNA's: reading a table, knowing which route wins and why, and making a network that heals itself.

## What you will learn

- How a router picks a route: longest prefix match, then administrative distance, then metric
- How OSPF forms neighbours, elects a DR, and floods link states in one area
- How a floating static route gives a backup path
- How a first-hop redundancy protocol (VRRP, and Cisco's HSRP) keeps a gateway alive

## What you will build

Static routes between HQ and one branch, then single-area OSPF across HQ and all three branches with summarised branch blocks, a floating static backup route, VRRP on HQ's staff gateway, and a failover test that measures how many pings are lost when a link or router fails.

## Key concepts

- **Longest prefix match:** the most specific route that matches the destination always wins, whatever its source
- **Administrative distance:** how much a router trusts a route's source: connected 0, static 1, eBGP 20, OSPF 110, RIP 120
- **OSPF adjacency:** two routers agree on area, subnet, hello and dead timers and MTU, then exchange link states
- **Floating static route:** a static route given a higher administrative distance so it is used only when the dynamic route disappears
- **First-hop redundancy:** two routers share one virtual gateway address so hosts keep working if one fails (VRRP, HSRP, GLBP)

## Prerequisites

- [Step 04](../step-04-wireless-and-network-access/README.md) finished and tagged `step-04-done`.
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

Every branch reaches every other site through OSPF; HQ sees each branch as one summary; you can explain any line of any routing table; and pulling the HQ-to-branch-1 link or stopping HQ's main staff router loses only a few seconds of pings.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| FRRouting | command line: `vtysh -c 'show ip route'`, `show ip ospf neighbor` inside each router |
| ping and tshark | command line inside lab hosts, output to files |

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
This is step 05 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-05-routing-between-sites/README.md first. Start step-05-routing-between-sites/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which links should OSPF prefer, and what is the backup path for each branch?** Decide costs so traffic takes the path you want, and name each branch's backup. The sharp question: if two paths have equal cost, what will OSPF do, and do you want that? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 05 in the Decisions table of step-05-routing-between-sites/NOTES.md. The question is: Which links should OSPF prefer, and what is the backup path for each branch? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Route by hand first, so you know what OSPF will automate.

```text
Remove dynamic routing from HQ and branch 1, then add static routes so a branch-1 desktop can reach an HQ server and back. Show me both routing tables and explain each line: the prefix, the next hop, the administrative distance and metric in brackets. Write the IOS form beside it in ios/routing.txt (ip route).
```

**4.** Turn on OSPF in one area across all four routers.

```text
Replace the static routes with single-area OSPF across HQ and the three branches, with router IDs, passive interfaces on host-facing ports and the link costs from my design call. Show me the neighbours on each router, the DR and BDR on any shared segment and why each was elected, and HQ's routing table. Write the IOS form in ios/routing.txt (router ospf, router-id, network ... area 0 or ip ospf area, passive-interface).
```

**5.** Break an adjacency on purpose and have your agent find it. Then race it on the next one.

```text
Change the hello timer on branch 2's uplink so its OSPF neighbour drops, without telling me which setting you changed. Then I'll race you: we both diagnose it from show commands and I write my answer in NOTES.md before you give yours.
```

**6.** Add a floating static backup route.

```text
Add a floating static route on branch 1 to HQ over the backup path from my design call, with an administrative distance higher than OSPF's 110. Show me that it isn't in the routing table while OSPF is up. Then take down branch 1's OSPF link and show me the floating route appear, and how many pings a continuous ping lost.
```

**7.** Make HQ's staff gateway redundant.

```text
Add a second HQ router for the staff VLAN and run VRRP so both share one virtual gateway address, with the first as master. Run a continuous ping from a staff desktop to a branch, stop the master router, and show me the backup take over and how many pings were lost. Explain how HSRP, Cisco's version, differs, and write its IOS form in ios/routing.txt (standby ip, standby priority, standby preempt).
```

**8. AI-closed check.** Your agent shows you three routing tables with one wrong route planted. With AI closed, find it and say which route a packet to a given address will take, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-05-routing-between-sites. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-05-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Router configurations in `lab/configs/`
- `ios/routing.txt`
- Routing tables before and after each failure
- Failover ping counts for a link and a router

## Testing targets

- Every site reaches every other site.
- HQ sees each branch as one summary route.
- A link failure and a router failure each lose only a few seconds of pings.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A router has routes to 10.5.0.0/16 by OSPF and 10.5.8.0/24 by static. A packet goes to 10.5.8.20. Which route is used?

- A. The OSPF /16, because OSPF is dynamic.
- B. The static /24, because its distance is lower.
- C. Both, sharing the load equally.
- D. The static /24, because it is the longer prefix.

*Choose one.*

**2.** Which route source does a Cisco router trust most, after directly connected networks?

- A. OSPF, with an administrative distance of 110 on every link.
- B. eBGP, with an administrative distance of 20.
- C. Static routes, with an administrative distance of 1.
- D. RIP, with an administrative distance of 120.

*Choose one.*

**3.** Two OSPF routers on the same link won't form a neighbourship. Which mismatch would cause this?

- A. Different hello and dead timers.
- B. Different router IDs.
- C. Different hostnames.
- D. Different interface descriptions.

*Choose one.*

**4.** On a shared Ethernet segment, how is the OSPF designated router chosen?

- A. Lowest router ID, then lowest priority.
- B. The router that booted first, always, whatever its priority.
- C. Highest interface priority, then highest router ID.
- D. The router with the most neighbours.

*Choose one.*

**5.** Why give a backup static route an administrative distance of 200 when OSPF is running?

- A. So it is used only if the OSPF route disappears.
- B. So it carries traffic in parallel with OSPF at all times.
- C. So OSPF advertises it to other routers.
- D. So it never enters the routing table.

*Choose one.*

**6.** What does `passive-interface` do on an OSPF router's host-facing port?

- A. Removes the subnet from OSPF, so other routers no longer learn it.
- B. Shuts the interface down.
- C. Makes the interface the DR.
- D. Stops sending hellos there while still advertising the subnet.

*Choose one.*

**7.** Two routers share virtual gateway 10.1.10.1 with VRRP. The master fails. What do the hosts notice?

- A. They must be given a new gateway by DHCP.
- B. Almost nothing: the backup takes over the same gateway address.
- C. They lose connectivity until the master router comes back up again.
- D. They switch to the backup's real address.

*Choose one.*

**8.** Which command shows the routes a FRRouting or Cisco router is actually using?

- A. `show ip ospf database`
- B. `show ip route`
- C. `show running-config`
- D. `show interfaces`

*Choose one.*

**9.** A route shows `[110/20]`. What are the two numbers?

- A. Metric 110 and hop count 20.
- B. Router ID 110 and area 20.
- C. Administrative distance 110 and metric 20.
- D. Distance 110, and the route is 20 seconds old

*Choose one.*

**10.** What is a default route's prefix in IPv4?

- A. 255.255.255.255/32
- B. 127.0.0.0/8
- C. 0.0.0.0/32
- D. 0.0.0.0/0

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Longest prefix match comes first; administrative distance only breaks ties between the same prefix. A is wrong: dynamic doesn't beat specific. B is wrong: the right route, but for the wrong reason: distance only compares equal prefixes. C is wrong: different prefixes never share load. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting user guide](https://docs.frrouting.org/en/latest/).

2. **C.** Connected is 0 and static is 1. A is wrong: 110 is less trusted than static. B is wrong: 20 is less trusted than 1. D is wrong: 120 is less trusted still. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

3. **A.** Neighbours must agree on area, subnet, timers, authentication and (to reach Full) MTU. B is wrong: router IDs must be different. C is wrong: hostnames don't matter to OSPF. D is wrong: descriptions are just labels. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html).

4. **C.** Priority wins first (0 means never DR); router ID breaks ties. It isn't pre-emptive once elected. A is wrong: it is the highest, not the lowest. B is wrong: boot order matters only because the election doesn't pre-empt, not as a rule. D is wrong: neighbour count isn't used. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html).

5. **A.** A floating static route waits behind the more trusted OSPF route. B is wrong: a higher distance means it loses while OSPF is up. C is wrong: a static route isn't advertised by OSPF unless redistributed. D is wrong: it enters the table when OSPF's route goes. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

6. **D.** Hosts don't need hellos, and a rogue router there can't form an adjacency. A is wrong: the subnet is still advertised. B is wrong: the interface stays up. C is wrong: no hellos means no DR role. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html).

7. **B.** The virtual IP and MAC move to the backup, so hosts keep their settings. A is wrong: no change is needed on hosts. C is wrong: that is the problem FHRPs solve. D is wrong: hosts keep using the virtual address. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting: VRRP](https://docs.frrouting.org/en/latest/vrrp.html).

8. **B.** The routing table is what forwarding decisions come from. A is wrong: that lists link states, not chosen routes. C is wrong: that shows configuration, not results. D is wrong: that shows interface state and counters. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [FRRouting user guide](https://docs.frrouting.org/en/latest/).

9. **C.** Brackets show [distance/metric]; 110 marks OSPF. A is wrong: the first is distance. B is wrong: these aren't IDs. D is wrong: age is shown separately. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

10. **D.** It matches every destination, so it is used last. A is wrong: that is a single broadcast address. B is wrong: that is loopback. C is wrong: a /32 matches only one address. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

</details>

## Submission checklist

- [ ] **Static first:** routing tables explained line by line.
- [ ] **OSPF:** four routers in one area, passive host ports, costs from your design call.
- [ ] **The race:** your diagnosis written before your agent's.
- [ ] **Backup:** a floating static route shown taking over.
- [ ] **Gateway:** VRRP failover with ping loss measured.
- [ ] **AI-closed:** the planted wrong route found.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-05-done` and pushed to your fork.

## References

- [FRRouting OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html)
- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)

---

[← Step 04](../step-04-wireless-and-network-access/README.md) · [Roadmap](../README.md#roadmap) · [Step 06 →](../step-06-network-services-and-security/README.md)
