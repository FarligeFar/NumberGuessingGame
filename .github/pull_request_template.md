## Summary

<!-- 1–3 lines describing what changed and why. -->

- **Backlog ID:** `MNT-xx` / `DEV-xx`

## Test Target

- [ ] `tests/acceptance/` (red-on-base / green-on-PR)
- [ ] `test_*.py` characterization / unit tests
- [ ] `doc/spike checklist` (no runtime code change)

## Verification & Coverage

- [ ] `python -m unittest discover -v` — pass (exit `0`)
- [ ] `python -m unittest discover -v -s tests/acceptance -p "test_*.py"` — pass (exit `0`)
- [ ] CI coverage check (`coverage run -m unittest discover -v && coverage report -m`) — pass

## ATDD Receipt

- **Model:** `<model name>`
- **Base commit red:** `<sha>` — `<failing test / assertion summary or N/A>`
- **PR commit green:** `<sha>` — `<passing summary or N/A>`
- **`tests/acceptance/` modified by Engineer?:** `No` / `Yes (explain why)`

## Reviewer Handoff Packet

- **`git status`:**
  ```text
  <paste `git status --short`>
  ```
- **`git diff` summary:**
  ```text
  <paste `git diff --stat`>
  ```
- **Exact new/modified `tests/acceptance/` paths:** `<none or list paths>`

## CODEOWNERS Checklist

Mark any protected paths touched by this PR (owner review required):

- [ ] `/.github/workflows/`
- [ ] `/tests/acceptance/`
- [ ] `/.vscode/settings.json`
- [ ] `/.agents/`
- [ ] `/.github/CODEOWNERS`
