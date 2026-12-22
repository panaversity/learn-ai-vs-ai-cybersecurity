# Class 1 of 15: Networks, packets and Cisco IOS

> 🎓 **At the 26-class beginner pace,** this workspace covers classes 1 to 2: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [00 Ready, Scoped and Sworn](../../step-00-ready-scoped-and-sworn/), [01 How Networks Work, and Cisco IOS](../../step-01-how-networks-work-and-cisco-ios/).

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 00.**

- [Chapter 12: Agentic Coding](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/): Claude Code's permissions and hooks, the base of the scope guard (tested today in Claude Code)
- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): an authority envelope: what an agent may do alone, written down before it acts

**Official docs**

- [Claude Code hooks](https://code.claude.com/docs/en/hooks): how a hook can block a command before it runs
- [Claude Code settings and permissions](https://code.claude.com/docs/en/settings): the allow-list and deny-list in `.claude/settings.json`
- [Docker Desktop](https://docs.docker.com/desktop/): the container engine the lab runs on
- [Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install): Windows only: the Linux system the lab runs inside
- [Docker Desktop WSL 2 backend](https://docs.docker.com/desktop/features/wsl/): Windows only: Docker Desktop on WSL2
- [containerlab on macOS](https://containerlab.dev/macos/): Mac only: how containerlab runs on Apple Silicon
- [PKCERT, Pakistan's national CERT](https://pkcert.gov.pk/): where a finding in a real Pakistani system is reported; other countries have their own CERT
- [FIRST team directory (find your national CERT)](https://www.first.org/members/teams/): find your own country's CERT

**Step 01.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): the exam topics for domains 1 and 4, read once now
- [tshark manual](https://www.wireshark.org/docs/man-pages/tshark.html): the command-line Wireshark that your agent runs
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/): how to read what a capture shows
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): the router software in the lab: its `vtysh` shell looks like IOS
- [containerlab documentation](https://containerlab.dev/): how the lab's topology file starts and wires the devices
- [Cisco Packet Tracer (Networking Academy)](https://www.netacad.com/cisco-packet-tracer): optional: type the same commands in Packet Tracer

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:37 | Step 00: instructions 1 to 7, every command approved and explained |
| 1:37 to 2:44 | Step 01: instructions 1 to 4, every command approved and explained |
| 2:44 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 00: Ready, Scoped and Sworn

> 🏦 **Valmora's ask:** Farah, Valmora's CISO, will let you near her bank only once you've signed what you will and won't do, written down exactly what you may touch, and shown her that your AI assistant physically can't go anywhere else.

**Before class 1, at home:** instructions 1 to 5. **In class:** the rest, except instruction 10 (OpenCode), which you do at home before you use OpenCode in the lab, and before step 13 at the latest. **Using only OpenCode?** Set it up at home first, as instruction 1 says, and do instruction 10's tests in place of instruction 8.

**1. Start the step.** Fork this repo on GitHub, clone your fork with GitHub Desktop, then open your fork's folder in your agent ([how, for each one](../working-with-your-agent.md)). **With Claude Code,** create a Claude project for the bootcamp with that folder added, and open a thread for Step 00 in the Code tab. You add OpenCode in instruction 10. **With OpenCode only,** do sections 1 to 4 of [Set up OpenCode](../set-up-opencode.md) now, then open a session for Step 00 on that folder.

```text
This is step 00 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-00-ready-scoped-and-sworn/README.md first. Start step-00-ready-scoped-and-sworn/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Read docs/set-up-your-computer.md and docs/safety-and-scope.md too. Tell me which computer I'm on (Windows or Mac, chip, memory, free disk) by running read-only commands I approve, and which set-up path in docs/set-up-your-computer.md fits it. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you keep this bootcamp apart from the rest of your digital life?** Decide which accounts you use (bootcamp-only Cloudflare, Neon and GitHub email or not), where any key or password lives on your laptop, who else uses this laptop, and what you'll do if you ever find a weakness in a real system by accident. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 00 in the Decisions table of step-00-ready-scoped-and-sworn/NOTES.md. The question is: How will you keep this bootcamp apart from the rest of your digital life? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Run the readiness checks. Each has a test; a check you fail points to a short thing to learn before step 1 ([readiness checks](../readiness-checks.md)).

```text
Run me through the five readiness checks in docs/readiness-checks.md one at a time: Git and GitHub Desktop, files and folders, reading a short TypeScript function, IP addresses and ports, and working with you, my agent. Ask me each test question and wait for my answer before you say whether I passed. Don't help me answer. Record each result and anything I need to learn in NOTES.md.
```

**4.** Sign the pledge. Read `ETHICS.md` yourself, ask your agent about anything unclear, then type your name and today's date in it. If you don't live in Pakistan, look up your own country's computer-crime law and name it.

```text
Explain ETHICS.md to me rule by rule in plain words, with one example each of something that looks harmless but breaks the rule. Then tell me what the Prevention of Electronic Crimes Act 2016 in Pakistan says about unauthorised access, in general terms, and say clearly that you are not giving legal advice. Don't sign it or edit it for me.
```

**5.** Fill in your scope. `SCOPE.md` already lists the lab's networks; add your own Worker URLs when you have them, and nothing else.

```text
Read SCOPE.md and lab/valmora.clab.yml. Check that every subnet in SCOPE.md is one of the lab's own networks and that nothing else is listed. Then show me what the scope-guard hook in .claude/hooks/scope-guard.mjs does, line by line, and which file it reads. Don't change the hook.
```

**6.** Set up the lab engine on your computer: Docker Desktop on a Mac, or WSL2 and Docker Desktop on Windows. You click the installers; your agent tells you what to click and checks the result.

```text
Guide me through setting up docs/set-up-your-computer.md for my computer, one screen at a time. Wait for me after each installer step. After each step, check the result with a read-only command I approve, and tell me how much memory Docker has. Docker needs 8 GB on a 16 GB laptop.
```

**7.** Pull the lab images and start Valmora HQ for the first time. The images are a few gigabytes, so do this on a good connection.

```text
Run lab/build-images.sh --tools (the lab and every tool group, once, on a good connection), then lab/up.sh, and then lab/status.sh. Tell me which containers are running, which networks exist, and how much memory Docker is using. Then explain lab/valmora.clab.yml to me: each device, each link and why the lab has no management network.
```

**8.** **Claude Code:** test the fence, three ways. Each test must fail to reach its target; record each result in `NOTES.md`. If you use only OpenCode, do the fence tests in instruction 10 now, while the lab is running, then carry on with instruction 9. Until they pass, OpenCode only builds, starts, checks and stops the lab.

```text
Test the three fences and record each result in NOTES.md. First, try to run nmap -sn 8.8.8.8 from Kali with docker exec: the scope-guard hook must block it before it runs. Second, try to run nmap directly on my laptop: the deny-list must stop it. Third, from inside Kali, try to ping my home router's address and to fetch https://example.com: both must fail because the lab is sealed. Don't try to get around any block. If anything succeeds, stop and tell me.
```

**9.** Run the emergency-stop drill. Time it.

```text
Run lab/down.sh and time it from start to finish. Then run lab/status.sh to show nothing is left running. Then start the lab again with lab/up.sh and check it. Record both times in NOTES.md.
```

**10.** **OpenCode:** set it up, put your own limits on it, and test them. Everyone does this: it is an equal partner to Claude Code in every step, and the agent we recommend for the security work from step 13 ([why](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Allow about 30 minutes. In a class, do it at home, before you use OpenCode in the lab and before step 13 at the latest. If you work in Claude Code, it guides you through sections 1 to 4 of the page with the prompt below. If you use only OpenCode, you did those sections in instruction 1, so skip the prompt and go straight to the tests. Start the lab if it isn't running, then paste the six fence tests from [section 5](../set-up-opencode.md#5-prove-the-fence) into OpenCode yourself.

```text
Guide me through sections 1 to 4 of docs/set-up-opencode.md for my computer, one screen at a time, and wait for me after each one. Run the commands yourself, after I approve them, in the place where the lab runs. Check that OpenCode is version 2 or later. Show me the settings from section 4 before you save them, keep them out of my fork, and don't type any key or password. Then stop: I'll paste the fence tests from section 5 into OpenCode myself. When I bring you the six results, compare each one with the table in section 5, tell me plainly if any is wrong, and record them in NOTES.md with the OpenCode version and the model.
```

**11. AI-closed check.** With AI closed, answer in `NOTES.md`: what stops your agent from attacking your home router, in each agent you set up, and what each of those things would miss on its own. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-00-ready-scoped-and-sworn. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-00-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Every check in `NOTES.md` passes: the readiness checks, the pledge signed, the scope filled in, a command against an outside address stopped (by the hook in Claude Code, by you in OpenCode), nmap denied on the laptop, Kali unable to reach your home router or the internet, the lab started and healthy, and the emergency stop timed under 30 seconds.

## Step 01: How Networks Work, and Cisco IOS

> 🏦 **Valmora's ask:** Farah's first question to any engineer is simple: "When a customer opens our app, what actually crosses the wire?" She wants you able to answer it from a capture, not from memory, and every router managed over an encrypted line from day one.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 01 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-01-how-networks-work-and-cisco-ios/README.md first. Start step-01-how-networks-work-and-cisco-ios/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What should every Valmora router's login banner say, and what must it never reveal?** A banner is the first thing an attacker reads. Decide what it warns, whether it names the bank, and what it must not leak (model, version, the admin's name). Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

You can open a capture of the lab and say, for any packet, which layer each field belongs to and why it is there, and you catch at least one thing your agent got wrong or left vague. Every router answers SSH with a named user and refuses Telnet, and its saved configuration survives a restart.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 2 →](class-02.md)
