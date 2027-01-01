# What each check looks for

## stepcheck

- **Files**: step 00's signed `ETHICS.md` and `SCOPE.md`; step 10's two screenshots (two of `claude.png`, `chatgpt.png` and `opencode.png`); step 14's `threat-model.md`; step 18's `REPORT.md` and `disclosure-letter.md`; `work/` in steps 34 to 36. Other evidence varies by step: the AI half checks it against the Submission checklist.
- **NOTES.md**: present; a Decisions row with **Me** as who decided; a defence video link in steps 8, 14, 18, 22, 27, 30 and 33; a filled AI-closed check section in steps 2, 8, 14, 18, 22, 27, 30, 33 and 34 to 36; three filled Reflection lines; hours.
- **FINDINGS.md: the loop** (steps 13, 15, 16, 17, 20, 24, 25, 26, 28, 29, 30, 33): entries in the `F-NN-NN` shape, each with Fix, Test, Detection and Status lines; Open with a date or reason; Accepted risk with a named person.
- **Git**: nothing that must never be committed is tracked (`lab/secrets/`, `.dev.vars`, `.env`, `hyperdrive.json`, keys, `node_modules/`, `.wrangler/`, `evidence-kali/`); no capture over 20 MB; `.claude/hooks/` and `.claude/settings.json` unchanged; the step's NOTES.md committed before its work (in the shared folders, such as `lab/` and `tools/`, only your own commits since the previous step's tag count).
- **Secrets**: private keys, GitHub, Anthropic, OpenAI, Cloudflare, AWS and NetBox tokens, connection strings with passwords, Bearer tokens, lab and Wazuh passwords. Lines marked synthetic or placeholder, `lab/secrets/`, files that git ignores and sample data are skipped. The value is never shown.
- **The rails the files can show**: the scope-guard hook and settings in place; attack tools and `git commit`/`git push` still denied; no attack tool or `docker exec` in the allow list; every `net` line in `SCOPE.md` inside the lab's ranges and every `host` line in the lab or your own `*.workers.dev`; no attack tool in a script outside `docker exec … kali`; no flooding tool anywhere; no port published on every interface in the lab's YAML.
- **Sentinel's rules** (from step 9, in `sentinel/`, `valmora-support/`, `capstone/` and the step folder): no company or user ID in a tool's input schema; no `McpAgent` and no SDK v1; SQL migrations force row-level security; no role with BYPASSRLS; no UPDATE or DELETE granted on `audit_log`.
- **Tests (--run)**: `node --test .claude/hooks/scope-guard.test.mjs`, then `npm test` in each related folder with a `package.json`.

## rails

The fork-wide part of the rails check alone, for a quick look after setup or a sync.

## secrets FOLDER

The secrets check on one folder.

## selftest

Builds a throwaway fork in a temporary folder with planted mistakes (a finding without a test, nmap on the laptop, hping3, a public range in scope, a published Wazuh port, a company ID in a tool input, McpAgent, BYPASSRLS, a connection string, a tracked `lab/secrets/` file, a removed hook) and checks each is caught, then checks a clean step 13 passes.
