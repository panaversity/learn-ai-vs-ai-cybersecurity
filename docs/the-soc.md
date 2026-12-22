# The SOC: the job you are learning, and where Sentinel fits

A **Security Operations Center (SOC)**, said "sock", is the team that watches an organisation's networks, computers and cloud systems around the clock, and finds, investigates and stops attacks. It is a team and a way of working, not a room or a product. Some companies run their own, and some pay another firm to do it.

In this bootcamp **you build a small one**. Your lab has its own SOC network, Wazuh collects the logs, Sentinel works the night shift, and you are the person who approves.

Sentinel is the AI analyst inside your SOC, not the whole SOC. The SOC is Wazuh, Sentinel and you together, because Sentinel proposes and a person decides.

## What a SOC does, and where you do it

| The work | In plain words | Your steps |
| --- | --- | --- |
| **Prepare** | Know every machine, collect its logs, close known holes, write down what to do in an attack | 13, 14, 19 to 21 |
| **Watch and detect** | Read alerts from the whole company and spot what isn't normal | 14, 22 |
| **Triage and investigate** | Throw out false alarms, find out how far a real attack has gone | 22, 31 |
| **Respond and recover** | Cut off the attacker, restore systems, learn from it | 20, 31, 32 |
| **Hunt** | Look for attackers that no alert has caught | 22 |
| **Report** | Tell the people in charge, and the regulator, what happened and what is still at risk | 18, 32 |

## The people

Many SOCs sort their analysts into tiers. Names and duties differ from company to company, so read the job posting, not only the title.

| Role | What they do | What Sentinel does | What stays with a person |
| --- | --- | --- | --- |
| **Tier 1: triage analyst** | Reads each alert first, drops false alarms, passes on the rest | Reads every alert and opens a case with its evidence | Deciding which alerts Sentinel may close alone, and checking the ones it closed |
| **Tier 2: incident responder** | Investigates real incidents, contains them and gets systems running again | Investigates and proposes an action | Approving the action, and answering for it |
| **Tier 3: threat hunter** | Takes the hardest cases and looks for attackers nobody has noticed | Searches the logs you point it at | Knowing where to look, and why |
| **Security engineer** | Runs the tools and tunes the detection rules | Nothing on its own | You write, test and tune every rule |
| **SOC manager** | Runs the team and reports to the CISO | Measures itself: false alarms, wrong calls, cost | Setting the limits and signing the report |

**You practise all five.** This is also the answer to "will AI take the Tier 1 job?" Sentinel can read more alerts than any person. It still makes mistakes, which is why step 31 measures them and a person approves every action. The skill to build is the one above triage: setting the limits, checking the machine and owning the decision.

## Red, blue and purple teams

| Team | What it does | In this bootcamp |
| --- | --- | --- |
| **Red** | Plays the attacker, with written permission, to find the weaknesses before a criminal does | You and Raider, in steps 15 to 17 and in every drill |
| **Blue** | Defends: watches, detects, responds and closes the holes. The SOC is part of it | You and Sentinel, from step 13 on |
| **Purple** | Both sides working together: each attack is shown to the defenders, who check it was caught and improve the defence. Usually a way of working, not a separate team | [The loop](the-loop.md): attack, fix, test, detection rule. In step 22 you replay your own attacks against your rules |

**A red team exercise isn't the same as a penetration test.** A penetration test looks for as many holes as it can in an agreed set of systems, and ends in a report like yours in step 18. A red team goes after one goal, such as reaching the payment system, often without telling the defenders, to learn whether anyone notices. Both need written permission first ([SCOPE.md](../SCOPE.md)).

**An "AI red team" is narrower.** It attacks an AI system itself, with prompt injection for example, to see what it can be tricked into. You build one in step 27.

## The tools

| Tool | What it does | Here |
| --- | --- | --- |
| **SIEM** | Collects logs from everywhere and raises alerts | Wazuh, from step 14 |
| **EDR** and **XDR** | EDR watches each computer and can act on it. XDR joins that with network, email and cloud | Endpoint work in step 20 |
| **SOAR** | Runs a fixed, approved response: isolate, block, open a ticket | The lab bridge's playbooks, step 31 |
| **Threat intelligence** | What is known about attackers and their methods | MITRE ATT&CK from step 14, and [real cases](real-cases.md) |

[The README](../README.md) names the commercial tools you will meet at work.

## Three ways to run one

| Model | Good for | The catch |
| --- | --- | --- |
| **In-house** | Full control, and people who know the company | Expensive: someone must be awake at 3 a.m., every night |
| **Managed**, run by a managed security service provider (**MSSP**) | Cover without hiring a whole team | The provider knows your business less well |
| **Co-managed** or **hybrid** | Your people by day, a partner for nights or special skills | Who decides what must be written down |

**This is a business you could run.** Sentinel serves several companies and keeps each one's data apart, which is what a managed provider needs. In step 33 you add a second company to it.

## What goes wrong

- **Alert fatigue.** So many alerts that people stop reading them, and the real one is missed. Step 22 has you tune a noisy rule and keep a false-alarm budget.
- **Too many tools** that don't share what they know. Step 14 brings every log into one place.
- **Too few people.** This is why AI triage is spreading, and why it has to be measured rather than trusted.

## Not the same as "SOC 2"

You will see **SOC 2** in contracts and job postings. It is an accountants' report, not a team: an auditor examines a service company's controls for security, availability, processing integrity, confidentiality or privacy, under [rules from the AICPA](https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2). A company can have either one without the other. If you sell a service like Sentinel, clients may ask you for a SOC 2 report.

## Read more

- [IBM: what is a security operations center?](https://www.ibm.com/think/topics/security-operations-center)
- [Palo Alto Networks: SOC roles and responsibilities](https://www.paloaltonetworks.com/cyberpedia/soc-roles-and-responsibilities)
- [IBM: what is red teaming?](https://www.ibm.com/think/topics/red-teaming), which also explains blue and purple teams
- [Fortinet: what is a SOC?](https://www.fortinet.com/resources/cyberglossary/what-is-soc), with the ways to run one

These companies sell security products and services, so read them for the ideas, not for what to buy.

---

[Back to the README](../README.md) · [Sentinel's architecture](sentinel-architecture.md) · [The practice network](the-practice-network.md)
