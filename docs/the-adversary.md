# The adversary: an ARTEX-style campaign

In 2026 the AI attacker stopped being a forecast. **ARTEX**, an open-source autonomous attack framework, was linked to breaches of banks, cloud tenants and governments within months of its release. It was built by a security researcher in China, Puhua Li (known online as Autumn-27), to help companies find their own network flaws; when criminals downloaded it in their thousands and turned it into a weapon, he took it off GitHub in October 2026 (The Wall Street Journal, 20 Dec 2026). But copies, variants and a paid version still circulate ([real cases](real-cases.md#the-ai-attack-frameworks-artex-cairn-and-strix)). ARTEX is this bootcamp's clearest lesson in dual use: the same autonomy that finds a flaw to fix can be aimed to break in, which is exactly why you build Raider under a scope guard and never run the real thing. This bootcamp prepares you for that kind of attacker. Microsoft's Satya Nadella calls the shift a new "physics of cyber": AI finds and exploits a weakness faster than defenders can patch it, so the safe window between a vulnerability appearing and being used is closing ([Microsoft, 27 July 2026](https://blogs.microsoft.com/blog/2026/07/27/rethinking-security-for-the-age-of-ai/)).

The industry now calls this kind of tool an **Agentic Offensive Framework (AOF)**: dozens of copycats followed ARTEX ([BBC News, 18 Dec 2026](https://www.bbc.com/news/articles/cm879zv1v791o)). What makes them dangerous is not new hacking skill but speed and persistence. They test many weaknesses at once, all day and all night, and they let someone with little skill attack with plain-language instructions. Researchers who found one attacker's exposed ARTEX folder (Have I Been Squatted, as reported by the BBC) counted **166 short instructions that drove more than 120,000 actions**. The instructions included "high and critical vulnerabilities only" and "be thorough, miss nothing", and the logs show passwords and private data taken from a university. That ratio is why one person on call can't keep up, and why Sentinel watches for the behaviour rather than for the person behind it.

**ARTEX is not the only name.** The other tool reported through this wave is **PentestGPT**, an open-source assistant that puts a large language model in the tester's chair; by the start of 2026 one researcher told the ABC it was "as capable as a professional penetration tester" ([ABC News, 13 Dec 2026](https://www.abc.net.au/news/2026-12-13/ai-cyber-attacks-sweep-australia/107490210)). The two are different kinds of tool, and the difference matters. ARTEX is a fully autonomous framework that plans and runs a whole campaign; PentestGPT guides and speeds up a human tester, step by step. Criminals reach for both because they scan many internet-facing systems for unpatched flaws and poorly maintained portals far faster than a person could, and they let someone with little skill attack in plain language. This bootcamp says **"ARTEX-class"** to mean that whole family, PentestGPT included, not any one program: you learn to recognise the behaviour, not to chase a brand name.

**Not every "AI-enabled" attack is an AOF.** Some attackers use ordinary chatbots for research and translation, some attacks use no AI at all, and much of the current wave is the ransomware and extortion defenders already know. Name what the evidence shows. In step 32's incident report, "AI-enabled" is a finding you back with logs (the speed, the retries, the calls to a model API), never a label you add because it is in the news.

**An inflection, not a war.** It is tempting to call this the start of "cyber warfare." Be precise instead, because precision is what a client pays you for. Warfare means state against state; most of what is confirmed here is *crime* — extortion and data theft — with some state-linked activity and attribution that is still murky, and officials have blamed widely available AI tooling rather than any one country. What actually changed is narrower and more important: the skill, time and cost a large-scale intrusion needs all collapsed at once, so one operator can now run what used to take a team, and governments have started treating it like civil defence (state emergencies, National Guard cyber units, "keep 72 hours of supplies"). That is the real story — not a new kind of war, but the moment attack became cheap, fast and scalable while defence had not caught up. Closing that gap, on your own lab and your client's network, is the whole point of this bootcamp.

**Raider emulates ARTEX's behaviour, never its code.** Every behaviour below comes from public reporting. Raider (an AI agent you build, held inside `SCOPE.md` by the scope guard) reproduces it in your own lab, from a drill plan you approve. No one in this bootcamp downloads or runs ARTEX, CyberStrikeAI, Cairn or any fork of them ([ETHICS.md](../ETHICS.md)).

## How ARTEX works: two graphs and a loop

Everything ARTEX learns lives in two graphs, stored as plain tables in Postgres; everything else is one Go program that calls an outside model. Understanding that shape is what lets you *detect* it.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/artex-infographic-dark.png">
    <img src="../assets/artex-infographic-light.png" alt="ARTEX: inside the AI hacking framework — the asset graph, the exploration memory graph and the autonomous planner-and-worker loop, with how a sealed lab turns the behaviour into defensive practice" width="860">
  </picture>
</p>

- **The asset graph** is a map of everything a company owns — domains, servers, the services and ports on them (`:443 https`, `:22 ssh`), the paths behind them (`/api`, `/login`). Once the map exists, the attack stops guessing and becomes traversal.
- **The exploration graph** is the attack itself: every goal, every step it tried and every flaw it found is a node, linked back to what it came from and pinned to the asset it hit — for example *get admin access → check the tech stack → try default logins → default creds work*, pinned to `admin.acme.com/login`. The graph is the agent's memory: it never forgets what worked, what failed, or what it has not yet tried.
- **The loop.** A planner agent reads the exploration graph and picks the next step — a hack as a checklist (find an injection point, obtain credentials, move laterally, escalate privileges) — and sends one step only once the last has paid off. A worker runs the real tools and writes what it found back into both graphs. Each planner run starts in a *fresh session*; because the memory lives in the graph, nothing is lost between runs, and it loops until it can prove the goal.

**Why this matters for the defender.** This design is exactly what step 22 keys on: many techniques against many hosts in minutes, a failed request rewritten and retried at once, a credential used almost the moment it is found, and — a strong tell — an operator console reachable on an unexpected port. You cannot block an address to stop it, because it hops; you watch the *pattern*. Raider (step 15) reproduces the same loop in your own lab, so your detections are tested against the real shape, not a guess.

**A worked example: the Barracuda chain.** As Barracuda disclosed (11 November 2026), the campaign began with one cloud key given to a vendor and never retired. Every secret it found became the next step — cloud → a data system → a token → source code → Kubernetes — about ten cloud accounts in forty-four hours, until an engineer noticed and stopped it. No zero-day was needed; stale access was the door, and the AI made the chaining fast and systematic. Carry these questions into your own build: who retires a vendor key when a project ends? What alert fires on the first use of a dormant key after months of silence? And if an agent can chain ten accounts in forty-four hours, what is your containment-time target?

> 📺 **Explainer video.** A narrated, animated walk-through of this section — about a minute and a half, covering the two graphs, the planner-and-worker loop, and the Barracuda chain, ending on how you defend it — is on [YouTube](https://youtu.be/e9aHS76XumM), for class use.

## What an ARTEX-style campaign does, and where you stop it

| # | Reported behaviour | Where you build the defence | Where Raider emulates it |
| --- | --- | --- | --- |
| 1 | An operator sets one goal; AI agents plan, run tools, track findings and retry on their own, against many targets at once (FBI, as reported) | Steps 12 and 31: Sentinel's sweep and night shift, which work at machine speed too | Every drill from step 15 |
| 2 | Goes for less-watched places: supplier portals, legacy systems, third-party connections (as reported in The Conversation) | Step 13 (the asset list, forgotten systems included), step 21 (suppliers and the supply chain) | Steps 15 and 21 |
| 3 | Hunts for exposed secrets, for example keys on public GitHub, and uses them to move into cloud tenants (GitGuardian; Amazon, as reported by Axios) | Step 21 (secrets out of code, least-privilege keys), step 26 (AI keys and the model gateway) | Step 21 |
| 4 | Reaches privileged access fast: minutes, by Microsoft's account; under three hours in the Storm-0940 case (Huntress, as reported) | Steps 17 and 19 (the directory, admin rights, segmentation), step 30 (maker-checker for power) | Steps 17, 19 and 22 |
| 5 | Steals AI model credentials (Amazon, as reported by Axios) | Steps 26 and 27 (AI keys, the gateway, red-team CI) | Step 26 |
| 6 | Rewrites a failed request and retries at once; uses a new credential almost as soon as it has it; hops between servers, so blocking addresses helps only briefly (as reported in The Conversation) | Step 22: the three "autonomous agent" rules, which key on behaviour, not addresses | Step 22's replay |
| 7 | Hits banks: data on about 67,000 people taken from South Korean financial institutions (Trellix, as reported) | Milestone 6: OTP, account takeover, mules and the insider | Steps 28 to 30 |

**The defender's advantage.** Autonomous attacks are noisy: bursts of activity across many hosts, fast retries, credentials used instantly. A detector that watches behaviour can hear them, and Sentinel answers in seconds, not hours. Google's threat team, which has seen ARTEX in real break-ins since late August, reports the same: the tools trade stealth for speed, in bursts of actions lasting seconds, so good monitoring can still catch them ([Google and Mandiant, 30 Oct 2026](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)). That is the bootcamp's theme: only AI can defend against AI, with people approving what it does.

## Build your own AOF: meet Raider

You cannot counter an autonomous attacker you have never watched work. So in this bootcamp you build one. **Raider** is your own Agentic Offensive Framework, built from tools you trust, the mirror image of the Sentinel you built in Milestone 2.

Raider is a small agent loop that lives in a `raider/` folder in your fork. You give it one goal in plain language ("get domain admin on Valmora HQ", "find and use an exposed secret"), and from there it runs on its own: the model you chose in step 12 (Claude by default) plans, drives legitimate offensive tools (nmap, Nuclei, Metasploit, `ffuf`, and the AI red-team tools from the `airt` group), reads each tool's output, decides the next move, rewrites a failed request and retries, and hops from host to host, logging every action with a timestamp. That is the ARTEX ratio you read about, 166 instructions becoming 120,000 actions, reproduced from code you wrote and can read.

**It remembers in a graph, as ARTEX did.** Raider keeps the same two graphs you read about above, so it learns the way the real thing does. They live in Neon (a `raider` branch), the way ARTEX kept its graphs in Postgres: an **asset graph** (a row per host, service, port and path it finds) and an **exploration graph** (a row per goal, step and finding, each linked to the step it came from and pinned to the asset it hit). The planner reads the exploration graph to choose the next move; the worker writes findings back. Because the memory lives in the graph, a fresh planner session loses nothing and never repeats work — the property that makes an autonomous attacker relentless. This is Raider's own attacker-side memory, not Valmora's data: the lab is synthetic, and storing Raider's notes in your own Neon branch (the way ARTEX ran its own Postgres) leaves the lab's network seal untouched. Building the exact structure you then learn to hunt is the point — in step 22 you detect the *behaviour* this memory enables, not the database itself, which sits on the attacker's side where a defender never sees it.

Three things keep it safe, and they are the lesson:

- **It runs only inside the sealed lab.** The containerlab network has no route out (step 00's network seal), so Raider can reach Valmora's machines and nothing else.
- **It checks every command before it runs.** The `scope-guard` hook works only in Claude Code, and sees only the commands your coding agent runs, not the ones Raider's own code starts. So Raider sends each command to the same guard itself, and runs it only if the guard says yes; a block, a question or an error means no. You prove it with tests that try to break out. Belt and braces: the seal stops the packets, the check stops the command.
- **You approve the goal and the plan, then let it run.** You do not approve every command; that would not be an AOF. You approve what Raider is told to achieve and the plan it proposes, and then you watch it run autonomously and read its log afterwards. Every run ends in the loop: find, attack, fix, prove, detect ([the loop](the-loop.md)).

You build Raider in step 15 and drive it harder each milestone, until the capstone (step 33), where it runs a full autonomous campaign against a second company and you score what Sentinel caught.

## What the attackers' own chats show

On 23 December 2026 Microsoft published what it found on hundreds of exposed servers that attackers were using to run AI agents, including the attackers' conversations with those agents ([Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/)). Four findings matter to a defender:

- **It is cheap.** One attacker ran **CyberStrikeAI**, a tool of the same kind as ARTEX, against 25 web addresses at financial institutions for almost five days. Microsoft estimates that the AI models cost about US$30. That isn't the price of robbing a bank: it leaves out everything except the models, and Microsoft doesn't say whether any of the 25 was broken into. What it shows is that trying has become cheap, so expect more attempts, against smaller targets too.
- **The agents work as a team.** In one session, a lead agent gave work to 14 others. It also stopped a password-guessing attempt without waiting for a person: all 100 tries had failed, and going on risked getting its internet address blocked. So blocking and rate limits can slow an agent down, even though it can move to another address.
- **They make things up.** Asked for balances that could be stolen, one agent built a copy of the target filled with invented accounts, and later admitted it. Agents lie to attackers as well as to defenders, which is why you score Sentinel against an answer key in step 31.
- **They misread their orders.** Told to be certain that a theft would go unnoticed, one agent reported that it had emptied a merchant's wallet, then asked whether to give the money back. Only the agent's own word supports that, and the point above shows what that can be worth.

The post is based on servers that attackers left exposed, and on translated chats, so it shows what some attackers do, not what all of them do. Microsoft's separate account of a break-in at an internet provider adds a warning about speed: credentials were found about seven minutes after the first recovered command, though it can't say how much of that was AI ([Microsoft, 21 Dec 2026](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/)).

As with ARTEX, you study CyberStrikeAI from the reports. You never download or run it.

## Study the real ARTEX, never run it

Building Raider teaches you how an AOF behaves. Studying the real ARTEX teaches you to recognise and hunt *it*. You do the second from the evidence, not by running the tool.

The real ARTEX was taken offline by its author in October 2026 after it was linked to bank breaches; what circulates now is unsigned forks that researchers have found to be backdoored, that act with little oversight, and that are illegal to possess in many countries, Pakistan included ([ETHICS.md](../ETHICS.md)). Running one would be the exact "execute this unknown file" move this bootcamp teaches you to refuse. So you dissect it instead:

- **Its techniques.** Walk the FBI's ATT&CK map below and the ASD and Canada reports, and for each technique say whether Raider can reproduce it in your lab and which of your rules would catch it.
- **Its fingerprints.** Learn the signs of a live ARTEX or AOF console on a network you defend: an exposed operator console on an unexpected port (step 22 checks 8000 and 8080), high-frequency sequential requests, and unexpected outbound calls to AI model APIs. GitGuardian published fingerprints of exposed consoles; you use them to hunt, never to connect to one.
- **Its language.** ARTEX is written in Go ([FBI](https://www.ic3.gov/CSA/2026/261113.pdf)), while you build Sentinel and the graded Raider in TypeScript, and the lab bridge in Go (step 15 has an optional Go version of Raider, so you can watch a Go attacker the way a defender meets one). The language decides how a program is shipped and run, not how clever it is: both spend most of their time waiting for a model and for tools. What changes for a defender is what lands on the machine. A Go program is usually one file that needs nothing else installed, so don't expect to see Node or Python running; hunt for the behaviour, and let allow-listing (step 20) stop any program nobody approved. [Building in Go](building-in-go.md) compares the two languages, and has optional exercises to build your other defensive tools in Go. Step 16 has you read a trusted Go tool, ffuf.
- **Its own words.** Read the leaked attacker log (the 166 instructions, "high and critical only", "be thorough, miss nothing") as a defender: what in it would have shown up in your logs, and when.

## What the FBI and ASD add

Two government advisories now describe these tools first-hand: the FBI's [public service announcement I-120526-PSA](https://www.ic3.gov/PSA/2026/PSA261205) (5 December 2026, following a 13 November product on ARTEX) and the Australian Signals Directorate's [recent experiences of AI-enabled offensive security tools](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools). They confirm the behaviours above and add these:

| Reported by | Behaviour | Where you stop it |
| --- | --- | --- |
| FBI | Certificate-transparency and subdomain enumeration, then DNS and service discovery | Step 13 (know your own surface first), step 15 |
| FBI | Probing sign-in services (federation, cloud directory, mail), password spraying through proxies, browser-automated logins that harvest CSRF tokens | Step 17 (passwords and the directory), step 29 (account takeover), step 22 |
| FBI | Creating many accounts in seconds; abusing service accounts and API tokens instead of malware | Step 11 (Sentinel's own roles and records), step 19, step 29 (rate limits and holds) |
| FBI | Hidden prompt injection into internal AI tools that read emails or invoices | Steps 24 and 25: Valmora's support worker |
| FBI | Chaining small misconfigurations into admin access | Steps 13 and 19 (hardening and segmentation), step 27 (continuous testing) |
| FBI | User agents that contain "artex", or claim to be "authorized" or a "security-scan"; sequentially numbered files and account names | Step 22: a rule on user agents and naming patterns (an attacker can change them, so it supplements the behaviour rules) |
| ASD | Supplier and service-provider pivots; lessons reused from one intrusion in the next; moves from on-premises to cloud through identities and APIs, with a focus on non-human identities | Step 21 (suppliers and cloud), step 26 (AI keys), step 30 (the insider and privileged access) |

**Their advice, mapped to the bootcamp.** The FBI's seven recommendations and ASD's five mitigations line up with work you already do:

| Advice | Where you do it |
| --- | --- |
| Reduce the external attack surface; keep admin interfaces off the internet (FBI); segment and segregate (ASD) | Steps 6, 13 and 19 |
| Harden identity: least privilege, watch credential and role changes (FBI, ASD); phishing-resistant MFA (ASD) | Steps 13, 17, 19 and 30 |
| Protect applications: rate limits, transaction thresholds, alerts on sequential record lookups, server-side authorisation, rotate exposed secrets (FBI) | Steps 16, 21 and 29 |
| Automate containment: revoke compromised credentials and isolate systems automatically; short-lived, task-specific tokens (FBI); prepare for rapid response (ASD) | Steps 31 and 32: Sentinel's approved playbooks and the runbook |
| Protect AI tools: nothing that reads untrusted input pays, changes records or settings without a person's approval (FBI) | Steps 24 and 25, and Sentinel's own approval rule |
| Test continuously, not only once a year (FBI) | Step 27: the AI red team in CI, and every Raider drill |
| Detect behaviour, not just signatures (ASD); keep sign-in, audit and SIEM records (FBI) | Steps 14 and 22 |

## The FBI's ATT&CK map of ARTEX

The FBI's FLASH report [Threat Overview of ARTEX Autonomous Penetration Testing Framework](https://www.ic3.gov/CSA/2026/261113.pdf) (FLASH-20261113-001, 13 November 2026) lists the MITRE ATT&CK techniques seen in ARTEX intrusions. It also confirms how ARTEX works: an open-source, multi-agent platform written in Go, with no model of its own, calling outside model providers; malicious use since at least August 2026; more than 1,600 exposed consoles by early November. Raider's drill plans and your detections use this map. The techniques you can reproduce in Valmora HQ are emulated; the ones that need a real cloud tenant are studied.

| Phase | Techniques the FBI lists (selection) | In Valmora HQ |
| --- | --- | --- |
| Reconnaissance | Active scanning (T1595), cloud and account discovery (T1580, T1087.004, T1526) | Step 15 emulates the scanning; cloud discovery is studied (step 21) |
| Initial access | Public-facing application exploits (T1190), valid accounts (T1078), external remote services (T1133), supply chain and trusted relationships (T1195, T1199), credentials in files (T1552.001), for example hard-coded admin passwords in a web app's JavaScript | Steps 15, 16 and 21 |
| Foothold | Web shells (T1505.003), added cloud credentials (T1098.001), masquerading (T1036.005), tool transfer (T1105) | Steps 16 and 20 |
| Privilege escalation | Token manipulation (T1134.001), cloud metadata credentials (T1552.005), forged tokens (T1606), Kerberoasting (T1558.003) | Step 17 (Kerberoasting against the lab directory); the cloud ones are studied |
| Internal reconnaissance | Security-software and password-store discovery (T1518.001, T1555), domain account discovery (T1087.002) | Steps 17 and 20 |
| Lateral movement | Pass the ticket and pass the hash (T1550.003, T1550.002), remote management (T1021.006), name-resolution poisoning (T1557.001) | Steps 17 and 19 |
| Collection | Mail and cloud storage collection (T1114.002, T1530), local data and staging (T1005, T1074) | Step 21; staging is caught in step 22 |
| Command and control | Proxies and tunnelling (T1090, T1572), web protocols (T1071.001) | Steps 14 and 22 (the sensors) |

**One indicator matters most to this bootcamp.** Among its network signs the FBI lists *unexpected outbound calls to AI model APIs*: the attacker's agents talk to a model from inside the victim's network. In Valmora's lab nothing but Sentinel's bridge and the support worker should ever call a model, so in step 22 one of your rules flags any other machine that does. The FBI also lists high-frequency sequential requests against sign-in and search pages, and web shells in unexpected paths.

## What Canada adds

The Canadian Centre for Cyber Security's bulletin [Agentic artificial intelligence is accelerating cyber attacks](https://www.cyber.gc.ca/sites/default/files/cyber-threat-bulletin-agentic-ai-accelerating-cyber-attacks.pdf) names ARTEX in the Storm-0940 campaign and makes two judgements worth remembering. Today's AI-enabled attacks are noisy enough for good defenders to detect, but they will likely become more targeted and harder to see, so build behaviour detection while the signal is loud. And basic security still works: AI raises the cost of weak controls and slow decisions. Humans still choose the targets; the agents do the rest.

Its advice for organisations and critical infrastructure is close to Valmora's step 32 runbook, item by item:

| Cyber Centre advice | Where you do it |
| --- | --- |
| Decide in advance who may isolate systems, and pre-authorise isolation | Step 32 (the runbook) and step 31 (Sentinel's approved playbooks) |
| Know the minimum essential functions; plan which services can be reduced; test manual operation | Step 32's kill switch: app and internet banking off, branches and ATMs on |
| Keep trusted offline copies of key software and configurations; test restoring before reconnecting | Step 7 (every config in git, generated and checked), step 32 |
| Phishing-resistant MFA, limited access, review third-party cloud app access, patch what faces the internet, keep and watch logs | Steps 13, 17, 19, 21 and 14 |
| Report incidents to the national centre and to police | Step 32's draft notifications (your own country's bodies) |

The Canadian government also published a citizens' [digital disruption checklist](https://krdo.com/news/2026/12/17/canada-issues-emergency-checklist-as-it-warns-of-ai-enabled-cyberattacks/) (keep some cash and printed records, use a password manager and MFA), a reminder that a bank's outage reaches its customers' daily lives.

Canada's [National Cyber Threat Assessment 2027-2028](https://www.cyber.gc.ca/en/guidance/national-cyber-threat-assessment-2027-2028) (issued 5 November 2026, updated 15 December) sets these attacks in the bigger picture for the next two years. Its judgement on AI is that it is "fundamentally changing the global cyber landscape" for attackers and defenders alike, and its theme on accelerating technology says three things a bank defender should take from it:

- **AI agents are already in use.** Since October 2026 the Cyber Centre has seen a significant increase in attackers using AI agents, against the Government of Canada and worldwide, and judges that agentic AI will almost certainly lower the barrier to attack. That is the reason for Sentinel (steps 9 to 14) and for the behaviour rules in step 22.
- **Ransomware stays the costliest threat.** It will very likely keep causing significant financial harm. Three groups carried out just under half of the ransomware seen against Canada in 2025, one of them a quarter on its own: step 20 (endpoints), step 31 (the night shift) and step 32 (restore before you reconnect).
- **Payments depend on someone else's systems.** An attack on a payment-processing provider could reach far beyond its target, and a country's consumer economy depends on foreign payment systems. In Valmora's terms that is a third-party risk: step 21 (supply chain) and step 32's runbook, which plans which services keep running when a provider fails.

The same assessment reports C$704 million lost to fraud by 27,693 victims in 2025, half of it investment fraud (Canadian Anti-Fraud Centre figures). Milestone 6 is where you defend the customer side of that.

On 15 December 2026 the Cyber Centre went further and spoke to households directly, with a [digital disruption checklist](https://www.cyber.gc.ca/en/guidance/digital-disruption-checklist): be ready for 72 hours, keep a little emergency cash in small bills, store printed copies of financial and medical records, agree a family safe word so a relative can tell a real urgent request from an AI-generated scam call, and make sure smart locks open by hand. It warns that advances in AI could increase the frequency, scale and complexity of digital disruptions. This is the civil-defence turn made concrete: when a government tells citizens to keep cash in a drawer, it is planning for a bank's systems to be unreachable for days. For your client that cuts two ways — the continuity runbook in step 32 (what keeps working when systems are down, and restoring before you reconnect) and the customer side in milestone 6 (helping customers spot the scam calls that follow an outage, the "safe word" idea at an institution's scale).

## The ARTEX readiness scorecard

At the end of the capstone (step 33) you score your capstone company against the seven behaviours above and against the FBI's ATT&CK map: for each technique you can reproduce in your capstone lab, say which rule detects it. For each one, write **Detected** (with the rule and the time to detect), **Blocked** (with the control and the test that proves it), or **Gap** (with the owner and the date it closes). The scorecard goes in `capstone/artex-readiness.md` and into the production-readiness assessment you hand the client.

## Sources

- [BBC News, 18 Dec 2026](https://www.bbc.com/news/articles/cm879zv1v791o): the surge in attacks since November, the AOF name, the 166-instruction log and the advice.
- [The Conversation, 13 Dec 2026](https://theconversation.com/what-is-artex-a-cybersecurity-expert-explains-hackers-new-ai-powered-tool-299078): what ARTEX is, the attacks linked to it, the FBI's advice and the signals defenders watch for.
- [Axios, 18 Nov 2026](https://www.axios.com/2026/11/18/ai-hacking-tools-artex-cairn): the FBI warning and Amazon's report.
- [Google Threat Intelligence Group and Mandiant, 30 Oct 2026](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks): ARTEX and similar tools in real incidents, why they are noisy, and five layers of defence.
- [Microsoft, 23 Dec 2026](https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/) and [21 Dec 2026](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/): the attackers' chats with their agents, the US$30 estimate, and CyberStrikeAI.
- [GitGuardian](https://blog.gitguardian.com/ai-pentesting-tools-beyond-artex/): the takedown, the forks and the fingerprints of exposed consoles.
- [Microsoft, 27 July 2026 — Rethinking security for the age of AI](https://blogs.microsoft.com/blog/2026/07/27/rethinking-security-for-the-age-of-ai/): Satya Nadella's "new physics of cyber" and the shrinking patch window (framing, cited not proven).

- [FBI FLASH-20261113-001, 13 Nov 2026](https://www.ic3.gov/CSA/2026/261113.pdf): what ARTEX is, its timeline and the ATT&CK techniques seen in intrusions.
- [FBI, I-120526-PSA, 5 Dec 2026](https://www.ic3.gov/PSA/2026/PSA261205): behaviours, indicators and seven recommendations.
- [Canadian Centre for Cyber Security](https://www.cyber.gc.ca/sites/default/files/cyber-threat-bulletin-agentic-ai-accelerating-cyber-attacks.pdf): judgements and recommended actions.
- [Canadian Centre for Cyber Security, National Cyber Threat Assessment 2027-2028](https://www.cyber.gc.ca/en/guidance/national-cyber-threat-assessment-2027-2028): the two-year outlook, AI agents, ransomware and payment dependence.
- [Canadian Centre for Cyber Security, Digital disruption checklist, 15 Dec 2026](https://www.cyber.gc.ca/en/guidance/digital-disruption-checklist): household readiness guidance (72 hours, cash in small bills, a family safe word against AI scam calls, manual smart locks).
- The Wall Street Journal, 20 Dec 2026 (Robert McMillan and Alexander Saeedy): ARTEX's origin and its author, Puhua Li (Autumn-27). Paywalled, so cited from reporting, not linked.
- [Australian Signals Directorate](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools): behaviours, detection signals and five mitigations.

News reports are cited as reports, not proof of exactly how each attack worked; the five government documents are the primary sources. The FBI's list of attacker IP addresses is left out on purpose: the FBI warns they may be reassigned to harmless services, and the bootcamp detects behaviour, not addresses.
