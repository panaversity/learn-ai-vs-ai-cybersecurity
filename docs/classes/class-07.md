# Class 7 of 15: Companies and records, a worker that wakes, and the bank's lab started

> 🎓 **At the 26-class beginner pace,** this workspace covers classes 12 to 13: work only on the steps [your class lists](../semester-edition.md#the-beginner-pace-26-classes).

**Steps:** [11 Companies, People and Records](../../step-11-companies-people-and-records/), [12 A Worker That Wakes](../../step-12-a-worker-that-wakes/), [13 Valmora HQ: Start It, Map It, Harden It](../../step-13-valmora-hq-start-map-harden/).

> 🤝 **Use Claude Code or [OpenCode](../set-up-opencode.md) for this class.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../when-claude-switches-models.md).

## Before class: read

**Step 11.**

- [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/): OAuth, token audience and the confused deputy
- [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/): row-level security and per-transaction company context

**Official docs**

- [Better Auth documentation](https://better-auth.com/docs): sign-in for Sentinel
- [Better Auth organization plugin](https://better-auth.com/docs/plugins/organization): companies and roles
- [Cloudflare D1](https://developers.cloudflare.com/d1/): where sign-in data lives, and only that
- [Neon documentation](https://neon.com/docs): where cases and the audit trail live
- [Neon: row-level security](https://neon.com/docs/guides/row-level-security): row-level security on Neon
- [Cloudflare Hyperdrive](https://developers.cloudflare.com/hyperdrive/): how the Worker reaches Neon

**Step 12.**

- [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/): agent harnesses, and how a worker runs a loop with tools

**Official docs**

- [Cloudflare Queues](https://developers.cloudflare.com/queues/): alerts arrive on a queue
- [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/): one watch desk per company
- [Cloudflare cron triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/): the 15-minute sweep
- [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md): the Pi Durable harness
- [Earendil: Pi Durable announcement](https://earendil.com/posts/pi-durable/): why a durable harness

**Step 13.**

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks): the hardening benchmarks you check against
- [Lynis](https://cisofy.com/lynis/): a free audit tool your agent runs on each server
- [Samba as an Active Directory domain controller](https://wiki.samba.org/index.php/Setting_up_Samba_as_an_Active_Directory_Domain_Controller): the directory server in the lab
- [Kali Linux in Docker](https://www.kali.org/docs/containers/official-kalilinux-docker-images/): the attacker machine
- [containerlab documentation](https://containerlab.dev/): the lab's topology file

## The plan for 3 hours

| Time | What |
| --- | --- |
| 0:00 to 0:15 | The idea of the day, explained by the instructor, with AI closed; questions |
| 0:15 to 0:30 | Start each step's thread; the design call written and committed |
| 0:30 to 1:15 | Step 11: instructions 1 to 4, every command approved and explained |
| 1:15 to 2:00 | Step 12: instructions 1 to 4, every command approved and explained |
| 2:00 to 2:45 | Step 13: instructions 1 to 4, every command approved and explained |
| 2:45 to 2:45 | Check, commit and push what you have; note where you stopped |
| 2:45 to 3:00 | Show one result to a classmate and explain one command you approved |

## Step 11: Companies, People and Records

> 🏦 **Valmora's ask:** If Sentinel works, Farah's friends at other banks will want it. But a bank's alerts are among its most secret data. She needs proof, run on every change, that no other company can ever see Valmora's cases.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 11 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-11-companies-people-and-records/README.md first. Start step-11-companies-people-and-records/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What may each role do with a case?** Write a table: read, comment, propose an action, approve an action, close, change policy. Fill it for analyst, approver and CISO. The sharp question: can a CISO approve their own proposal? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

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

### At home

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

### Done today when

An analyst at the test company, using every Sentinel tool, can't see, count or guess at one Valmora case, and the cross-tenant suite proves it; an analyst can't do what only an approver can; and every tool call writes an audit row nobody can alter.

## Step 12: A Worker That Wakes

> 🏦 **Valmora's ask:** Farah's team goes home at six. She wants something that reads every alert all night, files what matters, and wakes a person only when it should.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 12 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-12-a-worker-that-wakes/README.md first. Start step-12-a-worker-that-wakes/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which model runs Sentinel, and what may it do without a person?** Choose the model (Claude by default; a free or local one if you can show it holds up) and write what Sentinel may do alone in this step. The sharp question: what does your choice cost per thousand alerts? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 12 in the Decisions table of step-12-a-worker-that-wakes/NOTES.md. The question is: Which model runs Sentinel, and what may it do without a person? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add the alert queue and a consumer that files each alert once.

```text
Add a Cloudflare Queue for alerts, with a dead-letter queue after three failures, to sentinel/. The ingest endpoint from step 9 sends each normalised alert with the tenant envelope (orgId, requestId). The consumer re-checks the company and files a case using an idempotency key from the alert id, so a duplicate changes nothing. Write tests that send the same alert five times and show one case.
```

**4.** Give each company a watch desk.

```text
Add a WatchDesk Durable Object named org:<orgId> from the verified company, never from input. It holds open cases, a per-company rate limit for how many investigations run at once, and who is on call. Show me why one object per company keeps this consistent.
```

### At home

**5.** Run investigations on Pi Durable.

```text
Add Sentinel's investigation loop on Pi Durable: for each new case, it calls Sentinel's own MCP tools to look up the asset and explain the alert, writes a plain-words summary and a severity to the case, and stops. Use the model from my design call, named in one config line. Show me how a run that is killed halfway resumes.
```

**6.** Add the 15-minute sweep.

```text
Add a cron trigger every 15 minutes that, per company, groups alerts from the same source or against the same asset in the last hour into one case, and notes the pattern. Test it with a burst of 40 failed logins from one synthetic address.
```

**7.** Replay a recorded day, then flood it.

```text
Replay sentinel/test/samples/recorded-day.jsonl (500 synthetic alerts for Valmora and 50 for Northwind Test) through ingest. Show me how many cases were filed, grouped and refused, and three explanations. Then replay the same day again and show that nothing new is filed. Then send 5,000 duplicates in a minute and show the queue, the dead-letter queue and the cost.
```

**8. Go further (optional, not graded).** Build a worker that wakes, in Go. For learning only, never deployed: Sentinel itself stays in TypeScript. The Go Sentinel stops here; only the TypeScript one gets approvals and the night shift in step 31.

```text
Read docs/building-in-go.md first and follow its rules. Add a worker to the Go Sentinel: a fixed number of goroutines take alerts from a Neon table used as a queue, file each alert once even when it arrives twice, and give up after three failures into a dead-letter table. Add the 15-minute sweep with a ticker, and a small investigation loop with the official Anthropic Go SDK, with a limit on steps and a daily budget. Replay the recorded day, stop the process halfway and start it again, and show me that nothing was lost or filed twice. Then list what Queues, Durable Objects and Pi Durable did for us that we now had to write. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Sentinel explains a recorded day of alerts (milestone 2 has no attacker yet).

```text
Compare Sentinel's explanations of the recorded day with the answer file in sentinel/test/samples/recorded-day-key.md. Score each case right, partly right or wrong, list every wrong one with why, and record the score and the model cost in NOTES.md.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-12-a-worker-that-wakes. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-12-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

The recorded day replays into Sentinel and every alert is filed or grouped exactly once, explained in plain words, in the right company; replaying it a second time files nothing new; and a run killed halfway resumes and finishes.

## Step 13: Valmora HQ: Start It, Map It, Harden It

> 🏦 **Valmora's ask:** Farah inherited servers nobody has a list of. Before any testing, she wants to know what Valmora owns, what each machine exposes, and that the obvious doors are shut.

**In class:** instructions 1 to 4. **At home:** the rest, the practice questions and `NOTES.md`.

### In class

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 13 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-13-valmora-hq-start-map-harden/README.md first. Start step-13-valmora-hq-start-map-harden/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which three hardening changes come first, and why those?** You can't do everything today. Pick three from the Lynis and CIS findings and say what risk each removes. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 13 in the Decisions table of step-13-valmora-hq-start-map-harden/NOTES.md. The question is: Which three hardening changes come first, and why those? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start the servers and see what is there.

```text
Start Valmora HQ's servers with lab/up.sh --servers. Then, from the lab's admin desktop, list every container, its networks, its addresses and what it is for, and start step-13-valmora-hq-start-map-harden/assets.md as a table: name, address, zone, purpose, owner (a synthetic name), and services.
```

**4.** Map the doors from the attacker's side.

```text
From the Kali container only, run an nmap service scan of the lab's server VLAN, written to step-13-valmora-hq-start-map-harden/evidence/servers.xml. Read the XML and add each open port and service to assets.md. Mark any service no one asked for.
```

### At home

**5.** Find the default password, then remove it: your first trip around the loop.

```text
One lab service still has a default password. Without trying passwords against anything outside the lab, check each service's documented defaults against the lab only, and tell me which one works. Then start FINDINGS.md with this finding: change it to a generated password in lab/secrets/, write a test in tests/ that fails if the default works, and write a log rule that flags any login attempt with a default user name.
```

**6.** Harden each server against a baseline.

```text
Run Lynis on each server and save the reports to evidence/. Apply the three changes from my design call, plus SSH key-only login and no root login on every server. Rerun Lynis and show me the score before and after for each one.
```

**7.** Least privilege and MFA for admins.

```text
List every account with admin rights on each server and in the Samba directory. Remove any that isn't needed. Add a second factor for SSH admin sign-in on the servers (for example TOTP through PAM) using a synthetic admin account. Show me a sign-in with and without the second factor.
```

**8.** Write the patch plan.

```text
List the packages with known security updates on each server, rank them by exposure using assets.md, and write patch-plan.md: what to patch first, how to test it, and how to roll back. Don't patch the deliberately vulnerable services yet; step 15 uses them.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-13-valmora-hq-start-map-harden. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-13-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Done today when

Every machine is on the asset list with its services; each server's Lynis score has risen; the default password is gone, a test proves it, and a log rule would flag a login attempt with it; and admin sign-in needs a second factor.

---

[Your class, week by week](README.md) · [Semester edition](../semester-edition.md) · [Class 8 →](class-08.md)
