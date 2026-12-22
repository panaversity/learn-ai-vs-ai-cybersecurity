# Class 4 of 15: Network services and security, and the network as code

> 🎓 **At the 26-class beginner pace,** this workspace covers classes 7 to 8: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [06 Network Services and Security Basics](../../step-06-network-services-and-security/), [07 AI and the Network as Code](../../step-07-the-network-as-code/).

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 06.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 4's services and security topics
- [dnsmasq manual](https://thekelleys.org.uk/dnsmasq/docs/dnsmasq-man.html): DHCP and DNS in the lab
- [chrony documentation](https://chrony-project.org/documentation.html): NTP time
- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page): access lists and NAT on the Linux routers
- [WireGuard quick start](https://www.wireguard.com/quickstart/): a modern VPN between sites
- [strongSwan documentation](https://docs.strongswan.org/docs/latest/index.html): IPsec, the VPN CCNA tests

**Step 07.**

- [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/): how to trust code and configs you didn't write: review, tests and checks
- [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/): what an MCP server is, from NetBox's to the ones you will build

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 5: AI, and network operations and management
- [NetBox documentation](https://netboxlabs.com/docs/netbox/): the source of truth and its API
- [NetBox MCP server](https://github.com/netboxlabs/netbox-mcp-server): NetBox's MCP server, which your agent uses to read the network
- [Batfish documentation](https://batfish.readthedocs.io/en/latest/): checks a configuration change before it touches the network

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:37 | Step 06: instructions 1 to 4, every command approved and explained |
| 1:37 to 2:44 | Step 07: instructions 1 to 4, every command approved and explained |
| 2:44 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 06: Network Services and Security Basics

> 🏦 **Valmora's ask:** Farah's auditors found branch routers sending logs nowhere, clocks ten minutes apart, and an access list that allowed "any any" at the bottom. She wants the services that make logs trustworthy, and traffic between sites encrypted.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 06 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-06-network-services-and-security/README.md first. Start step-06-network-services-and-security/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which traffic gets priority on a branch's link to head office?** Voice? ATM transactions? The core banking app? Decide the order and what gets dropped first when the link is full. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

A branch desktop gets its address from HQ through relay, resolves internal names, reaches the internet through PAT, and has the same time as every router; every router logs to the syslog server; each access-list rule has a test that proves it; and branch-to-HQ traffic crosses an encrypted tunnel you can show in a capture.

## Step 07: AI and the Network as Code

> 🏦 **Valmora's ask:** Farah's team made 300 changes last year by hand and can't say who made half of them. She wants every change written down, checked by a machine, approved by a person and reversible in one step.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 07 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-07-the-network-as-code/README.md first. Start step-07-the-network-as-code/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which questions must the check answer before any change is applied?** Write your network's intents as yes-or-no questions ("Can a guest reach 10.x.x.x on any port?"). Decide which ones block a change outright and which only warn. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 07 in the Decisions table of step-07-the-network-as-code/NOTES.md. The question is: Which questions must the check answer before any change is applied? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Generate every router's configuration from NetBox.

```text
Create network/ as a small TypeScript project. Write a generator that reads sites, prefixes, VLANs and interfaces from NetBox's REST API and writes each router's FRRouting configuration to network/generated/frr/ and its Cisco IOS form to network/generated/ios/. Compare the output with the hand-written configs in lab/configs/ and show me every difference. Keep the NetBox token in lab/secrets/.
```

**4.** Write your intents as checks, and run Batfish against today's network.

```text
Turn my design-call questions in NOTES.md into Batfish checks in network/checks/: reachability between zones, no route leaks, no ACL line that is never matched. Start Batfish with lab/up.sh --with batfish, have each check call lab/tools/batfish/ask.sh on network/generated/ios/, and show me the report. Every check should pass on today's network; if one fails, show me why before we change anything.
```

### At home

**5.** Connect the NetBox MCP server so your agent can read the network.

```text
Connect NetBox's MCP server to yourself with read-only access, using the token from lab/secrets/ without printing it or writing it into a committed file. If you are Claude Code, put the server in this project's .mcp.json. If you are OpenCode, put it in my own settings file, ~/.config/opencode/opencode.json, under mcp.servers, and save a copy of the entry without the token as evidence/netbox-mcp.json in this step's folder. Tell me if I need to restart you. Then, using only its tools, answer: which prefixes does branch 2 have, and which VLAN is the ATM zone at HQ? Tell me which MCP tool you called for each answer.
```

**6.** Add branch 4 as a change: data, configs, check, then your approval.

```text
Propose adding branch 4 following my address plan: add it to NetBox, regenerate the configs, run the checks, and add the router to lab/valmora.clab.yml. Put everything on a new branch in my fork, called network/branch-4, and write a pull-request description with the Batfish report. Don't apply anything to the lab and don't commit: I'll review the diff and commit in GitHub Desktop.
```

**7.** Apply it with a health check and automatic rollback.

```text
Write network/apply.ts: it applies the generated configs to the lab routers one at a time, checks OSPF neighbours and a ping after each, and restores the previous config if a check fails. Apply branch 4 and show me the result. Then make a deliberately broken change, apply it, and show me the rollback.
```

**8.** Let your agent propose a bad change, and see the check stop it.

```text
Propose a change that sounds reasonable but opens the guest VLAN to the file server (for example "let guests print"). Run the checks on it and show me which check fails and why. Don't apply it.
```

**9. Go further (optional, not graded).** Build the config generator in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/netgen: it reads the same NetBox data as my generator in network/ and writes each router's FRRouting configuration with Go's text/template to go/out/, never to network/generated/. Compare its output with the TypeScript version file by file: the goal is no difference. It only writes files; applying a change still goes through the checks and network/apply.ts. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI-closed check.** Read a Batfish report with AI closed and say which intent failed, which line of the change caused it, and how you'd fix it. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-07-the-network-as-code. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-07-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Adding branch 4 is a pull request in your fork: data in NetBox, generated configs, a Batfish report showing every zone rule still holds, your approval, an apply that checks health and would roll back. A change that breaks a zone rule is caught by the check, not by a user.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 5 →](class-05.md)
