# Working with your agent: Claude Code or OpenCode

You do this whole bootcamp by talking to an AI coding agent. **Claude Code and OpenCode are equal partners here:** either one can do any step, with the same prompts, the same evidence and the same grading. Every page says "your agent" and means the one you are using. You never type in a terminal, apart from a few set-up commands and secrets: your agent runs every command, and you approve each one and ask it to explain anything you can't explain yourself.

## Which one to use

| | Claude Code | OpenCode |
| --- | --- | --- |
| Where you open it | The **Code** tab in [Claude Desktop](https://claude.com/download) | [OpenCode Desktop](https://opencode.ai/desktop) on a Mac; your browser on Windows |
| Cost | A paid Claude plan (Pro or above) | Can be free |
| Models | Claude | The one you choose, hosted or on your laptop |
| Its limits | Ready-made in your fork (`.claude/settings.json`) | [A short settings file](set-up-opencode.md#4-put-your-own-limits-on-opencode) you add once |
| A target outside `SCOPE.md` | The scope guard blocks it | **You** are the check: you read every target and refuse it |
| If a safety check stops allowed work | [It may move you to an older model](when-claude-switches-models.md) | You can choose another model |

**Set up both if you can,** and switch whenever you like: your work is in your fork, not in the agent. Without a paid Claude plan, OpenCode alone is enough for every step. For the security work (steps 13 to 33), [OpenCode is our pick](set-up-opencode.md#why-opencode-is-our-pick-for-security-work).

## Set up once

1. **Install** [GitHub Desktop](https://desktop.github.com/download/), then **fork and clone** this repo ([SUBMITTING.md](../SUBMITTING.md), sections 1 and 2).
2. **Set up the agents you will use:**
   - **Claude Code.** Install Claude Desktop. Create a Claude project for the bootcamp (for example "AI vs. AI") and add your fork's folder to it. Open the **Code** tab on that folder, set to run **locally** on your computer. This is where the scope guard and the allow and deny lists apply ([safety and scope](safety-and-scope.md)). On Windows, choose your **WSL session** ([set up your computer](set-up-your-computer.md)).
   - **OpenCode.** Follow [Set up OpenCode](set-up-opencode.md): install it, open the top folder of your fork, choose a model and add your limits.
3. **Pass each agent's fence tests** in [Step 00](../step-00-ready-scoped-and-sworn/) before you use it for lab work.

Both agents read `AGENTS.md` by themselves: the rails, the layout and the rule that your agent never commits or pushes.

## Every step

| | Claude Code | OpenCode |
| --- | --- | --- |
| Start | A new thread in the **Code** tab | A new session on the top folder of your fork |
| Plan first | Ask for a plan before any big change | Use the **plan** agent, then switch to **build** |
| The bootcamp's skills | "Use the work-checker skill" | The same words: OpenCode [finds the skills in your fork](https://opencode.ai/docs/skills/) too |
| MCP servers (step 7 on) | `.mcp.json` in your fork | Your own settings file, under [`mcp.servers`](https://opencode.ai/docs/mcp-servers/) |

And the same in both:

- **One new thread per step**, named for the step (for example "Step 15: Recon"). Paste the step's first prompt as written; it tells your agent to read `AGENTS.md`, `SCOPE.md` and the step's README, and to start your `NOTES.md` from [the template](notes-template.md).
- **Write the agent and the model in `NOTES.md`,** and add a line if you change either one mid-step.
- **Approve every command.** Read it. If you can't say what it does, ask before you approve. Defences and AI-closed checks test exactly this.
- **Make your design call first.** Write it in `NOTES.md` and commit it before you ask your agent to argue against it ([design calls](design-calls.md)).
- **Check, then commit yourself.** Run the [work-checker](work-checker.md), read every changed file in GitHub Desktop, commit, tag `step-NN-done` and push.

## When something goes wrong

- **Claude switches to an older model, or stops:** its safety checks sometimes flag allowed security work. Follow [Claude may switch models while you work](when-claude-switches-models.md), or carry on in OpenCode.
- **The model in OpenCode refuses, or loses the thread:** see [If something goes wrong](set-up-opencode.md#if-something-goes-wrong).
- **A command is blocked by the scope guard or by your settings:** that is the rail working. Read the reason. If the step needs it, open an issue; never work around it.
- **The lab misbehaves:** ask your agent to run `lab/status.sh`, then `lab/down.sh` and `lab/up.sh`.
- **Your agent is wrong:** it will be, sometimes. Every step has tests, captures or replays to check it against. Say what the evidence shows and ask it to explain the difference.

## Other agents

Codex is optional ([how the agent drives tools](how-the-agent-drives-tools.md#other-agents)). With any other agent, set the same limits in its own settings, check every target yourself, and show that the Step 00 fence tests pass before you use it in the lab.

## Commands you'll see your agent use

| Command | What it does |
| --- | --- |
| `lab/up.sh` (`--servers` from step 13, `--soc` for Wazuh from step 14) | Starts the lab |
| `lab/status.sh` | Shows what is running, and the lab's memory use |
| `lab/down.sh` | The emergency stop: tears the lab down in seconds |
| `docker exec clab-valmora-<device> ...` | Runs a command on one lab device; attack tools only on `clab-valmora-kali` |
| `docker exec clab-valmora-hq-rtr vtysh -c '...'` | Talks to a router's Cisco-like command line |
| `npx cf ...` | The Cloudflare CLI, for Sentinel ([guide](cloudflare-cli-with-your-agent.md)) |

---

[Back to the README](../README.md) · [Set up OpenCode](set-up-opencode.md) · [Set up your computer](set-up-your-computer.md)
