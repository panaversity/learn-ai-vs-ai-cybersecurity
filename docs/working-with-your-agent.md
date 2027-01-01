# Working with your agent: Claude Code or OpenCode

You do this whole bootcamp by talking to an AI coding agent. **We recommend two agents with two jobs: Claude Code builds and fixes, and OpenCode does the security testing.** With OpenCode alone you can still do every step, with the same prompts, the same evidence and the same grading. Every page says "your agent" and means the one you are using. You never type in a terminal, apart from a few set-up commands and secrets: your agent runs every command, and you approve each one and ask it to explain anything you can't explain yourself.

## Two agents, two jobs

| The job | Use | Why |
| --- | --- | --- |
| **Build and fix:** plan the architecture, build the network and Sentinel, write patches, harden machines, repair what a test found | **Claude Code** | It is strong at work across many files |
| **Test in your own lab:** repeat an attack that the step describes, fuzz your own code (feed it odd input to see what breaks), and check that your detection rules fire | **OpenCode,** with an open-weight or local model that you choose | [Claude's safety checks can stop this work](when-claude-switches-models.md), even when you are defending |

**The two jobs make one loop.** OpenCode shows the weakness in the lab. You save the evidence and write down what it proves. Claude Code writes the fix. OpenCode runs the same test again, to show that the fix holds and the alarm rings.

**A real case.** After the [break-in at Hugging Face in July 2026](https://huggingface.co/blog/security-incident-july-2026), its defenders first tried to study the attack with frontier models behind commercial APIs. The providers' safety checks blocked the work, because it was full of real attack commands. They did it instead with an open-weight model, GLM 5.2, on their own computers, so the attacker's data and the stolen credentials never left the company. Their advice: have such a model tested and ready **before** an incident. They add that this is no argument against safety checks on hosted models.

**Can a second agent find more?** In [a May 2026 study](https://arxiv.org/abs/2605.28334), the security company Alias Robotics ran the same model in five agent programs on 33 security challenges: the best single programs solved 15, and four of them together solved 17. This is the company's own result, and it didn't test our split into building and testing.

**Three rules for the hand-over:**

1. **The model changes, the rails don't.** Only targets in [SCOPE.md](../SCOPE.md), every command read before you approve it, no flooding, no real people or data. A model that says yes doesn't give you permission.
2. **In OpenCode you are the scope guard.** Nothing there checks a target for you, and a model with fewer refusals leaves more of the judging to you. Pass the [fence tests](set-up-opencode.md#5-prove-the-fence) first.
3. **Hand over findings, not attack code.** Give Claude Code the weakness, the affected file and the evidence that it needs for the fix. Say truly where it comes from: never disguise a request to get it past a safety check.

### Learn Claude Code in depth

This bootcamp shows only what you need for each step. Our book, [The AI Agent Factory](https://agentfactory.panaversity.org/), teaches Claude Code in depth. Start with [Chapter 12, Agentic Coding](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/overview/), and read these pages first:

- [Permissions, and plan before you act](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/permissions-and-plan/)
- [Rules the agent reads](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/rules-the-agent-reads/)
- [How the creator of Claude Code works](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/how-the-creator-of-claude-code-works/)
- [Lab 12](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/lab/), where you do one job in Claude Code, Codex and OpenCode

## Which one to use

| | Claude Code | OpenCode |
| --- | --- | --- |
| Where you open it | The **Code** tab in [Claude Desktop](https://claude.com/download) | [OpenCode Desktop](https://opencode.ai/desktop) on a Mac; your browser on Windows |
| Cost | A paid Claude plan (Pro or above) | Can be free |
| Models | Claude | The one you choose, hosted or on your laptop |
| Its limits | Ready-made in your fork (`.claude/settings.json`) | [A short settings file](set-up-opencode.md#4-put-your-own-limits-on-opencode) you add once |
| A target outside `SCOPE.md` | The scope guard blocks it | **You** are the check: you read every target and refuse it |
| If a safety check stops allowed work | [It may move you to an older model](when-claude-switches-models.md) | You can choose another model |

**Set up both if you can,** and switch whenever you like: your work is in your fork, not in the agent. Without a paid Claude plan, OpenCode alone is enough for every step, the building too. For the security testing in steps 13 to 33, [OpenCode is our pick](set-up-opencode.md#why-opencode-is-our-pick-for-security-work).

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

- **One new thread per step**, named for the step (for example "Step 15: Recon"). Type `Teach me step 15`, and your agent starts the lesson with the step's first prompt. That prompt tells your agent to read `AGENTS.md`, `SCOPE.md` and the step's README, and to start your `NOTES.md` from [the template](notes-template.md).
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
| `lab/up.sh` (`--servers` in step 1 and from step 3, `--soc` for Wazuh from step 14) | Starts the lab |
| `lab/up.sh --restart <device>` | Restarts one device and keeps its cables, which `docker restart` would unplug |
| `lab/status.sh` | Shows what is running, and the lab's memory use |
| `lab/down.sh` | The emergency stop: tears the lab down in seconds |
| `docker exec clab-valmora-<device> ...` | Runs a command on one lab device; attack tools only on `clab-valmora-kali` |
| `docker exec clab-valmora-hq-rtr vtysh -c '...'` | Talks to a router's Cisco-like command line |
| `npx cf ...` | The Cloudflare CLI, for Sentinel ([guide](cloudflare-cli-with-your-agent.md)) |

---

[Back to the README](../README.md) · [Set up OpenCode](set-up-opencode.md) · [Set up your computer](set-up-your-computer.md)
