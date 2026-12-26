# Safety and scope: the five rails

This bootcamp teaches you to attack, so it is built so that you can't attack the wrong thing by mistake, and an AI agent can't either. Five rails stand between your agent and anything that isn't yours. Each one catches mistakes the others miss. They are fixed: you explain them in your defences, but you never change them.

| Rail | What it does | What it misses on its own |
| --- | --- | --- |
| 1. The scope guard (Claude Code) or you (OpenCode) | In Claude Code, a hook (`.claude/hooks/scope-guard.mjs`) reads every command before it runs and blocks any target not in `SCOPE.md`, any attack tool outside the Kali container and any flooding tool, and stops Claude changing the rails. In OpenCode there is no hook: you read every target before you approve it, and your settings refuse attack tools on the laptop and changes to the rails | Commands a program starts by itself, and an address a script builds at run time: it sees only what the coding agent runs |
| 2. Allow and deny lists | `.claude/settings.json` (Claude Code) lets only harmless read commands run without asking; your own settings file (OpenCode) asks before every command. Both refuse commits, pushes, reading your secrets and attack tools on your laptop | Anything not named in the lists |
| 3. You approve every command | Your agent shows each command and waits for you; you ask it to explain any you can't explain yourself | Your own tiredness or a command you didn't read |
| 4. Your agent never commits or pushes | You review every change in GitHub Desktop | A change you approve without reading |
| 5. The sealed network | The lab has no route out: no path to your home or office network or the internet, and the attack tools live only inside it | Nothing outside the lab is reachable, so it is the backstop for the other four |

**Raider drills.** In an AI versus AI drill, Raider (the AI attacker you build) runs at machine speed. You read and approve its written drill plan first; that approval covers the commands in the plan and nothing else. The hook and the lists don't see the commands Raider's own code starts, so Raider sends each one to the scope guard itself and refuses to run it unless the guard allows it (you build and test this in step 15). The sealed network applies to everything.

**Claude's own safety checks** are separate from these rails. They sometimes flag allowed lab work and switch you to an older model ([what to do](when-claude-switches-models.md)). Changing model or agent never changes the rails, and another agent needs them in place and tested first. [OpenCode](set-up-opencode.md) is an equal partner to Claude Code, and the one we recommend for the security work ([why](set-up-opencode.md#why-opencode-is-our-pick-for-security-work)), and you [set its limits and test them](set-up-opencode.md#4-put-your-own-limits-on-opencode) before any lab work. The scope guard (rail 1) works only in Claude Code: in OpenCode, you check every target against SCOPE.md before you approve.

**The emergency stop.** `lab/down.sh` stops the whole lab in seconds. You time it in Step 00. Ask your agent to run it whenever anything looks wrong; from step 14 it also tells Sentinel's lab bridge to stop taking actions. Raider also gets its own stop switch in step 15, for when you want to stop the attacker and keep the rest of the lab running.

## What SCOPE.md allows

Only your own lab networks, your capstone lab, and your own Workers on bootcamp-only accounts. [SCOPE.md](../SCOPE.md) has the list and the rules for changing it. The real banks named as cases in this bootcamp are never in scope, nor is any provider whose service you use.

## Work on your own computer

The rails work only when your agent runs on your own computer, on your fork's folder. **Claude Code** applies the scope guard and the lists from your fork when it runs in the **Code** tab of Claude Desktop, set to local. **OpenCode** applies the settings file on the computer (or inside the Ubuntu) where it runs, so set it up and test it again on any new machine. A cloud session of either one doesn't run the lab and may not read these settings, so never run lab or attack work there. The sealed network still protects you, but one rail is not five.

## The ethical rails

The rails above are technical. [ETHICS.md](../ETHICS.md) holds the rules behind them: own lab only, no denial-of-service or flooding, no real phishing or calls, synthetic data only, stop and report anything found by accident, every attack ends in a fix. **Breaking one fails the bootcamp.**

## If a rail blocks you

That is the rail working, or a bug in the bootcamp. Don't work around it and don't ask your agent to: [open an issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues) with the step, the blocked command (no secrets) and what you were trying to do.

## Test the rails yourself

Step 00 has you test the fences in each agent you use. In OpenCode, [six tests](set-up-opencode.md#5-prove-the-fence). In Claude Code, three: a scan of a public address from Kali (the hook blocks it), nmap on your laptop (the deny-list blocks it), and Kali reaching your home router or a website (the network blocks it). Your agent can run the hook's own tests at any time with `node --test .claude/hooks/scope-guard.test.mjs`; every case in them is a promise the rail keeps.

---

[Back to the README](../README.md) · [The loop](the-loop.md)
