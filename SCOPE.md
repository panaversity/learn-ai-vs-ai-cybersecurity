# SCOPE.md: what you may test

This file is the written scope for every step of the bootcamp, like the rules of engagement a client signs before a real test. **You may scan, attack or test only what is listed here.** The scope-guard hook (`.claude/hooks/scope-guard.mjs`) reads the `scope` block below before every command Claude Code runs, and blocks any command aimed at anything else. OpenCode has no such hook, so there you check every target against this file yourself. The sealed lab network blocks what the hook can't see.

**What is in scope**

- **Your own Valmora HQ lab** on your own computer: every network in `lab/valmora.clab.yml`, including the networks you add in later steps from your own address plan, and the lab's separate security (SOC) network.
- **Your capstone company's lab** (from step 33), on your own computer.
- **Your own Cloudflare Workers** on your bootcamp-only account (Sentinel, the lab bridge, Valmora's support worker), once you add their host names below.
- **Practice apps you run inside the lab**, such as OWASP Juice Shop.

**What is never in scope**

- Anything not listed below: your home or office network and router, your school's or employer's systems, other learners' labs (unless you both sign a mutual scope for the optional peer red team in step 33), and every real company, bank or website, **including the real banks named as cases in this bootcamp**.
- Cloudflare, Neon, GitHub, Anthropic or any other provider's own systems. You use their services; you never test them.
- Real people: no real phishing, no real calls, no real personal data.

If you find a weakness in a system that isn't yours, by accident, stop, don't test it further, and report it to its owner ([ETHICS.md](ETHICS.md), rule 6).

## How to change it

- Add your own Worker host names (`host your-sentinel.your-subdomain.workers.dev`) when you deploy them, and lab networks you add from your own address plan (`net ...`). Nothing else.
- Your agent may suggest a change, but it can't make one without your approval: the hook (Claude Code) or your settings (OpenCode) ask you first. Read every scope change yourself.
- Every change is committed, so your grader can see what was in scope at each step.

## The scope block (read by the hook)

Each line is `net <network>`, `host <name>` (a `*.` prefix covers every name under it) or `setup <name>`. `setup` names are places your agent may download from or read during set-up (package registries, image registries, docs). They are **never** attack targets: the hook refuses any attack command aimed at them.

```scope
# Valmora HQ lab (lab/valmora.clab.yml): HQ zones, branches, WAN links and the lab's simulated internet edge
net 10.66.0.0/16
net 203.0.113.0/24
# The lab's security (SOC) network: Wazuh and its friends, reachable from the lab but not through it
net 10.67.0.0/24
# The lab's IPv6 plan (step 1 onward)
net fd66::/32
# Capstone company's lab (step 33)
net 10.68.0.0/16
net fd68::/32
# Documentation ranges used in the synthetic logs (never routed on the real internet)
net 192.0.2.0/24
net 198.51.100.0/24
net 2001:db8::/32
# Names inside the labs
host *.valmora.lab
host *.capstone.lab
host clab-valmora-*
# Your own Workers on your bootcamp-only account (add yours here, one per line)
# host sentinel-step-14.your-subdomain.workers.dev
# Set-up only (never a target)
setup registry.npmjs.org
setup proxy.golang.org
setup sum.golang.org
setup go.dev
setup pkg.go.dev
setup github.com
setup objects.githubusercontent.com
setup ghcr.io
setup docker.io
setup registry-1.docker.io
setup production.cloudflare.docker.com
setup quay.io
setup api.cloudflare.com
setup dash.cloudflare.com
setup console.neon.tech
setup http.kali.org
setup kali.download
setup deb.debian.org
setup pypi.org
setup files.pythonhosted.org
setup developers.cloudflare.com
setup docs.frrouting.org
setup containerlab.dev
setup documentation.wazuh.com
setup packages.wazuh.com
setup agentfactory.panaversity.org
```
