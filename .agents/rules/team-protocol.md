---
description: Collaborative multi-agent team protocol anchored in AGENTS.md
---

# Team Protocol

1. Treat `AGENTS.md` at the repository root as the single source of truth for project context, roles, and guardrails.
2. Operate collaboratively, not waterfall: run independent work (design audit, test planning, diff review, QA checks) in parallel whenever safe.
3. Preserve role write boundaries defined in `roles/*.md`—in particular, **Reviewer** is strictly read-only—plus any enabled optional-feature limits (e.g., `features/acceptance-driven-dev/atdd-loop.md`, `features/self-optimization/optimizer.md`).
4. Register subagents at runtime with `define_subagent` instead of directly invoking `.agents/agents/*.md` (Antigravity spawns direct `.agents/agents/*.md` invocations read-only and has no documented write-tool frontmatter key):
   - `engineer`: `EnableWriteTools: true`, `EnableMCPTools: false`, `EnableSubagentTools: false` (or use the main session for solo edits).
   - `qa-tester`: `EnableWriteTools: true`, `EnableMCPTools: true` *(only when UI/browser MCP checks are needed)*, `EnableSubagentTools: false`.
   - `reviewer`: `EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false` (true read-only; parent passes `git diff <base>...HEAD` and `git status`).
   - `architect`: `EnableWriteTools: false` *(`true` only when persisting specs/ADRs)*, `EnableMCPTools: false`, `EnableSubagentTools: false` *(`true` only when explicitly designated Team Lead)*.
   - `EnableWriteTools: true` is a coarse boolean bundling file writes and shell execution, so check `git diff`/`git status` after `qa-tester` or doc-writing `architect` runs.
5. Use the shared handoff format in `AGENTS.md`.
6. Do not claim a task is done without running all configured verification commands from `AGENTS.md` (test, lint/typecheck, and build) and reporting exit codes/results, or clearly stating why a command could not run. Any edit after **Reviewer** or **QA Tester** sign-off invalidates their prior verdict and requires re-verification before claiming `READY`.
