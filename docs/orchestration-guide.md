# Orchestration Guide

How to run `ai-dev-team` as a **collaborative, parallel team** rather than a rigid waterfall.

The patterns below work in **any** environment (separate chat tabs, CLI sessions, IDE subagents, or native orchestrators). Tool-specific shortcuts for Google Antigravity are listed at the bottom as an optional appendix.

---

## Pattern 1: Solo Feature (Small Changes)

Not every task needs four agents.

- **Best for:** Typos, docs-only edits, small bug fixes, single-function edits.
- **Flow:** Run **Engineer** directly using `AGENTS.md` → complete Section 1 of [`playbooks/pr-checklist.md`](../playbooks/pr-checklist.md), record checks run, and mark Sections 2–3 `N/A — low-risk solo change` (excluding auth, secrets, public APIs, DB schemas, and CI/config changes).

---

## Pattern 2: Parallel Design + Early Risk Check

- **Best for:** Medium-to-large features, schema/API changes, auth flows.
- **Flow:**
  1. **Architect** drafts the design, API contract, and parallelizable slices.
  2. In parallel, **Reviewer** audits the design for security/edge-case risks while **QA Tester** turns acceptance criteria into a test checklist.
  3. **Architect** incorporates feedback before code starts.

---

## Pattern 3: Parallel Build, Review & Verify Loop

```mermaid
flowchart LR
    Plan["Agreed Scope<br/>(AGENTS.md + Plan)"]
    Eng["Engineer<br/>(Implements Slice)"]
    Rev["Reviewer<br/>(Read-Only Audit)"]
    QA["QA Tester<br/>(Tests & UI Checks)"]
    Done(["Human Approval / Merge"])

    Plan --> Eng
    Eng --> Rev
    Eng --> QA
    Rev -.->|"Findings"| Eng
    QA -.->|"Repro steps"| Eng
    Rev --> Done
    QA --> Done
```

- **Best for:** Multi-file features, bug fixes with regression risk, pre-PR verification.
- **Why it beats waterfall:** **Reviewer** and **QA Tester** work in parallel the moment a diff exists, feeding findings back to **Engineer** simultaneously instead of waiting for sequential gates.

---

## Pattern 4: Adversarial Bug Hunt

- **Best for:** Flaky bugs, tricky regressions, production incidents.
- **Flow:**
  1. **QA Tester** isolates a reliable reproduction case or failing test.
  2. **Architect** (optional) and **Engineer** propose and evaluate competing root-cause hypotheses in parallel.
  3. **Engineer** applies the minimal fix; **Reviewer** checks for regressions; **QA Tester** verifies the repro now passes.

---

## Pattern 5: Parallel Refactor / Sharded Work

- **Best for:** Upgrading multiple independent modules, adding tests across several packages.
- **Flow:**
  1. **Architect** defines the exact target pattern and splits work into non-overlapping file slices.
  2. Multiple **Engineer** instances run in parallel—one slice per agent (ideally in isolated branches/worktrees).
  3. One **Reviewer** checks consistency across the combined diff while **QA Tester** runs the full suite.

---

## Optional Runner Mapping: Google Antigravity

If you use the optional `.agents/` Antigravity adapter, these built-in Antigravity workflows pair naturally with the patterns above:

| Antigravity Command / Feature | When to Use It | Mapping to `ai-dev-team` |
| :--- | :--- | :--- |
| **`/teamwork`** | Large multi-role features needing coordinated specialists with shared goals | Runs Architect, Engineer, Reviewer, and QA Tester collaboratively with feedback loops |
| **`/swarm`** | Parallel peer collaboration across independent slices or live back-and-forth critique | Spawns named workers (e.g., `engineer-api`, `engineer-ui`, `reviewer`, `qa-tester`) sharing a message board |
| **`/boost`** | Hard architectural problems, tricky bugs, or high-stakes changes needing deeper reasoning & verification | Pairs deeper planning with multiple perspectives before committing code |
| **`/run-workflow`** | Repeatable, structured fan-out/fan-in pipelines (e.g., audit 10 modules, then aggregate findings) | Orchestrates parallel Reviewer or QA Tester passes in code and summarizes results |

> **Note:** Those slash commands depend on the host Antigravity environment's built-in workflows—they are not files bundled inside `adapters/antigravity/.agents/`. You can also use Antigravity's native subagents without any slash command—just mention the role files (e.g., *"Follow `roles/reviewer.md` and review my current diff in read-only mode"*). Direct `.agents/agents/*.md` invocation spawns read-only; see [`.agents/rules/team-protocol.md`](../.agents/rules/team-protocol.md) for `define_subagent` runtime tool wiring.
