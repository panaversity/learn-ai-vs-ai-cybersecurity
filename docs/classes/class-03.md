# Class 3 of 15: Wireless, network access and routing

> 🎓 **At the 26-class beginner pace,** this workspace covers classes 5 to 6: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [04 Wireless and Network Access](../../step-04-wireless-and-network-access/), [05 Routing Between Sites](../../step-05-routing-between-sites/).

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 04.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 2's wireless and network-access topics
- [FreeRADIUS documentation](https://www.freeradius.org/documentation/): the RADIUS server in the lab
- [hostapd and IEEE 802.1X (wpa_supplicant project)](https://w1.fi/hostapd/): the 802.1X authenticator on the switch port

**Step 05.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 3's routing topics
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): FRRouting's routing table and `show` commands
- [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html): OSPF in FRRouting
- [FRRouting: VRRP](https://docs.frrouting.org/en/latest/vrrp.html): gateway redundancy with VRRP

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:37 | Step 04: instructions 1 to 4, every command approved and explained |
| 1:37 to 2:44 | Step 05: instructions 1 to 4, every command approved and explained |
| 2:44 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 04: Wireless and Network Access

> 🏦 **Valmora's ask:** A contractor once plugged a laptop into a branch wall socket and got the staff network. Farah wants the network to ask who you are before it lets you in, and branch Wi-Fi where a guest can never reach a teller.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 04 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-04-wireless-and-network-access/README.md first. Start step-04-wireless-and-network-access/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What happens to a device that fails 802.1X: blocked, or a quarantine VLAN?** Blocking is simple; a quarantine VLAN lets a broken laptop reach the help desk. Decide, and say what the quarantine VLAN may reach. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 04 in the Decisions table of step-04-wireless-and-network-access/NOTES.md. The question is: What happens to a device that fails 802.1X: blocked, or a quarantine VLAN? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start a RADIUS server with synthetic staff accounts.

```text
Use the lab's FreeRADIUS server (the radius node, cabled to hq-sw1 port 4) and put it on the management VLAN. Create five synthetic staff accounts (marked fake) with generated passwords stored in lab/secrets/. Test one with radtest and show me the Access-Accept and an Access-Reject for a wrong password.
```

**4.** Turn on 802.1X for the staff ports.

```text
Configure 802.1X on the staff access ports of the HQ switch using hostapd's wired authenticator against our RADIUS server, with the failure behaviour from my design call. Configure a staff desktop as a supplicant. Show me a desktop that signs in reaching the staff VLAN and one that doesn't landing where my design call says. Write the IOS form beside it in ios/access.txt (aaa new-model, radius server, dot1x system-auth-control, authentication port-control auto).
```

### At home

**5.** Lock the ATM ports with port security.

```text
Limit each ATM access port to one known MAC address with a violation mode that shuts the port. Then connect a second container to an ATM port and show me what happens. Explain the three violation modes (protect, restrict, shutdown) and write the IOS form in ios/access.txt (switchport port-security maximum 1, mac-address sticky, violation shutdown).
```

**6.** Have your agent design branch Wi-Fi. Then check it against your zones.

```text
Write step-04-wireless-and-network-access/wifi-design.md: Wi-Fi for a typical Valmora branch with a WLC at HQ and lightweight APs in the branch over CAPWAP. Give one WLAN per zone (staff with WPA3-Enterprise against our RADIUS, guest with WPA3-Personal and client isolation), the VLAN each WLAN maps to, the AP mode for each AP (local or FlexConnect, and one monitor-mode AP for rogue detection), 2.4 GHz channels 1, 6 and 11, 5 GHz channel plan and how roaming works. I'll check each WLAN against my step 3 zones myself.
```

**7.** Check every WLAN against the zones, with AI closed, and record what you'd change.

**8. Go further (optional, not graded).** Build the branch Wi-Fi in Cisco Packet Tracer with a WLC and two lightweight APs, and show a guest can't reach a staff host.

**9. AI-closed check.** Read the 802.1X log from a failed sign-in and say, without AI, which of the three roles refused it and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-04-wireless-and-network-access. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-04-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

A staff desktop that signs in lands in the staff VLAN; one that doesn't is blocked or quarantined as you decided; a second device on an ATM port is blocked; and the Wi-Fi design passes your own zone check line by line, with a guest provably unable to reach staff systems.

## Step 05: Routing Between Sites

> 🏦 **Valmora's ask:** When a branch's link to head office went down last year, its tellers sat idle for four hours. Farah wants every branch to find another path on its own, in seconds, and to know why each packet goes the way it does.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 05 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-05-routing-between-sites/README.md first. Start step-05-routing-between-sites/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which links should OSPF prefer, and what is the backup path for each branch?** Decide costs so traffic takes the path you want, and name each branch's backup. The sharp question: if two paths have equal cost, what will OSPF do, and do you want that? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

Every branch reaches every other site through OSPF; HQ sees each branch as one summary; you can explain any line of any routing table; and pulling the HQ-to-branch-1 link or stopping HQ's main staff router loses only a few seconds of pings.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 4 →](class-04.md)
