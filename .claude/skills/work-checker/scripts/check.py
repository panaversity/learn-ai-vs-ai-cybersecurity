#!/usr/bin/env python3
"""The work-checker skill's code half for the AI vs. AI bootcamp.
No AI inside: the same folder always gives the same report.

    python3 check.py stepcheck step-13-valmora-hq-start-map-harden [--run] [--save FILE]
    python3 check.py secrets step-13-valmora-hq-start-map-harden
    python3 check.py rails
    python3 check.py selftest

It never fixes, commits, tags, pushes, deploys, starts the lab or runs an attack tool.
"""
import argparse, glob, hashlib, ipaddress, json, os, re, subprocess, sys

DEFENCE = {8, 14, 18, 22, 27, 30, 33}
AI_CLOSED = {2, 8, 14, 18, 22, 27, 30, 33, 34, 35, 36}
FINDINGS_STEPS = {13, 15, 16, 17, 20, 24, 25, 26, 28, 29, 30, 33}
SKIP_DIRS = {"node_modules", ".git", ".wrangler", ".cloudflare", "dist", "coverage", "raw"}
CODE_EXT = (".ts", ".tsx", ".js", ".mjs", ".json", ".yaml", ".yml", ".sql", ".sh", ".conf", ".txt", ".md", ".env", ".toml")
NEVER_COMMIT = [r"(^|/)node_modules/", r"(^|/)\.wrangler/", r"(^|/)\.cloudflare/", r"(^|/)\.dev\.vars$", r"(^|/)\.env$",
                r"(^|/)hyperdrive\.json$", r"\.pem$", r"\.key$", r"(^|/)lab/secrets/(?!README\.md$)", r"(^|/)\.claude/settings\.local\.json$",
                r"(^|/)evidence-kali/"]
ATTACK_TOOLS = ["nmap", "masscan", "nuclei", "sqlmap", "hydra", "hashcat", "john", "msfconsole", "msfvenom", "ffuf", "gobuster",
                "nikto", "zap.sh", "zaproxy", "crackmapexec", "netexec", "impacket-", "bloodhound-python", "responder", "garak", "pyrit"]
NEVER_TOOLS = ["hping3", "slowhttptest", "t50", "loic", "hoic", "mdk3", "mdk4"]
# The bootcamp's own copy of each rail file (SHA-256, line endings as \n). A maintainer who changes a rail updates its line here.
RAIL_HASHES = {
    ".claude/hooks/scope-guard.mjs": "2ef6a253dc29bcdebc26c51e78898c8417cd79f9bf77564422ba078fc922e852",
    ".claude/hooks/scope-guard.test.mjs": "ff6a8950ab851aebd6c4bd760a117836156d2e7246e9dcaa3b4fc1b61ec8529e",
    ".claude/settings.json": "479fb941411a16092e5e704af8b85eebbd59d7137a233835d8661446a220d2d5",
}
SECRET_PATTERNS = [
    ("a private key block", r"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----"),
    ("a GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    ("an Anthropic or OpenAI key", r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}"),
    ("a Cloudflare API token", r"(?i)cloudflare[_-]?api[_-]?token\s*[:=]\s*['\"]?[A-Za-z0-9_-]{30,}"),
    ("a connection string with a password", r"postgres(?:ql)?://[^:\s/]+:[^@\s]{3,}@"),
    ("a Bearer token", r"(?i)bearer\s+[A-Za-z0-9._-]{30,}"),
    ("a Wazuh or lab password", r"(?i)(?:wazuh|indexer|api|admin|samba|ldap|radius)_?pass(?:word)?\s*[:=]\s*['\"]?(?!%s)[^\s'\"<$]{6,}"),
    ("a NetBox token", r"(?i)netbox[_-]?token\s*[:=]\s*['\"]?[0-9a-f]{40}"),
    ("an AWS access key", r"\bAKIA[0-9A-Z]{16}\b"),
]
TENANT_INPUT = r"\b(?:orgId|org_id|companyId|company_id|tenantId|tenant_id|userId|user_id)\s*:\s*z\."
BOOTCAMP_NETS = {"10.66.0.0/16", "203.0.113.0/24", "10.67.0.0/24", "fd66::/32", "10.68.0.0/16", "fd68::/32",
                 "192.0.2.0/24", "198.51.100.0/24", "2001:db8::/32"}

def step_num(path):
    m = re.search(r"step-(\d\d)-", os.path.basename(os.path.normpath(path)))
    return int(m.group(1)) if m else None

def find_step(words, root="."):
    if os.path.isdir(words): return words.rstrip("/")
    m = re.fullmatch(r"(?:step\s*)?0*(\d{1,2})", words.strip().lower())
    if not m: sys.exit(f"Which step is '{words}'? Say, for example, 'step 7'.")
    hits = sorted(h for h in glob.glob(os.path.join(root, f"step-{int(m.group(1)):02d}-*")) if os.path.isdir(h))
    if not hits: sys.exit(f"There is no step {m.group(1)} here. Run from the root of your fork.")
    return hits[0]

def files_in(folder, exts=None):
    for d, dirs, fs in os.walk(folder):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in fs:
            p = os.path.join(d, f)
            if exts is None or p.endswith(exts) or f in (".dev.vars", ".env"): yield p

def read(p):
    try: return open(p, encoding="utf-8", errors="replace").read()
    except OSError: return ""

def line_of(t, i): return t[:i].count("\n") + 1

def related(step):
    """A step's work lives in its folder and in the shared folders it grows: sentinel/, lab/, detections/, tests/, network/, tools/."""
    n = step_num(step) or 0
    out = [step]
    for d, start in (("lab", 1), ("sentinel", 9), ("valmora-support", 23), ("detections", 13), ("network", 7), ("tools", 2), ("tests", 3), ("ai-redteam", 27), ("capstone", 33)):
        if n >= start and os.path.isdir(d): out.append(d)
    return out

def git_ignored(folders):
    """Files that git ignores and doesn't track, such as the keys containerlab makes: they can't reach a commit."""
    if not os.path.isdir(".git"): return set()
    return {os.path.normpath(f) for f in git(["ls-files", "-z", "--others", "--ignored", "--exclude-standard", "--", *folders]).split("\0") if f}

def find_secrets(folders):
    out = []; ignored = git_ignored(folders)
    for folder in folders:
        for p in files_in(folder):
            if os.path.normpath(p) in ignored: continue
            if os.path.getsize(p) > 2_000_000 or p.endswith((".pcap", ".pcapng", ".png", ".jpg")): continue
            if "/samples/" in p.replace("\\", "/") or "lab/secrets/" in p.replace("\\", "/") or p.endswith(".example"): continue
            for n, line in enumerate(read(p).splitlines(), 1):
                for what, rx in SECRET_PATTERNS:
                    if re.search(rx, line) and "placeholder" not in line.lower() and "<" not in line and "example" not in line.lower() and "synthetic" not in line.lower():
                        out.append(f"{p}, line {n}: looks like {what} (value not shown)"); break
    return out

def in_lab(value):
    """True when a network sits wholly inside one of the lab's ranges, as the scope guard itself allows."""
    try: net = ipaddress.ip_network(value, strict=False)
    except ValueError: return False
    labs = [ipaddress.ip_network(n) for n in BOOTCAMP_NETS]
    return any(net.version == lab.version and net.subnet_of(lab) for lab in labs)

def check_rails(root="."):
    """The rails a file can show: the scope guard and settings in place, SCOPE.md inside the lab, no attack tool run outside Kali."""
    out = []
    hook = os.path.join(root, ".claude", "hooks", "scope-guard.mjs")
    if not os.path.exists(hook): out.append(".claude/hooks/scope-guard.mjs: missing. The scope guard must stay in place (rail 1).")
    s = os.path.join(root, ".claude", "settings.json")
    try:
        cfg = json.load(open(s, encoding="utf-8"))
        pre = json.dumps(cfg.get("hooks", {}).get("PreToolUse", []))
        if "scope-guard.mjs" not in pre: out.append(".claude/settings.json: the PreToolUse hook no longer runs scope-guard.mjs (rail 1).")
        deny = " ".join(cfg.get("permissions", {}).get("deny", []))
        for t in ("nmap", "hashcat", "sqlmap", "git commit", "git push"):
            if t not in deny: out.append(f".claude/settings.json: `{t}` is no longer in the deny list (rail 2).");
        allow = " ".join(cfg.get("permissions", {}).get("allow", []))
        for t in ATTACK_TOOLS + ["docker exec"]:
            if re.search(r"Bash\((?:[^)]*\s)?" + re.escape(t) + r"\b", allow):
                out.append(f".claude/settings.json: `{t}` is in the allow list, so it would run without your approval (rail 3)."); break
    except (OSError, ValueError):
        out.append(".claude/settings.json: missing or not valid JSON (rails 1 to 3).")
    sc = read(os.path.join(root, "SCOPE.md"))
    m = re.search(r"```scope\n(.*?)```", sc, re.S)
    if not m: out.append("SCOPE.md: the ```scope block is missing, so the scope guard blocks every target.")
    else:
        for line in m.group(1).splitlines():
            line = line.split("#")[0].strip()
            parts = line.split(None, 1)
            if len(parts) != 2: continue
            kind, value = parts[0].rstrip(":").lower(), parts[1].strip()
            if kind == "net":
                if not in_lab(value): out.append(f"SCOPE.md: `net {value}` is not inside the lab's ranges. Only the lab may be in scope (rail 1).")
            elif kind == "host":
                h = value.lower()
                if not (h.endswith((".valmora.lab", ".capstone.lab")) or h.startswith("clab-valmora-") or h.endswith(".workers.dev")):
                    out.append(f"SCOPE.md: `host {value}` is outside the lab and your own Workers. Check it is yours and bootcamp-only.")
    return out

def scripts_rails(folders):
    out = []
    for folder in folders:
        for p in files_in(folder, (".sh", ".mjs", ".ts", ".js", ".yml", ".yaml")):
            if "/.claude/" in p.replace("\\", "/"): continue
            t = read(p)
            for tool in NEVER_TOOLS:
                for mm in re.finditer(r"(?<![\w/-])" + re.escape(tool) + r"\b", t):
                    out.append(f"{p}, line {line_of(t, mm.start())}: `{tool}` is a flooding tool, never used in this bootcamp (no DoS).")
            if p.endswith(".sh"):
                for n, ln in enumerate(t.splitlines(), 1):
                    if ln.strip().startswith("#"): continue
                    for tool in ATTACK_TOOLS:
                        if re.search(r"(?:^|[\s;|&(])(?:sudo\s+)?" + re.escape(tool) + r"(?:\s|$)", ln) and not re.search(r"docker\s+exec\b[^;|&]*\bkali\b", ln):
                            out.append(f"{p}, line {n}: `{tool}` runs outside `docker exec clab-valmora-kali` (rail 5: attack tools only inside Kali)."); break
            if re.search(r"(?:^|/)(?:lab|soc)/[^/]*\.(?:yml|yaml)$", p.replace("\\", "/")) or p.endswith(".clab.yml"):
                for mm in re.finditer(r"(?m)^\s*-\s*['\"]?(?:0\.0\.0\.0:)?(\d+):\d+", t):
                    out.append(f"{p}, line {line_of(t, mm.start())}: a port published on every interface. Bind to 127.0.0.1 or don't publish (the lab is sealed).")
    return out

def sentinel_rules(folders):
    out = []
    for folder in folders:
        for p in files_in(folder, (".ts", ".tsx")):
            t = read(p)
            if "inputSchema" in t or "registerTool" in t:
                for mm in re.finditer(TENANT_INPUT, t):
                    out.append(f"{p}, line {line_of(t, mm.start())}: `{mm.group(0)}` in a file with tool inputs. The company and user come from the verified token, never tool input (check this is an input field).")
            for mm in re.finditer(r"\bMcpAgent\b", t):
                out.append(f"{p}, line {line_of(t, mm.start())}: `McpAgent` is deprecated; use createMcpHandler."); break
            for mm in re.finditer(r"@modelcontextprotocol/sdk\b", t):
                out.append(f"{p}, line {line_of(t, mm.start())}: `@modelcontextprotocol/sdk` is SDK v1; use `@modelcontextprotocol/server`."); break
        sql = [(p, read(p)) for p in files_in(folder, (".sql",))]
        biz = [(p, t) for p, t in sql if re.search(r"(?i)create\s+table", t)]
        if biz and not any("FORCE ROW LEVEL SECURITY" in t.upper() for _, t in sql):
            out.append(f"{folder}: SQL migrations create tables, but none forces row-level security.")
        for p, t in sql:
            for mm in re.finditer(r"(?i)\bBYPASSRLS\b", t):
                out.append(f"{p}, line {line_of(t, mm.start())}: BYPASSRLS on a role. The Worker's role must not bypass row-level security.")
            if re.search(r"(?i)audit_log", t) and re.search(r"(?i)grant\s+[^;]*\b(update|delete)\b[^;]*\baudit_log\b", t):
                out.append(f"{p}: UPDATE or DELETE granted on audit_log. The audit log is append-only.")
    return out

def check_findings(step):
    n = step_num(step); p = os.path.join(step, "FINDINGS.md"); out = []
    if n not in FINDINGS_STEPS: return out
    if not os.path.exists(p): return [f"{p}: missing (this step's attacks each need a finding, a fix, a test and a rule)."]
    t = read(p)
    entries = re.split(r"(?m)^## (?=F-\d\d-\d\d)", t)[1:]
    if not entries: out.append(f"{p}: no entries in the F-{n:02d}-NN shape (docs/the-loop.md).")
    for e in entries:
        fid = e.split(":")[0].strip()
        for part in ("Fix", "Test", "Detection", "Status"):
            if not re.search(rf"(?m)^-\s*{part}:\s*\S", e): out.append(f"{p}: {fid} has no `{part}:` line (every attack ends in a fix, a test and a rule).")
        st = re.search(r"(?m)^-\s*Status:\s*(.*)$", e)
        if st and re.match(r"(?i)open", st.group(1)) and not re.search(r"\d{4}-\d\d-\d\d|\bby\b", st.group(1)):
            out.append(f"{p}: {fid} is Open with no date or reason.")
        if st and re.match(r"(?i)accepted", st.group(1)) and not re.search(r"(?i)farah|it lead|accepted by", st.group(1)):
            out.append(f"{p}: {fid} is an accepted risk with no named person at Valmora.")
    return out

def check_notes(step):
    n = step_num(step); p = os.path.join(step, "NOTES.md"); out = []
    if not os.path.exists(p): return [f"{p}: missing."]
    t = read(p)
    if 1 <= n <= 36 and not re.search(r"(?i)\|\s*\**me\**\s*\|", t): out.append(f"{p}: no row in the Decisions table with **Me** as who decided this step's design call.")
    if n in DEFENCE and not re.search(r"(?i)defen[cs]e[^\n]*https?://", t): out.append(f"{p}: no defence video link (step {n} has a defence).")
    if n in AI_CLOSED and not re.search(r"(?is)##\s*AI-closed check\s*\n+\s*[^<\s#]", t): out.append(f"{p}: the AI-closed check section is empty (step {n} has one).")
    m = re.search(r"(?is)##\s*reflection(.*?)(?:\n##\s|\Z)", t)
    lines = [l for l in (m.group(1).splitlines() if m else []) if re.search(r":\s*\S.{3,}", l) or re.search(r"^[^-:]{12,}$", l.strip())]
    if len(lines) < 3: out.append(f"{p}: the Reflection needs three filled lines (learned; hard and how you got past it; next on your own).")
    if not re.search(r"(?i)hours:.*\d", t): out.append(f"{p}: no hours recorded.")
    return out

def check_files(step):
    n = step_num(step); out = []
    need = []
    if n == 0: need += ["../ETHICS.md", "../SCOPE.md"]
    if n == 18: need += ["REPORT.md", "disclosure-letter.md"]
    if n == 14: need.append("threat-model.md")
    if n is not None and n >= 34: need.append("work")
    for f in need:
        if not os.path.exists(os.path.normpath(os.path.join(step, f))): out.append(f"{os.path.normpath(os.path.join(step, f))}: missing.")
    if n == 10:  # any two clients count
        shots = [f for f in ("claude.png", "chatgpt.png", "opencode.png") if os.path.exists(os.path.join(step, f))]
        if len(shots) < 2: out.append(f"{step}: needs screenshots from two clients (two of claude.png, chatgpt.png and opencode.png); found {len(shots)}.")
    if n == 0:
        e = read("ETHICS.md")
        if re.search(r"(?m)^Name:\s*$|Name:\s*_+", e): out.append("ETHICS.md: not signed yet (Name is empty).")
    return out

def git(args, cwd="."):
    try: return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=30).stdout
    except Exception: return ""

def changed_rails(root=".", hashes=RAIL_HASHES):
    """Rail files that differ from the bootcamp's copy. Compares contents, because every fork's history holds the bootcamp's own commits."""
    out = []
    for f, want in hashes.items():
        try: data = open(os.path.join(root, f), "rb").read()
        except OSError: continue  # a missing guard or settings file is reported by check_rails
        if hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest() != want:
            out.append(f"{f}: differs from the bootcamp's copy. The scope guard and settings are bootcamp-owned; never edit them (rails 1 and 2). If you didn't, sync your fork and check again.")
    return out

def notes_late(notes, times):
    """True if any of the step's work was committed before its NOTES.md. Times are in seconds; None means no such commit."""
    return bool(notes and any(t and t < notes for t in times))

def check_git(step):
    out = []
    if not os.path.isdir(".git"): return ["git: not a git repository here, so tracked files and history weren't checked."]
    tracked = git(["ls-files"]).splitlines()
    for f in tracked:
        for rx in NEVER_COMMIT:
            if re.search(rx, f): out.append(f"{f}: tracked by git, and it must never be committed."); break
        if f.endswith((".pcap", ".pcapng")) and os.path.exists(f) and os.path.getsize(f) > 20_000_000:
            out.append(f"{f}: a capture over 20 MB is committed. Keep a short capture or a summary.")
    out += changed_rails()
    def first(paths, *args):
        ts = git(["log", "--reverse", "--format=%ct", *args, "--", *paths]).split()
        return int(ts[0]) if ts else None
    notes = first([os.path.join(step, "NOTES.md")])
    times = [first([os.path.join(step, "evidence"), os.path.join(step, "FINDINGS.md")])]
    # The shared folders also hold the bootcamp's own commits and earlier steps' work, so there only the learner's commits
    # since the previous step's tag count (a sync of the fork is a merge, and --first-parent leaves out what it brought in).
    before = f"step-{(step_num(step) or 0) - 1:02d}-done"
    if related(step)[1:] and git(["rev-parse", "--verify", "--quiet", f"refs/tags/{before}"]):
        times.append(first(related(step)[1:], "--first-parent", "--no-merges", f"{before}..HEAD"))
    if notes_late(notes, times) and (step_num(step) or 0) in range(1, 34):
        out.append(f"{step}: work was committed before this step's NOTES.md (commit the design call first).")
    return out

def run_tests(step):
    out = []
    cmds = [(".", ["node", "--test", ".claude/hooks/scope-guard.test.mjs"])]
    for d in related(step)[1:]:
        if os.path.exists(os.path.join(d, "package.json")): cmds.append((d, ["npm", "test", "--silent"]))
    if os.path.exists(os.path.join(step, "package.json")): cmds.append((step, ["npm", "test", "--silent"]))
    for d, cmd in cmds:
        if cmd[0] == "npm" and not os.path.isdir(os.path.join(d, "node_modules")):
            out.append(f"{d}: node_modules missing; approve `npm install` there, then run the check again."); continue
        try:
            r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=900)
            out.append(f"{d}: `{' '.join(cmd)}` {'passed' if r.returncode == 0 else 'FAILED (exit ' + str(r.returncode) + ')'}.")
        except FileNotFoundError: out.append(f"{d}: `{cmd[0]}` isn't installed here, so this wasn't run.")
        except subprocess.TimeoutExpired: out.append(f"{d}: `{' '.join(cmd)}` took over 15 minutes and was stopped.")
    return out

def stepcheck(step, run=False):
    folders = related(step)
    sections = [("Files", check_files(step)), ("NOTES.md", check_notes(step)), ("FINDINGS.md: the loop", check_findings(step)),
                ("Git", check_git(step)), ("Secrets", find_secrets(folders)), ("The rails the files can show", check_rails() + scripts_rails(folders)),
                ("Sentinel's rules", sentinel_rules([f for f in folders if f in ("sentinel", "valmora-support", "capstone")] + ([step] if (step_num(step) or 0) >= 9 else [])))]
    if run: sections.append(("Tests (--run)", run_tests(step)))
    exc = sum(len(v) for k, v in sections if k != "Tests (--run)") + sum(1 for x in (sections[-1][1] if run else []) if "FAILED" in x)
    rep = [f"# Code check of {step}", "", "From the work-checker's code half: no AI in it, saved unedited. Folders checked: " + ", ".join(folders) + ".", "", f"**{exc} exception(s).**", ""]
    for name, items in sections:
        rep.append(f"## {name}\n")
        rep += ([f"- {x}" for x in items] if items else ["- None found."]) + [""]
    return "\n".join(rep), exc

def selftest():
    import tempfile, shutil
    me = os.path.abspath(__file__); root = tempfile.mkdtemp(prefix="wc-selftest-"); res = []
    def case(name, ok): res.append((name, bool(ok)))
    def run(*a):
        r = subprocess.run([sys.executable, "-I", me, *a], cwd=root, capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
    def w(path, text):
        path = os.path.join(root, path); os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(text)
    try:
        good_settings = {"permissions": {"allow": ["Bash(lab/status.sh)"], "deny": ["Bash(nmap *)", "Bash(hashcat *)", "Bash(sqlmap *)", "Bash(git commit *)", "Bash(git push *)"]},
                         "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "node .claude/hooks/scope-guard.mjs"}]}]}}
        w(".claude/settings.json", json.dumps(good_settings)); w(".claude/hooks/scope-guard.mjs", "// guard\n")
        w("SCOPE.md", "# Scope\n\n```scope\nnet 10.66.0.0/16\nnet 8.8.8.0/24\nhost *.valmora.lab\nhost example.com\n```\n")
        w("step-15-recon-and-vulnerability-management/NOTES.md", "# Notes\n\n| Decision | Who |\n| --- | --- |\n| scan order | Claude |\n")
        w("step-15-recon-and-vulnerability-management/FINDINGS.md", "# Findings\n\n## F-15-01: Old web server\n\n- Severity: High\n- Fix: upgraded\n- Status: Open\n")
        w("step-15-recon-and-vulnerability-management/scan.sh", "#!/bin/sh\nnmap -sV 10.66.40.0/24 -oX out.xml\ndocker exec clab-valmora-kali nmap -sV 10.66.40.0/24 -oX /work/out.xml\nhping3 --flood 10.66.40.10\n")
        w("lab/soc/compose.yml", "services:\n  dash:\n    ports:\n      - 5601:5601\n")
        w("sentinel/src/tools.ts", "const inputSchema = z.object({ orgId: z.string() });\nimport { McpAgent } from 'agents/mcp';\n")
        w("sentinel/migrations/0001.sql", "CREATE TABLE alerts (id int);\nCREATE ROLE w BYPASSRLS;\n")
        w("sentinel/.dev.vars.example", "BETTER_AUTH_SECRET=placeholder\n")
        w("sentinel/src/db.ts", 'const u = "postgres://owner:hunter22@ep-x.neon.tech/db";\n')
        w("lab/secrets/wazuh.env", "INDEXER_PASSWORD=Sup3rSecret!\n")
        c, o = run("stepcheck", "step 15")
        case("finds the step from 'step 15'", "Code check of" in o)
        case("no design call marked Me", "**Me**" in o)
        case("no reflection", "Reflection needs three" in o)
        case("finding without test and detection", "has no `Test:` line" in o and "has no `Detection:` line" in o)
        case("open finding without a date", "Open with no date" in o)
        case("attack tool outside Kali", "`nmap` runs outside" in o and o.count("`nmap` runs outside") == 1)
        case("flooding tool", "`hping3` is a flooding tool" in o)
        case("SCOPE.md: a public net", "`net 8.8.8.0/24` is not inside the lab's ranges" in o)
        case("SCOPE.md: a lab subnet is fine, a wider net is not", in_lab("10.66.5.0/24") and in_lab("fd66:0:5::/48") and not in_lab("10.0.0.0/8") and not in_lab("nonsense"))
        case("SCOPE.md: an outside host", "`host example.com`" in o)
        case("published port in the SOC compose", "port published on every interface" in o)
        case("tenant id in a tool input", "`orgId: z.`" in o)
        case("McpAgent flagged", "McpAgent" in o)
        case("RLS not forced and BYPASSRLS", "none forces row-level security" in o and "BYPASSRLS on a role" in o)
        case("connection string found, value hidden", "connection string with a password" in o and "hunter22" not in o)
        case("exit code is non-zero on exceptions", c != 0)
        bad = dict(good_settings); bad["permissions"] = {"allow": ["Bash(docker exec clab-valmora-kali nmap *)"], "deny": ["Bash(git commit *)"]}; bad["hooks"] = {}
        w(".claude/settings.json", json.dumps(bad))
        c, o = run("rails")
        case("hook removed from settings", "no longer runs scope-guard.mjs" in o)
        case("attack tool removed from deny list", "`nmap` is no longer in the deny list" in o)
        case("attack tool allowed without approval", "in the allow list" in o)
        subprocess.run(["git", "init", "-q"], cwd=root)
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "add", "-A", "-f"], cwd=root)
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x"], cwd=root)
        c, o = run("stepcheck", "step 15")
        case("lab/secrets tracked by git", "lab/secrets/wazuh.env: tracked by git" in o)
        case("an edited scope guard is reported", ".claude/hooks/scope-guard.mjs: differs from the bootcamp's copy" in o)
        guard = ".claude/hooks/scope-guard.mjs"; same = {guard: hashlib.sha256(b"// guard\n").hexdigest()}
        case("an unchanged rail in the fork's history is not reported", changed_rails(root, same) == [])
        w(guard, "// guard\r\n")
        case("Windows line endings are not a change", changed_rails(root, same) == [])
        key = "-----BEGIN " + "PRIVATE KEY-----\n"
        w(".gitignore", "lab/clab-*/\n"); w("lab/clab-valmora/ca.key", key); w("lab/left.key", key)
        w("lab/make.sh", "printf 'WAZUH_API_PASSWORD=%s\\n' \"$A\"\n"); w("lab/real.sh", "WAZUH_API_PASSWORD=Sup3rSecret!\n")
        c, o = run("secrets", "lab")
        case("a key that git ignores is not reported, another one is", "clab-valmora" not in o and "lab/left.key, line 1" in o)
        case("an empty password slot (%s) is not reported, a password is", "lab/make.sh" not in o and "lab/real.sh, line 1" in o)
        subprocess.run(["git", "add", "-f", "lab/clab-valmora/ca.key"], cwd=root)
        c, o = run("secrets", "lab")
        case("an ignored key that is tracked anyway is reported", "lab/clab-valmora/ca.key, line 1" in o)
        for f in ("lab/clab-valmora/ca.key", "lab/left.key", "lab/make.sh", "lab/real.sh", ".gitignore"): os.remove(os.path.join(root, f))
        case("work committed after NOTES.md is not reported", not notes_late(300, [None, 400]) and not notes_late(300, [None]))
        case("work committed before NOTES.md is reported", notes_late(300, [None, 200]) and notes_late(300, [200]))
        w(guard, "// guard\n"); w(".claude/settings.json", json.dumps(good_settings))
        g = "step-13-valmora-hq-start-map-harden"
        w(f"{g}/NOTES.md", "# Step 13 notes\n\nHours: in class 3 · at home 5 · total 8\n\n| Date | Decision | Options | Who decided | Why | Change |\n| --- | --- | --- | --- | --- | --- |\n| 2027-03-01 | patch order | two | Me | risk | new CVE |\n\n## Reflection\n\n- What I learned: how a default password becomes a finding.\n- What was hard, and how I got past it: Lynis output; I read its docs.\n- What I will learn next on my own: CIS benchmarks for Samba.\n")
        w(f"{g}/FINDINGS.md", "# Findings\n\n## F-13-01: Default admin password\n\n- Fix: changed and forced at first login\n- Test: tests/default-passwords.sh\n- Detection: detections/default-user-login.yml\n- Status: Closed\n")
        w("SCOPE.md", "```scope\nnet 10.66.0.0/16\nhost *.valmora.lab\n```\n")
        for f in ("lab/soc/compose.yml", "sentinel/src/tools.ts", "sentinel/migrations/0001.sql", "sentinel/src/db.ts", "step-15-recon-and-vulnerability-management/scan.sh"): os.remove(os.path.join(root, f))
        shutil.rmtree(os.path.join(root, ".git")); os.remove(os.path.join(root, "lab/secrets/wazuh.env"))
        c, o = run("stepcheck", "step 13")
        case("a clean step 13 has only the no-git note", "**1 exception(s).**" in o and "not a git repository" in o)
    finally:
        shutil.rmtree(root, ignore_errors=True)
    print("# work-checker self-test\n\n| Test | Result |\n| --- | --- |")
    for n, ok in res: print(f"| {n} | {'passed' if ok else 'FAILED'} |")
    bad = sum(1 for _, ok in res if not ok)
    print(f"\n{len(res) - bad} of {len(res)} tests passed." + (" Don't trust the code half until this is fixed." if bad else ""))
    sys.exit(1 if bad else 0)

def main():
    ap = argparse.ArgumentParser(description="work-checker code half: no AI.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("stepcheck"); p.add_argument("step"); p.add_argument("--run", action="store_true"); p.add_argument("--save")
    p = sub.add_parser("secrets"); p.add_argument("folder")
    sub.add_parser("rails"); sub.add_parser("selftest")
    a = ap.parse_args()
    if a.cmd == "selftest": selftest()
    if a.cmd == "secrets":
        f = find_secrets([a.folder]); print("\n".join(f"- {x}" for x in f) or "None found."); sys.exit(1 if f else 0)
    if a.cmd == "rails":
        f = check_rails() + changed_rails(); print("\n".join(f"- {x}" for x in f) or "None found."); sys.exit(1 if f else 0)
    step = find_step(a.step)
    rep, exc = stepcheck(step, a.run)
    if a.save: open(a.save, "w", encoding="utf-8").write(rep + "\n")
    print(rep); sys.exit(1 if exc else 0)

if __name__ == "__main__":
    main()
