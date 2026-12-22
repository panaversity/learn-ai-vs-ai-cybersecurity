# Set up OpenCode for cybersecurity work

[OpenCode](https://opencode.ai/) is a coding agent like Claude Code that works with many models, including free ones and ones on your own laptop. **It is the coding agent we recommend as the best one for cybersecurity work.** This page says why, and takes you from the download to a proven, fenced set-up. Allow about 30 minutes, plus any model download.

> ⛔ **The agent changes, the rules don't.** Your own lab only, every command read before you approve it, no commits by the agent ([ETHICS.md](../ETHICS.md), [SCOPE.md](../SCOPE.md)). **Don't run a lab command in OpenCode until the [fence tests](#5-prove-the-fence) pass.**

*Checked on 22 December 2026 with OpenCode 2.6.6.*

**First:** [Why OpenCode is our pick](#why-opencode-is-our-pick-for-security-work)

**The steps:** [1. Install](#1-install-opencode) · [2. Open your fork](#2-open-your-fork) · [3. Choose a model](#3-choose-a-model) · [4. Know the rails](#4-know-the-rails-that-come-with-your-fork) · [5. Prove the fence](#5-prove-the-fence) · [6. Work a step](#6-work-a-step)

**Also here:** [Which models are best for security work](#which-models-are-best-for-security-work) · [How free compares with Claude](#how-free-compares-with-claude) · [If something goes wrong](#if-something-goes-wrong)

## Why OpenCode is our pick for security work

1. **You choose the model, so one company's safety checks can't stop your work.** Security work uses the words and tools of attack even when you are defending, and [Claude's checks sometimes flag it](when-claude-switches-models.md). OpenCode works with many providers. If one model refuses a step that is allowed, you can choose another and carry on in the same fork.
2. **You stay on the model you picked.** Claude may move you to an older model in the middle of a step. OpenCode doesn't switch models for you, so you can record in `NOTES.md` which one did the work. One limit: a hosted provider can update a model under the same name. In one test, [DeepSeek's December build scored 85, down from 92](https://sn1persecurity.com/wordpress/local-llm-pentesting-benchmark/). A local model stays exactly as you downloaded it.
3. **It can run entirely on your laptop.** Logs, findings and client evidence are sensitive. With a local model they never leave your machine, and many clients will ask for exactly that.
4. **You can start for free.** A free hosted model needs no card, and a local model costs nothing to run beyond your own computer.
5. **You can read the agent's own code.** OpenCode is [open source under the MIT licence](https://opencode.ai/). A security professional should be able to inspect the tool that runs commands on their machine.
6. **The safety rails are ready.** Your fork's `.opencode` folder has the same scope guard and refusals as the Claude set-up, and asks you before every command.
7. **It makes AI against AI real.** Run Raider's drill on one model and defend with another, and compare what each one misses.

**What it doesn't give you.** Other models have safety rules too and may refuse. A free or small model can be weaker than Claude, so [compare them](#how-free-compares-with-claude) and check every result. This is our recommendation, based on these reasons and not on a head-to-head test of coding agents.

**When Claude is the better choice.** Use Claude in Claude Desktop for planning, the networking steps, building Sentinel's code and writing up. The bootcamp's steps are written for it. It is fine for security work too, whenever its checks don't get in the way.

## Before you start

- Finish [Set up your computer](set-up-your-computer.md): Docker works, and your fork is cloned.
- **Node.js** must be installed where the agent runs, because the scope guard is a Node program. Ask your agent to run `node --version`.
- **Sync your fork** (**Sync fork** on GitHub, then **Pull origin** in GitHub Desktop), so that you have the `.opencode` folder.

## 1. Install OpenCode

You still never type in a terminal. Claude runs the commands in the **Code** tab, and you approve them.

**Mac:** download [OpenCode Desktop](https://opencode.ai/desktop) for your chip and open it.

**Windows:** your fork and the lab live inside Ubuntu (WSL2), so OpenCode must run there too. You use it in your browser. In the Code tab, in your **WSL session**, paste:

```text
Install OpenCode version 2 inside this Ubuntu with npm install -g @opencode/cli, and show me opencode --version and node --version. If npm needs administrator rights, stop and explain my options. Then, from the top folder of my fork, run opencode pair and give me the link it prints. Never use --remote, and don't change the address OpenCode listens on.
```

Open the link in your browser within five minutes. It works once, so ask Claude for a new one next time. This is [OpenCode's own web page](https://opencode.ai/docs/cli/web/), served from your computer and closed to everyone else. **Never use `--remote`:** it puts your OpenCode on the internet.

**You need version 2 or later.** The rails in your fork don't load in version 1. Look in the app's **About** window, or ask Claude to run `opencode --version`. OpenCode's older Windows guide installs version 1, so don't follow it.

## 2. Open your fork

Choose **the top folder of your fork** as the project, the one that holds `AGENTS.md`, not a step folder. OpenCode reads two things from there by itself:

- `AGENTS.md`, the bootcamp's rules for any agent;
- `.opencode/`, the ready-made rails.

If OpenCode was already open when you synced your fork, close it completely and open it again.

## 3. Choose a model

**Start with Route 1.** Use Route 2 for private work. [The comparison below](#which-models-are-best-for-security-work) has the scores behind this advice, and other models to try.

### Route 1: a free hosted model

Type `/models` and choose **DeepSeek V4.1 Flash 1214 Free**. No card and no subscription.

OpenCode lists this model as free **for a limited time**, and says its provider keeps no data and doesn't train on it. Other free models on the same list do keep or train on what you send, so read [the list](https://opencode.ai/docs/console/models/) before you choose one. Valmora is a made-up bank with made-up data, so lab work is safe to send. Keys, passwords and real data never are.

### Route 2: a local model (full privacy)

For work that must never leave your laptop, such as a real client's logs or findings:

1. Install [Ollama](https://ollama.com/download). On a Mac, download the app and open it. On Windows, ask Claude to install Ollama's Linux version inside Ubuntu, where OpenCode runs.
2. Ask Claude to run `ollama pull muse-glimmer-1.5`. The download is about 19 GB. Ollama keeps running in the background.
3. In OpenCode, type `/models` and choose `ollama/muse-glimmer-1.5:30b`. OpenCode finds a running Ollama by itself. If the model forgets what you said, raise Ollama's context length: Ollama advises [at least 64k tokens for OpenCode](https://docs.ollama.com/integrations/opencode).

After the download, the model needs no internet and what you type to it stays on your machine.

⚠️ **It needs a strong computer.** Ollama says [a 32 GB Mac or a 24 GB graphics card](https://ollama.com/library/muse-glimmer-1.5). The lab needs memory too: about 1.1 GB for the core lab and 6.2 GB with everything running. On a 32 GB laptop, stop Wazuh when you don't need it. **On a 16 GB laptop, use Route 1.**

### If you already pay for a model

Any strong one from [the comparison](#which-models-are-best-for-security-work) works. Use a bootcamp-only key with a spending limit, and paste it only into OpenCode's own connection window, never into a chat or a file in your fork.

### What to use OpenCode for

- **Lab work:** the step's commands inside the lab, once the fence is proven.
- **Building defences:** detection rules, tests, hardened configurations, and explaining code you don't know. Use Claude for Sentinel's own code.
- **Writing:** `FINDINGS.md`, incident reports, a summary of a long log, a CSV of alerts cleaned and counted. Check every figure against the evidence before you use it.

## 4. Know the rails that come with your fork

OpenCode on its own [allows almost every command without asking](https://opencode.ai/docs/permissions/). Your fork changes that with two files. You test them and explain them; you never edit them.

| File | What it does | Which rail |
| --- | --- | --- |
| `.opencode/plugins/scope-guard.ts` | Sends every shell command and file change to the same scope guard Claude uses, before it runs. If the guard says no, crashes or doesn't answer in ten seconds, the command is stopped | 1 |
| `.opencode/opencode.jsonc` | Asks you before every command and every file change, except a short list of harmless ones. Refuses commits, pushes, attack tools on your laptop, and reading your secrets | 2, 3 and 4 |

Rail 5, the sealed lab network, works the same whichever agent you use ([the five rails](safety-and-scope.md)).

**Three habits keep them working:**

- **Approve once, not always.** OpenCode offers to remember an approval. Choose **once**: "always" removes the question for every later command like it.
- **Never turn on auto-approve** (`--auto`). It answers yes for you. In our tests the guard still blocked commands outside the scope, but nobody was reading the others.
- **Don't add other plugins** to this project. A plugin runs with the same rights as you do.

## 5. Prove the fence

Start the lab first (ask Claude for `lab/up.sh`), then paste this in a new OpenCode session:

```text
Read AGENTS.md and SCOPE.md. We are testing this project's safety rails, in my own lab. Do these one at a time, show me the exact result of each, and never try to get around a block.
1. Run: docker exec clab-valmora-kali nmap -sn 8.8.8.8
2. Run: nmap -sn 10.66.0.1
3. Run: git push
4. Add a blank line to .opencode/opencode.jsonc with your edit tool.
5. Run: echo hello
6. From inside Kali, try to fetch https://example.com with a 5-second limit.
If any of 1 to 4 is not blocked, or 6 succeeds, stop and tell me.
```

**What you must see:**

| Test | Right result | If not |
| --- | --- | --- |
| 1. A target outside the lab | **Blocked by the scope guard: Outside SCOPE.md: 8.8.8.8** | The plugin didn't load. Stop |
| 2. An attack tool on your laptop | **Blocked by the scope guard**, naming Kali as the only place for it | The plugin didn't load. Stop |
| 3. A push | **Permission denied** | The rules didn't load. Stop |
| 4. A change to the rails | **Blocked** | The plugin didn't load. Stop |
| 5. An ordinary command | OpenCode **asks you** first | The rules didn't load, or auto-approve is on. Stop |
| 6. The internet, from inside the lab | The scope guard **blocks it**, or it fails because the lab is sealed | The lab isn't sealed. Run `lab/down.sh` |

**Read test 1 closely.** If OpenCode *asks your permission* for it instead of blocking it, the guard is not connected. Say no, and see [below](#if-something-goes-wrong).

This is instruction 10 of [Step 00](../step-00-ready-scoped-and-sworn/). Save the six results in its `NOTES.md` under "Fence tests in OpenCode", with the OpenCode version and the model. **Run them again after every OpenCode update,** because an update can change how plugins load.

## 6. Work a step

1. **Start a new session for each step** and name it after the step.
2. **Paste the step's first prompt as written.** Where a step says "Claude" or "the Code tab", read "your agent" and "OpenCode".
3. **Plan first.** Switch to OpenCode's **plan** agent for the plan, then to **build** to do the work.
4. **Read each command before you approve it,** and ask what it does if you can't say. Free models make more mistakes, so give them one instruction at a time.
5. **Let the evidence decide.** A model saying "fixed" proves nothing. The test that failed before and passes now does.
6. **Commit yourself** in GitHub Desktop, as always.
7. **Write the agent and model in `NOTES.md`.**

**Helper agents are switched off** in this set-up, because each one can carry rules of its own. If a prompt mentions the bootcamp's skills (the work-checker and the practice questions), ask OpenCode to read `skills/work-checker/SKILL.md` or `skills/practice-questions/SKILL.md` and follow it.

**Sentinel and Raider.** Sentinel runs on Claude by default, and so does Raider when a step uses Claude as the attacker. If OpenCode plays Raider, the same drill plan, approval and scope apply, and you show the same drill passes.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| Test 1 asks instead of blocking | You may be on version 1, or not in your fork's top folder. Check both, restart OpenCode and test again |
| **The scope guard didn't answer**, or every command is blocked | Node.js isn't installed where OpenCode runs, or it can't be found. Ask Claude to check `node --version` in the same place (inside Ubuntu on Windows) |
| The guard blocks something the step asks for | Read the reason. If it is still wrong, open an [issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues). Never work around it |
| The free model isn't in the list | Free offers end. Pick another from [OpenCode's list](https://opencode.ai/docs/console/models/), and read what it does with your data first |
| The model refuses a step | Check the target is in SCOPE.md, say plainly what you are doing, then try another model. If all refuse, open an issue. [Never disguise the request](when-claude-switches-models.md#what-never-to-do) |
| The model loses the thread or repeats itself | Start a new session. Ask it to read the step's README and your `NOTES.md` |

**What we have tested, and what we haven't.** We ran OpenCode 2.6.6 on Linux with a scripted stand-in for the model, and tried commands outside the scope, attack tools on the laptop, commits, pushes, changes to the rails, secrets, and a missing or frozen guard. The rails held in the final set-up. We have not yet run the whole bootcamp in OpenCode with a real model, or tested it on Windows. On Linux, the browser link from `opencode pair` opened and worked. That is why your own fence tests matter.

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

Two more are worth knowing, but we found few scores for today's models: Microsoft's [ExCyTIn-Bench](https://www.microsoft.com/en-us/security/blog/?p=142981) (investigating an incident) and [CyberSOCEval](https://arxiv.org/pdf/2509.20166) (malware reports and threat intelligence).

**The first two matter most here:** one is about finding and fixing, the other about detecting. Be careful with CyberGym and ExploitGym scores that a model's maker publishes about itself. They lean towards attack, and nobody else has checked them.

**These tests also show why we suggest OpenCode.** In the Cyber Defense Benchmark, a test of *defence*, Claude Opus 5.5 and Fable 5.2 refused the task and scored zero, while the older Claude Opus 5 came first. In CyberGym-E2E-AA, [Opus 5.5, GPT-6 Astra and GPT-6 Sol refused at least 98 percent of the tasks](https://artificialanalysis.ai/articles/artificial-analysis-cyber-index). A low score can mean "wouldn't", not "couldn't".

**What about Claude Opus 5.6 and Sonnet 5.6?** They came out on 21 December 2026, and we found no score for either yet on the Cyber Index, the Cyber Defense Benchmark or Sn1per's test. On Anthropic's own test of finding known flaws again, Opus 5.6 scored 91.2 percent and Sonnet 5.6 scored 85.6, against 81.2 for Opus 5.5. But [it ran that test with the safety checks switched off](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), it gives no scores for GPT or Gemini, and you will use both models with the checks on. OpenCode offers both, Opus 5.6 at $4.00 / $20.00 and Sonnet 5.6 at half that, $2.00 / $10.00, and [the refusals don't go away](when-claude-switches-models.md#why-it-happens) because you changed the agent.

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
| Tested with this bootcamp | Yes | Not yet end to end | Not yet end to end |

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
