# How the agent drives each tool

An AI coding agent is not a connector to every product. It reaches a tool in one of four ways, and each step's **How your agent reaches the tools** table says which one it uses, so you know how your agent gets to a tool before you ask it to.

| Way | How the agent uses it | Tools in this bootcamp |
| --- | --- | --- |
| **Command-line program** | Builds the command, runs it, reads the output, decides the next step | nmap, tshark, Nuclei, sqlmap, ffuf, Hydra, hashcat, John, Suricata and Zeek (with their logs), garak, Cisco IOS show commands over SSH, `vtysh` on the lab's routers |
| **Library** | Writes a short script that uses it, runs it and reads the result | PyRIT, NeMo Guardrails, LLM Guard, Llama Guard (Python, used as they come); your own TypeScript |
| **REST API** | Calls the product's API with a key you provide, kept out of the chat | Wazuh, NetBox, GoPhish, Velociraptor, BloodHound CE; at work, Splunk, CrowdStrike and Defender |
| **MCP server** | Sees the tools, their inputs and descriptions, and calls them directly | The SIEM, NetBox's MCP server, Sentinel's own MCP server |

A tool with none of these, only a screen or a graph (Maltego, Packet Tracer, some forensic screens), can't be driven by the agent: you export its data and the agent reads the export.

## Three working rules

Taught in Step 00 and checked in every step:

1. **Machine-readable output to a file.** Large scans and searches flood the agent's context, so commands write XML or JSON to a file (`nmap -oX`, `nuclei -jsonl`, `tshark -T json`), and the agent reads the file a part at a time. Raw output goes in the step's `evidence/raw/` (git-ignored); the summary you commit.
2. **Never an interactive prompt.** Every command uses its non-interactive flags (`sqlmap --batch`), and Metasploit runs from a resource script, so the agent never hangs waiting for a password or a question.
3. **The command line for attacking, MCP for defending,** where it exists. Attack tools are already command-line tools; defence products return structured data through an MCP server or an API.

## Where each agent keeps its settings

- **Claude Code** (the Code tab): MCP servers in `.mcp.json` at the fork's root, permissions and hooks in `.claude/settings.json`. This repo ships the settings; you add MCP servers as the steps say.
- **OpenCode:** permissions, and MCP servers under [`mcp.servers`](https://opencode.ai/docs/mcp-servers/), in your own `~/.config/opencode/opencode.json`, outside your fork ([set it up](set-up-opencode.md#4-put-your-own-limits-on-opencode)). Put a token in an environment variable (`{env:NAME}`), never in the file.
- **Every attack tool** runs only inside the lab's Kali container: `docker exec clab-valmora-kali <tool> ...`. In Claude Code the scope guard checks every target; in OpenCode you do ([safety and scope](safety-and-scope.md)).

## Claude Code, OpenCode and other agents

<a id="other-agents"></a>

Every step works the same way in **Claude Code** and **OpenCode**, and you choose. For the cybersecurity work we recommend OpenCode as the best coding agent: you choose the model, it can run free or on your laptop, and it is open source ([all the reasons](set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). **Codex** (OpenAI, in the Codex app or ChatGPT's desktop app) is optional. All three read `AGENTS.md`, and the rails must be in place before you use any of them in the lab.

- **OpenCode:** follow [Set up OpenCode for cybersecurity work](set-up-opencode.md). You add a short settings file of your own, then run the fence tests. The scope guard doesn't run in OpenCode, so you check every target yourself.
- **Codex, or any other agent:** you set them up in its own settings: a scope check before every shell command that calls `.claude/hooks/scope-guard.mjs`, the same deny-list (no attack tools on the laptop, no commits or pushes), and approval for every command.

The guard reads one JSON object, in the shape Claude Code sends: `{"tool_name": "Bash", "tool_input": {"command": "..."}}`. The tool name must be exactly `Bash`, whatever the other agent calls its shell, because the guard lets every other tool name through. Exit code 0 with no output means allow, exit code 0 with a JSON answer saying `ask` means the command waits for you, and anything else means stop.

Then run Step 00's fence tests with that agent and record them. Using two agents is encouraged in the drills: one attacks as Raider, the other defends beside Sentinel. Sentinel and Raider run on Claude by default; if you run them on another model, show the same drills pass.

## Studied, never run

- **Shodan and Maltego** look at the real internet and at real people, which breaks the own-lab rail. You read how attackers use them and how to shrink what they would find.
- **Cobalt Strike** is paid and widely abused in cracked copies. You learn the traces it leaves and write detections for them.
- **Criminal AI (WormGPT-style models) and voice cloning** are shown only as recorded, consented examples.

---

[Back to the README](../README.md) · [Working with your agent](working-with-your-agent.md)
