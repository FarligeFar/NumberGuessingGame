# Optional Feature: Acceptance-Driven Development (ATDD)

> **Status:** Disabled by default · **Core Impact:** Opt-in module · **Vendor-Neutral:** Plain Markdown + optional GitHub templates

An **opt-in, decoupled** workflow where your team's **`QA Tester`** writes independent, black-box acceptance tests *before* the **`Engineer`** writes production code—and those tests are locked so the `Engineer` cannot lower the bar it is judged against.

---

## Why This Matters

When the same agent writes both the implementation and the tests, a green test only proves the code matches that agent's *own assumption*. Separating test authorship from implementation—and proving new acceptance tests **fail on the base commit** before the change—catches misunderstood requirements and shortcut solutions early.

---

## The 4 Interlocking Principles

1. **Test before implementation:** Acceptance criteria (Given/When/Then) and tests are drafted before production code exists.
2. **Independent black-box authorship:** `QA Tester` works from requirements and public interfaces/contracts—not the `Engineer`'s internal code—and actively hunts for shortcut solutions that could cheat weak tests.
3. **Technical lock / separation of duties:** Once approved by a human, `Engineer` cannot modify acceptance tests (it can only *propose* a change for human sign-off).
4. **Documented proof (receipt):** New acceptance tests must **fail on the base commit** before the change and **pass on the change commit**.

---

## When to Enable (Risk-Based Team Flow)

| Change Type | Recommended Team Flow |
| :--- | :--- |
| Typo / trivial edit | `Engineer` only — skip ATDD lock |
| Small feature with clear acceptance criteria | `Engineer` (writes unit tests first) + `Reviewer` — skip separate acceptance-test lock |
| Hidden-bug / regression risk | `QA Tester` writes black-box tests **before** `Engineer` implements; `Reviewer` audits diff & shortcut coverage ([`atdd-loop.md`](./atdd-loop.md)) |
| Business-critical / security / billing | Full 4-role ATDD: `Architect` contracts → `QA Tester` black-box + shortcut tests + parallel `Reviewer` audit → human lock & red-on-base receipt → `Engineer` implements → `Reviewer` verifies diff & untouched tests (plus optional mutation testing) |

> **Relation to `roles/architect.md`:** By default, `roles/architect.md` encourages drafting test plans *in parallel while implementation is underway*. When you opt into ATDD for a medium/high-risk change, ATDD intentionally overrides that timing—locking acceptance tests **before** `Engineer` starts production code—while keeping everything before and after the lock collaborative and bidirectional.

---

## Markdown Rules vs. Hard Enforcement

- **Plain Markdown (this folder):** Defines the collaborative process, shortcut-hunting checklist, role boundaries, and receipt format. Works in any IDE, Git host, or agent runner.
- **Git host / harness (for *real* enforcement):** Prompts cannot physically block file edits. For hard enforcement on GitHub, copy and adapt [`templates/`](./templates/):
  - [`templates/CODEOWNERS.example`](./templates/CODEOWNERS.example) — Require human Code Owner approval for `tests/acceptance/`, `.github/CODEOWNERS` itself, CI workflows, and test-runner configs.
  - [`templates/acceptance-red-on-base.yml.example`](./templates/acceptance-red-on-base.yml.example) — **Single-PR** GitHub Actions template proving new/changed acceptance tests fail on the base commit (`base.sha`) and pass on the PR branch.
  - **Caveats to know before enabling:**
    - **GitHub `CODEOWNERS` limits:** Solo developers cannot approve their own PR (use a separate bot/machine account for the agent), and private-repo `CODEOWNERS` / ruleset enforcement requires a paid GitHub plan—see [`templates/CODEOWNERS.example`](./templates/CODEOWNERS.example) for details.
    - **Container read-only mounts (`:ro`):** Test runners often write caches or snapshots (`__pycache__`, Jest snapshots) inside test folders; redirect cache/snapshot paths outside `tests/acceptance/` before mounting `:ro`.
    - **Optional high-stakes extras:** Cross-vendor models and mutation testing on critical logic (see [`atdd-loop.md`](./atdd-loop.md)).

---

## How to Enable (Opt-In)

1. Add one opt-in line to your `AGENTS.md` under `Optional Features`:
   ```markdown
   - **Acceptance-Driven Dev (enabled):** For medium/high-risk changes, follow `features/acceptance-driven-dev/atdd-loop.md` before implementation.
   ```
2. *(Optional, for hard enforcement)* Adapt [`templates/CODEOWNERS.example`](./templates/CODEOWNERS.example) to `.github/CODEOWNERS` and [`templates/acceptance-red-on-base.yml.example`](./templates/acceptance-red-on-base.yml.example) to `.github/workflows/`.

### How to Disable

Delete that line from `AGENTS.md` (and remove any copied workflow/`CODEOWNERS` rules if no longer needed).

---

## What's Inside

| File | Purpose |
| :--- | :--- |
| [`atdd-loop.md`](./atdd-loop.md) | 6-step collaborative ATDD loop with bidirectional feedback and receipt format |
| [`templates/CODEOWNERS.example`](./templates/CODEOWNERS.example) | Optional GitHub `CODEOWNERS` template (self-owned + runner config reminder) |
| [`templates/acceptance-red-on-base.yml.example`](./templates/acceptance-red-on-base.yml.example) | Optional single-PR GitHub Actions template (split setup, pinned `base.sha`, deletion guard) |
