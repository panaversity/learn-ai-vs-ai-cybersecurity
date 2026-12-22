# Step 06: Network Services and Security Basics

You give Valmora the services every network quietly depends on (DHCP, DNS, NAT, time, SNMP, syslog and QoS for voice) and the basic security that guards them: access lists, device hardening and VPNs from branches to head office. Your agent plants a fault and you name the cause before it does; your agent reviews your access lists for holes, and you test each one.

> 🏦 **Valmora's ask:** Farah's auditors found branch routers sending logs nowhere, clocks ten minutes apart, and an access list that allowed "any any" at the bottom. She wants the services that make logs trustworthy, and traffic between sites encrypted.

> 🎓 **In a class?** This step is part of **class 7 of 26** at the beginner pace, or **class 4 of 15** (with step 07) at the faster pace. Open the [class 4 workspace](../docs/classes/class-04.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 4's services and security topics
- [dnsmasq manual](https://thekelleys.org.uk/dnsmasq/docs/dnsmasq-man.html): DHCP and DNS in the lab
- [chrony documentation](https://chrony-project.org/documentation.html): NTP time
- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page): access lists and NAT on the Linux routers
- [WireGuard quick start](https://www.wireguard.com/quickstart/): a modern VPN between sites
- [strongSwan documentation](https://docs.strongswan.org/docs/latest/index.html): IPsec, the VPN CCNA tests

## Why this step matters

Logs are only evidence if their clocks agree and they arrive somewhere safe. DHCP and DNS are what attackers poison first, and NAT hides a whole branch behind one address. Access lists are the first security control a network engineer writes, and the place where small mistakes (a rule in the wrong order, a missing deny) open big holes. Every later detection step depends on what you set up here.

## What you will learn

- How DHCP (with relay), DNS, NAT and PAT, NTP, SNMPv3 and syslog work, and what goes wrong with each
- How QoS marks and queues voice so calls survive a busy link
- How standard and extended access lists are read, ordered and placed
- How site-to-site VPNs work, with WireGuard in the lab and IPsec as CCNA expects

## What you will build

DHCP with relay to each branch, DNS for the bank's internal names, PAT at the internet edge, NTP from one source, SNMPv3 and syslog to the management VLAN, QoS marking voice as EF, access lists between zones with a test per rule, hardened routers (unused services off), and WireGuard tunnels from each branch to HQ, with the IPsec form written beside them.

## Key concepts

- **DORA:** Discover, Offer, Request, Acknowledge: how a DHCP client gets an address
- **DHCP relay:** a router forwarding DHCP broadcasts to a server on another subnet (`ip helper-address` in IOS)
- **PAT:** many inside addresses sharing one outside address, told apart by port numbers
- **Syslog severity:** 0 emergency to 7 debugging; a lower number is more serious
- **Implicit deny:** every access list ends with an invisible deny-everything rule
- **DSCP EF:** the Expedited Forwarding mark (46) that puts voice in the priority queue

## Prerequisites

- [Step 05](../step-05-routing-between-sites/README.md) finished and tagged `step-05-done`.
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

A branch desktop gets its address from HQ through relay, resolves internal names, reaches the internet through PAT, and has the same time as every router; every router logs to the syslog server; each access-list rule has a test that proves it; and branch-to-HQ traffic crosses an encrypted tunnel you can show in a capture.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| dnsmasq, chrony, rsyslog | command line inside their containers |
| nftables | command line on the routers, rules saved to files in `lab/configs/` |
| WireGuard | command line, `wg show` for status |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Access lists change only through a file in `lab/configs/` that you reviewed, never by a one-off command.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 06 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-06-network-services-and-security/README.md first. Start step-06-network-services-and-security/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which traffic gets priority on a branch's link to head office?** Voice? ATM transactions? The core banking app? Decide the order and what gets dropped first when the link is full. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 06 in the Decisions table of step-06-network-services-and-security/NOTES.md. The question is: Which traffic gets priority on a branch's link to head office? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Set up DHCP with relay, and DNS.

```text
Run DHCP and DNS for Valmora in one dnsmasq container at HQ: a scope per branch staff subnet from my plan, and internal names for every server. Set up DHCP relay on each branch router. Show me a branch desktop's DORA exchange in a capture, and its DNS lookup of the web server. Write the IOS form in ios/services.txt (ip dhcp pool, ip helper-address).
```

**4.** Add PAT at the internet edge, time and logging.

```text
On HQ's edge router, add PAT so internal hosts share the edge address on the lab's simulated internet segment, which is still inside the sealed lab. Point every router and server at one NTP source and every router at the syslog server with a severity level you choose and explain. Show me a translation table entry, the time offset on each router, and one log message from each router arriving. Write the IOS form in ios/services.txt (ip nat inside source list ... overload, ntp server, logging host, logging trap).
```

**5.** Turn on SNMPv3 and QoS for voice.

```text
Turn on SNMPv3 with authentication and encryption (authPriv) on the routers for the monitoring server, no v1 or v2c. Then mark voice traffic as DSCP EF and put it in a priority queue on each branch uplink, with the priorities from my design call. Show me a marked packet in a capture.
```

**6.** Write the access lists between zones, then have your agent look for holes.

```text
Write access rules between the zones from step 3 following least privilege: staff may reach the web and file servers on their ports only, ATMs may reach only the ATM controller, guests only the internet, and nothing reaches the management VLAN except the admin desktop. Put them in lab/configs/ with a comment per rule. Write the IOS form as extended ACLs in ios/acls.txt and say where each would be placed and why. Then review them as an attacker: list every hole you can find, but don't fix them.
```

**7.** Prove every rule with a test.

```text
Extend tests/zones.sh so it tests every allow and every deny rule in my access lists, one line each, and prints pass or fail. Fix only the holes I approve, one at a time, rerunning the tests after each.
```

**8.** Plant a fault for me to find, and race me.

```text
Break one network service (DHCP relay, DNS, NTP or a NAT rule) without telling me which. I'll diagnose it from symptoms and write my answer in NOTES.md before you give yours.
```

**9.** Encrypt branch-to-HQ traffic with WireGuard, and write the IPsec form CCNA expects.

```text
Build WireGuard tunnels from each branch router to HQ, with keys generated into lab/secrets/, and route branch-to-HQ traffic through them. Show me a capture on the WAN link before and after: plain packets, then only encrypted UDP. Then write in ios/vpn.txt how the same site-to-site VPN would be built with IPsec on Cisco routers (IKE phases, transform set, crypto map or tunnel interface).
```

**10. AI-closed check.** Read an access list of eight lines with AI closed and say which of five packets it permits, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-06-network-services-and-security. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-06-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Service and router configurations in `lab/configs/`
- `ios/services.txt`, `ios/acls.txt`, `ios/vpn.txt`
- Captures of DORA, a marked voice packet, and the WAN before and after the tunnel
- `tests/zones.sh` with a line per rule

## Testing targets

- `tests/zones.sh`: every allow and deny rule passes.
- Every router's clock agrees within a second and its logs arrive.
- The WAN capture shows only encrypted traffic between sites.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Branch desktops get no address, but the DHCP server at HQ is running. What is the most likely missing piece?

- A. A default route on the desktops.
- B. A DHCP relay on the branch router.
- C. A DNS server for the branch.
- D. An NTP source for the server and the branch

*Choose one.*

**2.** Which syslog severity is more serious: level 2 or level 5?

- A. Level 2 (critical).
- B. Level 5 (notification).
- C. They are equally serious.
- D. It depends on the device.

*Choose one.*

**3.** An extended ACL permits staff to the web server on TCP 443 and has no other lines. What happens to staff traffic to the file server?

- A. It is permitted, since nothing denies it.
- B. It is denied by the implicit deny.
- C. It is logged and permitted.
- D. It is sent to the web server instead.

*Choose one.*

**4.** Where should an extended ACL usually be placed?

- A. As close to the destination as possible.
- B. Only on the internet edge.
- C. On every interface in both directions.
- D. As close to the source as possible.

*Choose one.*

**5.** Which SNMP version and level should Valmora use?

- A. SNMPv2c with a long community string.
- B. SNMPv1 on the management VLAN only.
- C. SNMPv3 with noAuthNoPriv.
- D. SNMPv3 with authPriv.

*Choose one.*

**6.** With PAT, how does the edge router tell apart replies for two inside hosts sharing one outside address?

- A. By the hosts' MAC addresses.
- B. By the TTL of each packet.
- C. By the port numbers in its translation table.
- D. By sending each reply to both hosts and letting them sort it out.

*Choose one.*

**7.** Which DSCP value marks voice for the priority queue?

- A. AF41 (34)
- B. CS1 (8)
- C. Best effort (0)
- D. EF (46)

*Choose one.*

**8.** Why does accurate time matter to security?

- A. Logs from different devices can only be put in order if their clocks agree.
- B. Encryption keys expire faster when a device's clock is wrong.
- C. DHCP leases need exact time to the millisecond.
- D. OSPF refuses neighbours whose clocks differ.

*Choose one.*

**9.** In an IPsec site-to-site VPN, what does IKE phase 1 do?

- A. Builds a secure channel between the two peers to negotiate the rest.
- B. Encrypts the user data between the sites.
- C. Assigns addresses to the remote hosts, like DHCP does on a LAN, once the tunnel is up.
- D. Compresses traffic to save bandwidth.

*Choose one.*

**10.** DNS answers for internal names suddenly point to an unknown address. What should a defender suspect first?

- A. A broken OSPF neighbourship at the branch router
- B. An expired NTP source.
- C. A poisoned or rogue DNS or DHCP server.
- D. A full syslog disk.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** DHCP Discover is a broadcast; routers don't forward it unless told to relay it (`ip helper-address`). A is wrong: desktops need an address before a route matters. C is wrong: DNS comes after addressing. D is wrong: time doesn't stop DHCP. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [dnsmasq manual](https://thekelleys.org.uk/dnsmasq/docs/dnsmasq-man.html).

2. **A.** Lower numbers are more serious: 0 emergency, 2 critical, 5 notification, 7 debugging. B is wrong: 5 is less serious. C is wrong: the scale is ordered. D is wrong: the scale is standard. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

3. **B.** Every ACL ends with an implicit deny any. A is wrong: unmatched traffic is denied, not permitted. C is wrong: nothing logs it unless a line says so. D is wrong: ACLs filter; they don't redirect. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **D.** Extended ACLs match on source, destination and port, so filtering early saves bandwidth. Standard ACLs go near the destination. A is wrong: that is the rule for standard ACLs. B is wrong: internal zones need filtering too. C is wrong: that duplicates rules and invites mistakes. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

5. **D.** authPriv gives both authentication and encryption. A is wrong: community strings travel in clear text. B is wrong: v1 has no security at all. C is wrong: that level has neither. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

6. **C.** PAT maps inside address and port to the outside address and a unique port. A is wrong: MACs don't cross the router. B is wrong: TTL isn't used for this. D is wrong: replies go to one host. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page).

7. **D.** Expedited Forwarding is the standard mark for voice. A is wrong: AF41 is commonly for video. B is wrong: CS1 is often scavenger traffic. C is wrong: 0 gets no priority. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

8. **A.** Investigations line up events across devices; skewed clocks break the story (and certificates can fail too). B is wrong: key lifetimes aren't the main issue. C is wrong: leases tolerate skew. D is wrong: OSPF doesn't check clocks. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [chrony documentation](https://chrony-project.org/documentation.html).

9. **A.** Phase 1 authenticates the peers and protects phase 2, which sets up the data tunnels. B is wrong: that is the phase 2 SAs' job. C is wrong: VPNs don't assign host addresses here. D is wrong: compression isn't IKE's job. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [strongSwan documentation](https://docs.strongswan.org/docs/latest/index.html).

10. **C.** Attackers poison name resolution or hand out their own DNS server via rogue DHCP. A is wrong: routing wouldn't change DNS answers. B is wrong: time doesn't change names. D is wrong: logging doesn't affect answers. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [dnsmasq manual](https://thekelleys.org.uk/dnsmasq/docs/dnsmasq-man.html).

</details>

## Submission checklist

- [ ] **Services:** DHCP with relay, DNS, PAT, NTP, SNMPv3, syslog, each shown working.
- [ ] **QoS:** voice marked EF and prioritised as your design call says.
- [ ] **Access lists:** least privilege between zones, every rule tested, your agent's holes reviewed.
- [ ] **VPN:** WireGuard between sites, IPsec form written.
- [ ] **The race:** your diagnosis written before your agent's.
- [ ] **AI-closed:** the access-list reading recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-06-done` and pushed to your fork.

## References

- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page)
- [WireGuard quick start](https://www.wireguard.com/quickstart/)
- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)

---

[← Step 05](../step-05-routing-between-sites/README.md) · [Roadmap](../README.md#roadmap) · [Step 07 →](../step-07-the-network-as-code/README.md)
