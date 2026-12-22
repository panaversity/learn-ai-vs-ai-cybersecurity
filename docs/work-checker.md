# The work-checker skill

The **work-checker** is one of the bootcamp's skills (in [`skills/work-checker/`](../skills/work-checker/)). It comes with your fork, in `.claude/skills/`. Ask for it before you commit a step:

```text
Use the work-checker skill to check my step 15 before I commit.
```

## What it checks

1. **Code checks what code can check**, with `skills/work-checker/scripts/check.py`:
   - **files**: your signed `ETHICS.md` and `SCOPE.md` (step 00), screenshots (step 10), the threat model (step 14), the report and disclosure letter (step 18), and `work/` in steps 34 to 36;
   - **gaps in `NOTES.md`**: hours, a Decisions row with **Me** as who decided this step's design call, the defence link at steps 8, 14, 18, 22, 27, 30 and 33, the AI-closed check where the step has one, and the three reflection lines;
   - **the loop in `FINDINGS.md`**: every finding has a fix, a test, a detection rule and a status, an Open finding has a date, and an accepted risk names who accepted it ([the loop](the-loop.md));
   - **git**: nothing tracked that must never be (`lab/secrets/`, `.dev.vars`, keys, `node_modules/`), no giant capture, no change to the scope guard or settings, and the design call committed before the work;
   - **secrets**: anything that looks like a key, a token, a private key block, a lab or Wazuh password or a connection string, named by file and line, never shown;
   - **the rails it can read**: the scope guard and settings in place, attack tools still denied and never allowed without approval, `SCOPE.md` holding only the lab, no attack tool in a script outside the Kali container, no flooding tool anywhere, no lab port published on every interface;
   - **Sentinel's rules** (from step 9): no company or user ID in a tool's input schema, forced row-level security, no role that bypasses it, and an append-only audit log.
2. **Your agent reviews what code can't judge**: each item of the step's submission checklist against your files, whether every target stayed in scope and every attack was approved, whether each test really failed before the fix, and whether each detection rule really fired on the replay.
3. **Optionally,** if you allow it, it runs the scope guard's tests and Sentinel's test suites.

## Where it runs

Use it in Claude Code or OpenCode, open on your fork, where it can read the git history and run the tests. If you can't open your fork, Claude's chat tab can still check files, notes, findings and secrets: upload `skills/work-checker-skill.zip` in **Settings → Capabilities** first, then attach the step's files. It can't see git or run tests there.

## What it never does

It never fixes your work, commits, tags, pushes, deploys, starts the lab or runs an attack tool, and it never edits the rails. A clean report doesn't replace the grader. It reports what it found, with quotes and file names, and you decide.

---

[Back to the README](../README.md) · [SUBMITTING.md](../SUBMITTING.md)
