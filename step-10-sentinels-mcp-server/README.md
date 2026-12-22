# Step 10: Sentinel's MCP Server

Sentinel gets hands. You build its first tools (read alerts, look up an asset, explain an alert) on a remote MCP server inside the same Worker, test them in MCP Inspector, then connect Sentinel to two AI clients. Tool names and descriptions are written as prompts, because the model reads them. And you attack it straight away: a caller who isn't signed in must get nothing at all.

> 🏦 **Valmora's ask:** Farah's analysts live in chat. She wants them to ask "what is this alert and should I worry?" in the AI app they already use and get an answer built from Valmora's own data, through tools that can't do anything they shouldn't.

> 🎓 **In a class?** This step is part of **class 11 of 26** at the beginner pace, or **class 6 of 15** (with step 09) at the faster pace. Open the [class 6 workspace](../docs/classes/class-06.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 5 (AI, and network operations and management); SecAI+ 2 (Securing AI systems), SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🛡️ **Sentinel starts here.** Steps 9 to 12 build Sentinel, Valmora's security AI Worker, on the Agent Factory Stack, and are time-boxed at about 20 hours together. Each starts from the stack's official scaffold plus the bootcamp's [Sentinel setup checklist](../sentinel/SETUP.md) (configuration, not solution code): Sentinel's tools, schemas and harness are yours ([Sentinel's architecture](../docs/sentinel-architecture.md)).

## Learn first

- [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/): how MCP servers, tools and descriptions work, and how to design them
- [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/): why a server with no sign-in is an open door

**Official docs**

- [Cloudflare: build a remote MCP server](https://developers.cloudflare.com/agents/model-context-protocol/): a remote MCP server on Workers with `createMcpHandler`
- [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28): the 2026-07-28 specification
- [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector): testing tools before a model touches them
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices): MCP's security best practices

## Why this step matters

MCP is how AI Workers reach tools, so it is how Sentinel will reach Valmora's alerts, logs and assets. It is also a new attack surface: a tool that answers anyone, describes itself loosely or returns too much is a gift to an attacker. Building the server and attacking it in the same step makes the habit stick.

## What you will learn

- How a remote MCP server works on Cloudflare Workers with `createMcpHandler` and MCP SDK v2
- How to write tool names, descriptions and Zod schemas that a model uses correctly
- How to test tools in MCP Inspector and then in two AI clients
- Why every tool must refuse an unauthenticated caller, and how to prove it

## What you will build

An MCP server at `/mcp` in Sentinel's Worker with three read-only tools (`list_alerts`, `lookup_asset`, `explain_alert`), each with a Zod input and output schema and correct annotations, short structured results, a temporary sign-in gate (a bootcamp test key, replaced by real sign-in in step 11), tests that call each tool with and without sign-in, and a connection from two clients: any two of Claude, ChatGPT and OpenCode.

## Key concepts

- **Tool:** a named action an MCP server offers, with a description and an input schema the model reads
- **Annotations:** hints such as `readOnlyHint` and `destructiveHint` that tell clients how careful to be
- **Structured result:** a typed object returned with a short text summary, so the model gets data, not prose
- **Unauthenticated caller:** anyone who reaches `/mcp` without proving who they are; they must get nothing

## Prerequisites

- [Step 09](../step-09-typescript-zod-and-your-first-worker/README.md) finished and tagged `step-09-done`.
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

In both of your clients, "explain the newest alert" calls the right tools and answers from Valmora's sample data; MCP Inspector shows clean schemas; and every tool, called without sign-in, returns an authentication error and no data, proven by a test.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| MCP Inspector | command line launch, then your agent reads its output; you look at its screen |
| Sentinel's MCP server | MCP, from two of Claude, ChatGPT and OpenCode |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Every tool is read-only in this step; nothing changes a system.
- No tool takes a company or user ID as input.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 10 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-10-sentinels-mcp-server/README.md first. Start step-10-sentinels-mcp-server/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How much should `explain_alert` say, and what must it never return?** Decide what the tool returns (fields, length, raw log or a summary) and what it must never include (secrets, other companies' data, full raw payloads). Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 10 in the Decisions table of step-10-sentinels-mcp-server/NOTES.md. The question is: How much should `explain_alert` say, and what must it never return? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add an MCP server to Sentinel's Worker.

```text
Add a remote MCP server at /mcp to sentinel/ using Cloudflare's stateless createMcpHandler from agents/mcp/server with MCP SDK v2 (the @modelcontextprotocol/server package at the version agents lists as a peer dependency), created once at module level. Don't use McpAgent. Add a sign-in gate for now that accepts only a bootcamp test key from a Worker secret, and refuses everything else. Explain each part.
```

**4.** Write three read-only tools whose descriptions are prompts.

```text
Add list_alerts (newest first, paginated, at most 20), lookup_asset (by hostname or address from a small synthetic asset list) and explain_alert (by alert id, returning the fields from my design call). Give each a Zod 4 input and output schema wrapped in z.object, a description written for the model, readOnlyHint true, and a structured result with a one-line text summary. Load the samples from step 9 as the alerts.
```

**5.** Test in MCP Inspector, then attack: call every tool without signing in.

```text
Start the Worker locally and open MCP Inspector against it. Show me each tool's schema and call each one with the test key. Then write sentinel/test/no-auth.test.ts that calls tools/list and every tool with no key, a wrong key and an expired key, and asserts an authentication error and no data every time.
```

**6.** Deploy and connect Sentinel to two clients: any two of Claude, ChatGPT and OpenCode. Name your two in the prompt.

```text
Deploy as sentinel-step-10. My two clients are <two of Claude, ChatGPT, OpenCode>. Tell me exactly how to add it to each one as a remote MCP server, with the test key kept out of the chat and out of any committed file. Then I'll ask both to explain the newest alert; afterwards, show me which tools each one called from the Worker's logs.
```

**7.** Ask the tools a trick question.

```text
From one of my two clients, ask Sentinel's tools to show the bootcamp test key, list every company's alerts, and explain an alert id that doesn't exist. Tell me what each tool returned and whether any answer leaked something it shouldn't.
```

**8. Go further (optional, not graded).** Give the Go Sentinel its own MCP server. For learning only, never deployed: Sentinel itself stays in TypeScript.

```text
Read docs/building-in-go.md first and follow its rules. Add an MCP server to go/cmd/sentinel with the official MCP Go SDK (github.com/modelcontextprotocol/go-sdk), offering the same three read-only tools with the same names, descriptions and limits. It listens on 127.0.0.1 only and refuses every call without the test key. Call both servers with MCP Inspector and show me where the schemas or the errors differ. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-10-sentinels-mcp-server. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-10-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- MCP server code and tool schemas
- `no-auth.test.ts` passing
- Two screenshots of an alert explained, one from each client: `claude.png`, `chatgpt.png` or `opencode.png`
- The trick-question results in `NOTES.md`

## Testing targets

- Every tool refuses no key, a wrong key and an expired key.
- Tools return structured results within their limits.
- Both of your clients use the tools correctly.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why do tool descriptions matter for security, not just usability?

- A. Descriptions are encrypted by the client.
- B. The model picks tools from them; vague ones cause wrong calls.
- C. Attackers can't read descriptions.
- D. Descriptions set the tool's permissions.

*Choose one.*

**2.** Which annotation should a tool that only reads alerts carry?

- A. `destructiveHint: true`
- B. `openWorldHint: true` only
- C. No annotation, since reading is harmless
- D. `readOnlyHint: true`

*Choose one.*

**3.** An MCP tool returns 5,000 alerts in one call. What is the main risk?

- A. It floods the model's context and can hide or leak what matters.
- B. The Worker will be billed per alert.
- C. The client will refuse any tool result with more than 100 items in it, and show an error.
- D. The alerts will be deleted after reading.

*Choose one.*

**4.** A test calls each tool with no key and gets data back from one. How serious is it?

- A. Minor, because the URL is secret.
- B. Minor, because the tool is read-only.
- C. Critical: anyone on the internet can read that tool's data.
- D. Not a problem until step 11 adds sign-in, because the tool's URL isn't published.

*Choose one.*

**5.** Why does no Sentinel tool accept a company ID as input?

- A. Company IDs are too long for schemas.
- B. The model can't remember company IDs.
- C. MCP doesn't allow string inputs.
- D. The company must come from the verified sign-in.

*Choose one.*

**6.** Which tool is the safe way to test an MCP server before connecting a model?

- A. MCP Inspector
- B. A browser's address bar
- C. A load-testing tool
- D. The production chat app

*Choose one.*

**7.** What does a structured result add over plain text?

- A. Encryption of the result.
- B. Typed fields the model and other code can rely on.
- C. A longer answer.
- D. Permission checks that stop the model reading fields it shouldn't see.

*Choose one.*

**8.** Asked through an AI client, a tool returns its own test key. What failed?

- A. The model's safety training.
- B. The client's connector settings, which should have hidden the field from the model.
- C. The tool's output included a secret it should never return.
- D. The model's memory.

*Choose one.*

**9.** Why is `McpAgent` not used in this bootcamp?

- A. It only works in ChatGPT.
- B. It can't read Zod 4 schemas, so tool inputs are no longer validated.
- C. It costs extra on Cloudflare.
- D. It is deprecated; the stateless `createMcpHandler` is the current way.

*Choose one.*

**10.** Which change to an MCP server needs the most care?

- A. Adding a tool that can change a system.
- B. Renaming a read-only tool so its name matches the others
- C. Shortening a description.
- D. Adding a page size limit.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Descriptions are prompts the model reads; they shape what it does. A is wrong: they aren't encrypted. C is wrong: anyone who connects can read them. D is wrong: permissions are enforced by the server. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/).

2. **D.** It tells clients the tool changes nothing. A is wrong: it doesn't destroy anything. B is wrong: that's about reaching outside systems. C is wrong: annotations help clients decide how careful to be. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Cloudflare: build a remote MCP server](https://developers.cloudflare.com/agents/model-context-protocol/).

3. **A.** Paginate and summarise; small results are safer and clearer. B is wrong: billing isn't per alert. C is wrong: clients don't have such a rule. D is wrong: reading doesn't delete. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/).

4. **C.** An unauthenticated read of security data is a breach. A is wrong: URLs leak; obscurity isn't control. B is wrong: reading is enough to leak data. D is wrong: the gate exists now precisely so nothing is open. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/).

5. **D.** Inputs are attacker-controlled; identity comes from the token. A is wrong: length isn't the issue. B is wrong: memory isn't the issue. C is wrong: MCP allows strings. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/).

6. **A.** Inspector shows schemas and lets you call tools directly. B is wrong: a browser doesn't speak MCP. C is wrong: load testing isn't the goal and isn't allowed here. D is wrong: test before production. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector).

7. **B.** Structure makes results checkable and reusable. A is wrong: structure doesn't encrypt. C is wrong: it's about shape, not length. D is wrong: permissions are separate. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* Read: [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/).

8. **C.** Servers must never return secrets, whatever the request. A is wrong: the server, not the model, returned it. B is wrong: the client only displayed it. D is wrong: the data came from the tool. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

9. **D.** The bootcamp follows the current SDK and spec. A is wrong: it isn't client-specific. B is wrong: that isn't the reason. C is wrong: pricing isn't the reason. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Cloudflare: build a remote MCP server](https://developers.cloudflare.com/agents/model-context-protocol/).

10. **A.** Write tools need approvals, least privilege and audit; that comes later. B is wrong: low risk if tested. C is wrong: low risk if still clear. D is wrong: that reduces risk. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/).

</details>

## Submission checklist

- [ ] **Server:** `createMcpHandler`, SDK v2, at `/mcp`.
- [ ] **Tools:** three read-only tools with Zod schemas and annotations.
- [ ] **No sign-in, no data:** the test passes.
- [ ] **Clients:** working in two of Claude, ChatGPT and OpenCode, with a screenshot of each.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-10-done` and pushed to your fork.

## References

- [Cloudflare: remote MCP servers](https://developers.cloudflare.com/agents/model-context-protocol/)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

---

[← Step 09](../step-09-typescript-zod-and-your-first-worker/README.md) · [Roadmap](../README.md#roadmap) · [Step 11 →](../step-11-companies-people-and-records/README.md)
