# Quota & Token Efficiency Tips

Multi-agent workflows multiply both speed and token consumption. These practical habits keep your runs fast, sharp, and well within subscription quotas (such as **Google AI Pro**, Cursor Pro, Claude Pro, or Copilot plans).

---

## 1. Match Team Size to Risk & Blast Radius (Not File Count)

| Risk / Blast Radius | Recommended Roles | Why |
| :--- | :--- | :--- |
| Low risk (typos, docs, trivial UI copy) | `Engineer` only | Avoids 3× overhead for non-functional edits |
| Medium risk (isolated feature, low blast radius) | `Engineer` + `Reviewer` | Catches bugs without full `Architect` ceremony |
| High risk (auth, SQL, secrets, billing, public APIs, even in 1 file) | `Architect` + `Engineer` + `Reviewer` + `QA Tester` | Prevents expensive rework and security/data regressions |

## 2. Keep `AGENTS.md` and Rules Lean

- Always-on rules are loaded into **every** agent turn.
- Keep `AGENTS.md` concise and link out to `roles/`, `playbooks/`, and `docs/` so agents only read what they need (**progressive disclosure**).
- Avoid pasting entire style guides or API docs into `AGENTS.md`—link to the relevant file path instead.

## 3. Pass Focused Context, Not Whole Repos

- Give each role **exact file paths, diffs, or error logs** rather than asking it to "scan the whole codebase."
- For **Reviewer**, share the diff (`git diff`) plus the 2–3 lines of task context.
- For **QA Tester**, share the acceptance criteria and changed entry points—not the full design history.

## 4. Use Lighter Models for Scoped, Mechanical Tasks

When your IDE or runner lets you choose models per role or subagent:

- **Heavier / deeper reasoning models:** Architect decisions, subtle security reviews, tricky debugging.
- **Faster / lighter models:** Boilerplate tests, simple doc updates, quick diff sanity checks, formatting/cleanup.

## 5. Cap Context Growth

- Start a **fresh conversation** when switching to an unrelated feature or after a long debugging spiral.
- In runners that support context compaction (e.g., `/compact`), summarize completed phases before starting the next.
- Ask agents to return **concise structured handoffs** (like the format in `AGENTS.md`) instead of narrating every command they ran.

## 6. Fail Fast on Ambiguity

- One clarifying question costs ~50 tokens. Implementing the wrong architecture across four parallel agents costs thousands.
- When requirements are fuzzy, have **Architect** list 2–3 sharp questions for the human lead before spawning Engineers.

## 7. Avoid Redundant Parallel Work

- Don't launch two Engineers touching the same file unless you are explicitly comparing two approaches.
- Use isolated branches/worktrees only when parallel edits truly need isolation.
- Run **read-only** roles (Reviewer) concurrently with **QA Tester** to get maximum signal per minute without merge conflicts.
