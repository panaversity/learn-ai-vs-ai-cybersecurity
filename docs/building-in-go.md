# Building in Go: the lab bridge, and optional exercises

You use two languages in this bootcamp, each where it fits best:

- **Sentinel is in TypeScript.** So is everything else that is graded, except one program.
- **The lab bridge is in Go,** and graded in Go. You build it in [step 14](../step-14-see-everything-think-like-an-attacker/) and extend it in [step 31](../step-31-sentinel-on-the-night-shift/).

ARTEX, the attack framework you learn to defend against, is written in Go too, and so are tools you run in the lab, such as Nuclei and ffuf. If you want more Go, most steps where you write a program have a **Go further** exercise: build it again in Go, run both on the same inputs, and compare. Those exercises are optional, never graded and never needed for a later step.

## Why Sentinel is in TypeScript

Sentinel is one service on Cloudflare that serves many companies.

- **Cloudflare runs TypeScript natively,** with Queues, Durable Objects and Workflows ready to use. Go would first have to be compiled to WebAssembly.
- **The parts that keep companies apart work together in it:** Better Auth's organisations, one Durable Object per company, and Neon's row-level security behind one piece of code that sets the company. The design is what keeps companies apart, not the language, but one codebase makes the design easier to check.
- **Zod and Pi Durable** are TypeScript, and Sentinel uses both.

## Why the lab bridge is in Go

The bridge runs somewhere else: on the client's own network, unattended, on a machine you don't manage.

- **One file, nothing else to install.** A client's network team doesn't have to install or update Node.js for you.
- **Less to attack.** Go's standard library covers HTTPS, signing and JSON, so the bridge needs few outside packages, and its container holds almost nothing else.
- **It runs on what the client has.** The same code builds for Linux on Intel and on ARM, and for Windows.

**The price is a border between two languages.** Go signs a message and TypeScript checks it. If the two disagree about one byte, every alert is refused. So the bridge signs the exact bytes it sends, and both sides are tested against the same signing examples. Go has no Zod either, so the bridge decodes strictly and checks each field itself.

**You don't need to know Go first.** The bridge is small, your agent explains each piece by comparing it with your TypeScript, and the Basics section of [A Tour of Go](https://go.dev/tour/) is enough to read it.

## ARTEX in Go, Sentinel in TypeScript

The FBI describes ARTEX as an open-source, multi-agent platform written in Go ([FBI FLASH, 13 November 2026](https://www.ic3.gov/CSA/2026/261113.pdf)). One published test found a single Go program with a Next.js web console inside it and a PostgreSQL database ([IT-Connect](https://www.it-connect.tech/i-tested-artex-the-ai-offensive-framework-the-fbi-fears/)). Its author's reasons for choosing Go aren't in our sources. The table shows what each language is good at.

| | Go (ARTEX and the lab bridge) | TypeScript (Sentinel and Raider) |
| --- | --- | --- |
| **How it ships** | Usually one compiled file per system, with nothing else to install | JavaScript that needs a runtime: Node.js, or Cloudflare Workers |
| **Where it fits best** | A program that runs unattended on a server or laptop, such as an agent, a bridge or a command-line tool | A web service at the edge, an MCP server, a web interface |
| **Doing many things at once** | Goroutines and channels, using all processor cores | `async` and `await` on one thread, which suits work that mostly waits |
| **Errors** | Returned as values; forgetting to check one is the classic bug | Thrown as exceptions; forgetting to catch or await one is the classic bug |
| **Checking outside data** | Struct types, strict decoding and checks you write | Zod: one schema gives the type, the check and the JSON Schema |
| **On Cloudflare Workers** | Not a natural fit: Go has to be compiled to WebAssembly first | Native, with Queues, Durable Objects and Workflows ready to use |
| **AI agent libraries** | Official Go SDKs for MCP and Claude; you write more of the loop yourself | The same, plus the Pi Durable harness this bootcamp uses |

**Does Go make ARTEX a better attacker?** Not by itself. An AI agent spends most of its time waiting for a model and for tools, in either language. What makes an attack framework dangerous is the loop: plan, act, read, retry. You build that loop yourself, and you detect it by its behaviour.

**What it changes for a defender.** A Go program carries what it needs inside one file. You won't see Node or Python start, so "an unexpected runtime" is not a clue you can count on. Watch what the program does, and allow-list which programs may run at all (step 20).

## The optional exercises

**The Go versions of Sentinel (steps 9 to 12) are for learning only and are never deployed.** They show you how much Queues, Durable Objects, Better Auth and Pi Durable do for you.

**Where the optional versions stop.** The Go Sentinel stops after step 12: it has no incident Workflows, no approvals and no connection to the bridge, and in step 31 it only answers the test set so that you can compare scores. The TypeScript bridge stops after step 14: it sends findings, and step 31's approved actions are only in the Go bridge. The Go Raider does the same job as the TypeScript one, but later drills use the TypeScript Raider.

| Step | What you build | Where it goes in your fork |
| --- | --- | --- |
| [02](../step-02-address-plan-and-subnetting/) | Subnet calculator | `go/cmd/subnet` |
| [07](../step-07-the-network-as-code/) | Network config generator | `go/cmd/netgen` |
| [09](../step-09-typescript-zod-and-your-first-worker/) | Sentinel's alert parser | `go/cmd/sentinel`, `go/internal/alert` |
| [10](../step-10-sentinels-mcp-server/) | Sentinel's MCP server | `go/cmd/sentinel` |
| [11](../step-11-companies-people-and-records/) | Sentinel's companies and records | `go/cmd/sentinel` |
| [12](../step-12-a-worker-that-wakes/) | Sentinel's worker | `go/cmd/sentinel` |
| [14](../step-14-see-everything-think-like-an-attacker/) | The bridge again, in TypeScript, to compare | `tools/bridge-ts/` |
| [15](../step-15-recon-and-vulnerability-management/) | Scan triage tool | `go/cmd/triage` |
| [15](../step-15-recon-and-vulnerability-management/) | A Go version of Raider (the graded Raider stays TypeScript) | `go/cmd/raider` |
| [21](../step-21-email-cloud-and-supply-chain/) | Phishing-triage tool | `go/cmd/mailtriage` |
| [22](../step-22-detection-engineering/) | Detector for AI attack agents | `go/cmd/detector` |
| [23](../step-23-valmoras-ai-support-worker/) | The support worker's tools | `go/cmd/support` |
| [24](../step-24-prompt-injection-and-too-much-power/) | Checks that fail closed | `go/cmd/support` |
| [25](../step-25-poisoned-memory-tools-and-models/) | Tool pinning | `go/cmd/toolpin` |
| [26](../step-26-data-leaks-and-ai-in-production/) | Model gateway | `go/cmd/gateway` |
| [27](../step-27-ai-red-team-in-ci/) | The bridge and your Go programs in CI | your CI workflow |
| [28](../step-28-otp-done-right/) | OTP service | `go/cmd/otp` |
| [29](../step-29-account-takeover-and-money-mules/) | Login risk scorer | `go/cmd/risk` |
| [30](../step-30-the-inside-job/) | Maker-checker | `go/internal/makerchecker` |
| [31](../step-31-sentinel-on-the-night-shift/) | The night scorer | `go/cmd/nightscore` |
| [33](../step-33-capstone-secure-another-company/) | The bridge, packaged for a client | `capstone/bridge-release.md` |

Step 16 has a different one: you **read** ffuf's Go source instead of writing any.

If you only do three, do the subnet calculator (2), which is good practice before the bridge, the detector (22) and the packaged bridge (33).

## The rules

1. **One graded version.** The bridge is graded in Go, and everything else in TypeScript. The graded version is the one later steps build on and the one that stays running. The other version never replaces it.
2. **Two places.** The bridge lives in `lab/bridge/` as its own small module. All optional Go code goes in `go/` as a single module: programs in `go/cmd/<name>`, shared code in `go/internal/`. Compiled files go in `go/bin/`, which git ignores.
3. **Nothing to install.** Your agent runs Go in the official [`golang` Docker image](https://hub.docker.com/_/golang), with the version pinned and only that module and the test data it needs mounted. Raider is the one exception when it runs: it has to start tools in the Kali container, so your agent builds it in the image for your computer's system and you run the file from `go/bin/`. Never mount Docker's own socket into a container to get round this: it gives that container control of your whole Docker, and in effect your computer.
4. **Same inputs, same answers.** Use the same samples and test cases for both versions. When the answers differ, find out which is wrong; sometimes it is the TypeScript.
5. **Same rails.** Own lab only, synthetic data only, services bound to `127.0.0.1`, no secrets in code, and a person approves every action. The scope guard and [ETHICS.md](../ETHICS.md) apply to Go exactly as they do to TypeScript.
6. **Few dependencies.** Prefer Go's standard library, and commit `go.mod` and `go.sum`. Before you add a package, ask your agent who maintains it, and check it with `govulncheck`.
7. **Errors are never ignored.** In a security tool, a skipped error is a door left open. Run `go vet` and the tests with the race detector before you say it works.
8. **Write down the comparison.** End each exercise with three lines in the step's `NOTES.md`: what was easier in Go, what was harder, and which one you would give a client and why.

## Raider in Go, and what we don't build

**Raider** is built in TypeScript in [step 15](../step-15-recon-and-vulnerability-management/), and that version is the graded one. Step 15 also has an optional exercise to build the same attacker in Go, the language the real ARTEX uses, which makes the comparison honest: you learn to spot a Go attacker by its behaviour, not by looking for a Node or Python runtime. Both versions stay inside your fork and the sealed lab, and neither is ever shared. What keeps a practice attacker safe is the sealed network, the check Raider makes on every command and the synthetic data, not the language it is written in. The Go version keeps the same check and passes the same refusal tests before its first run.

**No other attack tools, and never ARTEX's own code.** Beyond Raider, don't write attack tools in Go here, and never download, read, build or run ARTEX's own code or its forks ([the adversary](the-adversary.md#study-the-real-artex-never-run-it)).

## Learn enough Go

- [A Tour of Go](https://go.dev/tour/): the language in your browser, with exercises.
- [Get started with Go](https://go.dev/doc/tutorial/getting-started): modules and your first program.
- [Effective Go](https://go.dev/doc/effective_go): how Go programmers write Go.
- [The MCP Go SDK](https://pkg.go.dev/github.com/modelcontextprotocol/go-sdk/mcp) and [Go's vulnerability checker](https://go.dev/doc/security/vuln/): for steps 10 and 27.

You already know more than you think. Ask your agent to explain each new piece by comparing it with the TypeScript you wrote.
