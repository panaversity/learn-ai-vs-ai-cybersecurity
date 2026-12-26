<p align="center">
  <img alt="AI vs. AI in the Hackpocalypse: Hands-On Ethical Hacking and Cyber Defense. A teal AI face and a red AI face stare each other down above a city at night, while a person sits at the screens between them." src="assets/hero.jpg">
</p>

# AI vs. AI in the Hackpocalypse: Hands-On Ethical Hacking and Cyber Defense

**ARTEX-class AI attackers never sleep. Only AI can defend against AI.** Don't take our word for it: build an AI defender, attack it with your own AI attacker in a sealed lab, and measure where it beats ordinary security rules and where it doesn't.

**In short:** 37 steps, with 7 build milestones and 3 exam steps. Networking is taught from zero. Prepares you for PCCD-F, Cisco CCNA and CompTIA SecAI+.

**Go straight to the course:** [Start with Step 00](step-00-ready-scoped-and-sworn/) · [At a glance](#at-a-glance) · [What you build](#what-you-build) · [Who it is for](#who-it-is-for) · [Roadmap](#roadmap)

<p align="center">
  <a href="https://www.youtube.com/watch?v=cAlZ1wzpif8">
    <img src="https://img.youtube.com/vi/cAlZ1wzpif8/maxresdefault.jpg" alt="Watch on YouTube: The AI Hackpocalypse Explained, a video by MARK&amp;AI" width="720">
  </a>
  <br>
  <em>📺 <strong>Start here: the AI hackpocalypse explained</strong>, by the YouTube channel MARK&amp;AI (<a href="https://www.youtube.com/watch?v=cAlZ1wzpif8">watch on YouTube</a>). The claims in it are the channel's own; ours are sourced below.</em>
</p>

## The danger: the hackpocalypse

Picture an ordinary morning. Your card is refused at the shop. Your bank's app won't open. The supermarket shelves are half empty. The airport is checking passengers in by hand, and the website that pays your benefits is down. Nobody can tell you when any of it will be back.

Each of these has already happened somewhere:

- **Banks:** at least 34 banks in Bangladesh suspended or limited online banking in December 2026, after attacks that the central bank's initial assessment says were powered by AI ([The Daily Star](https://www.thedailystar.net/news/crime-justice/news/ai-driven-cyberattacks-pound-digital-banking-4367506)).
- **Savings:** in Pakistan, about PKR 320 million was taken from Bank of Khyber accounts, says the country's cyber crime agency ([Profit, 15 Dec 2026](https://profit.pakistantoday.com.pk/2026/12/15/bank-of-khyber-cyberattack-nccia-arrests-suspect-in-multan-recovers-rs47-million-in-rs320-million-fraud-probe)), in what was reported as an AI-driven attack ([Times of Islamabad](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/)).
- **Shops:** in Australia, attacks hit more than twenty big organisations within weeks, and supermarket shelves were left empty. The minister for cyber security linked AI-powered tools to two of them, Woolworths and Australia Post ([press conference](https://minister.homeaffairs.gov.au/TonyBurke/Pages/press-conference-17122026.aspx)). AI use hasn't been shown in every case ([more](docs/real-cases.md#the-december-2026-australian-wave)).
- **Airports:** in September 2025, ransomware at one software supplier disrupted check-in at airports across Europe ([Al Jazeera](https://www.aljazeera.com/news/2025/9/22/cyberattack-on-european-airports-caused-by-ransomware-eu-finds)). No AI was reported in that one.
- **Benefits:** Kansas took its unemployment system offline in December 2026, after an attack its own investigation confirmed used AI ([Kansas Department of Labor](https://content.govdelivery.com/accounts/KSOG/bulletins/4368105)).
- **Governments:** Canada lost about 125,000 documents from its export permit system to attackers who appeared to use AI tools ([SecurityWeek](https://www.securityweek.com/canada-confirms-government-data-stolen-in-cyberattack-as-carney-warns-of-ai-threat/)).

People have started to call this the **hackpocalypse**: hack plus apocalypse, the fear that AI hacking will bring modern life to a halt. These are some of the organisations and countries already hit.

<p align="center">
  <a href="docs/real-cases.md#who-was-hit-the-two-pictures">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/hit-orgs-dark.png">
      <img alt="Well-known names, hit in 2026: 40 organisations hit by cyberattacks this year, from Woolworths, Sainsbury's and IKEA to Standard Chartered, Ryanair, Orlen and Hugging Face. Nine carry a mark showing that AI use was reported." src="assets/hit-orgs-light.png">
    </picture>
  </a>
</p>

<p align="center">
  <a href="docs/real-cases.md#who-was-hit-the-two-pictures">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/hit-countries-dark.png">
      <img alt="26 countries, hit in 2026: the flags of countries where an attack on an organisation was confirmed or reported this year, from Australia, the United States and the United Kingdom to Pakistan, Bangladesh, India, Japan and Kenya." src="assets/hit-countries-light.png">
    </picture>
  </a>
</p>

## What is going on?

Every name in the first picture is an organisation hit by a cyberattack in 2026, directly or through a company it relies on. Every flag in the second is a country where it happened. No kind of organisation looks safe.

**Why now?** A big part of the answer is a new kind of tool. In July 2026 a developer put a program called **ARTEX** online for free, to help companies find their own weak spots. It turns an AI chatbot into a hacker that keeps working by itself. Criminals downloaded it too. Its author took it offline in October, but copies had already spread.

<p align="center">
  <a href="https://youtu.be/e9aHS76XumM">
    <img src="https://img.youtube.com/vi/e9aHS76XumM/maxresdefault.jpg" alt="Watch on YouTube: How ARTEX works, the autonomous AI attack framework explained" width="480">
  </a>
  <br>
  <em>📺 <strong>How ARTEX works, and how you defend against it</strong> (<a href="https://youtu.be/e9aHS76XumM">watch on YouTube</a>) · more in <a href="docs/the-adversary.md">the adversary</a>.</em>
</p>

**What makes it so hard to stop?** It isn't cleverer than a good human hacker. It is faster, and it never gets tired. In one case a criminal typed only 166 short instructions. The AI agents then carried out more than 120,000 actions, day and night, and stole private data from a university in Japan.

**Is it always AI?** No. Some of these attacks were ordinary ones, done by people. That is why only some names in the first picture carry a red AI mark.

**What does it mean for you?** When a company loses your data, you are the one who gets the scam calls. You can protect yourself and your family in an evening: [Get ready at home](docs/get-ready-at-home.md).

**Is the world ending?** No. Security veterans who [spoke to the BBC](https://www.bbc.com/future/article/20261209-the-ai-hackpocalypse-is-coming-heres-how-to-get-ready) expect it to get worse before it gets better, with disruptions that come and go like big storms. In the long run they expect the defenders to win. For now there aren't enough of them, and that is the gap this bootcamp trains you to fill.

**Can it be stopped?** Often, yes. AI attackers mostly use old tricks at a new speed, so the basics still work: updates, a second sign-in step, limited access and good monitoring. The hard part is watching day and night at the speed of a machine. An AI defender, with a person in charge, can help, and in this bootcamp **you build one**.

*The facts about ARTEX and the 166 instructions are from [Joe Tidy's report for BBC News, 18 December 2026](https://www.bbc.com/news/articles/cm879zv1v791o), which also inspired this introduction. The "hackpocalypse" views are from [Thomas Germain's article for the BBC, 10 December 2026](https://www.bbc.com/future/article/20261209-the-ai-hackpocalypse-is-coming-heres-how-to-get-ready). For more, see the [real cases](docs/real-cases.md) and [the adversary](docs/the-adversary.md).*

## The answer: build your own AI defender

*A Panaversity bootcamp (course code FDE-561), the hands-on companion to [The AI Agent Factory](https://agentfactory.panaversity.org/) for networking and cyber security. It stands alone: you need no other bootcamp first.*

**Defend yourself and your country, and build a career doing it.** Build your own AI-powered security operations center ([SOC](docs/the-soc.md)), then test it with your own AI red team, all in your own sealed lab:

- 🔵 **Sentinel**, your AI defender, on the blue team: it watches around the clock, investigates alerts and recommends action.
- 🔴 **Raider**, your safe practice attacker, the red team, so your drills are truly AI against AI.
- 🧑‍💻 **You**, on both sides: the person who approves every change and stays in charge.

> [!IMPORTANT]
> **Why build an attacker to learn defence?** To find out what an attacker could really do to you, says Shahar Peled, co-founder and CEO of Terra Security, you have to **"attack like one, nonstop and at machine speed"** ([Entrepreneur India, December 2026](https://india.entrepreneur.com/business-news/palo-alto-networks-to-acquire-agentic-offensive-security-firm-terra-security)).
>
> That is Raider's job. You approve its plan, it attacks only your own lab, and Sentinel has to keep up.

## At a glance

| | |
| --- | --- |
| **How you learn** | Find the weakness, test it, fix it, prove the fix, detect the next one |
| **Size** | 37 steps: Step 00, 33 build steps in 7 milestones, and 3 exam steps. 7 recorded defences |
| **Prepares you for** | PCCD-F (Panaversity Certified Cyber Defender: Foundations), and through it Cisco's CCNA and CompTIA's SecAI+ |
| **Who can join** | Anyone who can read simple code and knows what an IP address is. Networking is taught from zero |
| **What you need** | A laptop with 16 GB of memory (the target minimum, still being tested on Windows and Intel Macs), free security tools and an AI coding agent: OpenCode (can be free), Claude Code (needs a paid Claude plan, Pro or above), or both |
| **Pace** | On your own, or in a class: 26 sessions over two quarters for beginners, 15 for people with experience |
| **Start** | [Open Step 00](step-00-ready-scoped-and-sworn/) |

> [!CAUTION]
> **Ethical hacking means your own lab, and nothing else.** Every attack in this bootcamp is aimed only at the practice bank you run on your own laptop. You sign [ETHICS.md](ETHICS.md) in Step 00, every step's targets are listed in [SCOPE.md](SCOPE.md), a scope-guard hook blocks any command Claude Code aims anywhere else (in OpenCode, you check each target yourself), and the lab network itself has no route out. No denial-of-service, no real phishing, no real people's data. **Breaking a rail fails the bootcamp.** Attacking a system you don't own, or don't have written permission to test, is a crime in most countries, including under Pakistan's Prevention of Electronic Crimes Act 2016. [Safety and scope](docs/safety-and-scope.md) explains every rail.

## Career Guide 2027: where this bootcamp can take you

<a href="https://agentfactory.panaversity.org/career-guide/"><img src="assets/career-guide-2027.jpg" alt="Cover of the Career Guide 2027, Powerful Combinations for the AI Era: AI plus your field plus experience. An experienced professional, a young person with a laptop, and a parent with a child stand on a road that leads to a city at sunrise" width="720"></a>

> **Make AI your foundation.**<br>
> **Make domain expertise your specialization.**<br>
> **Make experience your advantage.**<br>
> **Make solving real problems your career.**

Panaversity's free guide is for seasoned professionals, those starting their careers, and parents. Here it is in one minute:

1. **What is changing.** AI now does the routine part of many jobs, and beginners feel it first. A degree alone is no longer enough, and neither is experience alone.
2. **What to do about it.** Combine AI with a field you know well, then add experience.
3. **How far to go.** Level 1 is using and managing AI in your own field, with no coding. It is for everyone. Level 2 is building AI that other people use.
4. **Where it leads.** You can be excellent in your own profession, work with clients as an engineer, or start a company.
5. **How to begin.** In 90 days, finish one small piece of work that another person uses. You can start free.

**Where this bootcamp fits.** This bootcamp is **Level 2** for networking and cyber security, and it stands alone. You learn to defend a company's network, people and AI. You can start here if you can read simple code and know what an IP address is.

**[Read the Career Guide](https://agentfactory.panaversity.org/career-guide/)** or **[download the PDF](https://agentfactory.panaversity.org/downloads/career-guide.pdf)** to share with family and friends.

## What you build

You learn to design, build and run a company network with AI, then to secure an ordinary company's whole estate: network, servers, identity, staff laptops, email, web apps, cloud, and the AI systems it is starting to use. And you build the AI Worker that does the security job around the clock.

- **Sentinel, your AI defender.** A security AI Worker that never sleeps. From step 9 you build it on the Agent Factory Stack and deploy it to Cloudflare, where it runs 24/7 for your client. It starts by explaining alerts and grows each milestone, until in step 31 it works the night shift: it watches every alert, triages, investigates and proposes containment, and **a person approves anything that changes a system**. In the capstone it serves a second company as a second tenant, so you leave with a worker you could sell to small and mid-size firms.
- **Raider, the attacker you build.** In step 15 you build **Raider**, your own Agentic Offensive Framework and the mirror of the Sentinel you built in Milestone 2: an agent loop you give one goal, that then plans, drives trusted offensive tools, retries and moves host to host on its own, the way **ARTEX** (the autonomous framework behind real 2026 breaches) does, but from code you wrote, never ARTEX's own ([the adversary](docs/the-adversary.md#build-your-own-aof-meet-raider)). You approve the goal and the plan, then let Raider run autonomously at machine speed; the sealed network, and the scope check Raider runs on each of its own commands, block anything outside the lab. You study the real ARTEX from the public reports and a leaked log, and learn to hunt it, but never run it. You drive Raider in every Milestone 3 drill onward and run a full autonomous campaign in the capstone.
- **AI versus AI drills.** From milestone 3, every milestone ends with a drill: Raider attacks, Sentinel defends, and you record time to detect, time to contain and what each side missed. Milestones 1 and 2 use a race against your agent and a recorded day of alerts.
- **People stay accountable.** AI does the watching and the first response at machine speed; a named person approves actions, owns the result and can explain it in the defence.

> **AI Workers are the means. Trusted outcomes are the value. Human accountability is the foundation.**

> 💬 **Whose fire extinguisher?** JPMorgan's Jamie Dimon has likened buying cyber tools from the big AI companies to "buying a fire extinguisher from the arsonists" (his analogy, not a claim about any one vendor). It is one reason this bootcamp has you *build and understand* your own Sentinel on an open stack, with every action logged and a named person accountable, rather than trust a black box you cannot inspect. Argue the other side too: the big labs also ship the best defences. You decide where to trust and where to verify.

Every security step follows one loop: **find the weakness, attack it in your own lab, fix it, prove the fix with a test, add a detection rule.** A step isn't done until all five are in your fork ([the loop](docs/the-loop.md)).

### How Sentinel is built: the Agent Factory Stack

Sentinel is a serverless AI Worker: it wakes on every alert and on a schedule. Each part of it comes from the stack Panaversity's other bootcamps teach, and this bootcamp teaches all of it from the start (steps 9 to 12), with complete prompts.

| Part | Built with | What it does for Sentinel |
| --- | --- | --- |
| Code and data checks | TypeScript (strict), Zod 4 | One schema for every alert, finding, case and proposed action, so bad or hostile input is rejected before the model sees it |
| Harness | Pi Durable on Cloudflare | Runs the investigation loop; Claude by default, any model you choose, including a free one |
| Always on | Cloudflare Workers, Queues, a cron trigger | Alerts arrive on a queue and wake Sentinel; a sweep every 15 minutes catches what no single alert shows |
| Live state | Durable Objects | One watch desk per company (open cases, rate limits, who is on call), named from the verified company |
| Long investigations | Cloudflare Workflows | Each incident is a durable job with steps, retries and a wait for a person's approval |
| Tools | Sentinel's own MCP server (`createMcpHandler`, MCP SDK v2) | Read alerts, search logs, look up an asset, propose a block or an isolation |
| Records | Neon with row-level security, pgvector | Cases, evidence and the audit trail per company; past incidents and runbooks searched by meaning |
| People | Better Auth with organisations and roles | Analyst, approver and CISO roles; approvals in Claude or ChatGPT, and a Sentinel console as an MCP App |

**The lab bridge.** Your practice bank runs on your laptop and opens no inbound port. A small Go program inside the lab makes an outbound, authenticated connection to the company's watch desk, sends alerts up, and carries out only approved actions from a short allow-list (block an address, isolate a host, disable an account), each signed, checked and logged. [Sentinel's architecture](docs/sentinel-architecture.md) has the details and the scorecard Sentinel is graded on.

**Two languages, each where it fits.** Sentinel is in **TypeScript**, because it is multi-tenant and runs on Cloudflare, where TypeScript is native. The lab bridge is in **Go**, because it is installed on the client's own network, where one file with nothing else to install is an advantage. ARTEX is written in Go too. Everything else you build is in TypeScript, and most steps where you write a program have an optional, ungraded exercise to build it again in Go ([Building in Go](docs/building-in-go.md)).

## Your client: Valmora Bank

**Valmora Bank** is a made-up, ordinary, mid-size bank: a head office in a capital city (Lahore in the Pakistan examples), 40 branches, ATMs, a mobile app and internet banking, an IT team of twelve, staff laptops, email, a Windows-style directory, a few cloud services, and one new AI support worker it is piloting. It is not an AI-native company: most of its risk sits in ordinary servers, passwords, email and staff. Its CISO, **Farah**, hires you after a rival bank is robbed. Each step opens with `🏦 Valmora's ask`. The capstone moves to a company in another sector, by default a hospital.

The bootcamp is written for an international audience. The cases come from several countries, the law and regulator work uses your own country, and Pakistan (its law, PECA 2016, and its central bank, the State Bank of Pakistan) is the worked example. Every customer, account and card number in this bootcamp is fake and marked so; real banks appear only as cited news cases.

## AI-driven attacks that succeeded

These are attacks where AI did real work and the attacker got something: money, data, access or jobs. Each one becomes a step where you build the defence. The bootcamp cites them as cases, with dates and sources, never as proof of exactly how each attack was done.

| When | Victim | What AI did | Defended in |
| --- | --- | --- | --- |
| Dec 2026 | Banks in Bangladesh, 14 institutions named by the central bank ([reported](https://www.thedailystar.net/news/crime-justice/news/ai-driven-cyberattacks-pound-digital-banking-4367506)) | AI powered a coordinated attack, in the central bank's initial assessment; at least 34 banks limited online banking | Milestone 6 |
| Dec 2026 | Bank of Khyber, Pakistan (reported) | Logins from more than 6,000 addresses; about PKR 320 million taken, says the cyber crime agency | Milestone 6 |
| Feb 2026 | About 600 FortiGate firewalls in 55 countries ([AWS](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale/)) | An AI-assisted actor scanned, logged in with weak passwords and pulled configs | Milestones 1 and 4 |
| Nov 2025 | About 30 companies and government bodies ([Anthropic](https://www.anthropic.com/news/disrupting-AI-espionage)) | Claude Code ran 80 to 90 percent of an espionage campaign | The main theme: Sentinel against Raider |
| Aug 2025 | At least 17 organisations ([Anthropic](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)) | Claude Code ran reconnaissance, break-in and data theft, and wrote the ransom notes | Milestones 3, 4 and 7 |
| Feb 2024 | Arup, Hong Kong office | A deepfake video call with a fake CFO; about US$25 million paid out | Milestone 6 |

**Why speed decides it.** Mandiant's [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026) puts the mean time to exploit a vulnerability at about **7 days before** a patch exists. It also found the time from a break-in to the hand-off to a second criminal group fell from more than 8 hours in 2022 to **22 seconds** in 2025. No person on call answers in 22 seconds. That is the case for Sentinel watching 24/7, with people approving what it does. Mandiant also says 2025 was not the year breaches came directly from AI: most still began with basic human and system failures. So the bootcamp teaches the basics first. The BBC reports a global surge of attacks since November 2026, driven mostly by ARTEX and dozens of copycat Agentic Offensive Frameworks: one attacker's log shows 166 short instructions turned into more than 120,000 actions ([BBC News, 18 Dec 2026](https://www.bbc.com/news/articles/cm879zv1v791o)). The advice hasn't changed (patch, multi-factor sign-in, least access, watch for unusual automated behaviour); what has changed is how fast you must do it. Microsoft's Satya Nadella calls this a new "physics of cyber": AI can find a software flaw faster than security teams build and ship the fix, so the window between a flaw being found and used keeps shrinking ([Microsoft, 27 July 2026](https://blogs.microsoft.com/blog/2026/07/27/rethinking-security-for-the-age-of-ai/)). By December the warnings had grown sharper: Microsoft's president, Brad Smith, told Fox News' *Sunday Briefing* (13 December 2026) that an AI-related cyber incident could disrupt US food, water or power within 60 days, and that AI "is now being weaponized" ([Business Insider, Dec 2026](https://businessinsider.jp/article/2612-microsoft-brad-smith-cybersecurity-perfect-storm)). Treat that as one leader's on-air warning rather than a forecast to bank on, but note who is saying it, and how fast they expect things to move. Name the shift precisely, though: this is not the start of "cyber warfare" — most of what is confirmed is crime, not states — but the moment attack became cheap, fast and scalable while defence lagged behind. Closing that gap is what you do here.

[Real cases](docs/real-cases.md) has every case, what each one teaches, and the ones left out on purpose.

## The practice network: a whole bank on your laptop

Nothing physical is needed. Every router, switch and server is a small container, and one text file wires them together. The **Valmora HQ lab** ships ready-made in this repo (`lab/`): a head office with a router and firewall, a core switch with staff and server VLANs, a Samba directory, file, web and mail servers, a SIEM, three branches joined by OSPF, Linux staff desktops, and a Kali Linux attacker machine. You start it, map it, break it and defend it; you don't have to build it from scratch.

- **containerlab and FRRouting** run the network, with routers that have a Cisco-like command line. Your agent shows the **Cisco IOS form** of every configuration beside it, so you learn to read and reason about IOS as CCNA expects.
- **Wazuh, Suricata and Zeek** watch it, in their own containers on a separate network the lab can reach but not pass through.
- **It is sealed.** No device in the lab has a route to your home or office network or the internet, and attack tools exist only inside the Kali container. Step 00 proves the seal before you attack anything.
- **Cisco Packet Tracer** is optional exam practice for typing IOS by hand. It is never graded.

Tested on an Apple Silicon Mac on 20 December 2026: the core lab started in seconds and used about 1.1 GB; with the servers, intrusion detection and Wazuh running, the whole lab used about 6.2 GB. **A laptop with 16 GB of memory is the target minimum**, with Wazuh run only in the steps that need it. Windows laptops (WSL2) and Intel Macs are still being tested. [The practice network](docs/the-practice-network.md) has the topology, the address plan and the test results.

## How you work: Claude Code and OpenCode, equal partners

You work with an AI coding agent, and you choose which one: **Claude Code** (the **Code** tab in Claude Desktop) or **[OpenCode](docs/set-up-opencode.md)**. Either one can do every step, with the same prompts, the same evidence and the same grading. When this bootcamp says **"your agent"**, it means the one you are using.

You never type in a terminal, apart from a few set-up commands and secrets. You open your fork's folder in your agent and work in **one thread per step**. Your agent runs every command, on the lab's Linux machine (WSL2 on Windows, Docker Desktop or OrbStack on a Mac), and you approve each one and ask it to explain it. You review, commit, tag and push in **GitHub Desktop**. [Working with your agent](docs/working-with-your-agent.md) shows the set-up for both.

| | Claude Code | OpenCode |
| --- | --- | --- |
| Use it for | Every step | Every step, and our pick for the security work |
| Models | Claude | The one you choose, including free ones and ones on your own laptop |
| Cost | A paid Claude plan (Pro or above) | Can be free |
| Checks targets against `SCOPE.md` | The scope guard blocks them for you | You read every target before you approve it |
| Limits on commands | Ready-made in your fork | A short settings file you add in Step 00 |
| Bootcamp testing | The lab has been tested with it; nobody has finished the whole bootcamp yet | Its limits have been tested on Linux; no step has been run end to end with a real model yet |

**Set up both if you can.** Without a paid Claude plan, OpenCode alone is enough. With both, let one attack as Raider while the other defends as Sentinel, so the drills are truly AI against AI.

**Five rails keep it safe.** They are fixed: you explain them in your defences, but you never choose them.

1. **The scope guard.** A hook (`.claude/hooks/scope-guard.mjs`, ready-made) reads `SCOPE.md` and blocks any command aimed at an address outside the lab, whatever the prompt says. It works in Claude Code only: in OpenCode, you do this check by reading every target. You test it in Step 00; you never edit it.
2. **The allow and deny lists** (`.claude/settings.json` for Claude Code, your own settings file for OpenCode) let at most harmless read commands (the lab's status, logs, `git diff`, the tests) run without asking, and refuse commits, pushes, reading your secrets, and attack tools run directly on your laptop.
3. **You approve every command** and ask your agent to explain it first. In a Raider drill, approving the written drill plan is the approval for the commands in it, and Raider still checks every command against the scope guard, inside a lab with no route out.
4. **Your agent never commits or pushes,** and never touches a real network.
5. **The network enforces the scope.** The lab has no route out, so even a command that slips past the hook goes nowhere. One command, `lab/down.sh`, stops the whole lab in seconds.

**Why OpenCode is our pick for the security work** (attacking your own lab, hunting, detection and response):

- **you choose the model,** so one company's safety checks can't stop a step you are allowed to do;
- **you stay on the model you picked,** instead of being moved to an older one mid-step;
- **it can run entirely on your laptop,** so logs and client evidence never leave your machine;
- **you can start for free,** with no card;
- **it is open source,** so you can inspect the tool that runs your commands.

[The full reasons, the limits and the set-up](docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work) are on one page. Pass each agent's fence tests in Step 00 before you use it for lab work. The same rules apply in both. **Codex** (OpenAI) is an optional alternative. Sentinel and Raider, the two agents you build, run on Claude by default or on any model you choose.

> ⚠️ **Claude may switch models while you work.** Its safety checks are strict and sometimes step in even when you are defending. It doesn't mean you broke a rule. **[Set up OpenCode for the cybersecurity work](docs/set-up-opencode.md)** before you need it, read [what to do when Claude switches](docs/when-claude-switches-models.md), and see [the models that score best on security tests](docs/set-up-opencode.md#which-models-are-best-for-security-work).

### How the agent drives each tool

An AI coding agent is not a connector to every product. It reaches a tool in one of four ways, and each step names which one it uses.

| Way | How the agent uses it | Tools in this bootcamp |
| --- | --- | --- |
| Command-line program | Builds the command, runs it, reads the output | nmap, tshark, Nuclei, sqlmap, ffuf, Hydra, hashcat, Suricata, Zeek, garak |
| Library | Writes a short script that uses it | PyRIT and the guardrail libraries, used as they come; your own TypeScript |
| REST API | Calls the product's API with a key you keep out of the chat | Wazuh, NetBox, GoPhish, Velociraptor, BloodHound CE |
| MCP server | Sees the tools and calls them directly | The SIEM, NetBox, Sentinel's own MCP server |

Three working rules: **machine-readable output to a file** (scans write XML or JSON that your agent reads a part at a time), **never an interactive prompt** (every command uses its non-interactive flags), and **the command line for attacking, MCP for defending** where it exists. [How the agent drives tools](docs/how-the-agent-drives-tools.md) has the rest.

## Who it is for

Anyone who passes [Step 00](step-00-ready-scoped-and-sworn/)'s readiness checks: Git and GitHub Desktop, reading simple code, and what an IP address and a port are, each with a test and a short link to learn what's missing. **No other bootcamp is required.** TypeScript, Zod, Cloudflare, MCP, Better Auth, Neon and Pi Durable are taught from the start in steps 9 to 12. Graduates of the other Panaversity bootcamps move faster: [Build and Sell MCP Apps](https://github.com/panaversity/learn-mcp) graduates go through steps 9 to 11 quickly.

**Your computer:** a Windows laptop or a Mac with 16 GB of memory (the target minimum), used as it is: no dual boot and no reinstall. [Set up your computer](docs/set-up-your-computer.md) has the directions for both.

It leads to work as a network engineer, security analyst, penetration tester or security-minded forward deployed engineer, to running security for small and mid-size firms, and to selling them security AI Workers like Sentinel. Many security analysts work in a **Security Operations Center (SOC)**, the team that watches a company around the clock. You build a small one here: [the SOC](docs/the-soc.md) shows its roles and which steps practise each.

**How your work gets seen.** You finish with a public portfolio: a fork with a tested fix and a detection rule for each attack, a professional report and seven recorded defences. Graded work counts toward the [Official All Pakistan AI Talent Ranking](https://github.com/panaversity/learn-mcp/blob/main/RANKING.md), which Panaversity uses to choose engineers to deploy to its clients and which is open to employers looking for talent. A place in the ranking is an opportunity, not a promise of a job.

**Where the work is.** Regulators are pushing banks to upgrade. In India, the Reserve Bank and SEBI have issued frameworks for critical financial firms, and a Kotak Institutional Equities report, as reported by the [Indian Express on 20 December 2026](https://indianexpress.com/article/explained/explained-sci-tech/threat-cyber-attacks-ai-opportunity-indian-it-11013488/), calls the work "somewhat of an emergency in select cases". The same report says four firms (Accenture, Deloitte, EY and PwC) hold 42% of the global cybersecurity services market, and Indian IT firms 5.5%. That leaves room for small, specialised teams that bring their own security AI Workers. These are the report's figures, not the bootcamp's, and it also warns that client budgets will be clearer only after January 2027. The same engineer's video describes what stood out in one recent hire at a company that runs an AI SOC: they had built their own AI SOC at home. Sentinel is that portfolio piece, running against a lab you can show an employer.

## The exams: PCCD-F, then CCNA and SecAI+

You sit **PCCD-F, Panaversity Certified Cyber Defender: Foundations** first, at the end of step 36. It has two papers that mirror two outside exams domain for domain, written by Panaversity and never copied from either:

| Paper | Mirrors | Questions and time | Domains (questions) |
| --- | --- | --- | --- |
| **Paper N** (Network) | Cisco CCNA 200-301 v2.0 | 100 questions, 120 minutes | 1 Network infrastructure and connectivity (25); 2 Switching and network access (25); 3 IP routing (20); 4 Network services and security (20); 5 AI, and network operations and management (10) |
| **Paper S** (Secure AI) | CompTIA SecAI+ (CY0-001) | 60 questions, 60 minutes | 1 Basic AI concepts related to cybersecurity (10); 2 Securing AI systems (24); 3 AI-assisted security (14); 4 AI governance, risk and compliance (12) |

Pass each paper at 75 percent, with no domain below 60 percent. **A pass on Paper N is your signal to book CCNA, and a pass on Paper S to book SecAI+**, in either order. Every build step ends with ten practice questions tagged by paper and domain, and step 36 has two timed mocks of each paper with a readiness gate. The [PCCD-F exam guide](docs/pccd-f-exam-guide.md) has the blueprint, and the [certification map](docs/certification-map.md) shows which steps cover each domain.

Please read these plainly:

- **The bootcamp prepares you to pass; it can't guarantee it.** Before launch, every official objective is mapped to a step, the map is reviewed independently, and a pilot cohort's mock results are checked. Cisco and CompTIA don't endorse this bootcamp, and it uses no Cisco or CompTIA logos.
- **CCNA v2.0 testing starts on 3 February 2027**, and the bootcamp teaches v2.0. CCNA from zero often takes 150 hours or more on its own, so if you are new to networking, plan extra revision in step 35 before you book it.
- **CompTIA recommends 3 to 4 years in IT before SecAI+.** The labs stand in for some of that experience, not all of it.
- Both outside exams are paid. A passed PCCD-F score, out of 1,000, is added to your total in the [Official All Pakistan AI Talent Ranking](https://github.com/panaversity/learn-mcp/blob/main/RANKING.md), like your bootcamp grade.

## Desired outcomes

The book and every Panaversity program share four [desired outcomes](docs/desired-outcomes.md): **a self-directed learner**, **a confident AI-native professional**, **a builder who contributes** and **a responsible steward of AI**. Here, that means you can defend a company with AI and stay accountable for every action: you can say what Sentinel may do alone, prove what it refused, and stop the whole lab with one command.

## Take charge of your own learning

Security changes every month, so the skill that lasts is teaching yourself the next tool and the next attack. In every step you set your own goal, make your agent explain its work instead of just doing it, and end with three reflection lines in `NOTES.md`: what you learned, what was hard and how you got past it, and what you will learn next on your own. **[Take charge of your own learning](docs/take-charge-of-your-own-learning.md)** shows how. If you can't explain what you submit, you haven't learned it yet.

### Be the architect, not your agent's orchestrator

Your agent proposes, but it doesn't make your decisions. Some rules are **rails** (own lab only; a person approves every change). The tools and the lab are **defaults** you may change with a written reason. And every step has a **design call** that is yours: you write your options and your choice in `NOTES.md` and commit them, then your agent argues against your choice, and you decide. **[Be the architect](docs/design-calls.md)** explains how.

### Stay capable when the AI is wrong

Each milestone has a short **AI-closed check**, pass or fail: read a log and say what happened, find the fault in a router config, spot a wrong AI recommendation and explain why it is wrong. With AI closed, you name each command, your agent only runs it, and you read and explain the output. A defender who can't work without the agent can't tell when the agent is wrong.

Here is the kind of thing these checks catch. A sign-in page answers `200 OK` to a password-spraying attempt, and an agent reading only the web log calls it a successful login. It isn't: the page answered, and only the sign-in log says whether anyone got in. Juniors who let the AI do all the work never learn that difference; one cloud security engineer, quoting an ISC2 survey in a [2026 video on learning cyber security](https://www.youtube.com/watch?v=z8cFYNA6cPo), says 60% of entry-level people feel AI is taking away their on-the-job learning (the video's figure, not checked here). The AI-closed checks are where you get that learning back.

## How you learn: Read, Build, Defend

This bootcamp is taught with the **[Panaversity AI Learning Framework (PALF): Read, Build, Defend](docs/ai-learning-framework.md)**. **Read** the official docs and the book's chapters on governing and securing AI Workers at home, for understanding. **Build** each step in your own fork, for skill. **Defend** your work, through AI versus AI drills, AI-closed checks, seven recorded defences and grading against a public rubric, for proof that someone else can check. Competence first; the certificate follows.

The book, *The AI Agent Factory*, covers how to govern and secure AI Workers and the code that runs them, but it has no chapters on networking, servers, directories, endpoints or forensics. So milestones 1 to 4 link official sources (Cisco's CCNA exam topics, MITRE ATT&CK, OWASP, CIS, NIST and each tool's docs), and milestones 5 to 7 link the book.

## Getting started

1. **Fork** [panaversity/learn-ai-vs-ai-cybersecurity](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity) to your own account.
2. **Clone your fork** in GitHub Desktop (**File → Clone Repository**) and choose **For my own purposes**.
3. **Open your clone's folder in your agent,** Claude Code or OpenCode, and start a thread for Step 00 ([how, for each one](docs/working-with-your-agent.md)). Step 00 has you set up and test both.
4. **Do [Step 00](step-00-ready-scoped-and-sworn/)**: the readiness checks, your signed pledge, the fences tested in each agent, the lab started and the emergency stop tested.
5. **Keep your fork in sync** before each step: **Sync fork → Update branch** on GitHub, then **Fetch origin** and **Pull origin** in GitHub Desktop.
6. **Work, tag and submit.** Tag each finished step `step-NN-done` in GitHub Desktop and push it. [SUBMITTING.md](SUBMITTING.md) has the rubric and the form.

> ⛔ **Do not open pull requests to this repository.** Your work stays in your fork, and you submit through the form in [SUBMITTING.md](SUBMITTING.md).

> 💬 **Have a question? [Create an issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues).** Name the step in the title. Never paste a key, a password, a token or anything from a real system.

Two skills come with your fork: the [work-checker](docs/work-checker.md), which checks a step before you commit it (including that nothing secret or real is in it), and [practice-questions](docs/practice-questions.md), which asks you a step's questions (and step 35's 40 AI basics questions) one at a time and runs step 36's mocks as timed sittings.

### What it costs

Every security tool in the default path is free, and Cloudflare's and Neon's free plans cover Sentinel. You need a paid Claude plan (Pro or above) only if you choose Claude Code; OpenCode can run on a free or local model. Sentinel's model calls are the one running cost, kept small by a budget in every step. With [OpenCode on a free or local model](docs/set-up-opencode.md), for your agent and for Sentinel, the whole bootcamp is planned to cost nothing. Nobody has yet run that route end to end. [Costs and accounts](docs/costs-and-accounts.md) has the details, including why you use bootcamp-only Cloudflare and Neon accounts.

## Roadmap

The bootcamp has Step 00, **33 build steps in seven milestones** with a recorded defence at the end of each, and **3 exam steps**. Milestone 1 teaches networking itself, done with AI, and covers every domain of CCNA v2.0. Milestone 2 builds Sentinel and starts the bank. The rest covers the whole company and its AI.

#### Before you start

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 00 | [Ready, Scoped and Sworn](step-00-ready-scoped-and-sworn/) | — | 4 | before 1 | Ready to build |

#### Milestone 1: Networking with AI

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 01 | [How Networks Work, and Cisco IOS](step-01-how-networks-work-and-cisco-ios/) | 1, 4 | — | 1 | Ready to build |
| 02 | [Address Plan and Subnetting at Exam Speed](step-02-address-plan-and-subnetting/) | 1 | — | 2 | Ready to build |
| 03 | [Switching](step-03-switching/) | 2 | — | 2 | Ready to build |
| 04 | [Wireless and Network Access](step-04-wireless-and-network-access/) | 2 | — | 3 | Ready to build |
| 05 | [Routing Between Sites](step-05-routing-between-sites/) | 3 | — | 3 | Ready to build |
| 06 | [Network Services and Security Basics](step-06-network-services-and-security/) | 4 | — | 4 | Ready to build |
| 07 | [AI and the Network as Code](step-07-the-network-as-code/) | 5 | 3, 4 | 4 | Ready to build |
| 08 | [Troubleshoot the Whole Network](step-08-troubleshoot-the-whole-network/) (Defence) | 1, 2, 3, 4, 5 | — | 5 | Ready to build |

#### Milestone 2: Build Sentinel and the company

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 09 | [TypeScript, Zod and Your First Worker](step-09-typescript-zod-and-your-first-worker/) | 5 | — | 6 | Ready to build |
| 10 | [Sentinel's MCP Server](step-10-sentinels-mcp-server/) | 5 | 2, 3 | 6 | Ready to build |
| 11 | [Companies, People and Records](step-11-companies-people-and-records/) | — | 2 | 7 | Ready to build |
| 12 | [A Worker That Wakes](step-12-a-worker-that-wakes/) | — | 3 | 7 | Ready to build |
| 13 | [Valmora HQ: Start It, Map It, Harden It](step-13-valmora-hq-start-map-harden/) | 1, 2, 4 | — | 7 | Ready to build |
| 14 | [See Everything, Then Think Like an Attacker](step-14-see-everything-think-like-an-attacker/) (Defence) | 4 | 1, 3 | 8 | Ready to build |

#### Milestone 3: Ethical hacking on your own lab

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 15 | [Recon and Vulnerability Management](step-15-recon-and-vulnerability-management/) | — | 3 | 8 | Ready to build |
| 16 | [Web Application Attacks](step-16-web-application-attacks/) | — | 3 | 8 | Ready to build |
| 17 | [Passwords and the Directory](step-17-passwords-and-the-directory/) | 4 | — | 9 | Ready to build |
| 18 | [Write It Up](step-18-write-it-up/) (Defence) | — | 3 | 9 | Ready to build |

#### Milestone 4: Defend the network

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 19 | [Segmentation and Zero Trust](step-19-segmentation-and-zero-trust/) | 4 | — | 9 | Ready to build |
| 20 | [Endpoints](step-20-endpoints/) | — | 3 | 10 | Ready to build |
| 21 | [Email, Cloud and Supply Chain](step-21-email-cloud-and-supply-chain/) | — | 2, 3 | 10 | Ready to build |
| 22 | [Detection Engineering](step-22-detection-engineering/) (Defence) | — | 3 | 10 | Ready to build |

#### Milestone 5: Secure the AI systems

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 23 | [Valmora's AI Support Worker](step-23-valmoras-ai-support-worker/) | — | 1, 2 | 11 | Ready to build |
| 24 | [Prompt Injection and Too Much Power](step-24-prompt-injection-and-too-much-power/) | — | 2 | 11 | Ready to build |
| 25 | [Poisoned Memory, Tools and Models](step-25-poisoned-memory-tools-and-models/) | — | 1, 2 | 11 | Ready to build |
| 26 | [Data Leaks and AI in Production](step-26-data-leaks-and-ai-in-production/) | — | 2, 4 | 12 | Ready to build |
| 27 | [AI Red Team in CI](step-27-ai-red-team-in-ci/) (Defence) | — | 1, 2, 3 | 12 | Ready to build |

#### Milestone 6: Stop the bank robbery pattern

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 28 | [OTP Done Right](step-28-otp-done-right/) | — | — | 13 | Ready to build |
| 29 | [Account Takeover and Money Mules](step-29-account-takeover-and-money-mules/) | — | 3 | 13 | Ready to build |
| 30 | [The Inside Job](step-30-the-inside-job/) (Defence) | — | 4 | 13 | Ready to build |

#### Milestone 7: Respond, govern and prove it

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 31 | [Sentinel on the Night Shift](step-31-sentinel-on-the-night-shift/) | — | 2, 3 | 14 | Ready to build |
| 32 | [Incident Response and Governance](step-32-incident-response-and-governance/) | — | 3, 4 | 14 | Ready to build |
| 33 | [Capstone: Secure Another Company](step-33-capstone-secure-another-company/) (Defence) | all | all | 15 | Ready to build |

#### Exam steps: 34 to 36

| Step | Title | CCNA domains | SecAI+ domains | Class | Instructions |
| --- | --- | --- | --- | --- | --- |
| 34 | [Know the Exams](step-34-know-the-exams/) | — | — | after 15 | Ready to build |
| 35 | [Revise Your Weak Domains](step-35-revise-weak-domains/) | — | — | after 15 | Ready to build |
| 36 | [Timed Practice and Booking](step-36-timed-practice-and-booking/) | — | — | after 15 | Ready to build |

### Milestones

| Milestone | Steps | Defence | What AI does on defence | AI versus AI drill | Marks | Hours (estimate) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Networking with AI | 1 to 8 | Step 8 | Your agent designs, configures and troubleshoots the network with you; every change is checked before it is applied | Your agent finds a fault you planted, and you race it | 180 | 55 to 70 |
| 2 Build Sentinel and the company | 9 to 14 | Step 14 | Sentinel reads the SIEM's alerts and explains them in plain words | Sentinel explains a recorded day of alerts | 150 | 32 to 40 |
| 3 Ethical hacking on your own lab | 15 to 18 | Step 18 | Sentinel spots scans, exploit attempts and password spraying as they happen | Raider scans and exploits; Sentinel raises the alarm | 130 | 28 to 35 |
| 4 Defend the network | 19 to 22 | Step 22 | Sentinel hunts across logs and suggests firewall and rule changes | Raider tries to move from a staff desktop to the payments server | 120 | 22 to 28 |
| 5 Secure the AI systems | 23 to 27 | Step 27 | Sentinel watches Valmora's own AI worker for injection and tool misuse | Raider plants instructions in tickets and email | 150 | 28 to 35 |
| 6 Stop the bank robbery pattern | 28 to 30 | Step 30 | Sentinel scores logins and transfers and holds suspicious payments | Raider replays a takeover from thousands of addresses | 100 | 12 to 16 |
| 7 Respond, govern and prove it | 31 to 33 | Step 33 | Sentinel runs the first hour of an incident and writes the report | A full timed incident, Sentinel first, people approving | 170 | 23 to 30 |
| Exams | 34 to 36 | None | | | Pass or fail | 20 to 26 |

Grades are out of 1,000. Step 00 and the exam steps are pass or fail. The hours are rough estimates, about **300 to 360 hours in all** if you are new to networking or code and **220 to 280** if you aren't, until a pilot cohort measures them. Three things keep it there: the lab ships ready-made, related topics share a step, and extras sit in **Go further** lists that are never graded.

**Fast track.** If you already hold CCNA, you can test out of Milestone 1 by passing step 8's AI-closed troubleshooting lab ([how](docs/fast-track.md)).

**Stack checkpoint.** Steps 9 to 12 are time-boxed at about 20 hours together, with a ready-made project setup (configuration, not solution code) and a checker. To go on to step 13, you show Sentinel filing a case from a recorded alert, its tools refusing a caller who isn't signed in, and the cross-tenant test passing. If you stall, take the slower path: an extra week on steps 9 to 12.

> 🎓 **Taking this bootcamp in a class?** **New to networking or code? Take the 26-class beginner pace** (two quarters of 13 classes), which we recommend for most learners. If you already work with networks or write software, take the faster pace of 15 classes. Classes are 3 hours, and both paces cover the same steps, milestones and exams; practice questions, mocks and steps 34 to 36 are done at home. Start with the [Student Guide](docs/student-guide.md), then work from [Your class, week by week](docs/classes/README.md). The [semester edition](docs/semester-edition.md) has both timetables. In a class you submit after each milestone; on your own, you submit once at the end.

## The tools

Every tool in the default path is free. Tools come in three tiers, and depth on the core decides graduation.

- **Core** (you use and explain them on your own, AI closed): nmap, tshark, FRRouting and Linux networking, Wazuh, Sigma, Suricata, hashcat, OWASP ZAP and the Agent Factory Stack.
- **Guided** (one supervised exercise each): NetBox, Batfish, Nuclei, Metasploit, sqlmap, ffuf, Hydra, John the Ripper, BloodHound CE, Impacket, Zeek, Atomic Red Team, gitleaks, Trivy, GoPhish (lab mail only), garak, PyRIT, AgentDojo, the guardrail libraries (NeMo Guardrails, LLM Guard, Llama Guard), Shuffle and Velociraptor.
- **Awareness** (what it is for and its limits): everything else, including the commercial tools below and the tools that are **studied, never run**: Shodan and Maltego look at the real internet and real people, which breaks the own-lab rail; Cobalt Strike is paid and widely abused in cracked copies, so you learn the traces it leaves instead. The same goes for **ARTEX, CyberStrikeAI, Cairn and Strix**, open-source AI attack frameworks that criminals and state groups used in real breaches in 2026: you study how they work and hunt for their traces in step 22, while Raider, held by the scope guard, plays the autonomous attacker in your lab.

### How attack and defence tools pair

| Attack stage | What the attacker uses | What catches it | Where in the bootcamp |
| --- | --- | --- | --- |
| Recon | nmap, internet scans | Zeek, Suricata, firewall logs | Steps 15, 22 |
| Phishing and voice scams | AI-written lures, cloned voices | SPF, DKIM and DMARC, MFA, call-back checks, staff training | Steps 21, 28, 29 |
| Get in | Web attacks, known holes, stolen passwords | Patching, a web firewall, MFA, endpoint detection, the SIEM | Steps 15 to 17, 20 |
| Stay in and move sideways | Attack-path tools, credential theft | Segmentation, directory hardening, the SIEM | Steps 17, 19, 22 |
| Abuse the AI | Prompt injection, poisoned tools and memory | Guardrails, least-privilege tools, approvals, agent logs | Steps 23 to 27 |
| Steal data or money | Exfiltration over DNS or HTTPS, mule accounts | Suricata, proxy logs, the SIEM, fraud rules | Steps 22, 29 |

### What you will meet at work

The labs stay on free tools, but you should recognise the commercial ones.

| Job | Free tool in the lab | Common commercial tools |
| --- | --- | --- |
| SIEM | Wazuh | Splunk, Microsoft Sentinel, Elastic Security |
| Endpoint detection and response | Wazuh agent, auditd | CrowdStrike Falcon, Microsoft Defender for Endpoint, SentinelOne |
| Firewall | nftables, OPNsense | Cisco, Palo Alto Networks, Fortinet |
| Vulnerability scanning | nmap scripts, Nuclei (OpenVAS optional) | Tenable Nessus, Qualys |
| Continuous AI penetration testing | Raider, a small one you build (step 15) | Terra Security, Horizon3.ai NodeZero, Pentera |
| SOAR | the lab bridge's playbooks (Shuffle optional) | Cortex XSOAR, Splunk SOAR, Tines |
| AI security model | Claude, or any model you choose, running Sentinel and Raider | Frontier models built for cyber defence, such as Google's [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) and OpenAI's [GPT-6.2 Cyber](https://openai.com/index/introducing-gpt-6-2-cyber/) (both December 2026), which only vetted partners and selected customers can use |

Big vendors are investing in this kind of work. In December 2026 Palo Alto Networks agreed to buy **Terra Security**, whose AI agents attack a company's own systems all the time, show which weaknesses can really be exploited, block them until they are fixed, and then test again, with people supervising and a kill switch ([press release](https://investors.paloaltonetworks.com/node/21206/pdf), [Entrepreneur India](https://india.entrepreneur.com/business-news/palo-alto-networks-to-acquire-agentic-offensive-security-firm-terra-security)). Those are the companies' own claims, and the deal hasn't closed yet. You build a small version of the same ideas in steps 15 to 18, and aim it only at your own lab.

Models like these will keep changing. What doesn't change is what you build around them: the scope rules, the approvals, the audit trail and the tests. Sentinel is built so that you can swap the model and run the same benchmark again (step 22).

The steps follow **MITRE ATT&CK** for attacks on the company, **CIS Benchmarks** for hardening, **NIST CSF 2.0** and **ISO 27001** for governance, and for the AI milestone the **OWASP Top 10 for Agentic Applications** and the **OWASP MCP Top 10**.

## Official documentation

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf) · [Cisco CCNA certification](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html) · [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/)
- [containerlab documentation](https://containerlab.dev/) · [FRRouting user guide](https://docs.frrouting.org/en/latest/) · [tshark manual](https://www.wireshark.org/docs/man-pages/tshark.html) · [NetBox documentation](https://netboxlabs.com/docs/netbox/) · [Batfish documentation](https://batfish.readthedocs.io/en/latest/) · [Cisco Packet Tracer (Networking Academy)](https://www.netacad.com/cisco-packet-tracer)
- [Kali Linux documentation](https://www.kali.org/docs/) · [Nmap reference guide](https://nmap.org/book/man.html) · [OWASP ZAP documentation](https://www.zaproxy.org/docs/) · [hashcat wiki](https://hashcat.net/wiki/) · [Wazuh documentation](https://documentation.wazuh.com/current/index.html) · [Suricata documentation](https://docs.suricata.io/en/latest/) · [Zeek documentation](https://docs.zeek.org/en/current/) · [Sigma rules](https://sigmahq.io/docs/basics/rules.html)
- [Cloudflare Workers](https://developers.cloudflare.com/workers/) · [Cloudflare CLI (cf)](https://developers.cloudflare.com/cf/) · [Cloudflare Queues](https://developers.cloudflare.com/queues/) · [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/) · [Cloudflare Workflows](https://developers.cloudflare.com/workflows/) · [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) · [Zod 4 documentation](https://zod.dev/) · [Neon documentation](https://neon.com/docs) · [Better Auth documentation](https://better-auth.com/docs) · [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md)
- [MITRE ATT&CK](https://attack.mitre.org/) · [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) · [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) · [ISO/IEC 27001](https://www.iso.org/standard/27001) · [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) · [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10) · [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## The Panaversity programs

Eight hands-on bootcamps follow *[The AI Agent Factory](https://agentfactory.panaversity.org/)*, each built in your own GitHub fork. Seven are one path, from managing AI Workers to building them, making them improve, founding a company on them and taking them into the physical world. The eighth, this one, stands alone: it teaches you to defend any company, and the AI Workers it runs, with AI.

### Eight bootcamps

```mermaid
flowchart LR
  B1["1. AI at Work (CCAO-F)"]
  B2["2. MCP Apps (CCDV-F Part I)"]
  B3["3. Self-Improving AI Workers (CCDV-F Part II)"]
  B4["4. Founders Academy (Part I)"]
  B5["5. Ambient AI Workers (Academy Part II)"]
  B6["6. Composable AI Workers (Academy Part III)"]
  B7["7. Physical AI Workers (Academy Part IV)"]
  B8["8. AI vs. AI Cyber Defense (PCCD-F, CCNA, SecAI+)"]
  B1 --> B2 --> B3
  B4 --> B5 --> B6 --> B7
  B1 -.-> B4
  B3 -. "with Labs 33 and 34" .-> B5
  B3 -.-> B4
  B2 -. "helpful, not required" .-> B8
  classDef here fill:#cce3fd,stroke:#1f6feb,stroke-width:3px
  class B8 here
```

Pick the route that fits your goal:

- **Manager route:** bootcamp 1 only. You manage AI Workers in your own job and pass PCAO-F, then CCAO-F.
- **Developer (FDE) route:** bootcamps 1, 2 and 3. You build MCP Apps and self-improving AI Workers for clients and pass PCDV-F, then CCDV-F.
- **Founder route:** bootcamps 4, 5, 6 and 7, the Academy's four parts. You build your own AI-native company.
- **Security route:** bootcamp 8, on its own or after any other. You defend a company's network, systems, people and AI with AI, and pass PCCD-F, then CCNA and SecAI+.

**What stays the same in all eight.** You fork the bootcamp, clone it with GitHub Desktop, and build with a coding agent (Claude, with alternatives each bootcamp names) that never commits or pushes: you read every diff, commit, tag and push yourself. Every bootcamp teaches with [Read, Build, Defend](https://agentfactory.panaversity.org/how-to-use-this-book/#the-panaversity-ai-learning-framework-read-build-defend) and shares the same four desired outcomes. The AI Examination Board grades your submissions, and its grades feed one consolidated [Official All Pakistan AI Talent Ranking](https://github.com/panaversity/learn-mcp/blob/main/RANKING.md).

| # | Bootcamp | For | What you learn to do | Prepares for |
| --- | --- | --- | --- | --- |
| 1 | [Put AI Workers to Work: The CCAO-F Bootcamp](https://github.com/panaversity/learn-ai-at-work) | Anyone, with no AI, coding or GitHub experience | Manage AI Workers: brief them, check their work, and sign before anything leaves the company | PCAO-F, then CCAO-F |
| 2 | [Build and Sell MCP Apps: The CCDV-F Bootcamp Part I](https://github.com/panaversity/learn-mcp) | Builders, after PCAO-F | Build multi-tenant remote MCP servers and apps for Claude and ChatGPT | PCDV-F, then CCDV-F |
| 3 | [Build and Sell Self Improving AI Workers: The CCDV-F Bootcamp Part II](https://github.com/panaversity/learn-self-improving-workers) | Builders, after Part I | Build AI Workers that hold a role, improve from feedback and are sold by the work they do | PCDV-F, then CCDV-F |
| 4 | [The AI-Native Founders Academy: Build a Universal AI Application, Become an FDE or a One-Person Unicorn](https://github.com/panaversity/learn-ai-native-startup) | Founders, alone or as a founding pair; needs no other program first | Take your own startup from idea to a company that runs without you | PCSF-F |
| 5 | [Build Serverless Ambient AI Workers (The AI-Native Founders Academy Part II)](https://github.com/panaversity/learn-ambient-ai-workers) | Founders after the Academy, or builders after bootcamp 3 and the book's Labs 33 and 34 | Make the worker ambient: standing duties, its own identity, browser and computer, any model | PCSF-F (Domain 9) |
| 6 | [Build Composable AI Workers (The AI-Native Founders Academy Part III)](https://github.com/panaversity/learn-composable-ai-workers) | Graduates of the Academy Part II | Take the worker apart into bricks with contracts, run it on any runtime, connect it to anyone | PCSF-P |
| 7 | [Build Physical AI Workers Ready for the Model Hardware Standard (The AI-Native Founders Academy Part IV)](https://github.com/panaversity/learn-physical-ai) | Graduates of the Academy Part III | Give the worker a body: sensors and actuators behind three checks, ready for MHS | PCPAI-F |
| 8 | **AI vs. AI in the Hackpocalypse: Hands-On Ethical Hacking and Cyber Defense** (you are here) | Anyone who passes its Step 00; no other bootcamp required | Build and run a company network with AI, attack it only in your own lab, defend it, and build Sentinel, a security AI Worker that runs 24/7 | PCCD-F, then CCNA and SecAI+ |

The book's [Practise in a bootcamp](https://agentfactory.panaversity.org/how-to-use-this-book/#practise-in-a-bootcamp) says which one fits you.

**Where you go next.** After PCCD-F, CCNA and SecAI+, advanced AI security certifications by role are a natural next step, for example for managers, governance or red teams. On the attack side, EC-Council's [Certified Ethical Hacker (C|EH)](https://www.eccouncil.org/train-certify/certified-ethical-hacker-ceh/) and its newer Certified Offensive AI Security Professional (C|OASP) are two examples. Check each one on its owner's site before you plan for it. If you want to build more AI Workers, bootcamps 2 and 3 take Sentinel's stack further.

## License

[MIT](LICENSE)
