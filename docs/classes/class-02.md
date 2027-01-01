# Class 2 of 15: Address plan, subnetting and switching

> 🎓 **At the 26-class beginner pace,** this workspace covers classes 3 to 4: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [02 Address Plan and Subnetting at Exam Speed](../../step-02-address-plan-and-subnetting/), [03 Switching](../../step-03-switching/).

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 02.**

**Read in the book first** (about 40 minutes, and a few questions at the end of each lesson)

- **Chapter 7, Addresses and Subnets**
  - [7.1 Counting in Binary and Hexadecimal](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/binary-and-hexadecimal/)
  - [7.2 An IPv4 Address, Its Mask, and Public and Private Ranges](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/ipv4-address-and-mask/)
  - [7.3 Near or Far? The Default Gateway and ARP](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/near-or-far/)
  - [7.4 Dividing a Network: Subnets of the Right Size](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/dividing-a-network/)
  - [7.5 Subnetting at Exam Speed](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/subnetting-at-exam-speed/)
  - [7.6 IPv6 Addresses, Prefixes and Neighbours](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/ipv6-addresses/)
  - [7.7 How a Device Gets an IPv6 Address, and Modified EUI-64](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/how-a-device-gets-ipv6/)
  - [7.8 Finding an Address Fault](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/finding-an-address-fault/)
  - [7.9 What an Attacker Does with It](https://aicybersecurity.panaversity.org/docs/networks-for-defenders/addresses-and-subnets/what-an-attacker-does/)

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 1's IPv4 and IPv6 addressing topics
- [NetBox documentation](https://netboxlabs.com/docs/netbox/): prefixes, VLANs and sites as the source of truth
- [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html): enough TypeScript for the calculator

**Step 03.**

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

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:37 | Step 02: instructions 1 to 4, every command approved and explained |
| 1:37 to 2:44 | Step 03: instructions 1 to 4, every command approved and explained |
| 2:44 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 02: Address Plan and Subnetting at Exam Speed

> 🏦 **Valmora's ask:** Valmora is opening forty branches over three years. Farah wants one address plan that never has to be redone, where a glance at an address tells her the branch and the zone, and that her auditors can read.

**In class:** instructions 1 to 4. **At home:** the rest, [the practice questions](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-02.html) and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 02 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-02-address-plan-and-subnetting/README.md first. Start step-02-address-plan-and-subnetting/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you split addresses across 40 branches, and what does an address tell you at a glance?** Decide the block for branches, how big each branch's block is, where each zone sits inside it, and whether the third octet should mean the branch. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 02 in the Decisions table of step-02-address-plan-and-subnetting/NOTES.md. The question is: How will you split addresses across 40 branches, and what does an address tell you at a glance? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Have your agent draft a plan. Then find its mistake: every draft has at least one (an overlap, a wrong broadcast address, a summary that doesn't summarise).

```text
Draft an IPv4 address plan for Valmora following my design call in step-02-address-plan-and-subnetting/NOTES.md: HQ plus 40 branches, each with staff, servers, ATMs, guests, voice and management subnets, inside 10.66.0.0/16, the lab's block in SCOPE.md (so every address in the plan stays in scope). Give each subnet its network address, mask, first and last usable host and broadcast address, and give the summary route for each branch and for all branches. Write it to step-02-address-plan-and-subnetting/plan-ipv4.md. I will check it myself, so don't tell me where you think it might be wrong.
```

**4.** Check the plan with AI closed. Pick ten subnets and work each one out by hand. Write any mistake you find in `NOTES.md`.

### At home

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

### Done today when

The plan fits 40 branches with room to double, each branch summarises to one IPv4 route and one IPv6 /48, every subnet has a reason for its size, and you subnet a /27 question in under 30 seconds with AI closed, ten times in a row.

## Step 03: Switching

> 🏦 **Valmora's ask:** Valmora's last network was flat: the guest Wi-Fi could reach the ATM controller. Farah wants zones that can't see each other, and switches that survive a cable plugged into the wrong port.

**In class:** instructions 1 to 4. **At home:** the rest, [the practice questions](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-03.html) and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 03 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-03-switching/README.md first. Start step-03-switching/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which switch should be the spanning-tree root, and which VLAN is native on the trunks?** Pick the root on purpose (and a backup root), and pick a native VLAN. The sharp question: what happens if you leave both to default? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

Zone tests show staff, servers, ATMs and guests separated exactly as your plan says; a cable that makes a loop is blocked by spanning tree within seconds; a rogue switch on an edge port is shut down; and pulling one link of the bundle loses no pings.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 3 →](class-03.md)
