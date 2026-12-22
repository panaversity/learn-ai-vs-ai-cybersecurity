# Check of STEP before commit

Checked on DATE with the work-checker skill. Pass and fail come from the code's report, `step-check.md` (no AI in it, saved unedited). The leads in part 2 are the agent's reading: check each quote yourself before you act on it.

**Where it ran:** the Code tab, with `--run` / the chat tab, on attached files, without the tests and git checks.

## 1. What the code found

N exception(s). For each one, in the code's own words, then the likely cause:

- [ ] **"EXCEPTION, COPIED WORD FOR WORD"**. Likely because …; check … (`file`, line N).

## 2. The agent's review: leads to check yourself

One line per Submission checklist item, in the README's order:

- [ ] **Item, in short.** Evidence found: "quote" (`file`, line N). / Evidence missing: what to look for. / Can't tell from the files: something seen only in the running lab, the Wazuh dashboard, a client or the defence video.

Then any other lead:

- [ ] **Short title.** What I noticed. Quote: "…" (`file`, line N). Check: …

## 3. Not checked

What needed checking and had no command: the lab running, an alert reaching Wazuh and Sentinel, the deployed Worker answering, the defence video, the screenshots.

## 4. Your decisions

- [ ] Each thing only you can decide, with where to record it (`NOTES.md`, `FINDINGS.md`, or a question for your instructor).
