# The Panaversity AI Method

The **Panaversity AI Method** is the way Panaversity's own team works with AI on every piece of real work. It is also the way you work through every step of this bootcamp. The book describes it in [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#what-is-the-panaversity-ai-method). One idea sits under all five steps: **AI does most of the work, and a person decides what the work is for and when it is done.** In this bootcamp, that person is you. The work is human-directed, AI-executed, evidence-verified, human-approved and continuously improved.

## The five steps at a glance

| Step | Who | In this bootcamp |
| --- | --- | --- |
| 1. Understand and define the problem | You | Read Valmora's ask, write your "Done when" sentence in `NOTES.md`, and make your design call |
| 2. Set up the environment | You, with your agent | Your fork open in Claude Code or OpenCode, the rails tested in Step 00, the lab running |
| 3. Write the four-part brief | You | Each step's prompts are briefs; you add your own goal, limits and the evidence you want |
| 4. Improve with the Dr. Gilsdorf method | Your agent and a second AI | Grade the work out of 10 with evidence, improve in rounds toward 9.5, get an independent review |
| 5. Check and commit | You | Run the tests and the work-checker, read every diff, commit, tag and push yourself |

## Step 1: Understand and define the problem

Before you paste a prompt, read the step's summary and Valmora's ask, and write one sentence in `NOTES.md`: **Done when** (for example, "Done when the staff VLAN can't reach the server VLAN, a test proves it, and a rule flags any attempt"). Then make the step's [design call](design-calls.md) and commit it.

## Step 2: Set up the environment

Once, in Step 00: fork and clone with GitHub Desktop, open your fork's folder in Claude Code or OpenCode ([how](working-with-your-agent.md)), and test the five rails ([safety and scope](safety-and-scope.md)). Every step: a new thread, the lab started with `lab/up.sh`, and `lab/status.sh` green before you begin.

**Work on your own computer, not in a cloud session.** For other work, the cloud suits jobs that can run on their own in the background. Here you want close control, and the rails protect you only when your agent runs locally, on your fork's folder ([why](safety-and-scope.md)).

## Step 3: Write the four-part brief

A good brief has four parts: **the goal** (what done looks like), **the context** (the files, the lab, what earlier steps built), **the limits** (the rails, the scope, what must not change) and **the evidence** you want back (a test, a capture, a replay, a file and line). Each step's prompts are written this way. Read one before you paste it, and add what only you know. Spend your words on what the files can't tell your agent: who will use the result, what to show as proof and what to leave out. When something is wrong, offer your theory as a theory: "I suspect the firewall rule. Test that against at least one other explanation before you change anything, and show me the evidence that proves the cause."

## Step 4: Improve the work with the Dr. Gilsdorf method

Named after Zia Khan's MBA professor at Arizona State University, who had students iterate until the work earned top marks:

1. **Your agent runs the checks and grades the work out of 10,** each grade citing its evidence: a test result, a file and line, a capture.
2. **Your agent improves it until it reaches 9.5 and every check passes.** A failed test always outweighs a grade.
3. **A second AI reviews it independently** at each milestone, ideally by opening the same folder in your other agent (OpenCode if you built in Claude Code, Claude Code if you built in OpenCode) or in Codex, review only, without the first agent's grades. If you have only one, ask your agent to zip the step's work (never `lab/secrets/`, `.dev.vars`, `.env` or `node_modules/`) for ChatGPT on the web. Ask it to go through the requirements one by one:

   ```text
   Check this step's work against the step's README, its submission checklist, the captures and the test results. Don't rely on what its author says was checked. For each requirement, say: met, not met, or could not be checked, and give the evidence. Then list each problem, with how serious it is and a fix. Don't change any files.
   ```

4. **Paste the review back into your agent,** which fixes what holds up and says why it rejects the rest.
5. **Your agent runs every check again,** because a fix can break what passed before. Between fixes, ask for only the checks the change touches: newer models check more by default, and running everything after every small fix is slow. The full run at the end always happens.

In security work, add one more reviewer: **Raider**. A defence that hasn't been attacked hasn't been checked.

## Step 5: Check and commit

1. **Check the facts and the behaviour** yourself: run the attack again and watch it fail, watch the rule fire, read the capture.
2. **Run the [work-checker](work-checker.md).** It checks the files, the notes, the rails and that no secret is staged.
3. **Read the diff in GitHub Desktop,** every file. Nothing from `lab/secrets/`, no real data, no change to `.claude/`.
4. **Commit by hand,** tag `step-NN-done` and push to your fork. Never open a pull request to the bootcamp repo.

**When a new model comes out, change very little.** Your briefs, your checks and your approvals stay the same, because they say what the job needs, not how one model behaves. Try an old brief unchanged on three to five jobs whose right answers you know, such as prompts from steps you have finished. Compare the quality, the time and the cost. Then add or remove a line only for a problem you saw.

## Rules that never change

- Your agent never commits or pushes; you do.
- You approve every command, and can explain it.
- A failed test, an open finding without a reason, or a broken rail means the step isn't done, whatever the grade says.
- If you can't explain what you submit, you haven't learned it yet.

---

[Back to the README](../README.md) · [Take charge of your own learning](take-charge-of-your-own-learning.md)
