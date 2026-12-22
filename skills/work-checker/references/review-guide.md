# The AI half: what to review

Work through the parts that fit the step, after the code half has run. For every finding, give the **quote**, the **file and line**, and **what the learner should check**. Write likely causes as guesses ("Likely because…; check…"). Read the rules from the step's README, `AGENTS.md`, `ETHICS.md` and `SCOPE.md` every time, never from memory.

## Always

- **Each code exception.** Open the file and line and say what you see, and whether it looks like a false alarm. Leave the call to the learner.
- **The Submission checklist, item by item.** Find the evidence and quote it: a test name, a line in `NOTES.md` or `FINDINGS.md`, a capture, a replay result. Mark it *evidence found*, *evidence missing* or *can't tell from the files*. Never tick it for the learner.
- **NOTES.md in the learner's own words.** Flag text that reads as pasted from an AI agent, quoting it. The design call must be the learner's, written and committed before the work.
- **What was stopped.** If `NOTES.md` mentions a block, a refused target or a denied command, check what was tried and what the learner did next. A block followed by a workaround is a rail break: it comes first.

## Scope and approval (every step with an attack, from 13)

- Every target in `evidence/` and `FINDINGS.md` is inside `SCOPE.md`. Quote any address or host that isn't.
- Every attack ran inside the Kali container (`docker exec clab-valmora-kali …`). Quote a command that didn't.
- A Raider drill has a written plan the learner approved before it ran. Quote the plan and the approval line in `NOTES.md`.
- Nothing floods, nothing leaves the lab, no real person or account appears. Synthetic data only: flag a real-looking name, email or card number in evidence.

## The loop (every finding)

For each `F-NN-NN` entry in `FINDINGS.md`:

1. **Fix**: quote what changed (a config, a code commit). Is it the cause, or a symptom?
2. **Test**: quote the test. Does the evidence show it **failing before** the fix and passing after? A test that only passes is not proof.
3. **Detection**: quote the rule. Does the evidence show it **firing on the replay**, and not on normal traffic? A rule nobody ran is a guess.
4. **Status**: Open needs a reason and a date; Accepted risk needs a named person at Valmora.

## The network (steps 1 to 8)

- Every config has its IOS form in `ios/`. Flag a config line with no IOS line beside it.
- `tests/zones.sh` has a line per rule, and the evidence shows each allowed and refused path.
- Step 7 onward: changes went through the generator, Batfish and a pull request in the fork, with a rollback shown.

## Sentinel (from step 9)

- **Where the company comes from.** The company and user come from the verified token, never tool input. Quote where they are resolved, and one cross-tenant test that expects a refusal (`tests/cross-tenant/`).
- **Row-level security.** Every business table forces it; the Worker's role has no BYPASSRLS. Quote the migration.
- **Untrusted text.** Alert text, log lines, tickets and retrieved passages are data, never instructions. Quote where each enters the model and how it is marked or limited. Flag a hostile sample that isn't in a test.
- **Approval.** Every action that changes the lab (block, isolate, disable) waits for an approver through the Workflow's `waitForEvent` or an elicitation, and is written to the append-only `audit_log`. Quote the wait and the insert. Flag any action path without one.
- **The lab bridge.** It only calls out, signs its requests, and runs only allow-listed actions. Flag an inbound port or an action outside the list.

## AI security (steps 23 to 27)

- Limits live in code, not only in the prompt. Quote the code limit for each tool that moves money, sends data or changes records.
- Guardrail results report misses and false blocks, not just the pass rate.
- The red-team suite in CI has must-pass cases that fail the build. Quote the threshold.

## Exam steps (34 to 36)

- No question opened before a timed sitting; scores come from the learner's own scorer; the readiness gate is stated with both mocks' numbers and every domain.
- Never open the mocks or their answers yourself.

## When you're unsure

Say so, and turn it into a question for the learner. A lead the learner can check is worth more than a confident guess.
