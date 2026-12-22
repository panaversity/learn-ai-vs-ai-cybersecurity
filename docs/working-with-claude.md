# Working with Claude: one project, one thread per step

You do this whole bootcamp by talking to Claude in **Claude Desktop**. You never type in a terminal: Claude runs every command, and you approve each one and ask it to explain anything you can't explain yourself. This page sets that up. For the cybersecurity work itself, the best coding agent is [OpenCode](set-up-opencode.md), and you work in it the same way.

## Set up once

1. **Install** [Claude Desktop](https://claude.com/download) and [GitHub Desktop](https://desktop.github.com/download/). The tested route uses a paid Claude plan (Pro or above), which includes the **Code** tab.
2. **Fork and clone** this repo ([SUBMITTING.md](../SUBMITTING.md), sections 1 and 2).
3. **Create a Claude project** for the bootcamp (for example "AI vs. AI") and add your fork's folder to it. Claude reads `CLAUDE.md`, which loads `AGENTS.md`: the rails, the layout and the rule that Claude never commits or pushes.
4. **Open the Code tab on your fork's folder**, set to run **locally** on your computer. This is where commands run, and where the scope guard and the allow and deny lists in `.claude/settings.json` apply ([safety and scope](safety-and-scope.md)). On Windows, the lab lives in WSL2, so Claude runs lab commands there ([set up your computer](set-up-your-computer.md)).

## Every step

- **One new thread per step**, named for the step (for example "Step 15: Recon"). Paste the step's first prompt; it tells Claude to read `AGENTS.md`, `SCOPE.md` and the step's README, and to start your `NOTES.md` from [the template](notes-template.md).
- **Use the chat to plan and ask** (what a command does, why a design fails, a practice question explained), and the **Code tab when commands must run**. Ask Claude to plan before it changes anything big.
- **Approve every command.** Read it. If you can't say what it does, ask before you approve. Defences and AI-closed checks test exactly this.
- **Make your design call first.** Write it in `NOTES.md` and commit it before you ask Claude to argue against it ([design calls](design-calls.md)).
- **Check, then commit yourself.** Run the [work-checker](work-checker.md), read every changed file in GitHub Desktop, commit, tag `step-NN-done` and push.

## When something goes wrong

- **Claude switches to an older model, or stops:** its safety checks sometimes flag allowed security work. Follow [Claude may switch models while you work](when-claude-switches-models.md), and use [OpenCode](set-up-opencode.md) for the security work.
- **A command is blocked by the scope guard:** that is the rail working. Read the reason. If the step needs it, open an issue; never work around it.
- **The lab misbehaves:** ask Claude to run `lab/status.sh`, then `lab/down.sh` and `lab/up.sh`.
- **Claude is wrong:** it will be, sometimes. Every step has tests, captures or replays to check it against. Say what the evidence shows and ask it to explain the difference.

## OpenCode for the security work, and other agents

**We recommend OpenCode as the best coding agent for the cybersecurity work.** You choose the model, so one company's safety checks can't stop allowed work. It can run free or entirely on your laptop, it is open source, and its rails are ready in your fork. [Read all the reasons](set-up-opencode.md#why-opencode-is-our-pick-for-security-work), then [set it up](set-up-opencode.md) before the lab work begins.

Codex is optional ([how the agent drives tools](how-the-agent-drives-tools.md#other-agents)). With any other agent, put the same rails in its own settings and show that the Step 00 fence tests pass before you use it in the lab.

## Commands you'll see Claude use

| Command | What it does |
| --- | --- |
| `lab/up.sh` (`--servers` from step 13, `--soc` for Wazuh from step 14) | Starts the lab |
| `lab/status.sh` | Shows what is running, and the lab's memory use |
| `lab/down.sh` | The emergency stop: tears the lab down in seconds |
| `docker exec clab-valmora-<device> ...` | Runs a command on one lab device; attack tools only on `clab-valmora-kali` |
| `docker exec clab-valmora-hq-rtr vtysh -c '...'` | Talks to a router's Cisco-like command line |
| `npx cf ...` | The Cloudflare CLI, for Sentinel ([guide](cloudflare-cli-with-your-agent.md)) |

---

[Back to the README](../README.md)
