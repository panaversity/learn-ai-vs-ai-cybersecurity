# Step 03: Switching

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 03` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You divide Valmora's network into zones at layer 2: VLANs for staff, servers, ATMs and guests, trunks between switches, spanning tree to stop loops, and links bundled for speed and failover. Your agent writes the configurations from your plan, with the IOS form beside each, and you prove what matters: a guest can't reach a server, and a loop doesn't take the bank down.

> 🏦 **Valmora's ask:** Valmora's last network was flat: the guest Wi-Fi could reach the ATM controller. Farah wants zones that can't see each other, and switches that survive a cable plugged into the wrong port.

> 🎓 **In a class?** This step is part of **class 4 of 26** at the beginner pace, or **class 2 of 15** (with step 02) at the faster pace. Open the [class 2 workspace](../docs/classes/class-02.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 2 (Switching and network access); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

**Read in the book first** (about 45 minutes, and a few questions at the end of each lesson)

- **Chapter 8, Switching**
  - [8.1 How a Switch Learns, and Where a Broadcast Stops](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/how-a-switch-learns/)
  - [8.2 VLANs: Several Networks in One Box](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/vlans/)
  - [8.3 Trunks: Many VLANs on One Cable](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/trunks/)
  - [8.4 Ports for Phones, Printers, Access Points and Hosts](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/ports-for-devices/)
  - [8.5 Several Links as One: EtherChannel and LACP](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/etherchannel/)
  - [8.6 From One VLAN to Another: a Router, or a Switch with SVIs](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/between-vlans/)
  - [8.7 Is the Network Map True? CDP and LLDP](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/is-the-map-true/)
  - [8.8 What an Attacker Does with It](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/switching/what-an-attacker-does/)
- **Chapter 9, Loops and Spanning Tree**
  - [9.1 Why a Loop Stops a Network](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/loops-and-spanning-tree/why-a-loop-stops-a-network/)
  - [9.2 Who Is the Root? Port Roles and the Blocked Port](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/loops-and-spanning-tree/who-is-the-root/)
  - [9.3 Fast, and for Each VLAN: Rapid PVST+ and PortFast](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/loops-and-spanning-tree/rapid-and-portfast/)
  - [9.4 Three Guards: BPDU Guard, Root Guard and Loop Guard](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/loops-and-spanning-tree/three-guards/)
  - [9.5 What an Attacker Does with It](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/loops-and-spanning-tree/what-an-attacker-does/)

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
Add a second HQ switch, hq-sw2, to lab/valmora.clab.yml, linked to hq-sw1 by two cables, and keep both cables down for now. Connect four small desktops to it, so that every zone has a device to test with: hq-staff2, hq-guest1, hq-atm1 and hq-phone1. Start the lab with lab/up.sh --servers, because the servers are a zone too. Then create the staff, server, ATM, guest, voice and management VLANs from my step 2 plan on both switches, with access ports for each lab host in the right VLAN. Show me the Linux bridge commands and the IOS form beside them in ios/switching.txt (vlan, name, switchport mode access, switchport access vlan).
```

**4.** Trunk the switches and tag the frames. Watch the tags in a capture.

```text
Make one link between the switches an 802.1Q trunk that allows only our VLANs, with the native VLAN from my design call. Capture on the trunk while hq-staff1 pings hq-staff2 on the other switch, and show me the 802.1Q tag. Write the IOS form beside it (switchport mode trunk, switchport trunk allowed vlan, switchport trunk native vlan).
```

**5.** Turn on spanning tree with your chosen root, then make a loop on purpose.

```text
Turn on spanning tree on both switches with the root and backup root from my design call. The lab's Linux bridge runs classic spanning tree (802.1D), so a port waits 30 seconds before it forwards, and it has no PortFast: tell me how Rapid PVST+ differs. Then make a loop by bringing up the second cable without bundling it, and show me which port spanning tree blocks and why, from the bridge IDs and path costs. Add BPDU guard on access ports, and write the IOS form beside each setting, with PortFast on the access ports.
```

**6.** Plug in a rogue switch and watch BPDU guard stop it.

```text
Attach a small extra bridge container to a staff access port and have it send spanning-tree messages. Show me the port being shut down by BPDU guard, and how an engineer would bring it back. Then remove the rogue switch.
```

**7.** Bundle the two links with LACP and pull one.

```text
Replace the two separate links with one LACP bundle (Linux bond in 802.3ad mode). Run a continuous ping from hq-staff1 to hq-staff2 while I tell you to take one link down, and show me how many pings were lost. Write the IOS form (channel-group mode active) in ios/switching.txt.
```

**8.** Prove the zones with a test, not a diagram.

```text
First check with lab/status.sh that a server is running. If none is, stop and tell me, because lab/up.sh rebuilds the lab and clears the addresses of its hosts. Then write tests/zones.sh: from one host in each VLAN, try to reach one host in every other VLAN and print a matrix of reached or blocked. At this stage there is no router between VLANs, so every cross-zone cell must be blocked. Different subnets alone would already stop a ping, so try each cell a second time from a spare address in the other zone's subnet, and take that address away afterwards. Also show that each device answers inside its own VLAN. Run it and save the matrix to evidence/zones.txt.
```

**9. AI-closed check.** First ask your agent to list in `ios/switching.txt` the commands that show a port's VLAN, move the port and test the result, with how to read their output. Then your agent moves one access port into the wrong VLAN without telling you. With AI closed, find which port and fix it, naming each command. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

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

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what happens if somebody connects two switches with a second cable. Then ask me why a guest's laptop can't reach an ATM, and how I showed it. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-03.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Three switches in the paper mill

> A paper mill in Viana do Castelo has three switches in a triangle: CORE, EAST and WEST. All run Rapid PVST+, and there is only one VLAN. No port cost has been changed. The servers are at CORE, so the mill wants CORE to be the root bridge. At the moment it is not.
>
> EAST belongs to the paper machine. Its maker looks after it, and will not change any setting before August. The mill's own team looks after CORE and WEST. On Thursday morning, it connects a fourth switch, NORTH, to port 14 of WEST, with one cable.
>
> ```text
> switch   priority   MAC address
> CORE     32768      0011.2200.0900
> EAST     28672      0011.2200.0700
> WEST     32768      0011.2200.0300
>
> link         speed       cost
> CORE-EAST    1 Gb/s       20000
> CORE-WEST    1 Gb/s       20000
> EAST-WEST    100 Mb/s    200000
> ```
>
> **Constraints**
>
> 1. All access ports have PortFast and BPDU guard.
> 2. The mill's staff may not connect switches of their own. The team may add a switch when it needs one.

**1.** On Wednesday, which link in the triangle carries no user traffic, because one of its ports is blocked? *Choose one.*

- **A.** CORE-WEST
- **B.** EAST-WEST
- **C.** None of the three
- **D.** CORE-EAST

**2.** It is May. What should the team do, so that CORE becomes the root? *Choose one.*

- **A.** Set the priority of CORE to 28672
- **B.** Set the priority of EAST and WEST to 61440
- **C.** Set the priority of CORE to 24576
- **D.** Set the priority of WEST to 61440

**3.** CORE is the root now. On Thursday morning, the log on WEST shows:

```text
%SPANTREE-2-BLOCK_BPDUGUARD: Received BPDU on port
  Gi1/0/14 with BPDU Guard enabled. Disabling port.
%PM-4-ERR_DISABLE: bpduguard error detected on Gi1/0/14,
  putting Gi1/0/14 in err-disable state
```

What should the team do next? *Choose one.*

- **A.** Set the port up as a link between switches, then enable it
- **B.** Unplug what is on the port, then enable it with no change
- **C.** Enable the port with no change, and see if it stays up
- **D.** Turn spanning tree off at the other end, then enable the port

#### Case 2: Two switches at the beach hotel

> A hotel in Diani has two switches, DESK and TOWER. Two cables of 1 Gb/s join them, as one LACP bundle that works as a trunk. VLAN 10 is for the office, VLAN 20 for guests, VLAN 30 for phones, and VLAN 99 is not used by anything. All four exist on both switches.
>
> The DHCP server for the guests is at DESK, in VLAN 20. Guests at DESK get an address, and guests at TOWER don't. The office works on both sides. Every night, 40 office PCs at DESK each copy their files to one server at TOWER, and both cables are then full.
>
> ```text
> DESK   Po1  trunk  native 99  VLANs allowed 10,20,30
> TOWER  Po1  trunk  native 99  VLANs allowed 10,30
> ```
>
> **Constraints**
>
> 1. Only VLAN 99 may be the native VLAN of a trunk.
> 2. Phones are in VLAN 30. The new phones tag their frames, and have a socket for a PC. The old phones can do neither.
> 3. The server at TOWER has a port of 10 Gb/s. All free ports on both switches run at 1 Gb/s.

**4.** What brings the guests at TOWER back? *Choose one.*

- **A.** Allow VLAN 20 on the bundle at TOWER
- **B.** Make VLAN 20 the native VLAN at both ends
- **C.** Set up a DHCP relay for VLAN 20 at TOWER
- **D.** Allow VLAN 99 on the bundle at both ends

**5.** The nightly copy from DESK to TOWER takes too long. What makes it faster? *Choose one.*

- **A.** Join the switches with a link of 10 Gb/s
- **B.** Add a third cable of 1 Gb/s to the bundle
- **C.** Set LACP to active at both ends of the bundle
- **D.** Give the server a second card of 10 Gb/s

**6.** A lift at TOWER gets one of the old phones, for emergency calls. How should its port be set? *Choose one.*

- **A.** Trunk, native 99, VLAN 30 allowed
- **B.** Access VLAN 30, no voice VLAN
- **C.** Access VLAN 10, voice VLAN 30
- **D.** Access VLAN 99, voice VLAN 30

#### Single questions

**7.** A trainer visits a training centre in Dhangadhi with their own laptop, and connects it to port 8. Visitors belong in the guest VLAN, and need only the internet. The laptop shows a link, but reaches nothing. Its address was typed in at another customer. The facts are:

```text
VLAN  name    ports          network          DHCP
10    staff   Gi1/0/1-6      10.10.10.0/24    yes
20    guest   Gi1/0/7-12     10.10.20.0/24    yes

laptop on Gi1/0/8:  10.10.10.40/24, router 10.10.10.1
```

What should be changed? *Choose one.*

- **A.** The port, to be a trunk for VLANs 10 and 20
- **B.** The router, to let VLAN 20 into VLAN 10
- **C.** The port, to be in VLAN 10 like the address
- **D.** The laptop, to get its address by DHCP

**8.** A bakery chain in Porto joins two Cisco switches with one cable. VLANs 10 and 20 exist on both, but only PCs in VLAN 1 reach each other. The house rule says that the mode of a port must not depend on what the other end is set to. Both ends show the same:

```text
Name: Gi1/0/24
Administrative Mode: dynamic auto
Operational Mode: static access
Access Mode VLAN: 1 (default)
Trunking Native Mode VLAN: 1 (default)
Trunking VLANs Enabled: ALL
```

What should be set on both ends? *Choose one.*

- **A.** The mode of the port to dynamic desirable
- **B.** The access VLAN of the port to 10
- **C.** The mode of the port to trunk
- **D.** The list of allowed VLANs to 10 and 20

**9.** The port authority in Sines bundles two cables to a switch of its telecom provider. The bundle stays down. The provider has set its end to LACP passive, and says that this setting is the same for all customers. The port authority's switch shows:

```text
Group  Port-channel  Protocol    Ports
1      Po1(SD)       LACP        Gi1/0/1(I)  Gi1/0/2(I)

interface range Gi1/0/1-2
 channel-group 1 mode passive
```

Which mode should the port authority use on its two ports? *Choose one.*

- **A.** auto
- **B.** desirable
- **C.** active
- **D.** on

**10.** At the bus station in Nakuru, a device with the MAC address 0050.5600.1a2b sends far too much traffic. All ticket windows are at SW2. The windows must stay online. The technician finds:

```text
SW1# show mac address-table address 0050.5600.1a2b
 10   0050.5600.1a2b   DYNAMIC   Gi1/0/24
SW1# show lldp neighbors
 SW2      Gi1/0/24     (its port: Gi1/0/1)
SW2# show mac address-table address 0050.5600.1a2b
 10   0050.5600.1a2b   DYNAMIC   Gi1/0/9
SW2# show lldp neighbors
 SW1      Gi1/0/1      (its port: Gi1/0/24)
```

Which port should be shut down first? *Choose one.*

- **A.** Gi1/0/24 on SW1
- **B.** Gi1/0/1 on SW2
- **C.** Gi1/0/9 on SW1
- **D.** Gi1/0/9 on SW2

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** EAST has the lowest priority, so it is the root. WEST reaches it through CORE for 20000 + 20000 = 40000, and directly for 200000. So WEST blocks its direct port. (A) counts the switches on the way and not the cost. The way through CORE has two links, but it is much cheaper. (C) would leave a loop. In a triangle, spanning tree always blocks one port. (D) looks for the root by the lowest MAC address, as if all priorities were equal, and forgets the slow link. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco IOS XE: configuring Spanning Tree Protocol](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-17/configuration_guide/lyr2/b_1717_lyr2_9300_cg/configuring_spanning_tree_protocol.html)

**2. C.** The lowest priority wins, and EAST has 28672. The next step below it is 24576. This needs no change on EAST. (A) only makes CORE equal to EAST. Then the lower MAC address decides, and that is EAST's. (B) would work, since 32768 is then the lowest. But nobody may change EAST before August. (D) puts WEST last, but WEST is not the root. EAST still has the lowest value. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco IOS XE: configuring Spanning Tree Protocol](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-17/configuration_guide/lyr2/b_1717_lyr2_9300_cg/configuring_spanning_tree_protocol.html)

**3. A.** Port 14 is where the team itself has connected NORTH. A switch always sends BPDUs, so the port can't stay an access port with BPDU guard. (B) is the usual cure, and right for a switch that somebody has plugged in without permission. NORTH belongs there. (C) brings the port up for a moment. The next BPDU from NORTH shuts it down again. (D) stops the messages, but then nothing protects the network when NORTH gets a second cable. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Recover Errdisable Port State](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol/69980-errdisable-recovery.html)

**4. A.** Both ends must allow a VLAN before its frames get through. DESK allows VLAN 20, and TOWER drops it. (B) goes against constraint 1. And a native VLAN also has to be on the list of allowed VLANs. (C) is right when the server is in another VLAN. Here it is in the guests' own VLAN, and only the trunk stands between them. (D) lets a VLAN through that nothing uses. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco IOS XE: Configure VLAN Trunking](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan-trunks.html)

**5. B.** 40 PCs open 40 connections, and a bundle spreads them over its cables. The cables are full, so a third one adds room, and there are free ports for it. (A) would help even more, and it is the only cure when one connection has to be faster. But no port of 10 Gb/s is free (constraint 3). (C) decides who starts the talk about the bundle. The bundle is already up. (D) widens the way at the server. The copy is held up earlier, on two full cables of 1 Gb/s. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco IOS XE: EtherChannel Configuration Guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/etherchannel/etherchannel-configuration-guide/m_ethernetchannel.html)

**6. B.** The old phone sends its frames without a tag (constraint 2). The port puts such frames into its access VLAN, so that must be 30. (A) expects a tag on the phone's frames. Without one, they land in VLAN 99. (C) is the usual setting for a desk with a phone and a PC. The old phone's frames would land in the office VLAN. (D) would also put the untagged frames into VLAN 99, which leads nowhere. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco IOS XE: Configure Voice VLAN](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-voice-vlan.html)

**7. D.** The port is in the right VLAN for a visitor. The address belongs to another network, so the laptop looks for a router that isn't in VLAN 20. (A) is for a link that carries several VLANs with tags. The laptop sends none. (B) opens the staff network to all guests, and the laptop would still have the wrong address. (C) would make the address fit. It is right for a PC of the staff, but it lets a visitor into the staff network. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Key concepts](#key-concepts)

**8. C.** Two ports on dynamic auto wait for each other, so both stay access ports. A port in the mode trunk is a trunk, whatever the other end is set to. (A) would also bring up a trunk. But the port would become one only because the other end agrees, and the house rule forbids that. (B) lets VLAN 10 through, and nothing else. VLAN 20 needs the cable too. (D) is right when the trunk is up and leaves these VLANs out. Here there is no trunk, and the list already says ALL. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco IOS XE: Configure VLAN Trunking](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan-trunks.html)

**9. C.** A passive port only answers. When both ends are passive, nobody sends the first LACP message. Only the port authority can change its end. (A) only answers, like passive, and in PAgP. (B) starts a talk too, but in PAgP, which is another protocol. The provider's end would not understand it. (D) builds a bundle without any protocol. It fits an end that is set to on as well, and the provider's end speaks LACP. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco IOS XE: EtherChannel Configuration Guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/etherchannel/etherchannel-configuration-guide/m_ethernetchannel.html)

**10. D.** SW1 learned the address on port 24, but SW2 is behind that port. SW2 sees the device on its own port 9, and no other switch is there. (A) is where SW1 sees the device. But this is the cable to SW2, and all windows would go offline. (B) is the other end of the same cable, so it cuts off the windows too. (C) takes the port number from the wrong switch. SW1 sees the device on port 24. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: tracing a MAC address through Catalyst switches](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol-stp-8021d/221722-troubleshoot-mac-flaps-loop-on-cisco-cat.html)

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
