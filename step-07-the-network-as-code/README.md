# Step 07: AI and the Network as Code

You stop changing the network by hand. Every configuration now lives in Git, is generated from NetBox through its API, is checked before it is applied, and rolls back if it fails. Your agent reads the network through the NetBox MCP server and proposes each change as a pull request in your fork, and a check proves the change before you approve it. This is how AI and network operations meet: AI proposes, checks prove, a person decides.

> 🏦 **Valmora's ask:** Farah's team made 300 changes last year by hand and can't say who made half of them. She wants every change written down, checked by a machine, approved by a person and reversible in one step.

> 🎓 **In a class?** This step is part of **class 8 of 26** at the beginner pace, or **class 4 of 15** (with step 06) at the faster pace. Open the [class 4 workspace](../docs/classes/class-04.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 5 (AI, and network operations and management); SecAI+ 3 (AI-assisted security), SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

- [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/): how to trust code and configs you didn't write: review, tests and checks
- [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/): what an MCP server is, from NetBox's to the ones you will build

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 5: AI, and network operations and management
- [NetBox documentation](https://netboxlabs.com/docs/netbox/): the source of truth and its API
- [NetBox MCP server](https://github.com/netboxlabs/netbox-mcp-server): NetBox's MCP server, which your agent uses to read the network
- [Batfish documentation](https://batfish.readthedocs.io/en/latest/): checks a configuration change before it touches the network

## Why this step matters

An AI that can change a network can break it faster than any person. The answer isn't to keep AI away; it is to put it behind the same discipline good network teams already use: a source of truth, changes as code, an automatic check and a human approval. Batfish is the check: it answers questions like "can a guest still reach the ATM controller after this change?" before anything is applied. This step is CCNA's domain 5, and it is also the pattern Sentinel follows later.

## What you will learn

- How a source of truth, configs as code and a pre-change check fit together
- How REST APIs, JSON and an MCP server let tools and AI read the network
- How to prove a change safe before applying it, and roll it back after
- Where AI helps in network operations, and why a person still approves

## What you will build

A `network/` folder that generates each router's configuration from NetBox with a TypeScript script, a Batfish check that answers your zone and reachability questions for every proposed change, an apply script that rolls back on a failed health check, and the NetBox MCP server connected so your agent can read the network. One real change (adding branch 4) goes through the whole path as a pull request in your fork.

## Key concepts

- **Source of truth:** NetBox: the record every configuration is generated from
- **Configuration as code:** configurations generated from data and kept in Git, so every change has a diff, an author and a history
- **Pre-change verification:** a model of the network (Batfish) answers reachability questions about a change before it is applied
- **Controller-based networking:** a central controller pushes policy to devices through APIs; the control plane is separated from the data plane
- **Intent:** what the network should do ("guests never reach ATMs"), written so a machine can check it

## Prerequisites

- [Step 06](../step-06-network-services-and-security/README.md) finished and tagged `step-06-done`.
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

Adding branch 4 is a pull request in your fork: data in NetBox, generated configs, a Batfish report showing every zone rule still holds, your approval, an apply that checks health and would roll back. A change that breaks a zone rule is caught by the check, not by a user.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| NetBox | REST API from your TypeScript scripts, and its MCP server for your agent to read |
| Batfish | the lab's ready-made `lab/tools/batfish/ask.sh`, called from your TypeScript checks, on the IOS form of each config |
| Git and GitHub Desktop | you commit and open the pull request in your own fork |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Every network change from now on goes through `network/` and its check; a hand change to a router is treated as a fault.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 07 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-07-the-network-as-code/README.md first. Start step-07-the-network-as-code/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which questions must the check answer before any change is applied?** Write your network's intents as yes-or-no questions ("Can a guest reach 10.x.x.x on any port?"). Decide which ones block a change outright and which only warn. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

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

### Evidence to commit

- `network/` with the generator, checks and apply script
- The branch-4 pull request in your fork, with its Batfish report
- The read-only NetBox server's settings, with no token in them: `.mcp.json` (Claude Code) or `evidence/netbox-mcp.json` (OpenCode)
- The rollback output

## Testing targets

- The generator's output matches the working configs.
- Every intent check passes on the current network, and the guest-printing change fails.
- A broken change rolls back automatically.

## Practice questions

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The agent proposes a firewall change that looks right. What should happen before it is applied?

- A. The agent applies it and watches for complaints.
- B. A second AI agent reviews and agrees with it, and then it is applied automatically.
- C. It is applied at night when traffic is low.
- D. An automatic check proves the network's intents still hold, then a person approves.

*Choose one.*

**2.** What makes NetBox a source of truth rather than just documentation?

- A. It is stored in the cloud, so engineers can reach it from anywhere.
- B. It draws network diagrams.
- C. Only senior engineers can edit it.
- D. Configurations are generated from it, so the network follows the record.

*Choose one.*

**3.** In controller-based networking, what is separated from the devices?

- A. The control plane, which decides where traffic goes.
- B. The data plane, which forwards packets at line rate.
- C. The power supply, for redundancy.
- D. The management VLAN, for security.

*Choose one.*

**4.** Which data format do most network REST APIs return?

- A. JSON
- B. CSV
- C. PDF
- D. YAML only

*Choose one.*

**5.** Batfish reports that after a change a guest host can reach the ATM controller. What is the right next step?

- A. Apply it and add a monitoring alert.
- B. Ask the agent whether the report is a false alarm and apply it if so.
- C. Reject the change and fix the line that opened the path.
- D. Apply it but only on one branch first.

*Choose one.*

**6.** Why does `network/apply.ts` check OSPF neighbours and a ping after each router?

- A. So it can roll back as soon as a change breaks something.
- B. So it can measure the change's speed.
- C. So Batfish can learn from the result and improve its model.
- D. So the routers save their configuration.

*Choose one.*

**7.** What does an MCP server give the agent that a long prompt with pasted data doesn't?

- A. Permission to change any device.
- B. Live, structured tools it can call, with described inputs.
- C. A copy of the whole network in its memory, kept in sync.
- D. A guarantee that its answers are correct.

*Choose one.*

**8.** Which statement about AI in network operations is closest to this step's approach?

- A. AI should never touch configurations.
- B. AI should apply changes because it is faster than people.
- C. AI drafts and diagnoses; checks and a person decide.
- D. AI should replace the change process.

*Choose one.*

**9.** Every config change is a commit in Git. What does that give an auditor?

- A. Proof the change was correct.
- B. Who changed what, when, and why, with the exact diff.
- C. Encryption of the configs at rest, with keys per device.
- D. Automatic rollback without a script.

*Choose one.*

**10.** Which phrase best describes intent-based networking?

- A. Typing each command on each device according to what you intend.
- B. Stating what the network must do, and letting checks and tools make the devices match.
- C. Letting users choose their own VLANs.
- D. Using AI to guess what users want.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** AI proposes, a check proves, a person decides. A is wrong: users shouldn't be the test. B is wrong: agreement isn't proof. C is wrong: timing reduces impact; it doesn't check correctness. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/).

2. **D.** If configs come from the data, the data can't drift from reality without a diff. A is wrong: location doesn't make it the truth. B is wrong: diagrams are a by-product. C is wrong: permissions don't make data authoritative. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [NetBox documentation](https://netboxlabs.com/docs/netbox/).

3. **A.** A controller makes decisions centrally; devices keep forwarding. B is wrong: devices still forward. C is wrong: not a networking plane. D is wrong: VLANs aren't planes. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

4. **A.** REST APIs mostly exchange JSON objects. B is wrong: rarely used for APIs. C is wrong: not a data format for APIs. D is wrong: YAML is used for config files more than API responses. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [NetBox documentation](https://netboxlabs.com/docs/netbox/).

5. **C.** A failed intent blocks the change. A is wrong: alerting after the fact accepts the hole. B is wrong: a model's opinion doesn't overrule a check. D is wrong: a hole in one branch is still a hole. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Batfish documentation](https://batfish.readthedocs.io/en/latest/).

6. **A.** Health checks after each step limit how far a bad change spreads. B is wrong: speed isn't the point. C is wrong: Batfish works on configs, not live results. D is wrong: saving is separate. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Batfish documentation](https://batfish.readthedocs.io/en/latest/).

7. **B.** MCP exposes tools; the read-only token limits what they can do. A is wrong: access is whatever the token allows; here, read-only. C is wrong: it queries on demand. D is wrong: no tool guarantees correctness. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/).

8. **C.** The discipline is the same as for people, with a machine check in front. A is wrong: that wastes AI's speed at drafting and diagnosing. B is wrong: speed without checks is how outages spread. D is wrong: the process is what makes AI safe. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/).

9. **B.** History and diffs answer the audit question; tests answer correctness. A is wrong: history isn't proof of correctness. C is wrong: Git doesn't encrypt. D is wrong: rollback still needs a process. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/).

10. **B.** Intent is the goal written so a machine can check and enforce it. A is wrong: that is manual configuration. C is wrong: that isn't what intent means. D is wrong: intent is written by the owner, not guessed. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* Read: [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

</details>

## Submission checklist

- [ ] **Source of truth:** configs generated from NetBox.
- [ ] **Intents:** your design-call questions as Batfish checks.
- [ ] **MCP:** your agent answered from NetBox's MCP server, tools named.
- [ ] **Branch 4:** added through a pull request in your fork with its check report.
- [ ] **Rollback:** a broken change rolled back.
- [ ] **AI-closed:** the Batfish report read and explained.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-07-done` and pushed to your fork.

## References

- [NetBox MCP server](https://github.com/netboxlabs/netbox-mcp-server)
- [Batfish documentation](https://batfish.readthedocs.io/en/latest/)

---

[← Step 06](../step-06-network-services-and-security/README.md) · [Roadmap](../README.md#roadmap) · [Step 08 →](../step-08-troubleshoot-the-whole-network/README.md)
