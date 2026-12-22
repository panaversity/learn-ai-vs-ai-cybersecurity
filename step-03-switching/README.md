# Step 03: Switching

You divide Valmora's network into zones at layer 2: VLANs for staff, servers, ATMs and guests, trunks between switches, spanning tree to stop loops, and links bundled for speed and failover. Your agent writes the configurations from your plan, with the IOS form beside each, and you prove what matters: a guest can't reach a server, and a loop doesn't take the bank down.

> 🏦 **Valmora's ask:** Valmora's last network was flat: the guest Wi-Fi could reach the ATM controller. Farah wants zones that can't see each other, and switches that survive a cable plugged into the wrong port.

> 🎓 **In a class?** This step is part of **class 4 of 26** at the beginner pace, or **class 2 of 15** (with step 02) at the faster pace. Open the [class 2 workspace](../docs/classes/class-02.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 2 (Switching and network access); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 2's VLAN, trunking, spanning tree and EtherChannel topics
- [Linux bridge VLAN filtering (iproute2 bridge manual)](https://man7.org/linux/man-pages/man8/bridge.8.html): how a Linux bridge carries VLANs in the lab
- [containerlab documentation](https://containerlab.dev/): adding the second switch to the topology

## Why this step matters

Segmentation is the cheapest security control a bank has, and it starts at layer 2. Most of the moves an attacker makes after getting in, from a staff desktop to a server, are moves between zones. Zones set up today become the firewall rules of step 19 and the alerts of step 22. Spanning tree is the other half: a network that loops is down, and down is a security problem too.

## What you will learn

- How VLANs and 802.1Q trunks separate zones on shared switches
- How spanning tree picks a root bridge and blocks loops, and how PortFast and BPDU guard protect edge ports
- How link aggregation (LACP) adds speed and failover
- How to prove separation with tests instead of trusting a diagram

## What you will build

Staff, server, ATM, guest, voice and management VLANs on HQ's switches, an 802.1Q trunk between two switches with a native VLAN that carries nothing, spanning tree with a chosen root and BPDU guard on edge ports, a two-link LACP bundle, and a test script that proves which zones can reach which.

## Key concepts

- **VLAN:** a separate layer-2 network on shared switches; hosts in different VLANs need a router to talk
- **802.1Q trunk:** a link that carries many VLANs, each frame tagged with its VLAN ID
- **Native VLAN:** the VLAN sent untagged on a trunk; set to an unused VLAN so nothing rides on it
- **Root bridge:** the switch with the lowest bridge ID, from which spanning tree builds a loop-free tree
- **BPDU guard:** shuts an edge port that receives a spanning-tree message, the sign of a switch plugged in where it shouldn't be
- **LACP:** the standard protocol for bundling links into one logical link (EtherChannel in Cisco's word)

## Prerequisites

- [Step 02](../step-02-address-plan-and-subnetting/README.md) finished and tagged `step-02-done`.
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

Zone tests show staff, servers, ATMs and guests separated exactly as your plan says; a cable that makes a loop is blocked by spanning tree within seconds; a rogue switch on an edge port is shut down; and pulling one link of the bundle loses no pings.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Linux bridge and iproute2 | command line inside each switch container |
| tshark | command line, to watch tags and spanning-tree messages |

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
This is step 03 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-03-switching/README.md first. Start step-03-switching/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which switch should be the spanning-tree root, and which VLAN is native on the trunks?** Pick the root on purpose (and a backup root), and pick a native VLAN. The sharp question: what happens if you leave both to default? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 03 in the Decisions table of step-03-switching/NOTES.md. The question is: Which switch should be the spanning-tree root, and which VLAN is native on the trunks? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add the second HQ switch to the lab and create the VLANs from your plan.

```text
Add a second HQ switch to lab/valmora.clab.yml, linked to the first by two cables. Then create the staff, server, ATM, guest, voice and management VLANs from my step 2 plan on both switches, with access ports for each lab host in the right VLAN. Show me the Linux bridge commands and the IOS form beside them in ios/switching.txt (vlan, name, switchport mode access, switchport access vlan).
```

**4.** Trunk the switches and tag the frames. Watch the tags in a capture.

```text
Make one link between the switches an 802.1Q trunk that allows only our VLANs, with the native VLAN from my design call. Capture on the trunk while a staff desktop pings its gateway and show me the 802.1Q tag. Write the IOS form beside it (switchport mode trunk, switchport trunk allowed vlan, switchport trunk native vlan).
```

**5.** Turn on spanning tree with your chosen root, then make a loop on purpose.

```text
Turn on spanning tree (Rapid STP) on both switches with the root and backup root from my design call. Then make a loop by bringing up the second cable without bundling it, and show me which port spanning tree blocks and why, from the bridge IDs and path costs. Add PortFast-style edge settings and BPDU guard on access ports, and the IOS form beside each.
```

**6.** Plug in a rogue switch and watch BPDU guard stop it.

```text
Attach a small extra bridge container to a staff access port and have it send spanning-tree messages. Show me the port being shut down by BPDU guard, and how an engineer would bring it back. Then remove the rogue switch.
```

**7.** Bundle the two links with LACP and pull one.

```text
Replace the two separate links with one LACP bundle (Linux bond in 802.3ad mode). Run a continuous ping from a staff desktop to a server while I tell you to take one link down, and show me how many pings were lost. Write the IOS form (channel-group mode active) in ios/switching.txt.
```

**8.** Prove the zones with a test, not a diagram.

```text
Write tests/zones.sh: from one host in each VLAN, try to reach one host in every other VLAN and print a matrix of reached or blocked. At this stage there is no router between VLANs, so every cross-zone cell must be blocked. Run it and save the matrix to evidence/zones.txt.
```

**9. AI-closed check.** Your agent moves one access port into the wrong VLAN without telling you. With AI closed, find which port and fix it, naming each command. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-03-switching. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-03-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `lab/valmora.clab.yml` with the second switch
- Switch configurations in `lab/configs/`
- `ios/switching.txt`
- Captures of a tagged frame and of the loop being blocked
- `tests/zones.sh` and `evidence/zones.txt`

## Testing targets

- `tests/zones.sh`: every cross-zone cell blocked.
- A loop is blocked within seconds; a rogue switch's port is shut down.
- Pulling one bundled link loses at most a few pings.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Two switches with default priorities run spanning tree. Which becomes the root bridge?

- A. The one with the lower MAC address.
- B. The one switched on first.
- C. The one with more ports.
- D. The one with the higher MAC address.

*Choose one.*

**2.** A host in VLAN 10 and a host in VLAN 20 on the same switch can't ping each other. What is needed?

- A. A trunk between the two access ports, carrying both VLANs
- B. A router or layer-3 switch to route between the VLANs.
- C. Spanning tree on both ports.
- D. The same native VLAN on both ports.

*Choose one.*

**3.** Why set the native VLAN on a trunk to an unused VLAN?

- A. Untagged traffic lands nowhere useful, blocking VLAN-hopping tricks.
- B. It makes the trunk faster.
- C. It lets the trunk carry more VLANs than the 4,094 the standard allows.
- D. It is required for spanning tree to work.

*Choose one.*

**4.** A port with BPDU guard receives a spanning-tree BPDU. What happens?

- A. The port becomes the root port.
- B. The BPDU is forwarded to the root.
- C. The port is put into an error-disabled state.
- D. The port's VLAN is changed to the native VLAN.

*Choose one.*

**5.** Which LACP mode pair will form a bundle?

- A. passive and passive
- B. active and passive
- C. on and active
- D. desirable and passive

*Choose one.*

**6.** Which IOS command makes a port carry only VLANs 10, 20 and 30 on a trunk?

- A. `switchport access vlan 10,20,30`
- B. `switchport trunk native vlan 10,20,30` on both ends
- C. `vlan 10,20,30`
- D. `switchport trunk allowed vlan 10,20,30`

*Choose one.*

**7.** What is PortFast for?

- A. Making a trunk negotiate faster with the switch at the other end of the link.
- B. Raising a port's speed to 10 Gbps.
- C. Choosing the root bridge faster.
- D. Letting an edge port forward at once, skipping listening and learning.

*Choose one.*

**8.** What does an 802.1Q tag add to an Ethernet frame?

- A. A second destination MAC address.
- B. A 4-byte field with the VLAN ID.
- C. An encrypted copy of the payload.
- D. The IP address of the next switch.

*Choose one.*

**9.** Rapid spanning tree (802.1w) improves on the original 802.1D mainly by what?

- A. Converging in seconds rather than 30 to 50.
- B. Removing the need to elect a root bridge at all
- C. Allowing loops on access ports.
- D. Running only on trunks.

*Choose one.*

**10.** Which tool lets a switch learn which device is on its neighbour port, using an open standard?

- A. CDP
- B. VTP
- C. LLDP
- D. DTP

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Bridge ID is priority then MAC; with equal priorities, the lower MAC wins. That's why you choose the root on purpose. B is wrong: boot order doesn't decide the election. C is wrong: port count isn't part of the bridge ID. D is wrong: lower wins, not higher. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

2. **B.** VLANs are separate layer-2 networks; moving between them is routing. A is wrong: access ports don't trunk to each other, and a trunk wouldn't route. C is wrong: spanning tree prevents loops; it doesn't connect VLANs. D is wrong: native VLAN applies to trunks, not access ports. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

3. **A.** Double-tagging attacks rely on the native VLAN; parking it on an unused VLAN defeats them. B is wrong: speed is unchanged. C is wrong: the allowed VLAN list sets that. D is wrong: spanning tree works with any native VLAN. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **C.** BPDU guard assumes a switch was plugged into an edge port and shuts the port. A is wrong: root port selection is for switch-to-switch links. B is wrong: it is stopped, not passed on. D is wrong: VLANs don't change. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

5. **B.** At least one side must actively send LACP; passive only answers. A is wrong: neither side starts the negotiation. C is wrong: `on` doesn't speak LACP, so it won't negotiate with active. D is wrong: `desirable` is PAgP, Cisco's older protocol, not LACP. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

6. **D.** The allowed list limits which VLANs cross the trunk. A is wrong: access ports carry one VLAN. B is wrong: the native VLAN is a single VLAN. C is wrong: that creates the VLANs; it doesn't limit a trunk. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

7. **D.** Edge ports with one host don't need spanning tree's wait. A is wrong: it's for host ports, not trunks. B is wrong: it doesn't change link speed. C is wrong: root election is unrelated. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

8. **B.** The tag is 4 bytes, holding a 12-bit VLAN ID and a priority. A is wrong: no extra MAC is added. C is wrong: tagging doesn't encrypt. D is wrong: layer 2 tags carry no IP addresses. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Linux bridge VLAN filtering (iproute2 bridge manual)](https://man7.org/linux/man-pages/man8/bridge.8.html).

9. **A.** RSTP uses proposals and agreements to move ports quickly. B is wrong: RSTP still elects a root. C is wrong: loops are never allowed. D is wrong: it runs on all switch ports. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

10. **C.** LLDP is the IEEE standard; CDP is Cisco's own. A is wrong: CDP is Cisco-proprietary. B is wrong: VTP shares VLAN databases. D is wrong: DTP negotiates trunking. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

</details>

## Submission checklist

- [ ] **VLANs:** every zone in its own VLAN on both switches.
- [ ] **Trunk:** only our VLANs allowed, an unused native VLAN.
- [ ] **Spanning tree:** your root and backup root, BPDU guard on edge ports, a loop shown blocked.
- [ ] **LACP:** a bundle that survives a pulled link.
- [ ] **Zones:** the test matrix committed.
- [ ] **AI-closed:** the misplaced port found and fixed.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-03-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [bridge(8) manual](https://man7.org/linux/man-pages/man8/bridge.8.html)

---

[← Step 02](../step-02-address-plan-and-subnetting/README.md) · [Roadmap](../README.md#roadmap) · [Step 04 →](../step-04-wireless-and-network-access/README.md)
