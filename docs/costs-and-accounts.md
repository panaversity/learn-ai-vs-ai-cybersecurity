# Costs and accounts

**Every security tool in the default path is free,** and the lab runs on the laptop you already have. What can cost money:

| Item | Cost | Notes |
| --- | --- | --- |
| Your agent | OpenCode can be free. Claude Code needs a paid Claude plan (Pro or above) | You choose; either one can do every step. The lab itself has been tested with Claude Code |
| Sentinel's model calls | Small, and capped | Sentinel's one running cost. Every step sets a budget; recorded alerts in tests cost nothing; live runs are capped |
| Cloudflare | Free plan covers the build | Workers, Queues, Durable Objects, Workflows, D1 |
| Neon | Free plan covers the build | Delete each step's branch once it is graded, except milestone steps |
| CCNA and SecAI+ | Paid exams | Booked only after you pass PCCD-F's matching paper |
| PCCD-F | Fee to be announced | |
| Optional | Cisco Packet Tracer and CML-Free are free; the Windows AD track may need a short-lived cloud lab you delete after step 17 | |

**The zero-cost route** is OpenCode with a free hosted or local model, for the agent and for Sentinel ([set up here](set-up-opencode.md)). It is planned to cost nothing. Nobody has yet run it end to end. OpenCode is also [our pick for the security work](set-up-opencode.md#why-opencode-is-our-pick-for-security-work), whatever you pay. If you take this route, show that Step 00's fence tests and every drill pass on it.

## Bootcamp-only accounts

Use **bootcamp-only** Cloudflare, Neon and model-provider accounts or projects, with a monthly spending limit on the model key:

- nothing you build or break here sits beside real work or real data;
- a leaked key can only reach the bootcamp;
- you can delete everything at the end.

Keep production credentials, and your employer's VPN or tools, off the laptop you use for the lab where you can, and never connect them while the lab runs.

## Clean up

At the end: delete your Workers, Queues, D1 databases and Neon branches (your agent lists them; you delete what's no longer graded), revoke API keys, run `lab/down.sh` and remove the lab's images with Docker Desktop's **Images** view.

---

[Back to the README](../README.md)
