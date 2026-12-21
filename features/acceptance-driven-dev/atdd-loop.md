# The 6-Step ATDD Loop

An opt-in, collaborative workflow separating **acceptance test authorship** (`QA Tester`) from **implementation** (`Engineer`) for changes with meaningful business or regression risk.

Everything **before** and **after** the lock stays parallel and bidirectional—the single intentional gate is human approval of the acceptance tests before `Engineer` writes production code.

---

## Step 0: Lock the Public Contract (`Architect` / Human Lead)

Before `QA Tester` writes tests, make sure the public contract exists (even for medium-risk tasks where `Architect` might otherwise be skipped):
- Module/import path, function/API signatures (including parameter names/types), and error types.
- Determinism strategy (e.g., injected clock vs. fake timers) so tests don't leak testability hacks into public APIs unapproved.
- **`Test Target`:** declare one of the three canonical values before writing any tests:
  - `tests/acceptance/` (red-on-base) — new behavior or bug fix that fails on base commit under `acceptance-check.yml`
  - `test_*.py` (characterization) — tests for *already-working* behavior (must NOT go in `tests/acceptance/`)
  - `doc/spike checklist` — docs-only, process-only, workflow-only, or time-boxed spike items

## Step 1: Write Black-Box Tests First (`QA Tester`)

Using requirements, acceptance criteria, and public interfaces/contracts from `Architect` (**not** internal implementation details):
- Write scenarios in **Given / When / Then** form inside a dedicated directory (recommended: `tests/acceptance/`).
- Test observable behavior at the boundary (API, CLI, or UI contract) so tests survive refactoring.
- Keep acceptance tests self-contained when possible (avoid silently adding shared helpers or new dev dependencies in the same PR unless pre-existing on `<default-branch>`).

## Step 2: Shortcut Audit — Parallel Peer Check (`QA Tester` ↔ `Reviewer` ↔ `Architect`)

In parallel, ask: *"What is the laziest literal shortcut that would make these tests pass without truly solving the requirement?"*

Example:
- Requirement: *"API rate limiter caps requests at 5 per minute per API key."*
- Weak test: sends 6 requests from one key in a second → passes if the code just uses a global counter shared by all keys!
- Strong test: **also** verifies a *second* API key is unaffected while the first key is throttled, and that the first key resets after the window expires.

`QA Tester` adds tests for the likeliest shortcuts; `Reviewer` (read-only) audits for blind spots; `Architect` clarifies any ambiguous contract edge cases.

## Step 3: Red Check on Base Commit (`QA Tester`)

Run the **new draft** acceptance tests against the **pinned base commit** (without any production changes):
- They **must fail (red)** with an actual assertion failure—not a dependency install error, syntax error, or empty test collection.
- **Greenfield exception:** When testing a brand-new module or symbol that does not exist yet on the base commit, either land a minimal stub first or explicitly allow `ImportError`/`AttributeError` for that named missing symbol.
- If a **new draft test** is already green on the base commit, it does not measure the new requirement—rewrite or remove that new draft test (never delete existing approved tests without explicit human approval).

## Step 4: Human Approval & Lock

- Human lead reviews the small set of acceptance criteria and tests (high leverage before code exists).
- Choose the locking model that matches your CI setup:
  - **Single-PR model** (works with [`templates/acceptance-red-on-base.yml.example`](./templates/acceptance-red-on-base.yml.example)): `QA Tester` adds tests on the PR branch → red-on-base + green-on-PR both run in CI → `CODEOWNERS` blocks tampering with `tests/acceptance/` during review.
  - **Two-PR model** (strongest separation): PR 1 merges approved tests-only (with red-on-base check *only*—green check is skipped because implementation doesn't exist yet); PR 2 implements the feature against the already-merged locked tests (green check required, `tests/acceptance/` untouched). *(Caveat: merging failing tests onto `<default-branch>` temporarily turns `<default-branch>` red and blocks unrelated parallel PRs unless you mark them pending/xfail until PR 2 or target a short-lived feature branch.)*
- **Bidirectional escape hatch:** If `Engineer` discovers a test encodes an impossible, contradictory, or outdated contract, `Engineer` **pushes back** to `QA Tester` / `Architect` and *proposes* a test update—never silently edits `tests/acceptance/`.

## Step 5: Implement Against the Contract (`Engineer`)

- Implement the smallest clean change that makes the locked acceptance tests pass.
- `Engineer` may still write internal unit tests elsewhere (e.g., `tests/unit/`).
- Run the project's test, lint/typecheck, and build commands from `AGENTS.md`.

## Step 6: Verification Receipt & Review (`Reviewer` + `QA Tester`)

Before merge (or before human sign-off in local/non-PR workflows), attach this compact receipt alongside `QA Tester`'s normal `### QA Verdict` / `### Test Matrix` (from `roles/qa-tester.md`):

```markdown
### ATDD Receipt
- **Model:** `Single-PR` | `Two-PR`
- **Base commit tested (red):** `<sha>` → `<X test methods / Y subtest assertion failures>`
- **Change commit tested (green):** `<sha>` → `<Z passed, 0 skipped>`
- **`tests/acceptance/` modified by Engineer?** `No` | `Yes — approved by <human>`
- **Shortcut tests included:** `<1–2 lines>`
- **Mutation test (optional):** `<tool + score / N/A>`
```

*(Optional high-stakes extras: run `QA Tester` and `Engineer` on different model families to reduce shared misreadings, and run mutation testing such as Stryker or `mutmut` on business-critical modules.)*
