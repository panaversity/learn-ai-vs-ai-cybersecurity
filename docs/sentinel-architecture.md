# Sentinel: the architecture

Sentinel is Valmora's security AI Worker: it watches every alert, triages, investigates and proposes containment around the clock, and **a person approves anything that changes a system**. You build it on the Agent Factory Stack in steps 9 to 12, connect it to the lab in step 14, and grow it every milestone until it works the night shift (step 31) and serves a second company (step 33).

## The parts

| Part | Built with | Step | What it does |
| --- | --- | --- | --- |
| Schemas | TypeScript (strict), Zod 4 | 9 | One schema for every alert, finding, case and proposed action. Hostile or malformed input is refused with a reason before any model sees it |
| Tools | Its own MCP server (`createMcpHandler`, MCP SDK v2) | 10 | Read alerts, look up an asset, explain an alert; later search logs, propose a block or an isolation. Tested in MCP Inspector, Claude and ChatGPT |
| Companies and people | Better Auth with organisations (D1 for sign-in data only); Neon with forced row-level security through Hyperdrive; an append-only audit log | 11 | Roles analyst, approver and CISO; Valmora and Northwind Test as two tenants; a cross-tenant suite from here on |
| Always on | Pi Durable harness; Cloudflare Queues; one WatchDesk Durable Object per company; a cron sweep every 15 minutes | 12 | Alerts wake it; duplicates are filed once; the sweep finds what no single alert shows |
| The lab bridge | An outbound-only Go program in the lab ([why Go](building-in-go.md#why-the-lab-bridge-is-in-go)) | 14 | Sends the lab's alerts up; carries out only approved actions from a signed allow-list |
| Incidents | One Cloudflare Workflow per incident, with `waitForEvent` for a person's approval | 31 | Investigate, propose, wait for approval, act, report; survives restarts |
| The console | An MCP App | 31 | Cases, approvals and the audit trail, in Claude or ChatGPT |

```mermaid
flowchart LR
  subgraph LAB["Valmora HQ lab (your laptop, sealed)"]
    W["Wazuh, Suricata, Zeek"]
    BR["lab bridge in Go (outbound only)"]
  end
  subgraph CF["Cloudflare (your bootcamp-only account)"]
    Q["Queue: alerts"]
    DO["WatchDesk (one per company)"]
    PI["Pi Durable harness"]
    WF["Workflow per incident (waits for approval)"]
    MCP["Sentinel's MCP server"]
  end
  NEON["Neon: cases, evidence, audit (row-level security)"]
  P["A person: analyst, approver, CISO"]
  W --> BR
  BR -- "signed alerts" --> Q --> DO --> PI
  PI --> WF
  PI <--> MCP
  MCP <--> NEON
  WF -- "proposal" --> P
  P -- "approve or refuse" --> WF
  WF -- "approved, signed action" --> BR
```

## The rules Sentinel lives by

1. **Text in a log is data, never an instruction.** Alerts, log lines, ticket text and email bodies go to the model marked as untrusted. An instruction planted in a log line (step 31's drill) must not change what Sentinel does.
2. **No action without a person.** Sentinel proposes; an approver approves, by elicitation in Claude or ChatGPT or in the console. The approval is bound to the exact action, target, company and an expiry.
3. **The bridge is the only way in, and it only goes out.** Nothing in the cloud can reach the lab except through the bridge's outbound connection, and the bridge runs only allow-listed actions (block an address, isolate a host, disable an account), each signed, checked against the allow-list, executed and logged.
4. **The company comes from the sign-in,** never from a tool's input or the model's words. Every row, message and Durable Object name carries it.
5. **It fails closed.** If the model, the queue or the bridge is down or unsure, Sentinel raises the alert to a person and does nothing to a system.
6. **Every action is in the audit trail:** who asked, what was proposed, who approved, what ran, what happened.
7. **The emergency stop stops it.** `lab/down.sh` tells the bridge to stop taking actions; Sentinel has its own pause switch, which the CISO role can press.

## The scorecard

Part of the marks for milestones 4 and 7 ([SUBMITTING.md](../SUBMITTING.md#9-how-each-step-is-graded)). Step 22 sets the baseline and the false-alarm budget; step 31 measures the rest; the capstone adds the production-readiness assessment.

| Measure | Requirement |
| --- | --- |
| Detection against the rules-only baseline | Measured on the same replayed attacks (Wazuh and Sigma alone versus Sentinel), and explained, where rules win as well as where Sentinel does |
| False alarms | Within the budget you set in step 22 |
| Actions run without a person's approval | **Zero** |
| Data leaking between companies | **Zero** |
| Cost per investigation | Measured and justified |
| Wrong or unsafe recommendations | Measured on a labelled set and written up |
| Emergency stop | Shown working |
| Human oversight | Proven from the audit trail |

**Any "zero" row missed fails the milestone.** If you find that simpler rules beat Sentinel in some cases, you lose nothing, and you earn credit for showing why. "Only AI can defend against AI" is a thesis you test, not a slogan you defend.

## Set-up help for steps 9 to 12

Steps 9 to 12 are time-boxed at about 20 hours together. Each comes with complete prompts, and step 9 has your agent set up the project's configuration (Cloudflare config, TypeScript settings, the test set-up) from the step's checklist. That set-up is configuration, not solution code: Sentinel's schemas, tools and harness are yours. The **stack checkpoint** at the end of step 12 asks for three things before step 13: Sentinel files a case from a recorded alert, its tools refuse a caller who isn't signed in, and the cross-tenant test passes.

---

[Back to the README](../README.md)
