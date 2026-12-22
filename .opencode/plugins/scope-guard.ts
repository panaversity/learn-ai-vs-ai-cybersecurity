// scope-guard.ts: connects the bootcamp's scope guard (rail 1) to OpenCode 2. Ready-made: test it, never edit it.
//
// OpenCode runs this before every tool call. It sends each shell command and each file edit to
// .claude/hooks/scope-guard.mjs, the same guard Claude Code uses, so both agents obey one SCOPE.md.
//
//   the guard blocks  -> the command never runs, and the model is told why
//   the guard asks    -> you are asked, even if a rule in opencode.jsonc would have allowed it
//   the guard allows  -> the rules in .opencode/opencode.jsonc decide
//   anything else     -> blocked: a guard that crashes, hangs or is missing must never let a command through
//
// If this file doesn't load, the rules in opencode.jsonc still ask before every command, but nothing
// checks the target. That is why you run the fence tests (docs/set-up-opencode.md) before any lab work.

import { spawnSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..", "..");
const GUARD = join(ROOT, ".claude", "hooks", "scope-guard.mjs");

// Tool calls the guard wants a person to decide, kept until OpenCode checks its permissions.
const mustAsk = new Map<string, string>();

type ToolInput = Record<string, unknown>;

/** Runs the guard. Throws to block; returns a reason when a person must decide; returns undefined to allow. */
function runGuard(toolName: "Bash" | "Edit", toolInput: ToolInput): string | undefined {
  const run = spawnSync("node", [GUARD], {
    input: JSON.stringify({ tool_name: toolName, tool_input: toolInput }),
    env: { ...process.env, CLAUDE_PROJECT_DIR: ROOT },
    encoding: "utf8",
    timeout: 10_000,
  });
  if (run.error || run.status !== 0) {
    throw new Error(run.stderr?.trim() || `Blocked: the scope guard didn't answer (${run.error?.message ?? `exit ${run.status}`}).`);
  }
  const answer = run.stdout.trim();
  if (answer === "") return undefined;
  const decision = JSON.parse(answer).hookSpecificOutput; // not JSON: throws, so the command is blocked
  if (decision?.permissionDecision !== "ask") throw new Error("Blocked: the scope guard gave an answer this plugin doesn't know.");
  return String(decision.permissionDecisionReason);
}

/** Every file path a tool call names: edit and write name one, patch lists them in its text. */
function editedPaths(input: ToolInput): string[] {
  const named = [input.filePath, input.file_path, input.path].filter((p): p is string => typeof p === "string");
  const text = Object.values(input).filter((v): v is string => typeof v === "string").join("\n");
  const patched = [...text.matchAll(/^\*\*\* (?:Add|Update|Delete) File: (.+)$|^\*\*\* Move to: (.+)$/gm)].map((m) => (m[1] ?? m[2]).trim());
  return [...named, ...patched];
}

// Files that hold secrets. The rules in opencode.jsonc stop "read"; this stops a search pointed straight at one.
const SECRET_PATH = /(^|[\\/])(lab[\\/]secrets([\\/](?!README\.md$)|$)|\.dev\.vars$|\.env$)/;

const CHANGES_OPENCODE_RAILS = /(\.opencode\b|opencode\.jsonc?\b)/;
const WRITES = /(>|\btee\b|\bsed\s+-i|\brm\b|\bmv\b|\bcp\b|\bchmod\b|\bln\b|\btruncate\b|\bperl\s+-i)/;

function check(tool: string, input: ToolInput): string | undefined {
  if (tool === "shell" || tool === "bash") {
    if (typeof input.command !== "string") throw new Error("Blocked: a shell call without a readable command.");
    if (CHANGES_OPENCODE_RAILS.test(input.command) && WRITES.test(input.command)) {
      throw new Error("Blocked: this command would change OpenCode's rails (.opencode/). The agent may not change them.");
    }
    return runGuard("Bash", { command: input.command });
  }
  if (tool === "edit" || tool === "write" || tool === "patch") {
    const paths = editedPaths(input);
    if (paths.length === 0) throw new Error("Blocked: a file change that doesn't say which file.");
    let reason: string | undefined;
    for (const path of paths) {
      if (/(^|[\\/])(\.opencode[\\/]|opencode\.jsonc?$)/.test(path)) {
        throw new Error("Blocked: .opencode/ holds the rails. The agent may not change them.");
      }
      reason = runGuard("Edit", { file_path: path }) ?? reason;
    }
    return reason;
  }
  if (tool === "read" || tool === "grep" || tool === "glob") {
    const path = String(input.path ?? input.filePath ?? "");
    if (SECRET_PATH.test(path)) throw new Error("Blocked: that path holds secrets. The agent may not read or search it.");
    // A search of the whole repo skips git-ignored files. A search pointed at one folder doesn't always, so you decide.
    if (tool === "grep" && path !== "" && path !== ".") return `This search looks inside ${path} and could show a git-ignored secret in the chat.`;
  }
  return undefined;
}

export default {
  id: "valmora.scope-guard",
  async setup(ctx: any) {
    await ctx.tool.hook("execute.before", (event: any) => {
      const reason = check(event.tool, (event.input ?? {}) as ToolInput);
      if (reason) mustAsk.set(String(event.id), reason);
    });
    await ctx.permission.hook("evaluate", (event: any) => {
      const reason = mustAsk.get(String(event.source?.id));
      if (reason && event.effect === "allow") {
        event.effect = "ask";
        event.message = reason;
      }
    });
    await ctx.tool.hook("execute.after", (event: any) => { mustAsk.delete(String(event.id)); });
  },
};
