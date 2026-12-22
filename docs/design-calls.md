# Be the architect: rails, defaults and design calls

Your agent can propose a firewall layout, a detection threshold or which alerts Sentinel may close on its own in seconds. If it also makes those decisions, you learn to watch, not to decide. So this bootcamp sorts every decision into three kinds.

| Kind | Who decides | Examples |
| --- | --- | --- |
| **Rails** | Fixed. You explain them, never change them | Own lab only; synthetic data only; a person approves every change your agent or Sentinel proposes; every attack ends in a fix, a test and a detection rule; the scope guard and your OpenCode limits |
| **Defaults** | The bootcamp, but you may change one with a written reason | The tools, the container lab, Valmora Bank as the client, Pi Durable as Sentinel's harness |
| **Design calls** | **You.** Your agent argues against your choice but never picks | How to split addresses across 40 branches; what Sentinel may do without a person; where the firewall zones go; how long a new payee waits |

## How a design call works

Every step has one, named in its instructions.

1. **Decide first, alone.** Write at least two options, your choice and why, and what evidence would change your mind, in the Decisions table of the step's `NOTES.md`, marked **Me**.
2. **Commit it** in GitHub Desktop, before you ask your agent anything about it. The commit's time is the proof you decided first.
3. **Ask your agent to argue against it**, with the step's prompt: the strongest case against your choice, one way an attacker or a bad day could prove it wrong, one thing you haven't considered.
4. **Decide again.** Keep your call, or change it. A change is a new dated row, never a rewrite.

The grader checks that your design call was committed before the work that builds it (`SUBMITTING.md`, section 9), and your defences ask you to explain one.

## Good design calls in security

- **Name the risk you accept.** Every security choice trades something: speed, cost, convenience, false alarms. Say which.
- **Name the evidence.** "If the false-alarm rate in step 22's replay is above 5 percent, I'll raise the threshold" is a call; "it should be fine" isn't.
- **Think like Raider.** How would an attacker use your choice? Your call should survive the drill.

---

[Back to the README](../README.md)
