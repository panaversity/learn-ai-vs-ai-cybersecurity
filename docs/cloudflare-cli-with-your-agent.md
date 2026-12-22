# Let Your Agent Run the Cloudflare CLI

Sentinel runs on Cloudflare (steps 9 to 33), and every Cloudflare job in this bootcamp is done with the **Cloudflare CLI, `cf`**, Cloudflare's command-line tool. As with every other command here, **your agent runs it and you approve it**, after reading it and asking what it does if you aren't sure. The one thing you do yourself is type a secret, so that no key ever enters a chat ([Cloudflare CLI docs](https://developers.cloudflare.com/cf/)).

> **The exception to "you never type in a terminal", after set-up.** A secret value (a model provider key, Better Auth's secret, the lab bridge's signing key) and the Hyperdrive config, which holds Neon's password, are entered by you, in your own terminal window, at a hidden prompt. Your agent writes the command; you run it. On Windows, open your Ubuntu (WSL) terminal from the Start menu; on a Mac, the Terminal app.

## Installing it

You don't install `cf` on your computer yourself. Cloudflare lets a project list it as a development package, and projects created with `cf init` already do ([get started](https://developers.cloudflare.com/cf/get-started/)). So each step that has a Worker has `cf` in its `package.json`, and `npm install` brings it, together with Vite and Cloudflare's Vite plugin, which `cf` builds with in a project made by `cf init`. A plain Worker converted from Wrangler with `cf migrate` keeps Wrangler's bundler, and Wrangler itself, until you move it to the Vite plugin ([how migration works](https://developers.cloudflare.com/cf/wrangler/#how-migration-works)). Expect about 280 MB in each step's `node_modules`, more than half of it the local Workers runtime (`workerd`), so install while you have a good connection. That way every learner, and every step, uses the version the lockfile pins. `cf` needs the current Node.js LTS (this bootcamp uses Node 24, which your agent installs in Step 00's set-up or step 9); Cloudflare doesn't support Bun for it. Check it with:

```text
Run npx cf --version in this step's folder and tell me which version is installed and where it came from (this step's package.json, or somewhere else). If it isn't installed, tell me why before you install anything.
```

Cloudflare also offers a global install (`npm install --global cf`). Don't use it here: a global copy can differ from the step's pinned version.

## The rule

- **Your agent runs every `cf` and `wrangler` command.** You approve each one that isn't routine, after reading it.
- **You type a command yourself only when your agent must not see what goes into it.** In this bootcamp that is one case: a secret value. Creating a Hyperdrive config counts too, because its request holds a database password (see [Hyperdrive](#hyperdrive-the-command-you-run)). When a step needs a deployed secret, your agent writes the command for you, such as `npx cf workers secrets update BETTER_AUTH_SECRET`, and you run it in your own terminal and paste the value at its hidden prompt. A key never goes into a prompt, a chat or a file your agent reads.
- **Some steps are yours by hand.** Making your Cloudflare account, approving `cf`'s sign-in in your browser, and deleting a database in the Cloudflare dashboard. Your agent can't click in a browser, and a deleted database can't be restored.

## Cloudflare jobs and the `cf` command for each

Use `cf` for every Cloudflare job it can do, and the dashboard only to look around. When your agent proposes a command, check it against this table. Commands that take an ID (such as `<queue-id>`) need the resource's ID, not its name; your agent can find it with the matching `list` command. Each command was checked in `cf` 1.0.0 on 10 December 2026.

| Job | Command | Who runs it |
| --- | --- | --- |
| Create a KV namespace | `npx cf kv namespaces create` | Your agent, after you approve |
| Create a D1 database | `npx cf d1 create` | Your agent, after you approve |
| Create a queue | `npx cf queues create` | Your agent, after you approve |
| Create an R2 bucket | `npx cf r2 buckets create` | Your agent, after you approve |
| Create an AI Gateway | `npx cf ai-gateway gateways create` | Your agent, after you approve |
| Create a Hyperdrive config for Neon, with query caching off | `npx cf hyperdrive create --body ...` | **You**, because it holds a password (below) |
| Serve the Worker on a custom domain | `domains` in `cloudflare.config.ts`, applied by `npx cf deploy` | Your agent, after you approve the deploy |
| See Durable Object namespaces | `npx cf durable-objects namespaces list` | Your agent |
| See a queue's backlog, or its dead-letter queue's | `npx cf queues metrics get <queue-id>` | Your agent |
| Watch Workflow runs | `npx cf workflows instances list`, then `npx cf workflows instances get <instance-id>` | Your agent |
| Read logs and traces | `npx cf o11y telemetry query`, or `npx cf observability tail --worker <name>` for live logs | Your agent |
| Turn on a billing notification | `npx cf alerting policies create` (alert type `billing_usage_alert`) | Your agent, after you approve |
| Export a D1 database | `npx wrangler d1 export` (`cf` can't yet) | Your agent, after you approve |

For any other job, your agent should look the command up rather than guess: `npx cf cli search "<what you want to do>"` lists matching commands, and `npx cf docs search "<question>"` searches Cloudflare's docs. Keep those searches free of names, domains and IDs, as `cf` itself asks.

### Hyperdrive: the command you run

A Hyperdrive config is created with the database role's password inside the request, and this stack needs query caching off, which `cf` sets only through the raw request (`--body`). So:

1. Your agent writes the request to a git-ignored file, `hyperdrive.json`, with the Neon host, database, role and `"caching": { "disabled": true }`, and the password left as `PASTE-PASSWORD-HERE`.
2. You replace the placeholder with the password in your editor, then run `npx cf hyperdrive create --body "$(cat hyperdrive.json)"` in your own terminal, in the step folder. In Windows PowerShell, use `--body (Get-Content hyperdrive.json -Raw)`.
3. You give your agent only the ID the command prints, for `cloudflare.config.ts`, and delete `hyperdrive.json`.

A prompt for it:

```text
This step needs a Hyperdrive config. Write hyperdrive.json for it (Neon host, database, the connector role, caching disabled, the password as PASTE-PASSWORD-HERE), check that the file is git-ignored, and tell me the exact command to run in my own terminal. Don't run it and don't read the file after I edit it. I'll give you the ID.
```

We checked this request with `--dry-run` on 10 December 2026 (it accepted `"caching": { "disabled": true }`), not against a live account yet.

## Prompts that teach you `cf`

```text
Before you run any cf command in this step, list the ones you plan to run, in order, with one line each on what it changes in my Cloudflare account and whether it can be undone. Wait for my approval of the list, then ask again before each command that creates, changes or deletes something.
```

```text
Do a dry run of this step's deploy (npx cf build, then npx cf deploy --prebuilt --dry-run). Don't deploy. Tell me the Worker's name, its bindings, its compatibility date and how big the upload is, and anything that looks wrong.
```

```text
This step needs a secret named <NAME>. Write the exact command I should run in my own terminal, tell me where to get the value, and check afterwards (without printing it) that the Worker can see the secret. Never ask me to paste the value here.
```

## Sentinel's names

Name each deployed Worker for the step where it last changed, such as `sentinel-step-14` and `valmora-support-step-23`, so earlier milestone steps stay live while they are graded. Add each Worker's host name to `SCOPE.md` (`host sentinel-step-14.<your-subdomain>.workers.dev`) before any test aims a tool at it.

---

[Back to the README](../README.md) · [Working with your agent](working-with-your-agent.md)
