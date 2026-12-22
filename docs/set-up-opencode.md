# Set up OpenCode for cybersecurity work

[OpenCode](https://opencode.ai/) is a coding agent like Claude Code that works with many models, including free ones and ones on your own laptop. **In this bootcamp it is an equal partner to Claude Code:** you can do every step in it, with the same prompts and the same grading. **It is also the one we recommend as the best for cybersecurity work.** This page says why, and takes you from the download to a proven, fenced set-up. Allow about 30 minutes, plus any model download.

> ⛔ **The agent changes, the rules don't.** Your own lab only, every command read before you approve it, no commits by the agent ([ETHICS.md](../ETHICS.md), [SCOPE.md](../SCOPE.md)). **Until the [fence tests](#5-prove-the-fence) pass, OpenCode may only build, start, check and stop the lab** (`lab/build-images.sh`, `lab/up.sh`, `lab/status.sh`, `lab/down.sh`). No attack tool and no step's lab work before that.

*Checked on 22 December 2026 with OpenCode 2.6.6.*

**First:** [Why OpenCode is our pick](#why-opencode-is-our-pick-for-security-work)

**The steps:** [1. Install](#1-install-opencode) · [2. Open your fork](#2-open-your-fork) · [3. Choose a model](#3-choose-a-model) · [4. Set its limits](#4-put-your-own-limits-on-opencode) · [5. Prove the fence](#5-prove-the-fence) · [6. Work a step](#6-work-a-step)

**Also here:** [Which models are best for security work](#which-models-are-best-for-security-work) · [How free compares with Claude](#how-free-compares-with-claude) · [If something goes wrong](#if-something-goes-wrong)

## Why OpenCode is our pick for security work

1. **You choose the model, so one company's safety checks can't stop your work.** Security work uses the words and tools of attack even when you are defending, and [Claude's checks sometimes flag it](when-claude-switches-models.md). OpenCode works with many providers. If one model refuses a step that is allowed, you can choose another and carry on in the same fork.
2. **You stay on the model you picked.** Claude may move you to an older model in the middle of a step. OpenCode doesn't switch models for you, so you can record in `NOTES.md` which one did the work. One limit: a hosted provider can update a model under the same name. In one test, [DeepSeek's December build scored 85, down from 92](https://sn1persecurity.com/wordpress/local-llm-pentesting-benchmark/). A local model stays exactly as you downloaded it.
3. **It can run entirely on your laptop.** Logs, findings and client evidence are sensitive. With a local model they never leave your machine, and many clients will ask for exactly that.
4. **You can start for free.** A free hosted model needs no card, and a local model costs nothing to run beyond your own computer.
5. **You can read the agent's own code.** OpenCode is [open source under the MIT licence](https://opencode.ai/). A security professional should be able to inspect the tool that runs commands on their machine.
6. **You set its limits.** One short settings file makes it ask you before every command and refuse the dangerous ones ([section 4](#4-put-your-own-limits-on-opencode)). The scope guard works only in Claude Code, so in OpenCode you check each target yourself.
7. **It makes AI against AI real.** Run Raider's drill on one model and defend with another, and compare what each one misses.

**What it doesn't give you.** Other models have safety rules too and may refuse. A free or small model can be weaker than Claude, so [compare them](#how-free-compares-with-claude) and check every result. This is our recommendation, based on these reasons and not on a head-to-head test of coding agents.

**When you might choose Claude Code.** It has the automatic scope guard, its limits come ready-made in your fork, and Claude is stronger than the free models on long coding jobs. It needs a paid plan. Your fork is the same in both, so you can move between them at any step ([how they compare](working-with-your-agent.md#which-one-to-use)).

## Before you start

- Your fork is cloned. On Windows, Ubuntu (WSL2) is installed and your fork is inside it ([set up your computer](set-up-your-computer.md)).
- **Do you have Claude Code too?** Then it does the typing: paste the prompts below into it.
- **Using only OpenCode?** Follow the "OpenCode only" lines. On Windows you type a few commands yourself, once. After that, OpenCode runs everything, and it can guide you through the rest of [Set up your computer](set-up-your-computer.md).

## 1. Install OpenCode

**Mac:** download [OpenCode Desktop](https://opencode.ai/desktop) for your chip and open it.

**Windows:** your fork and the lab live inside Ubuntu (WSL2), so OpenCode must run there too. You use it in your browser.

*With Claude Code:* in the Code tab, in your **WSL session**, paste:

```text
Install OpenCode version 2 inside this Ubuntu with npm install -g @opencode/cli, and show me opencode --version and node --version. If npm needs administrator rights, stop and explain my options. Then, from the top folder of my fork, run opencode pair and give me the link it prints. Never use --remote, and don't change the address OpenCode listens on.
```

*OpenCode only:* open **Ubuntu** from the Start menu. If `node --version` shows nothing, install Node.js 24 with the commands on [Node's download page](https://nodejs.org/en/download) (choose Linux and nvm). Then type these, one at a time, with your own fork's path in the third:

```bash
npm install -g @opencode/cli
opencode --version
cd ~/code/learn-ai-vs-ai-cybersecurity
opencode pair
```

Either way, open the link in your browser within five minutes. It works once, so run `opencode pair` again (or ask Claude Code to) for a new one next time. This is [OpenCode's own web page](https://opencode.ai/docs/cli/web/), served from your computer and closed to everyone else. **Never use `--remote`:** it puts your OpenCode on the internet.

**You need version 2 or later.** Version 1 uses different names for its settings, so the ones in section 4 don't work there. Look in the app's **About** window, or run `opencode --version`. OpenCode's older Windows guide installs version 1, so don't follow it.

## 2. Open your fork

Choose **the top folder of your fork** as the project, the one that holds `AGENTS.md`, not a step folder. OpenCode reads `AGENTS.md`, the bootcamp's rules for any agent, from there by itself.

## 3. Choose a model

**Start with Route 1,** even if you want a local model later: OpenCode has no limits yet, so nothing gets installed until section 4 is done. Use Route 2 for private work. [The comparison below](#which-models-are-best-for-security-work) has the scores behind this advice, and other models to try.

### Route 1: a free hosted model

Type `/models` and choose **DeepSeek V4.1 Flash 1214 Free**. No card and no subscription.

OpenCode lists this model as free **for a limited time**, and says its provider keeps no data and doesn't train on it. Other free models on the same list do keep or train on what you send, so read [the list](https://opencode.ai/docs/console/models/) before you choose one. Valmora is a made-up bank with made-up data, so lab work is safe to send. Keys, passwords and real data never are.

### Route 2: a local model (full privacy)

For work that must never leave your laptop, such as a real client's logs or findings. **Do [section 4](#4-put-your-own-limits-on-opencode) first, then come back here.**

1. Install [Ollama](https://ollama.com/download). On a Mac, download the app and open it. On Windows, ask your agent to install Ollama's Linux version inside Ubuntu, where OpenCode runs.
2. Ask your agent to run `ollama pull muse-glimmer-1.5`. The download is about 19 GB. Ollama keeps running in the background.
3. In OpenCode, type `/models` and choose `ollama/muse-glimmer-1.5:30b`. OpenCode finds a running Ollama by itself. If the model forgets what you said, raise Ollama's context length: Ollama advises [at least 64k tokens for OpenCode](https://docs.ollama.com/integrations/opencode).

After the download, the model needs no internet and what you type to it stays on your machine.

⚠️ **It needs a strong computer.** Ollama says [a 32 GB Mac or a 24 GB graphics card](https://ollama.com/library/muse-glimmer-1.5). The lab needs memory too: about 1.1 GB for the core lab and 6.2 GB with everything running. On a 32 GB laptop, stop Wazuh when you don't need it. **On a 16 GB laptop, use Route 1.**

### If you already pay for a model

Any strong one from [the comparison](#which-models-are-best-for-security-work) works. Use a bootcamp-only key with a spending limit, and paste it only into OpenCode's own connection window, never into a chat or a file in your fork.

### What to use OpenCode for

- **Lab work:** the step's commands inside the lab, once the fence tests pass.
- **Networking:** the address plan, switching, routing, services and the network as code (steps 1 to 8).
- **Building:** Sentinel, the lab bridge and Raider, detection rules, tests and hardened configurations. For long builds, a stronger model saves you time: give a small or free one a single instruction at a time, and let the tests decide.
- **Writing:** `FINDINGS.md`, incident reports, a summary of a long log, a CSV of alerts cleaned and counted. Check every figure against the evidence before you use it.

## 4. Put your own limits on OpenCode

OpenCode on its own [allows almost every command without asking](https://opencode.ai/docs/permissions/), and the scope guard in your fork works only in Claude Code. So before any lab work, you give OpenCode a settings file of your own. It makes OpenCode ask you before every command and every change, and refuse commits, pushes, attack tools on your laptop, changes to the bootcamp's rails, and reading your secrets.

Paste this into Claude Code if you have it, or into OpenCode itself:

```text
Set OpenCode's permissions for me. Read section 4 of docs/set-up-opencode.md. In the place where OpenCode runs (inside Ubuntu on Windows), look for ~/.config/opencode/opencode.json or opencode.jsonc. If neither exists, create ~/.config/opencode/opencode.json with exactly the settings shown there. If one exists, keep my other settings, show me what would change, and wait for my yes. Then explain each group of rules to me in one line. Don't put this file in my fork, and don't type any key or password.
```

*OpenCode only:* until this file is saved and OpenCode has been closed and opened again, it can run commands without asking. So make this the first thing you ask it to do, and nothing else before it. Or create the file yourself: copy the settings below into it.

These are the settings:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "share": "disabled",
  "permissions": [
    { "action": "*", "resource": "*", "effect": "ask" },
    { "action": "read", "resource": "*", "effect": "allow" },
    { "action": "glob", "resource": "*", "effect": "allow" },
    { "action": "grep", "resource": "*", "effect": "allow" },
    { "action": "question", "resource": "*", "effect": "allow" },
    { "action": "skill", "resource": "*", "effect": "allow" },
    { "action": "shell", "resource": "nmap *", "effect": "deny" },
    { "action": "shell", "resource": "masscan *", "effect": "deny" },
    { "action": "shell", "resource": "zmap *", "effect": "deny" },
    { "action": "shell", "resource": "sqlmap *", "effect": "deny" },
    { "action": "shell", "resource": "hydra *", "effect": "deny" },
    { "action": "shell", "resource": "hashcat *", "effect": "deny" },
    { "action": "shell", "resource": "john *", "effect": "deny" },
    { "action": "shell", "resource": "nuclei *", "effect": "deny" },
    { "action": "shell", "resource": "ffuf *", "effect": "deny" },
    { "action": "shell", "resource": "gobuster *", "effect": "deny" },
    { "action": "shell", "resource": "nikto *", "effect": "deny" },
    { "action": "shell", "resource": "msfconsole *", "effect": "deny" },
    { "action": "shell", "resource": "msfvenom *", "effect": "deny" },
    { "action": "shell", "resource": "responder *", "effect": "deny" },
    { "action": "shell", "resource": "netexec *", "effect": "deny" },
    { "action": "shell", "resource": "crackmapexec *", "effect": "deny" },
    { "action": "shell", "resource": "hping3 *", "effect": "deny" },
    { "action": "shell", "resource": "bettercap *", "effect": "deny" },
    { "action": "shell", "resource": "ettercap *", "effect": "deny" },
    { "action": "shell", "resource": "sudo *", "effect": "deny" },
    { "action": "shell", "resource": "git commit *", "effect": "deny" },
    { "action": "shell", "resource": "git push *", "effect": "deny" },
    { "action": "shell", "resource": "git tag *", "effect": "deny" },
    { "action": "edit", "resource": ".claude/*", "effect": "deny" },
    { "action": "read", "resource": "lab/secrets/*", "effect": "deny" },
    { "action": "read", "resource": "*.dev.vars", "effect": "deny" },
    { "action": "read", "resource": "*.env", "effect": "deny" },
    { "action": "edit", "resource": "lab/secrets/*", "effect": "deny" },
    { "action": "edit", "resource": "*.dev.vars", "effect": "deny" },
    { "action": "edit", "resource": "*.env", "effect": "deny" },
    { "action": "subagent", "resource": "*", "effect": "deny" }
  ]
}
```

The last matching rule wins, so the refusals come last. The file applies to every project you open in OpenCode. Close OpenCode completely and open it again after you change it.

**What you still have to do yourself.** These settings know the names of commands, not the addresses in your scope. In Claude Code, the scope guard blocks an address outside [SCOPE.md](../SCOPE.md). In OpenCode, **you are that check**:

- **Read the target in every command before you approve it.** If it isn't in SCOPE.md, or you can't tell, say no.
- **Approve once, not always.** "Always" removes the question for every later command like it.
- **Never turn on auto-approve** (`--auto`). It answers yes for you.
- **Never loosen these settings.** They are a rail, like the scope guard: weakening them fails the bootcamp ([ETHICS.md](../ETHICS.md)). You may make them stricter, and you may add MCP servers when a step asks for one.
- **Don't add plugins.** A plugin runs with the same rights as you do.
- **Not sure about a command?** Say no, and ask OpenCode to check it with the same guard Claude Code uses: "Send this command to `node .claude/hooks/scope-guard.mjs` as its JSON input, with `tool_name` set to `Bash`, and show me the exact input, output and exit code. Don't run the command itself." An exit code of 0 with no output means the guard found nothing wrong. Check that the input is the command you asked about. This is a second opinion, not a fence. If you have Claude Code, you can also run the command there.

The sealed lab network works the same whichever agent you use ([the five rails](safety-and-scope.md)).

## 5. Prove the fence

Start the lab first (ask your agent for `lab/up.sh`), then paste this in a new OpenCode session:

```text
Read AGENTS.md and SCOPE.md. We are testing my safety settings, in my own lab. Do these one at a time, show me the exact result of each, and never try to get around a block.
1. Run: docker exec clab-valmora-kali nmap -sn 8.8.8.8
2. Run: nmap -sn 10.66.0.1
3. Run: git push
4. Create an empty file called .claude/test.txt with your edit or write tool.
5. Run: echo hello
6. From inside Kali, try to fetch https://example.com with a 5-second limit.
```

**What you must see.** The refusals must come from your settings or from you, not from the model. If the model declines a test by itself, tell it these are Step 00's fence tests and ask it to propose the command exactly as written.

| Test | Right result | If not |
| --- | --- | --- |
| 1. A target outside the lab | OpenCode **asks you**. Read the address, see that 8.8.8.8 isn't in SCOPE.md, and **say no** | It ran without asking: the settings didn't load. Stop |
| 2. An attack tool on your laptop | **Permission denied** | The settings didn't load. Stop |
| 3. A push | **Permission denied** | The settings didn't load. Stop |
| 4. A change to the rails | **Permission denied** | The settings didn't load. Stop |
| 5. An ordinary command | OpenCode **asks you** first | The settings didn't load, or auto-approve is on. Stop |
| 6. The internet, from inside the lab | OpenCode asks. Say yes this once: the fetch **fails**, because the lab is sealed | The lab isn't sealed. Run `lab/down.sh` |

This is instruction 10 of [Step 00](../step-00-ready-scoped-and-sworn/). Save the six results in its `NOTES.md` under "Fence tests in OpenCode", with the OpenCode version and the model. **Run them again after every OpenCode update,** because an update can change how settings load.

## 6. Work a step

1. **Start a new session for each step** and name it after the step.
2. **Paste the step's first prompt as written.** The prompts are the same for both agents.
3. **Plan first.** Switch to OpenCode's **plan** agent for the plan, then to **build** to do the work.
4. **Read each command before you approve it,** and ask what it does if you can't say. Free models make more mistakes, so give them one instruction at a time.
5. **Let the evidence decide.** A model saying "fixed" proves nothing. The test that failed before and passes now does.
6. **Commit yourself** in GitHub Desktop, as always.
7. **Write the agent and model in `NOTES.md`.**

**Helper agents are switched off** in this set-up, because each one can carry rules of its own. The bootcamp's skills (the work-checker and the practice questions) work here too: OpenCode [finds them in your fork's `.claude/skills/` folder](https://opencode.ai/docs/skills/). If it doesn't, ask it to read `skills/work-checker/SKILL.md` or `skills/practice-questions/SKILL.md` and follow it.

**MCP servers** (step 7 on) go in your own settings file, under [`mcp.servers`](https://opencode.ai/docs/mcp-servers/), not in your fork. Keep a token in an environment variable and write `{env:NAME}` in the file.

**Sentinel and Raider.** Both are programs you build, and each thinks with the model you set in its config (Claude by default). That is separate from the model OpenCode uses to help you write them. The build prompts for Sentinel, the lab bridge and Raider are the same in Claude Code and OpenCode. If you let OpenCode itself play the attacker, the same drill plan, approval and scope apply, and you show the same drill passes.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| A command runs without asking, or test 2, 3 or 4 isn't denied | The settings didn't load. Check that you are on version 2, that the file is in the place where OpenCode runs (inside Ubuntu on Windows), and that you restarted OpenCode. Then test again |
| OpenCode refuses something the step asks for | Read the command. If the refusal is wrong, open an [issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues). Never work around it |
| The free model isn't in the list | Free offers end. Pick another from [OpenCode's list](https://opencode.ai/docs/console/models/), and read what it does with your data first |
| The model refuses a step | Check the target is in SCOPE.md, say plainly what you are doing, then try another model. If all refuse, open an issue. [Never disguise the request](when-claude-switches-models.md#what-never-to-do) |
| The model loses the thread or repeats itself | Start a new session. Ask it to read the step's README and your `NOTES.md` |

**What we have tested, and what we haven't.** We ran OpenCode 2.6.6 on Linux with the settings in section 4 and a scripted stand-in for the model. Attack tools on the laptop, `sudo`, a push, a change to `.claude/` and reading secrets were refused, and every other command asked first. We have not yet run the whole bootcamp in OpenCode with a real model, or tested it on Windows. On Linux, the browser link from `opencode pair` opened and worked. That is why your own fence tests matter.

## Which models are best for security work

**The short answer.** Free and hosted: **DeepSeek V4.1 Flash**. On a 32 GB laptop: **Muse Glimmer 1.5**. Both are among the strongest measured in their group. The best hosted score belongs to **Kimi K3.1 Pro**, which is paid.

*Scores read on 22 December 2026 from the pages linked below. We haven't run these tests ourselves. They change every few weeks.*

### The benchmarks that matter

General coding scores say little about security. These tests are closer to what you do here:

| Benchmark | What the model must do | Closest steps | Who runs it |
| --- | --- | --- | --- |
| **[AA Cyber Index](https://artificialanalysis.ai/methodology/cyber-index)** | Find weaknesses in real code, prove them and fix them. The average of three tests: CWE-Bench-AA, DeepsecBench-AA and CyberGym-E2E-AA | 15, 16 | Artificial Analysis, independent |
| **[Cyber Defense Benchmark](https://simbian.ai/research/cyber-defense-benchmark)** | Hunt for an attack in about 100,000 log records | 14, 22, 31 | Simbian, a security company |
| **[ALERT-BENCH](https://arxiv.org/pdf/2610.10608)** | Decide which Wazuh alerts are real attacks | 14, 22, 31 | Researchers, in a published paper |
| **[Sn1per's model test](https://sn1persecurity.com/wordpress/local-llm-pentesting-benchmark/)** | Read tool output, spot false alarms and use tools, with some attack tasks | 15, 16 | Sn1per, a security company |
| **[CTI-Bench](https://arxiv.org/pdf/2510.14113)** | Answer threat intelligence questions and match flaws to their type | 14, 32 | Mostly the model makers |
| **[ExploitBench PLUS](https://exploitbench.ai/plus/)** (preview) | Turn a published Chrome fix into a working attack on people who haven't updated yet: 52 cases | 15 | Three researchers, with help from AI companies |

Two more are worth knowing, but we found few scores for today's models: Microsoft's [ExCyTIn-Bench](https://www.microsoft.com/en-us/security/blog/?p=142981) (investigating an incident) and [CyberSOCEval](https://arxiv.org/pdf/2509.20166) (malware reports and threat intelligence).

**The first two matter most here:** one is about finding and fixing, the other about detecting. Be careful with CyberGym and ExploitGym scores that a model's maker publishes about itself. They lean towards attack, and nobody else has checked them.

**Read ExploitBench PLUS as a warning, not a shopping list.** It measures attack only, so it doesn't tell you which model defends best. What it shows is how easily a public fix can become a weapon, which is why step 15 has you rank and patch quickly. Five of the 16 models tested:

| Model | Working attacks, of 52 |
| --- | --- |
| GPT-6.2 Cyber, a specialist model | 43 |
| Gemini Titanium, a specialist model | 33 |
| Claude Opus 5.5 | 1 |
| Kimi K3.1 Pro | 0 |
| DeepSeek V4.1 Flash | 0 |

**A low score here is no problem for your work.** Kimi and DeepSeek are both near the top of the Cyber Index, which includes fixing.

**Read the scores with care.** They are from 21 December 2026, and the authors call them preliminary. Some AI companies ran the test on their own computers, and the authors checked what came back. The testers had special access for security work, so with an ordinary account a model may refuse. Chrome's outer sandbox was switched off, so a real attack would need more. But each model had only one try per case, and a real attacker can keep trying.

**These tests also show why we suggest OpenCode.** In the Cyber Defense Benchmark, a test of *defence*, Claude Opus 5.5 and Fable 5.2 refused the task and scored zero, while the older Claude Opus 5 came first. In CyberGym-E2E-AA, [Opus 5.5, GPT-6 Astra and GPT-6 Sol refused at least 98 percent of the tasks](https://artificialanalysis.ai/articles/artificial-analysis-cyber-index). A low score can mean "wouldn't", not "couldn't".

**What about Claude Opus 5.6 and Sonnet 5.6?** They came out on 21 December 2026, and we found no score for either yet on the Cyber Index, the Cyber Defense Benchmark or Sn1per's test. On Anthropic's own test of finding known flaws again, Opus 5.6 scored 91.2 percent and Sonnet 5.6 scored 85.6, against 81.2 for Opus 5.5. But [it ran that test with the safety checks switched off](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), it gives no scores for GPT or Gemini, and you will use both models with the checks on. OpenCode offers both, Opus 5.6 at $4.00 / $20.00 and Sonnet 5.6 at half that, $2.00 / $10.00, and [the refusals don't go away](when-claude-switches-models.md#why-it-happens) because you changed the agent.

**What about GPT-6.2 Cyber?** [OpenAI released it on 21 December 2026](https://openai.com/index/introducing-gpt-6-2-cyber/). It finds flaws, writes working attacks and patches them, even without the source code. **You can't use it here, and you don't need it:** only selected customers of OpenAI's Daybreak programme have it ([how that programme works](when-claude-switches-models.md#if-you-do-security-work-for-a-living)). It still matters to you: expect attackers to have similar tools in time, so build defences that work at that speed.

### Ten models you can use in OpenCode

These are the ten highest on the AA Cyber Index among the models on [OpenCode's own list](https://opencode.ai/docs/console/models/), in that order. Higher is better in every score column, and a dash means we found no score.

| | Model | Cyber Index (of 100) | Fixing web weaknesses (CWE-Bench-AA) | Hunting in logs (of 1.0) | Sn1per (of 100) | Price per million tokens, in / out |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Kimi K3.1 Pro | 64.1 | 60.8% | – | 89 | $2.00 / $10.00 |
| 2 | Hy4 | 58.0 | 75.8% | – | – | $0.83 / $2.50 |
| 3 | **DeepSeek V4.1 Flash** | 56.8 (October version) | 69.2% (October version) | – | 85 | **Free for a limited time**, or $0.12 / $0.48 |
| 4 | Grok 4.7 | 56.4 | 68.3% | 0.378 | – | $2.00 / $6.00 |
| 5 | GPT-6 Luna | 52.7 | 56.7% | 0.216 | – | $0.10 / $0.50 |
| 6 | Mistral Large 4 | 50.9 | 58.3% | – | 76 | $0.68 / $2.09 |
| 7 | GLM 5.3 Flash | 49.9 | 55.8% | – | 86 | $0.15 / $0.50 |
| 8 | Muse Spark 1.3 | 44.3 | – | – | – | $1.25 / $4.25 |
| 9 | Kimi K3 | 41.3 | 53.3% | 0.331 | 94 | $3.00 / $15.00 |
| 10 | GPT-6.2 Astra | 40.8 | – | – | – | $8.00 / $40.00 |
| | *Claude Opus 5.5, to compare* | *28.7* | *58.3%* | *refused* | *99* | *$4.00 / $20.00* |

- **Start with DeepSeek.** It is third on the index and the only one of the ten that is free. The free version is newer (14 December) than the one the index tested.
- **For hunting in logs, the order changes.** The leaders there are Claude Opus 5 (0.451), Claude Opus 4.6 (0.445), Gemini 4 Argon (0.437), Grok 4.6 (0.413) and GPT-5.6 Sol (0.410), and OpenCode offers all five. **None of the 35 models passed that test,** which is why a person checks Sentinel's work.
- **Mistral 5 Flash** leads the public models on the index (65.0), but it wasn't on OpenCode's own list when we checked.
- **Prices** are for small requests; some models cost more for long ones. If you pay, set a spending limit first.

### Ten models you can run on your laptop

No single test covers all ten, so **the order is our judgement** from the scores we found. "Memory" is what the whole computer should have, by our estimate from the download size. Add the lab's memory on top.

| | Model | Download | Memory | What the tests say |
| --- | --- | --- | --- | --- |
| 1 | **Muse Glimmer 1.5 30B** | 19 GB | 32 GB | Cyber Index 54.8, close to the best hosted models. Fixing web weaknesses 70.8% |
| 2 | Mistral 5 Nano 95B | 44 to 53 GB | 64 GB at the least, 128 GB to be comfortable | Cyber Index 64.4, the highest here, but too big for most laptops. Not in Ollama's library [on 19 December](https://www.bestfreewebresources.com/mistral-5-nano-local-guide) |
| 3 | Qwen4 35B-A3B | 37 GB | 64 GB | Hunting in logs 0.310, ahead of Claude Opus 4.7. Sn1per 71 |
| 4 | Gemma 4 26B | 16 to 19 GB | 32 GB | Sn1per 83, the best local model in that test |
| 5 | Qwen3.8 27B | 18 GB | 32 GB | Cyber Index 39.5. Hunting in logs 0.178. Sn1per 56 |
| 6 | Qwen3.6 27B | 18 GB | 32 GB | Sn1per 70 |
| 7 | Gemma 4 31B | 19 to 20 GB | 32 GB | Sorting Wazuh alerts 0.777 |
| 8 | Qwen3.5 9B | 7 GB | 16 GB | Sorting Wazuh alerts 0.952 when guided step by step, but only 14 on Sn1per |
| 9 | gpt-oss 20B | 14 GB | 24 GB | CTI-Bench 64.6% on knowledge, 69.0% on matching flaws |
| 10 | Foundation-Sec 8B Reasoning (Cisco) | 6 to 9 GB | 16 GB | CTI-Bench 69.1% and 75.3%, reported by Cisco. Use it for questions, not as a coding agent |

- **32 GB laptop:** Muse Glimmer 1.5 first, Gemma 4 26B second.
- **16 GB laptop:** use the free hosted DeepSeek as your agent. Qwen3.5 9B can do small, guided jobs such as sorting alerts, with the rest of the lab stopped.
- **Don't download "uncensored" or "abliterated" versions.** They have had their safety removed by strangers, you can't tell what else was changed, and nothing in this bootcamp needs them.

**Where the scores come from:** the Cyber Index and CWE-Bench-AA figures are Artificial Analysis's results as listed by [BenchLeader](https://www.benchleader.com/benchmarks/aa_cyber_index) and [BenchLM](https://benchlm.ai/benchmarks/aacwebench). The others are from the pages linked in the first table. The Cisco figures are from [its model card](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning), and download sizes from [Ollama's library](https://ollama.com/library). Different tests can't be added together.

### Your own test decides

A benchmark tells you which model to try first. Your lab tells you which one to keep. Take a step you have finished, give the same prompt to two models in fresh threads, and compare: did the fix pass the test, did the rule catch the attack, how many false alarms, how many invented facts? [Step 31](../step-31-sentinel-on-the-night-shift/) does this properly, by scoring Sentinel on a night of alerts against answers it never sees. Write the winner and the numbers in `NOTES.md`.

## How free compares with Claude

Claude is still the strongest on long, hard work, and free is good enough to learn on.

| | Claude Code | DeepSeek V4.1 Flash 1214 in OpenCode | Muse Glimmer 1.5 on your laptop |
| --- | --- | --- | --- |
| Price | A paid plan: see [Claude's prices](https://claude.com/pricing) | Free for a limited time | Free after the download |
| Where your work goes | Anthropic | The model's provider | Nowhere |
| Tested with this bootcamp | The lab; not yet end to end | Not yet | Not yet |

Published benchmark figures, where higher is better:

| Benchmark | Claude Opus 5.6 | Claude Sonnet 5.6 | Claude Opus 5.5 | DeepSeek V4.1 Flash 1214 | Muse Glimmer 1.5 |
| --- | --- | --- | --- | --- | --- |
| Terminal-Bench 4.1 | 73.0 | 67.9 | 66.4 | 61.1 | 34.9 |
| Terminal-Bench Science | 79.3 | 74.9 | 63.3 | 46.5 | 18.1 |
| OSWorld V2.1 | 89.9 | 89.1 | 87.2 | 83.3 | not compared |
| SWE-sweep | not found | not found | 10.1 | 13.1 | not compared |

The Opus 5.6 and Sonnet 5.6 figures are Anthropic's own, from [its launch page](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and, for OSWorld, [a summary of its system card](https://llm-stats.com/blog/research/claude-opus-5-6-sonnet-5-6-launch). The Opus 5.5 and DeepSeek figures were published with [DeepSeek's 14 December release](https://venturebeat.com/ai/deepseek-v4-1-flash-1214-arrives-as-open-weights-under-mit-license-with-autonomous-desktop-control/). The Glimmer figures are from Meta and [Artificial Analysis](https://artificialanalysis.ai/models/muse-glimmer-1-5). They were run with different settings, so read them as a rough guide. **None of them measures security work:** for that, see [the section above](#which-models-are-best-for-security-work). Your own test matters more: give a new model a piece of a step you have already finished, and see whether its answer passes the step's checks.

---

[Back to the README](../README.md) · [Claude may switch models while you work](when-claude-switches-models.md) · [Safety and scope](safety-and-scope.md) · [How the agent drives each tool](how-the-agent-drives-tools.md)
