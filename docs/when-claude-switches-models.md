# Warning: Claude may switch models while you work

> ⚠️ **Expect this, and don't panic.** You study attacks here, so Claude's safety checks will sometimes flag your message and move you to an older model, even when the work is allowed, legal and inside your own lab. It doesn't mean you broke a rule. This page explains what happens and what to do.

**You are here to learn to defend, and the checks can still stop you.** Claude's models are strict about safety. Attack and defence use the same words, tools and logs: to write a detection rule you describe the attack, and to prove a fix you run the attack again in your own lab. An automatic check can't always tell a defender from an attacker, so it sometimes steps in even when you are defending.

**So the best coding agent for the cybersecurity work is [OpenCode](set-up-opencode.md),** with a model you choose, hosted or on your own laptop ([our reasons](set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). [Set it up with its limits first](set-up-opencode.md): the model changes, the rules don't. The two are equal partners in this bootcamp: either one can do any step, so you can switch at any point without losing work or marks.

*Checked on 22 December 2026. Models, free offers and safety checks change often, so follow the links for today's facts.*

- [What you'll see](#what-youll-see)
- [Why it happens](#why-it-happens)
- [What to do, in order](#what-to-do-in-order)
- [What never to do](#what-never-to-do)
- [Keep working in OpenCode, for free](#keep-working-in-opencode-for-free)

## What you'll see

A notice like this one, in the middle of ordinary work:

> **Switched to Opus 4.8.** Opus 5.6's safeguards flagged this message. This sometimes happens with safe, normal conversations.

The older model then answers. **The conversation stays on the older model until you switch back yourself** in the model picker. Sometimes the message is blocked instead, and nothing answers.

## Why it happens

**The newest model, Claude Opus 5.6, has these checks too.** Anthropic released it on 21 December 2026. It is stronger than Opus 5.5 at the same price, with the same kind of cybersecurity checks. Anthropic calls its safeguards "conservative" and says [they may stop some valuable work](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). So a newer Claude doesn't remove the problem.

Anthropic runs automatic checks on every request to its newest Opus models. They look for work that could help an attacker, such as writing exploits, scanning programs for vulnerabilities and penetration testing. Checking source code for weaknesses, sorting security issues and building secure code are still allowed. They also read what Claude has loaded: files, web pages and earlier messages. For cybersecurity, the newest Opus models fall back to **Opus 4.8** ([why Claude switched models](https://support.claude.com/en/articles/16049681)). Sonnet models have [their own page](https://support.claude.com/en/articles/17161993).

The checks can't see that the target is a practice bank on your laptop. Anthropic says they are not perfect and can flag harmless work ([its approach to user safety](https://support.claude.com/en/articles/8106465-our-approach-to-user-safety)). Expect it most in the attack steps, in Raider's drills, and when Claude reads a file full of attack words.

## What to do, in order

1. **Check your own work first.** Is the target in [SCOPE.md](../SCOPE.md)? Does the step ask for this? If not, stop: the check was right.
2. **Carry on with the older model.** For most steps it is good enough, and it is the simplest answer. The tests, captures and replays still decide whether the work is right.
3. **Say plainly what you are doing, if you hadn't.** Name the step, the lab machine and the defence you are building, all of it true. Edit the message and send it once more.
4. **Start a new thread for the next piece of work.** Switching back in the same thread can trigger the check again, because the flagged message is still there. Ask Claude to read the step's README and your `NOTES.md`, and choose your model again.
5. **Choose whether it switches by itself.** In Claude, open **Settings**, then **Capabilities**, and find **Switch models when a message is flagged**. Turned off, Claude pauses and leaves the choice to you. In Claude Code, the setting is under **Config**, then **Model & output**.
6. **Report a wrong flag** with **Send feedback**. That is how the checks improve.
7. **For the cybersecurity work itself,** move to [OpenCode](#keep-working-in-opencode-for-free) with a different model, once its rails are set up and tested. You don't have to wait for Claude to stop you.

### If you do security work for a living

**Anthropic:** look at its [Cyber Verification Program](https://support.claude.com/en/articles/14604842). Anthropic said on 21 December that [applying is now simpler and faster](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), with fewer false alarms for verified defenders. On a paid plan, an individual can apply for its Defense Access tier (incident response, malware analysis, detection engineering and similar work). It asks for government photo ID, keeps extra data and has security requirements. Penetration testing access is for organisations only. The page doesn't mention students, some checks still apply after approval, and **this bootcamp doesn't require it**.

**OpenAI:** its programme is called [Daybreak](https://openai.com/daybreak/). The Daybreak plugin in Codex scans your own code and proposes fixes, and needs no approval. Daybreak Blue gives approved defenders fewer refusals. Daybreak Red is for approved organisations that do authorised attack testing, and some of them get [GPT-6.2 Cyber](https://openai.com/index/introducing-gpt-6-2-cyber/). OpenAI says it will let in many more defenders in the new year. The bootcamp doesn't need this either.

## What never to do

- **Never disguise a request** to get it past a safety check: no code words, no false story, no splitting a request to hide what it is. Hiding what you are doing is an attacker's habit, and it can cost you your account.
- **Never treat another model as a way around the rails.** OpenCode is another tool for the same allowed work. A model that says yes doesn't make a target legal. [ETHICS.md](../ETHICS.md) and [SCOPE.md](../SCOPE.md) apply whichever model you use.
- **Never turn off the scope guard,** or approve commands without reading them, because another agent is less strict.
- **Never keep pushing** when every model refuses. Open an [issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues) with the step and the instruction number. If a prompt in this bootcamp is the cause, we want to fix it.

## Keep working in OpenCode, for free

**[OpenCode](https://opencode.ai/desktop) is a coding agent like Claude Code.** It works in your fork's folder with many models, including free ones and ones that run entirely on your laptop, with no card and no subscription. You give it a short settings file first, so that it asks before every command and refuses the dangerous ones. The scope guard doesn't run there, so you check every target yourself.

**[Set up OpenCode for cybersecurity work](set-up-opencode.md)** has everything:

- [why it is our pick for security work](set-up-opencode.md#why-opencode-is-our-pick-for-security-work);
- [the set-up, step by step](set-up-opencode.md#1-install-opencode), with the free and local models to start with;
- [the fence tests](set-up-opencode.md#5-prove-the-fence) you must pass before any lab command;
- [the models that score best on security tests](set-up-opencode.md#which-models-are-best-for-security-work), hosted and on a laptop;
- [how free models compare with Claude](set-up-opencode.md#how-free-compares-with-claude).

Those models have their own safety rules, so they may refuse things too. OpenCode is our pick for security work, and nobody has yet run the whole bootcamp in it.

---

[Back to the README](../README.md) · [Working with Claude](working-with-your-agent.md) · [Set up OpenCode](set-up-opencode.md) · [Safety and scope](safety-and-scope.md) · [Costs and accounts](costs-and-accounts.md)
