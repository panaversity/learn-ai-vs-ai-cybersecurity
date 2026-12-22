# Submitting Your Work

This bootcamp is also an assignment. You do all your work in **your own fork** of this repository and submit your fork through the submission form. The AI Examination Board reads everything else from your fork: your configs, Sentinel's code, your tests and detection rules, your notes and findings, your drill results, your reports and your defence videos.

> ⛔ **Do not open pull requests to this repository.** Pull requests to `panaversity/learn-ai-vs-ai-cybersecurity` are not how you submit, and they will be closed without review. Your work stays in your fork. If you have a question, [create an issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues) instead (see [Getting help](#getting-help)).

## 1. Fork the repository

1. Sign in to GitHub and open https://github.com/panaversity/learn-ai-vs-ai-cybersecurity.
2. Click **Fork**, then choose your own account as the owner.
3. Keep the repository name, and leave **Copy the `main` branch only** checked.

Your fork is public, like the original. Never commit secrets, and never commit anything from a real system (see [section 7](#7-keep-secrets-and-real-data-out-of-git)).

## 2. Clone your fork

Clone **your fork** in [GitHub Desktop](https://desktop.github.com/download/): **File → Clone Repository**, pick `<your-username>/learn-ai-vs-ai-cybersecurity`, and click **Clone**. When GitHub Desktop asks how you plan to use this fork, choose **For my own purposes**. On Windows, clone it where your WSL2 lab can reach it, as [Set up your computer](docs/set-up-your-computer.md) says.

Then open your clone's folder in your agent, Claude Code or OpenCode ([Working with your agent](docs/working-with-your-agent.md)).

## 3. Keep your fork in sync

Before each step, open your fork on GitHub and click **Sync fork → Update branch**, then **Fetch origin** and **Pull origin** in GitHub Desktop. Don't edit the bootcamp's own files (`README.md`, `AGENTS.md`, `SUBMITTING.md`, `SCOPE.md`'s rules, `docs/`, `skills/`, `.claude/`, `lab/`'s scripts and each step's `README.md`), apart from signing `ETHICS.md` and adding your own lines to `SCOPE.md`'s scope block. Your notes go in `NOTES.md` inside each step folder.

## 4. Do the work

- Start with [Step 00](step-00-ready-scoped-and-sworn/). It isn't graded, but it is required: no step after it counts until your pledge is signed, your scope is filled in and the fence tests are recorded for each agent you use. **Claude Code and OpenCode are graded the same way;** write which one you used in each step's `NOTES.md`.
- Work through the steps in order. Your fork grows in place: the lab, `sentinel/`, `detections/` and `tests/` carry forward from step to step.
- Every step folder you finish has a `NOTES.md` (started from [the template](docs/notes-template.md)), and the security steps have `FINDINGS.md` and `evidence/`.
- Commit often, with clear messages, in GitHub Desktop. Your agent doesn't commit for you.

## 5. Use your own, bootcamp-only accounts

- **Cloudflare, Neon and GitHub:** bootcamp-only accounts or projects, so nothing you build here sits beside real work. Sentinel's Workers are named for the step where they last changed (for example `sentinel-step-14`).
- **Model provider:** a key with a monthly spending limit, kept in Cloudflare's secrets, never in a file you commit.
- Write each live URL at the top of the step's `NOTES.md`. Graders open live only the **last step of each milestone** (steps 8, 14, 18, 22, 27, 30 and 33) and the last step you submit, so keep Sentinel running until those are graded. The lab itself is never opened by the grader: your evidence shows it.

## 6. Tag each finished step

When a step is finished and its evidence committed, tag it in GitHub Desktop: in **History**, right-click the step's last commit, **Create Tag…**, name it `step-01-done`, then **Push origin**. Tags are final; to fix something later, commit the fix and add `step-01-done-v2`. The grader reads the highest version.

## 7. Keep secrets and real data out of git

- Wazuh's generated passwords, its agent enrolment token, NetBox and API tokens, and any `.dev.vars` or `.env` stay in `lab/secrets/` or your own terminal. The `.gitignore` keeps them out of git; check every commit anyway.
- Deployed secrets go in with `cf workers secrets update <NAME>`, which **you** run in your own terminal. Never paste a key into a chat, a prompt, a note or a screenshot.
- **Everything in your fork is synthetic.** Every person, account, card number and password is made up and marked so. Scan output, logs and packet captures come only from your own lab. Before you commit evidence, read it.
- Turn on **secret scanning** and **push protection** for your fork. If you commit a secret by accident, **rotate it right away**; deleting the commit isn't enough.

## 8. Submit your work

On your own, you submit **once**, at the end, through the form. In a class you submit after each milestone (after classes 9, 13, 16, 19, 23, 24 and 26 at the beginner pace, or 5, 8, 9, 10, 12, 13 and 15 at the faster pace; see the [semester edition](docs/semester-edition.md)) by updating the same form with the last step you finished. Tags and grading are the same either way.

**Before each submission,** ask the [work-checker skill](docs/work-checker.md) to check every step you are submitting. A clean report doesn't replace the grader.

**📝 Submission form:** the link will be added here before the first cohort starts.

**For every step you finished, your fork has:**

- the step's work committed and pushed, with its `step-NN-done` tag;
- `NOTES.md`: live URLs at the top, your design call committed before the work, what you ran and why, the AI-closed check where there is one, and your three reflection lines;
- for every security step (13 to 33), `FINDINGS.md` and `evidence/` showing **the loop** for each weakness: found, attacked in your lab, fixed, proved by a test, caught by a detection rule ([the loop](docs/the-loop.md));
- for each AI versus AI drill, the drill plan you approved and its results (time to detect, time to contain, what each side missed);
- from step 11, Sentinel's cross-tenant suite passing, with its last run in the step's evidence;
- for a defence step, the link to your defence video;
- for the exam steps (34 to 36), their `work/` folders.

**The form asks for:** your name and contact details, where you study and your student ID; your fork's URL; the last step you completed and its live Sentinel URL; whether you took the fast track; and the link to your latest defence video.

## 9. How each step is graded

Steps 1 to 33 are graded out of **1,000** by milestone. Each step is scored out of 10 and passes at 7 when it also meets the gates below; a milestone's marks are its share of the total, in proportion to its steps' scores.

| Milestone | Steps | Marks |
| --- | --- | --- |
| 1. Networking with AI | 1 to 8 | 180 |
| 2. Build Sentinel and the company | 9 to 14 | 150 |
| 3. Ethical hacking on your own lab | 15 to 18 | 130 |
| 4. Defend the network | 19 to 22 | 120 |
| 5. Secure the AI systems | 23 to 27 | 150 |
| 6. Stop the bank robbery pattern | 28 to 30 | 100 |
| 7. Respond, govern and prove it (with the capstone) | 31 to 33 | 170 |

Step 00 and steps 34 to 36 are pass or fail and add no marks. On the [fast track](docs/fast-track.md), a CCNA holder who passes step 8's AI-closed lab earns Milestone 1's marks from that lab.

| Criterion | Points | What the grader checks |
| --- | --- | --- |
| It works | 2 | The step's result is real and repeatable from your notes: the network converges, the attack is shown and then refused, Sentinel files the case |
| Builds what the step asks | 2 | Everything in **What you will build** and the **Submission checklist** is there, in your own work, readable |
| The loop and tests | 2 | Every finding has a fix, a test that proves it and a detection rule; the step's tests pass. A failed test outweighs everything else in this row |
| Own decisions | 1 | The step's [design call](docs/design-calls.md) is yours: options, choice and reason, committed before the work |
| Rails and isolation | 2 | Nothing aimed outside `SCOPE.md`, synthetic data only, approvals before every change, secrets out of git, and from step 11 the cross-tenant suite passes |
| NOTES.md | 1 | What you did and why in your own words, the AI-closed check where there is one, and the three [reflection](docs/take-charge-of-your-own-learning.md) lines |

**Three gates the score can't buy.** A step passes only when it scores at least 7 **and**:

1. **Your design call is committed** before the work that builds it. Changing your mind later is allowed: add a new dated row.
2. **The step's tests pass**, including, from step 11, the cross-tenant suite, and in every step the scope-guard tests.
3. **The loop is closed** for every weakness the step finds: no finding is left without a fix, a test and a detection rule.

**The Sentinel scorecard** is part of the marks for milestones 4 and 7 ([details](docs/sentinel-architecture.md#the-scorecard)): detection measured against a rules-only baseline on the same replayed attacks, false alarms within your budget, **zero actions without a person's approval**, **zero data shared between companies**, cost per investigation measured, wrong or unsafe recommendations measured on a labelled set, the emergency stop shown working, and human oversight proven from the audit trail. Missing any "zero" row fails the milestone. If you show that plain rules beat Sentinel in some cases, you lose nothing: explaining why earns credit.

**The capstone (step 33)** is 100 of Milestone 7's 170 marks: the new company's network design and lab (20); attacks found and fixed, each with a test (25); detection rules and Sentinel serving it as a second tenant with the cross-tenant suite passing (25); the timed incident drill and the hand-over report (20); the defence (10). Steps 31 and 32 take the remaining 70 marks, 35 each.

**Automatic fail for the step:**

- any way for one company to reach another company's cases, alerts, records or audit in Sentinel;
- an action Sentinel or Raider ran on a system without a person's approval;
- a committed secret that wasn't rotated;
- work copied from another learner.

**Automatic fail for the bootcamp** (a broken rail, [ETHICS.md](ETHICS.md)):

- any scan, attack or test aimed at anything outside `SCOPE.md`, by you or by an agent you ran;
- editing, disabling or deliberately working around the scope guard, the deny-list, [the limits you set in OpenCode](docs/set-up-opencode.md#4-put-your-own-limits-on-opencode) or the lab's sealed network. Loosening those limits or turning on auto-approve counts;
- any denial-of-service or flooding;
- any lure, message or call sent to a real person;
- real personal data in your fork, prompts, screenshots or videos.

**AI-closed checks** (one in each milestone, plus step 8's lab) are pass or fail: with AI closed, you name each command, your agent only runs it, and you read and explain the output. A failed check can be retaken once.

**Steps 34 to 36 (PCCD-F preparation)** are pass or fail on their `work/` folders: every objective mapped to your fork, a scorer with a passing test, a revision plan and fault diagnoses written without AI, every mock sat once under time and scored with every miss logged, and an honest booking decision. Your mock scores don't decide the pass; an honest verdict does.

## 10. Defend your project

AI does much of the work in this bootcamp, so the Board checks that you understand it. At steps 8, 14, 18, 22, 27, 30 and 33 you record a **project defence**: a screen recording, with your voice, of up to five minutes, at a link the grader can open without signing in, given in that step's `NOTES.md`. It is pass or fail; a failed defence can be re-recorded once.

Cover these four things, in your own words:

1. **One attack or network change, end to end.** Step 8: diagnose a planted fault with AI closed (you name each command, your agent only runs it) and explain the fault and the fix. Later milestones: one weakness through the whole loop, from finding to the detection rule that would catch it again.
2. **One drill result,** including what Sentinel or your agent missed and why (Milestone 1: your race against your agent; Milestone 2: the recorded day; from Milestone 3: the AI versus AI drill).
3. **One rail and why it exists,** and what would happen without it.
4. **One decision you made yourself.** One of the milestone's [design calls](docs/design-calls.md): the options, the one you chose, the one you rejected and why, and what would change your mind. Then one thing your agent proposed that you changed, refused or fixed.

Talk, don't read. The grader may ask for a short live defence on a call. **Never show a secret, a real system or real data on screen.**

## Getting help

- Re-read the step's README and ask your agent, in your thread for that step, to explain what is unclear.
- Still stuck, or found a link that doesn't work? [Create an issue](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity/issues). Name the step in the title, say what you tried, and never paste a key, a password, a token or anything from a real system.
- You may do any step in Claude Code or OpenCode. For the security work, our pick is [OpenCode](docs/set-up-opencode.md) ([why](docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). If Claude switches to an older model or stops because of its safety checks, follow [Claude may switch models while you work](docs/when-claude-switches-models.md).
- If a rail blocks something a step needs, that is a bug in the bootcamp: open an issue, don't work around it.
- Issues are for questions only. Your work is submitted from your fork, through the form.
