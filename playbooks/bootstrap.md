# Playbook: Brownfield Bootstrap

A lightweight, low-token checklist for safely adopting `ai-dev-team` in an existing repository.

**Core rule:** Never clobber existing project files, tool configs, or CI—inspect first, merge carefully, keep `AGENTS.md` lean, and verify every command before saving.

---

## 1. Pre-Flight Check (No Clobbering)

- [ ] Capture baseline `git status` first so pre-existing dirty files are not confused with bootstrap edits.
- [ ] Never overwrite an existing `README.md` or `LICENSE`.
- [ ] Detect existing AI, GitHub, and workflow configs before copying anything:
  - `AGENTS.md` and `CLAUDE.md`
  - `.agents/`, `.claude/`, `.cursor/`
  - `.github/copilot-instructions.md`, `.github/CODEOWNERS`, `.github/workflows/`
- [ ] Merge manually instead of blind-overwriting any existing file or folder.
  - On Windows PowerShell, check targets with `Test-Path` before copying—`Copy-Item -Recurse` can nest folders inside existing targets (see [`README.md#how-tools-connect-to-agentsmd`](https://github.com/FarligeFar/ai-dev-team#how-tools-connect-to-agentsmd)). Note shell syntax differences (`FOO=bar`, `&&` in PS 5.1) when recording commands.
- [ ] Copy only missing core files at the repo root: `AGENTS.md`, `roles/`, `playbooks/`, and `docs/` (so relative links to `docs/orchestration-guide.md` and `docs/quota-tips.md` resolve offline).
  - If `AGENTS.md` already exists, merge `Project Context`, `Team Philosophy`, `Role Map`, `Shared Guardrails`, `Shared Artifacts & Handoff Format`, and `Reusable Playbooks` without deleting existing rules. When re-running on an already-bootstrapped repo, update existing sections instead of duplicating them.
- [ ] Skip `CLAUDE.md` unless the team uses Claude Code; if `CLAUDE.md` already exists, merge `@AGENTS.md` into it rather than replacing it.

## 2. Discover Stack & Commands (Hard-Capped Project Context)

- [ ] Inspect **only** build manifests and CI configs (e.g., `package.json`, `pyproject.toml`, `requirements*.txt`, `go.mod`, `Cargo.toml`, `*.csproj`/`*.sln`, `pom.xml`/`build.gradle*`, `Makefile`, `justfile`, `Taskfile.yml`, `.github/workflows/*`, `.gitlab-ci.yml`)—do not crawl the codebase.
- [ ] Remove the `Template Notice` callout in [`AGENTS.md`](../AGENTS.md), update its intro line (replace `"the ai-dev-team template repository"` with the adopting project's description), and fill **only** the 5 `Project Context` placeholders (`Project Name`, `Primary Stack`, `Test Command`, `Lint / Typecheck Command`, `Build Command`), reserving space under `Project Context` solely for Section 3's short `### Key Docs` bullet list.
- [ ] Keep each field to 1 line (keep both lint and typecheck commands when separate; for monorepos/polyglot repos, list the root runner or a short `api: ...; web: ...` pair and link workspace docs under `### Key Docs`). For multi-step CI `run:` blocks, avoid joining with `;` (it can mask an earlier non-zero exit code)—keep commands separate or use `&&` where supported (PowerShell 5.1 lacks `&&`). When a CI wrapper tool is not installed locally, keep the CI command as primary (`unverified in bootstrap env: <reason>`) and optionally note a passing native/stdlib fallback. Write `N/A — <reason>` strictly when a command does not exist in the repo yet.
- [ ] Keep total `AGENTS.md` lean per [`docs/quota-tips.md`](../docs/quota-tips.md)—never paste directory trees, style essays, or dependency dumps inside `AGENTS.md`.

## 3. Preserve Domain Rules (Progressive Disclosure)

- [ ] Check for existing `docs/`, `CONTRIBUTING.md`, `SECURITY.md`, ADRs, lint/format configs, or legacy AI rules.
- [ ] Place high-signal doc links in a short `### Key Docs` bullet list under `Project Context` in `AGENTS.md`, 1 concise line each (`path/to/doc` — `1-phrase scope`, ~5–8 links max), instead of copying prose into `AGENTS.md`.
- [ ] Leave existing tool/linter configs as the source of truth rather than restating formatting rules in Markdown.

## 4. Optional Adapters & Features (Opt-In Only)

- [ ] Verify `AGENTS.md`, `roles/`, `playbooks/`, and `docs/` exist at the repo root before enabling any adapter.
- [ ] Copy only adapters for tools the team actively uses, following each adapter's `README.md` in `adapters/` (`Test-Path` check + manual merge if the target folder already exists).
- [ ] Keep all modules in `features/` **OFF** by default unless explicitly requested by the Human Lead.
- [ ] When `adapters/` or `features/` are **not** copied, unlink (leave as plain code paths) or remove the relative links pointing to them in copied `AGENTS.md`, `playbooks/`, and `docs/` so no dead local links remain.

## 5. Verification Gate

- [ ] Confirm discovered commands are local and non-destructive before running; never install deps, mutate lockfiles, or print `.env`/secrets without approval. Check `git ls-files` (or disable cache/bytecode writes, e.g., `PYTHONDONTWRITEBYTECODE=1`) so verification does not mutate accidentally tracked generated files.
- [ ] Run every populated `Test Command`, `Lint / Typecheck Command`, and `Build Command` once; confirm exit code `0`.
- [ ] Never invent or leave guessed commands in `AGENTS.md`: keep manifest/CI-confirmed commands that cannot run and distinguish **env-blocked** (`(unverified in bootstrap env: <reason>)`) from a **pre-existing red suite** on base (`(pre-existing failure on base: <summary>)`); reserve `N/A — <reason>` strictly for commands absent from the repo.
- [ ] Post-bootstrap checks: `Template Notice` removed, intro line updated, no leftover `<...>` placeholders, `### Key Docs` and copied Markdown files have no dead relative links (after unlinking/removing uncopied optional folders), and `features/` stayed OFF (no unintended opt-in lines or workflows added).
- [ ] Compare `git status` and `git diff` against baseline for protected paths (`README.md`, `LICENSE`, `.github/`, `CLAUDE.md`, `.agents/`, `.claude/`, `.cursor/`, lockfiles/artifacts, and no accidental deletions in merged `AGENTS.md`).

---

## 6. Copy-Paste Bootstrap Prompt

Paste this prompt to have an agent bootstrap an existing repository safely:

```text
Bootstrap ai-dev-team (from <template path or repo URL>) in this existing repository following playbooks/bootstrap.md:
1. Run the Pre-Flight Check first (record baseline `git status`, check existing files with `Test-Path`/`ls`, never overwrite `README.md`, `LICENSE`, or existing `AGENTS.md`, `CLAUDE.md`, `.github/`, `.agents/`, `.claude/`, or `.cursor/`; copy missing `AGENTS.md`, `roles/`, `playbooks/`, and `docs/`, and merge/update sections idempotently without deleting existing rules).
2. Inspect only manifests and CI workflows to remove the Template Notice callout in `AGENTS.md`, update its intro line, fill the 5 Project Context lines (1 line each, both lint and typecheck if separate, brief `api: ...; web: ...` for monorepos, keep CI commands separate or `&&`-chained rather than `;`, `N/A — <reason>` strictly if absent), and add up to 5–8 one-line `### Key Docs` links.
3. Keep adapters opt-in (confirm `AGENTS.md`, `roles/`, `playbooks/`, and `docs/` exist first), leave `features/` disabled unless requested, and unlink/remove relative links to uncopied optional folders (`adapters/`, `features/`) in copied Markdown files.
4. Confirm commands are local/non-destructive (no dep installs, lockfile edits, or secret printing; avoid dirtying tracked cache/bytecode files), run every populated Test, Lint/Typecheck, and Build command once for exit code `0` (distinguish env-blocked vs. pre-existing red suite), run post-bootstrap checks (`Template Notice` removed, intro line updated, no `<...>` placeholders, no dead relative links, `features/` OFF), verify `git status`/`git diff` on protected paths, and report using the Handoff Format in `AGENTS.md`.
```

## 7. Updating from Upstream

- Diff upstream `AGENTS.md`, `roles/`, `playbooks/`, and `docs/` against your local copy before merging.
- Merge structural improvements and guardrail updates manually—never overwrite `Project Context`, `### Key Docs`, or local repo rules.
- Re-verify relative Markdown links and `git status` / `git diff` before committing.
