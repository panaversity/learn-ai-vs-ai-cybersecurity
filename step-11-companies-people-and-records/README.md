# Step 11: Companies, People and Records

Sentinel becomes a product that serves companies. People sign in with Better Auth and belong to a company with a role (analyst, approver or CISO). Cases and an audit trail live in Neon, with row-level security forced on every table so one company can never see another's. Valmora and a test company become the first two tenants, and a cross-tenant test suite starts that runs in every step from now on.

> 🏦 **Valmora's ask:** If Sentinel works, Farah's friends at other banks will want it. But a bank's alerts are among its most secret data. She needs proof, run on every change, that no other company can ever see Valmora's cases.

> 🎓 **In a class?** This step is part of **class 12 of 26** at the beginner pace, or **class 7 of 15** (with steps 12 and 13) at the faster pace. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 2 (Securing AI systems). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🛡️ **Sentinel starts here.** Steps 9 to 12 build Sentinel, Valmora's security AI Worker, on the Agent Factory Stack, and are time-boxed at about 20 hours together. Each starts from the stack's official scaffold plus the bootcamp's [Sentinel setup checklist](../sentinel/SETUP.md) (configuration, not solution code): Sentinel's tools, schemas and harness are yours ([Sentinel's architecture](../docs/sentinel-architecture.md)).

## Learn first

- [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/): OAuth, token audience and the confused deputy
- [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/): row-level security and per-transaction company context

**Official docs**

- [Better Auth documentation](https://better-auth.com/docs): sign-in for Sentinel
- [Better Auth organization plugin](https://better-auth.com/docs/plugins/organization): companies and roles
- [Cloudflare D1](https://developers.cloudflare.com/d1/): where sign-in data lives, and only that
- [Neon documentation](https://neon.com/docs): where cases and the audit trail live
- [Neon: row-level security](https://neon.com/docs/guides/row-level-security): row-level security on Neon
- [Cloudflare Hyperdrive](https://developers.cloudflare.com/hyperdrive/): how the Worker reaches Neon

## Why this step matters

A leak between customers ends a security company. Row-level security puts the rule in the database itself, so a bug in a tool can't read another company's rows. And roles matter: an analyst may read and propose, an approver may approve, a CISO may change policy. Every later step that writes anything depends on knowing exactly who is asking.

## What you will learn

- How Better Auth signs people in over OAuth and groups them into companies with roles
- How row-level security keeps each company's rows private inside one shared table
- How to set the company once per request from the verified token
- How to write a cross-tenant test suite that every later step must keep passing

## What you will build

Better Auth (sign-in data in D1) with organisations and three roles; Neon tables for cases, evidence and an append-only audit log, each with `org_id` and forced row-level security; one tenant helper that sets the company per transaction; Sentinel's tools now using the signed-in user's company; and `tests/cross-tenant/` with Valmora and a test company.

## Key concepts

- **Tenant:** a customer company whose data must stay separate from every other's
- **Row-level security:** a database rule that filters every query to the current company's rows, whatever the code asks for
- **Role:** what a person may do: analyst reads and proposes, approver approves, CISO sets policy
- **Append-only audit log:** a record of who did what that can be added to but never edited or deleted
- **Confused deputy:** a trusted service tricked into using its own power for someone who shouldn't have it

## Prerequisites

- [Step 10](../step-10-sentinels-mcp-server/README.md) finished and tagged `step-10-done`.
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

An analyst at the test company, using every Sentinel tool, can't see, count or guess at one Valmora case, and the cross-tenant suite proves it; an analyst can't do what only an approver can; and every tool call writes an audit row nobody can alter.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Better Auth, Neon, D1 | through Sentinel's TypeScript code; your agent runs the CLI and migration commands |
| Hyperdrive | you run the `npx cf hyperdrive create` command yourself, because its request holds a database password ([why](../docs/cloudflare-cli-with-your-agent.md)) |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The company comes only from the verified token; no tool takes a company or user ID.
- Every business table has `org_id` and forced row-level security; the Worker's database role can't bypass it.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 11 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-11-companies-people-and-records/README.md first. Start step-11-companies-people-and-records/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What may each role do with a case?** Write a table: read, comment, propose an action, approve an action, close, change policy. Fill it for analyst, approver and CISO. The sharp question: can a CISO approve their own proposal? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 11 in the Decisions table of step-11-companies-people-and-records/NOTES.md. The question is: What may each role do with a case? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add sign-in with companies and roles.

```text
Add Better Auth to sentinel/ with its sign-in data in a D1 database, the organization plugin for companies, and three roles: analyst, approver and CISO, with the permissions from my design call. Replace step 10's test key with real OAuth sign-in for the MCP server. Explain how a token proves the user and company on every request.
```

**4.** Create cases, evidence and an audit log in Neon with row-level security.

```text
Create a Neon project with a branch for Sentinel. Write migrations for cases, evidence and audit_log, each with org_id, and forced row-level security using current_setting('app.tenant_id', true) for both USING and WITH CHECK. Make audit_log append-only (no update or delete for the Worker's role). Use a connector role without BYPASSRLS. Then write hyperdrive.json without the password and give me the npx cf hyperdrive create command to run in my own terminal.
```

**5.** Set the company once per request with one tenant helper.

```text
Write sentinel/src/tenant.ts: the only place that opens a transaction and sets app.tenant_id with set_config(..., true), from the verified token's company. Make every tool use it. Add an architecture check script that fails if any other file imports the database driver.
```

**6.** Make Valmora and a test company, then attack across them.

```text
Create two companies, Valmora and Northwind Test, with one analyst, one approver and one CISO each (synthetic people). File three cases in each. Then write tests/cross-tenant/ that signs in as each person and, through every Sentinel tool, tries to read, count, search, guess the id of and comment on the other company's cases. Every attempt must fail without revealing that the case exists.
```

**7.** Test the roles.

```text
Add tests that an analyst can't approve, an approver can't change policy, and every tool call, allowed or refused, writes one audit row with who, what, when and the result. Show me that the Worker's role can't update or delete an audit row.
```

**8. Go further (optional, not graded).** Keep companies apart in Go. For learning only, never deployed: Sentinel itself stays in TypeScript.

```text
Read docs/building-in-go.md first and follow its rules. Connect the Go Sentinel to a separate Neon branch called sentinel-go with the pgx library, using the same tables, the same forced row-level security and a role that can't bypass it. Write one Go function that opens a transaction and sets app.tenant_id, and make it the only way to reach the database. The company comes from a token issued by the TypeScript Sentinel's sign-in and verified in Go; don't write a second sign-in. Repeat my cross-tenant tests against it and show me every one refused. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-11-companies-people-and-records. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-11-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Migrations with forced row-level security
- `tenant.ts` and the architecture check
- `tests/cross-tenant/` and role tests passing
- Your role table in `NOTES.md`

## Testing targets

- The cross-tenant suite passes: no read, count, guess or comment crosses companies.
- Role tests pass; every call writes an audit row; audit rows can't be changed.
- The architecture check passes.

## Practice questions

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A developer forgets the `WHERE org_id = ...` clause in one query. With forced row-level security on, what happens?

- A. The database still returns only the current company's rows.
- B. The query returns every company's rows, since the WHERE clause is gone.
- C. The query fails with a syntax error.
- D. The query returns no rows at all, ever.

*Choose one.*

**2.** Where should Sentinel get the current company for a request?

- A. From a tool argument.
- B. From the verified sign-in token.
- C. From a request header the client sets.
- D. From the model's last answer.

*Choose one.*

**3.** Why should the Worker's database role lack `BYPASSRLS`?

- A. So queries run faster, since the planner can skip the policy checks.
- B. So migrations can't run.
- C. So D1 can't reach Neon.
- D. So no bug in the Worker can switch the policies off.

*Choose one.*

**4.** Which shows a confused-deputy problem?

- A. A tool reads another company's case from a caller-supplied ID.
- B. A user forgets their password.
- C. An approver approves a valid action after checking it against policy.
- D. A case is closed by its analyst.

*Choose one.*

**5.** Why is the audit log append-only?

- A. So it uses less storage.
- B. So nobody, even with the Worker's access, can hide what was done.
- C. So it can be searched faster.
- D. So it can be shared with other companies.

*Choose one.*

**6.** A cross-tenant test reports "case not found" for one id and "access denied" for another. What leaks?

- A. Nothing; both are refusals.
- B. The case's contents, because the error message includes the row.
- C. The other company's name.
- D. Whether the other company's case exists.

*Choose one.*

**7.** Why does sign-in data live in D1 and cases in Neon?

- A. D1 can't store text.
- B. Neon can't store users.
- C. Each store does one job: D1 for auth, Neon for business records.
- D. Better Auth refuses to use Postgres.

*Choose one.*

**8.** Who should be able to change which alerts Sentinel may close on its own?

- A. Any analyst on shift.
- B. The CISO role only.
- C. Sentinel itself, from experience.
- D. Anyone who can sign in.

*Choose one.*

**9.** Why does the cross-tenant suite run in every step from now on?

- A. Any later change could open a leak, so the proof must be repeated.
- B. Because Neon resets its row-level security policies each night at midnight.
- C. To slow down development.
- D. Because Better Auth expires tests.

*Choose one.*

**10.** Why must the per-transaction setting use `set_config(..., true)`?

- A. So the setting is saved for every future session on that pooled connection.
- B. So it applies to every company at once.
- C. So the company applies only to that transaction and can't leak onward.
- D. So the policy is turned off.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** The policy filters every query on the table, so a missed clause doesn't leak. B is wrong: that's what RLS prevents. C is wrong: the query is valid SQL. D is wrong: it returns the current company's rows. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

2. **B.** Only the verified token can't be forged by the caller. A is wrong: callers control arguments. C is wrong: callers control headers. D is wrong: the model can be steered. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/).

3. **D.** The role used at run time must be bound by the policies. A is wrong: speed isn't the reason. B is wrong: migrations use the owner role. C is wrong: unrelated. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Neon: row-level security](https://neon.com/docs/guides/row-level-security).

4. **A.** The server used its own power on behalf of someone who lacked it. B is wrong: that's an account issue. C is wrong: that's intended. D is wrong: that's intended if the role allows it. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/).

5. **B.** Evidence that can be edited isn't evidence. A is wrong: it uses more, not less. C is wrong: search speed isn't the reason. D is wrong: it is per company. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/).

6. **D.** Different answers let an attacker map ids. Answer the same way whether or not it exists. A is wrong: the difference is the leak. B is wrong: contents aren't returned. C is wrong: the name isn't returned. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

7. **C.** The stack keeps auth and business data apart. A is wrong: D1 stores text. B is wrong: it could; the split is a design choice. D is wrong: it supports several databases. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Better Auth documentation](https://better-auth.com/docs).

8. **B.** Policy belongs to the most accountable role. A is wrong: analysts work within policy. C is wrong: an AI doesn't set its own authority. D is wrong: too broad. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* Read: [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/).

9. **A.** Isolation is a property every change must keep. B is wrong: policies persist. C is wrong: speed isn't the point. D is wrong: nothing expires tests. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/).

10. **C.** Local settings end with the transaction, which matters with pooled connections. A is wrong: the opposite. B is wrong: it sets one company. D is wrong: it sets, not disables. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* Read: [Neon: row-level security](https://neon.com/docs/guides/row-level-security).

</details>

## Submission checklist

- [ ] **Sign-in:** Better Auth with companies and three roles.
- [ ] **Records:** cases, evidence and an append-only audit log in Neon with forced row-level security.
- [ ] **Tenant helper:** the only place the company is set.
- [ ] **Two tenants:** Valmora and Northwind Test, with the cross-tenant suite passing.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-11-done` and pushed to your fork.

## References

- [Better Auth organization plugin](https://better-auth.com/docs/plugins/organization)
- [Neon row-level security](https://neon.com/docs/guides/row-level-security)

---

[← Step 10](../step-10-sentinels-mcp-server/README.md) · [Roadmap](../README.md#roadmap) · [Step 12 →](../step-12-a-worker-that-wakes/README.md)
