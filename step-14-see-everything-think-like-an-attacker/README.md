# Step 14: See Everything, Then Think Like an Attacker

Every machine and router now sends its logs to Wazuh, and Sentinel goes live: a lab bridge carries the lab's real alerts out to the Sentinel you built in steps 9 to 12, which explains each one in plain words. Then you think like an attacker on paper: a threat model of Valmora using the two chains (the attacker's Recon, Get in, Stay in, Steal, and the defender's Prevent, Detect, Respond), with attack trees and top risks mapped to MITRE ATT&CK. Milestone 2 ends with your defence.

> 🏦 **Valmora's ask:** Farah's rival bank was robbed through logins from thousands of addresses, and nobody saw the pattern because the logs were in forty places. She wants one place where everything is seen, a worker that reads it all night, and a ranked list of what to fix first.

> 🎓 **In a class?** This step is part of **class 13 of 26** at the beginner pace, or **class 8 of 15** (with steps 15 and 16) at the faster pace. Open the [class 8 workspace](../docs/classes/class-08.md) for the day's plan. In class: instructions 1 to 5. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 2. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 4 (Network services and security); SecAI+ 1 (Basic AI concepts related to cybersecurity), SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Bank of Khyber, December 2026: about PKR 320 million taken, says Pakistan's cyber crime agency ([Profit, 15 Dec 2026](https://profit.pakistantoday.com.pk/2026/12/15/bank-of-khyber-cyberattack-nccia-arrests-suspect-in-multan-recovers-rs47-million-in-rs320-million-fraud-probe)), using AI tools and more than 6,000 IP addresses ([Times of Islamabad](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/)). Only logs collected in one place show a pattern like that.

## Learn first

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): what Sentinel may do alone, and what needs a person

**Official docs**

- [Wazuh documentation](https://documentation.wazuh.com/current/index.html): the SIEM: agents, findings and rules (version 5 differs from 4.x guides)
- [Suricata documentation](https://docs.suricata.io/en/latest/): network intrusion detection on the HQ router
- [auditd, the Linux audit system](https://man7.org/linux/man-pages/man8/auditd.8.html): process and file events on Linux, read by the Wazuh agent
- [MITRE ATT&CK](https://attack.mitre.org/): the attacker's moves, named the same way everywhere
- [A Tour of Go](https://go.dev/tour/): enough Go to read your bridge: do the Basics section

## Why this step matters

Detection is only as good as what you collect. A deleted log on one server is an attacker covering tracks, and if nobody notices, the next ten steps of defence don't matter. Connecting the lab to Sentinel makes the theme real: the AI defender now reads real alerts from a real (lab) attack surface. And a threat model on paper, before any attack, is how a team decides what to fix first instead of fixing what is loudest.

## What you will learn

- How Wazuh agents, syslog and Suricata feed one SIEM, and how Wazuh 5 differs from older guides
- How the lab bridge sends alerts out and lets only approved actions back in, and why it is written in Go
- How to threat-model with the two chains, attack trees and MITRE ATT&CK
- How to rank risks so the fixes go where they matter

## What you will build

Wazuh agents on every server and desktop, syslog from every router, Suricata's alerts (with Wazuh's Suricata rules turned on), auditd on the servers; the lab bridge connected to Sentinel so lab alerts become Sentinel cases; a rule that fires when a log is deleted; and `threat-model.md` with the two chains, three attack trees, the top ten risks mapped to ATT&CK, and the three you'd fix first.

## Key concepts

- **SOC:** a Security Operations Center: the team that watches a company's systems around the clock and answers attacks. This step starts yours ([the SOC](../docs/the-soc.md))
- **SIEM:** a system that collects logs from everywhere, correlates them and raises alerts
- **Lab bridge:** a small Go program inside the lab that sends alerts out to Sentinel over one signed outbound connection, and runs only approved actions from a short allow-list
- **Kill chain:** the attacker's steps in order: here, Recon, Get in, Stay in, Steal
- **Attack tree:** a goal at the top and every way to reach it below, so defences can be placed on each branch
- **MITRE ATT&CK:** a shared catalogue of attacker techniques, each with an id such as T1110 (brute force)

## Prerequisites

- [Step 13](../step-13-valmora-hq-start-map-harden/README.md) finished and tagged `step-13-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

A scan from Kali becomes a Wazuh finding and then a Sentinel case with a plain-words explanation, within five minutes; deleting a log on a server raises an alert; the bridge accepts no inbound connection; and your threat model names the three risks you would fix first, with reasons Farah could follow.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Wazuh | its API, and its MCP server where you enable one, for Sentinel and for your agent |
| Suricata and Zeek | the `ids` tool group on hq-rtr; Suricata's alerts read through Wazuh |
| The lab bridge | Go you write with your agent's help; your agent builds and tests it in the official `golang` container |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The lab bridge is the lab's only outbound flow: one signed connection, synthetic alerts out, and only allow-listed actions back, each signed, checked and logged.
- Wazuh's generated passwords and the agent enrolment token stay in `lab/secrets/`.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 14 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-14-see-everything-think-like-an-attacker/README.md first. Start step-14-see-everything-think-like-an-attacker/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which three risks do you fix first, and why those?** From your threat model, choose three. The sharp question: which attack on your list would hurt Valmora most and is cheapest for an attacker? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 14 in the Decisions table of step-14-see-everything-think-like-an-attacker/NOTES.md. The question is: Which three risks do you fix first, and why those? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start Wazuh and connect every source.

```text
Start Wazuh and the network sensors with lab/up.sh --soc --with ids. Enrol a Wazuh agent on every server and staff desktop with the enrolment token from lab/secrets/, send every router's syslog to it, turn on auditd on the servers (the Linux audit system, which Wazuh reads), and turn on Wazuh's Suricata rules, which are off by default in Wazuh 5. Show me each source arriving.
```

**4.** Make an attack visible: scan from Kali and follow it.

```text
From Kali only, run a quick nmap scan of the server VLAN. Then show me the Suricata alert, the Wazuh finding and its rule, and the time between the scan and the finding. Wazuh 5 may label this scan wrongly: tell me what label it gives and whether you agree.
```

**5.** Write your own rule for the label Wazuh got wrong.

```text
Write a Wazuh rule that labels the scan as reconnaissance (ATT&CK T1046, Network Service Discovery) instead of the label Wazuh gave it. Test it with a second scan and show me the new finding.
```

**6.** Delete a log, and make sure someone notices.

```text
On the file server, delete yesterday's auth log as an attacker covering tracks would. Show me whether any alert fired. If none did, add a file-integrity rule for the log folder and a rule for log clearing, then repeat and show the alert.
```

**7.** Write the lab bridge in Go. Sentinel is in TypeScript because it runs on Cloudflare; the bridge is in Go because it is installed on the client's own network, where one file with nothing else to install is an advantage ([why](../docs/building-in-go.md#why-the-lab-bridge-is-in-go)). You don't need to know Go already: ask your agent to explain each piece by comparing it with your TypeScript.

```text
Read docs/building-in-go.md first. Write lab/bridge/ in Go, as its own small module, with the standard library where you can: it reads new Wazuh findings, signs the exact bytes it sends with a bridge key from lab/secrets/, and sends them to Sentinel's ingest endpoint over one outbound HTTPS connection. It opens no port and accepts no actions yet. Decode every finding strictly and refuse what doesn't fit, because log text is untrusted. When Sentinel is unreachable, keep a limited number of findings, try again with growing waits, and never send one twice as new. Put signing examples in lab/bridge/testdata/ and test them in both languages, so that Go signs and Sentinel's TypeScript checks the same way. Build it with the official golang image, version pinned, as one static program in a minimal container called valmora-bridge, so that lab/down.sh stops it. Run go vet, the tests with the race detector, and govulncheck. Explain each piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**8.** Connect the lab to Sentinel through the bridge.

```text
Start the bridge and connect it to Sentinel. Then show me a lab scan becoming a Sentinel case with its explanation, and prove that nothing can connect into the bridge.
```

**9.** Model the threats on paper.

```text
Help me start threat-model.md. For Valmora, set out the attacker's chain (Recon, Get in, Stay in, Steal) and the defender's (Prevent, Detect, Respond), then three attack trees: steal money from customer accounts, read customers' data, stop the bank. Map each leaf to an ATT&CK technique id. I'll rank the risks myself; don't rank them for me.
```

**10. Go further (optional, not graded).** Build the bridge again in TypeScript, and compare. The Go bridge is the graded one, and the only one that gets step 31's approved actions.

```text
Read docs/building-in-go.md first and follow its rules. Write tools/bridge-ts/ in TypeScript with the same job as lab/bridge/, checked against the same signing examples. Run it in place of the Go bridge, never beside it. Compare the two: image size, memory, start time, how many packages each depends on, and what each does when Sentinel is unreachable for a minute. This version only sends findings: the approved actions in step 31 go into the Go bridge alone. Then put the Go bridge back, and help me write three lines on which one a client's network team would rather install. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**11. AI versus AI drill.** Sentinel explains a recorded day of the lab's own alerts.

```text
Replay the last day of Valmora's real lab findings through the bridge into Sentinel. For each case, compare Sentinel's explanation with the Wazuh finding and its raw events. Score each right, partly right or wrong, list what Sentinel missed, and record it in NOTES.md.
```

**12. AI-closed check.** Read a page of Wazuh findings with AI closed and say what happened, in order, and which ATT&CK technique each line shows. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**13. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-14-see-everything-think-like-an-attacker. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**14. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-14-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Every source reporting to Wazuh
- The scan followed from Suricata to Sentinel, with times
- Your reconnaissance rule and the log-deletion rule
- `lab/bridge/` in Go, with its test results and the no-inbound proof
- `threat-model.md`
- The drill score

## Testing targets

- A scan becomes a Sentinel case within five minutes.
- Deleting a log raises an alert.
- The bridge's Go tests pass, and Go and TypeScript agree on every signing example.
- Nothing can connect into the bridge; Kali still can't reach the internet.
- The cross-tenant suite still passes.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why does the lab bridge open only an outbound connection?

- A. So nothing on the internet can reach into the lab through it.
- B. Outbound connections are faster.
- C. Cloudflare doesn't accept inbound connections to Workers from home networks.
- D. So alerts arrive in order.

*Choose one.*

**2.** A log file on a server is deleted at 03:00 and nothing alerts. What is missing?

- A. A faster SIEM that stores more events before deleting the oldest
- B. More disk space.
- C. A second firewall.
- D. File-integrity monitoring or a rule for log clearing.

*Choose one.*

**3.** Which ATT&CK technique describes scanning for open services?

- A. T1110, Brute Force
- B. T1566, Phishing
- C. T1046, Network Service Discovery
- D. T1486, Data Encrypted for Impact

*Choose one.*

**4.** Wazuh labels a port scan as exfiltration. What should an analyst do?

- A. Check the raw events, then correct the rule so the label is right.
- B. Trust the label as it is, since the SIEM is the expert on technique mapping.
- C. Delete the finding.
- D. Turn off Suricata.

*Choose one.*

**5.** What does an attack tree help a team decide?

- A. Which attacker to arrest.
- B. Where defences go, so each path to the goal is blocked or watched.
- C. Which server to buy next.
- D. How many analysts to hire.

*Choose one.*

**6.** Why collect router logs as well as server logs?

- A. Routers have more disk space.
- B. Servers can't send logs.
- C. Routers are always attacked first, so their logs hold the earliest clues.
- D. Network devices see traffic and logins that servers never do.

*Choose one.*

**7.** In the defender's chain, what comes after Detect?

- A. Recon
- B. Steal
- C. Prevent
- D. Respond

*Choose one.*

**8.** Sentinel explains an alert and says a host is safe, but the raw events show a new admin account was created. What should the analyst trust?

- A. Sentinel, because it reads everything.
- B. The raw events, and record Sentinel's miss.
- C. Whichever answer came first.
- D. Neither until the vendor confirms.

*Choose one.*

**9.** Why turn on Wazuh's Suricata rules in this step?

- A. They make Wazuh use less memory.
- B. Suricata won't start without them.
- C. Wazuh 5 ships them switched off, so network alerts stay silent.
- D. They replace the need for agents.

*Choose one.*

**10.** Which is the best reason to rank risks before fixing them?

- A. Effort goes where it removes the most harm.
- B. It looks good in the report.
- C. It lets you skip testing the low-risk fixes, which saves time for the big ones.
- D. It makes the SIEM faster.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** An inbound path would be a door into the lab. B is wrong: speed isn't the reason. C is wrong: not the reason. D is wrong: ordering isn't the reason. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Cloudflare Workers](https://developers.cloudflare.com/workers/).

2. **D.** Attackers clear logs to hide; defenders watch for that. A is wrong: speed doesn't help. B is wrong: unrelated. C is wrong: unrelated. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Wazuh documentation](https://documentation.wazuh.com/current/index.html).

3. **C.** Service scanning is discovery. A is wrong: that's guessing passwords. B is wrong: that's lures. D is wrong: that's ransomware. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

4. **A.** Labels are only as good as rules; wrong labels mislead responders. B is wrong: tools are wrong sometimes. C is wrong: that destroys evidence. D is wrong: that removes the source. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Wazuh documentation](https://documentation.wazuh.com/current/index.html).

5. **B.** Each branch is a path; defences go on branches. A is wrong: not its purpose. C is wrong: not its purpose. D is wrong: not its purpose. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MITRE ATT&CK](https://attack.mitre.org/).

6. **D.** Weak logins on network devices are a known door, as the FortiGate case showed. A is wrong: not the reason. B is wrong: they can. C is wrong: not always. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* Read: [AWS Security Blog: AI-augmented threat actor accesses FortiGate devices at scale](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale/).

7. **D.** Prevent, Detect, Respond. A is wrong: that's the attacker's first step. B is wrong: that's the attacker's last step. C is wrong: that comes first. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

8. **B.** AI summaries are checked against evidence; misses are measured. A is wrong: it can be wrong. C is wrong: order isn't a test. D is wrong: the evidence is in front of them. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/).

9. **C.** Found in testing on 20 December 2026. A is wrong: they use a little more. B is wrong: Suricata runs either way. D is wrong: agents are still needed. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Wazuh documentation](https://documentation.wazuh.com/current/index.html).

10. **A.** Ranking turns a long list into a plan. B is wrong: not the reason. C is wrong: testing is still needed. D is wrong: unrelated. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

</details>

## Submission checklist

- [ ] **Collection:** agents, syslog, Suricata and auditd all reporting.
- [ ] **Rules:** your reconnaissance rule and the log-deletion alert.
- [ ] **Sentinel live:** lab alerts become Sentinel cases through the outbound-only Go bridge, and you can explain its code.
- [ ] **Threat model:** two chains, three attack trees, ATT&CK ids, your top three.
- [ ] **Drill:** the recorded day scored.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-14-done` and pushed to your fork.

## References

- [Wazuh documentation](https://documentation.wazuh.com/current/index.html)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [Sentinel's architecture](../docs/sentinel-architecture.md)

---

[← Step 13](../step-13-valmora-hq-start-map-harden/README.md) · [Roadmap](../README.md#roadmap) · [Step 15 →](../step-15-recon-and-vulnerability-management/README.md)
