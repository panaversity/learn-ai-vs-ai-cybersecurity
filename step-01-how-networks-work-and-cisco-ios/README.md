# Step 01: How Networks Work, and Cisco IOS

You learn the network the way an engineer does: by watching it. Your agent captures traffic in Valmora's lab and explains each packet, layer by layer, and you check every claim against the bytes. Then you set up the lab's routers from a blank state: a name, a banner, local users, saved configuration and management over SSH only, with the Cisco IOS form of every line beside it. The step ends with AI closed: you name every command to set up a blank router, and your agent only runs them.

> 🏦 **Valmora's ask:** Farah's first question to any engineer is simple: "When a customer opens our app, what actually crosses the wire?" She wants you able to answer it from a capture, not from memory, and every router managed over an encrypted line from day one.

> 🎓 **In a class?** This step is part of **class 2 of 26** at the beginner pace, or **class 1 of 15** (with step 00) at the faster pace. Open the [class 1 workspace](../docs/classes/class-01.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity), CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** About 600 FortiGate firewalls were taken in five weeks in early 2026 by an AI-assisted actor who logged in with weak credentials and pulled their configurations ([AWS Security Blog](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale/)). Every device you configure from today gets strong local users and SSH only.

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): the exam topics for domains 1 and 4, read once now
- [tshark manual](https://www.wireshark.org/docs/man-pages/tshark.html): the command-line Wireshark that your agent runs
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/): how to read what a capture shows
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): the router software in the lab: its `vtysh` shell looks like IOS
- [containerlab documentation](https://containerlab.dev/): how the lab's topology file starts and wires the devices
- [Cisco Packet Tracer (Networking Academy)](https://www.netacad.com/cisco-packet-tracer): optional: type the same commands in Packet Tracer

## Why this step matters

Every attack and every defence later in this bootcamp is a story told in packets. A scan is a burst of SYNs, a stolen session is a cookie in a header, a leak is a DNS query that shouldn't exist. Learners who can read a capture can check what an AI tells them about one, and that is the habit this whole bootcamp runs on. Setting up the routers by hand, with AI closed at the end, makes sure the commands are yours before your agent starts typing them for you.

## What you will learn

- The TCP/IP layers, and what Ethernet, IPv4 and IPv6, TCP and UDP, DNS and TLS each add to a packet
- How to read a capture and check an AI's explanation against it
- Router command modes, show commands, and running versus startup configuration, in FRRouting and in Cisco IOS
- How to manage a device over SSH only, with local users and no default passwords

## What you will build

Packet captures of your own lab traffic (a DNS lookup, a web request over TLS, a ping across a branch), each explained in `NOTES.md` with the layer each field belongs to; the lab's four routers set up with a hostname, a login banner, local users with strong passwords and SSH-only management, configuration saved, and the IOS form of each in `ios/basic-setup.txt`.

## Key concepts

- **Encapsulation:** each layer wraps the one above it: an HTTP request inside TCP, inside IP, inside an Ethernet frame
- **Three-way handshake:** SYN, SYN-ACK, ACK: how TCP opens a connection before any data moves
- **Running and startup configuration:** the configuration in use now, and the one loaded at the next boot; changes are lost unless saved
- **Command modes:** IOS user EXEC (`>`), privileged EXEC (`#`) and global configuration (`(config)#`); FRRouting's `vtysh` copies them
- **SSH-only management:** remote management over an encrypted channel with named users, never Telnet and never a shared password

## Prerequisites

- [Step 00](../step-00-ready-scoped-and-sworn/README.md) finished and tagged `step-00-done`.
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

You can open a capture of the lab and say, for any packet, which layer each field belongs to and why it is there, and you catch at least one thing your agent got wrong or left vague. Every router answers SSH with a named user and refuses Telnet, and its saved configuration survives a restart.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| tshark | command line inside a lab node: `tshark -w` to a file, then `tshark -r` with filters |
| FRRouting | command line: `vtysh -c` inside each router container |
| ssh | command line from the lab's admin desktop to each router |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- No default or shared passwords on any device; each password is generated and kept in `lab/secrets/`, which git ignores.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 01 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-01-how-networks-work-and-cisco-ios/README.md first. Start step-01-how-networks-work-and-cisco-ios/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What should every Valmora router's login banner say, and what must it never reveal?** A banner is the first thing an attacker reads. Decide what it warns, whether it names the bank, and what it must not leak (model, version, the admin's name). Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 01 in the Decisions table of step-01-how-networks-work-and-cisco-ios/NOTES.md. The question is: What should every Valmora router's login banner say, and what must it never reveal? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Capture three conversations in the lab and have your agent explain them.

```text
Capture traffic on the HQ router's staff-side interface for 30 seconds while a staff desktop looks up the web server's name, fetches its home page over HTTPS, and pings a branch desktop. Save it to step-01-how-networks-work-and-cisco-ios/evidence/first.pcap. Then read it with tshark and explain each conversation layer by layer: Ethernet, IP, TCP or UDP, then DNS, TLS or ICMP. For every claim, show me the field in the capture that proves it.
```

**4.** Check your agent's explanation yourself. Pick five claims and find each one in the packets. Note in `NOTES.md` anything that was wrong, vague or missing.

```text
I'm going to check your explanation. For the TCP handshake to the web server, show me only the three packets with their flags, sequence numbers and acknowledgment numbers, and nothing else. Don't explain them: I'll write the explanation myself.
```

**5.** Compare IPv4 and IPv6 in the same lab.

```text
Show me one IPv6 packet from the lab next to one IPv4 packet: the header fields of each, the link-local address the branch router uses, and why IPv6 has no broadcast. Then list what IPv6 uses instead of ARP, and capture one example of it.
```

**6.** Set up every router for management: hostname, banner, local users, SSH only, configuration saved. Your agent writes the IOS form beside each line.

```text
On each of the four routers, set the hostname, the banner from my design call, a local admin user with a generated strong password stored in lab/secrets/ (never in the chat), SSH-only access, and save the configuration. Show me the FRRouting commands and, beside them, the Cisco IOS equivalent (hostname, banner motd, username secret, ip domain-name, crypto key generate rsa modulus 2048, line vty with transport input ssh and login local, copy running-config startup-config) in ios/basic-setup.txt. Then prove Telnet is refused and SSH works.
```

**7.** Prove the configuration survives a restart.

```text
Restart the branch-1 router container. Before and after, show me its running configuration and tell me which lines changed, if any. Then show me the IOS commands that would show the same thing on a Cisco router: show running-config, show startup-config, show version, show ip interface brief.
```

**8. AI-closed check.** Your agent resets branch 3's router to a blank configuration. You name every command, in order, to give it a hostname, a banner, a local user, SSH-only access and a saved configuration; your agent runs only what you name. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-01-how-networks-work-and-cisco-ios. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-01-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `evidence/first.pcap` and your agent's explanation, with your corrections in `NOTES.md`
- Router configurations in `lab/configs/`
- `ios/basic-setup.txt` with the IOS form of every line
- Proof that Telnet is refused, SSH works, and the configuration survives a restart

## Testing targets

- Every router: SSH with a named user works, Telnet is refused, no default password exists.
- The configuration is identical before and after a restart.
- The AI-closed setup of branch 3 works first time or is fixed by you.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A capture shows a client send SYN, the server reply SYN-ACK, and the client send ACK. What has happened?

- A. A TLS session has been encrypted.
- B. A DNS name has been resolved.
- C. A TCP connection has opened.
- D. A UDP stream has been acknowledged.

*Choose one.*

**2.** Which layer adds the source and destination MAC addresses?

- A. The network layer (IP).
- B. The transport layer (TCP).
- C. The data link layer (Ethernet).
- D. The session layer (TLS).

*Choose one.*

**3.** An engineer changes a router's configuration and the router reboots overnight. In the morning the change is gone. What was missed?

- A. `copy running-config startup-config`
- B. `show running-config`
- C. `reload in 5`, then `write erase` to clear the old copy
- D. `terminal monitor`

*Choose one.*

**4.** Which set of IOS commands lets a router accept SSH but refuse Telnet on its remote lines?

- A. `line console 0`, then `transport input ssh`
- B. `line vty 0 4`, then `transport input ssh` and `login local`
- C. `line vty 0 4`, then `transport input all`
- D. `ip ssh version 2` with no line commands, since SSH turns itself on

*Choose one.*

**5.** A router has a hostname and a local user, but `crypto key generate rsa` fails. What is most likely missing?

- A. A login banner, set with `banner motd`.
- B. An enable secret.
- C. A default route.
- D. A domain name, set with `ip domain-name`.

*Choose one.*

**6.** What does a client send first when it opens a TLS 1.3 session after the TCP handshake?

- A. A certificate.
- B. A SYN.
- C. A ClientHello.
- D. A session ticket.

*Choose one.*

**7.** Which address is an IPv6 link-local address?

- A. `2001:db8::1`
- B. `fd00::1`
- C. `ff02::1`
- D. `fe80::1`

*Choose one.*

**8.** IPv6 has no broadcast. What does a host use to find a neighbour's MAC address?

- A. ARP requests to `ff:ff:ff:ff:ff:ff`.
- B. Neighbor Discovery (neighbor solicitation).
- C. DHCPv6 address requests.
- D. Reverse DNS lookups.

*Choose one.*

**9.** Which prompt shows that an IOS user is in privileged EXEC mode?

- A. `R1>`
- B. `R1(config)#`
- C. `R1(config-if)#`
- D. `R1#`

*Choose one.*

**10.** A DNS lookup in the capture goes to port 53 over UDP and gets an answer. When would the same lookup use TCP instead?

- A. When the answer is too large for one UDP response.
- B. When the client wants the answer encrypted on the wire.
- C. When the server is on another subnet.
- D. Whenever the client is a Linux machine.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** SYN, SYN-ACK, ACK is TCP's three-way handshake; data flows only after it. A is wrong: TLS starts after the handshake, with a ClientHello. B is wrong: DNS usually runs over UDP port 53 with a query and a response. D is wrong: UDP has no handshake and no acknowledgments. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

2. **C.** MAC addresses are in the Ethernet header and change at every router hop. A is wrong: IP adds IP addresses, which stay the same end to end without NAT. B is wrong: TCP adds port numbers. D is wrong: TLS encrypts data; it adds no addresses. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

3. **A.** Changes live in the running configuration until they are saved to startup. B is wrong: it only displays the configuration. C is wrong: it schedules a reboot; it saves nothing. D is wrong: it shows log messages on the session. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [FRRouting user guide](https://docs.frrouting.org/en/latest/).

4. **B.** VTY lines take remote sessions; `transport input ssh` allows only SSH and `login local` uses the local users. A is wrong: the console is the local cable port, not remote access. C is wrong: `all` still allows Telnet. D is wrong: it sets the SSH version but leaves the lines' transport as it was. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [FRRouting user guide](https://docs.frrouting.org/en/latest/).

5. **D.** IOS names the RSA key from the hostname and domain name, so both must exist first. A is wrong: a banner is good practice but not needed for keys. B is wrong: the enable secret protects privileged mode; keys don't need it. C is wrong: routing has nothing to do with key generation. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [FRRouting user guide](https://docs.frrouting.org/en/latest/).

6. **C.** The client starts TLS with a ClientHello listing its versions, ciphers and key share. A is wrong: the server sends the certificate. B is wrong: SYN belongs to TCP and came before. D is wrong: tickets come later, for resuming sessions. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

7. **D.** Link-local addresses are in `fe80::/10` and never leave the link. A is wrong: 2001:db8::/32 is the documentation prefix, global in form. B is wrong: fd00::/8 is a unique local address, routable inside an organisation. C is wrong: ff02::1 is the all-nodes multicast group. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

8. **B.** NDP, part of ICMPv6, sends a solicitation to a solicited-node multicast address. A is wrong: ARP is IPv4's method and uses broadcast. C is wrong: DHCPv6 gives addresses; it doesn't resolve MACs. D is wrong: DNS maps names, not link-layer addresses. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

9. **D.** The `#` alone marks privileged EXEC. A is wrong: `>` is user EXEC. B is wrong: that is global configuration. C is wrong: that is interface configuration. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [FRRouting user guide](https://docs.frrouting.org/en/latest/).

10. **A.** DNS falls back to TCP for large answers, such as zone transfers or truncated replies. B is wrong: plain DNS over TCP is not encrypted; that takes DNS over TLS or HTTPS. C is wrong: distance doesn't change the transport. D is wrong: the operating system doesn't decide this. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* Read: [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

</details>

## Submission checklist

- [ ] **Captures:** three conversations captured and explained, with at least one correction of your own.
- [ ] **IPv6:** one IPv6 packet explained next to an IPv4 one.
- [ ] **Routers:** hostname, banner, local users, SSH only, saved, on all four.
- [ ] **IOS:** `ios/basic-setup.txt` complete.
- [ ] **AI-closed:** branch 3 set up from blank with your commands, recorded in `NOTES.md`.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-01-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [The practice network](../docs/the-practice-network.md)
- [How your agent drives each tool](../docs/how-the-agent-drives-tools.md)

---

[← Step 00](../step-00-ready-scoped-and-sworn/README.md) · [Roadmap](../README.md#roadmap) · [Step 02 →](../step-02-address-plan-and-subnetting/README.md)
