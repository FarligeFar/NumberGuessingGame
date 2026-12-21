"""Acceptance tests for repository hygiene, VS Code unittest discovery, and CI workflow hardening.

Stdlib-only, zero-network black-box checks run under:
    python -m unittest discover -v -s tests/acceptance -p "test_*.py"
"""

from __future__ import annotations

import fnmatch
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def _run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def _strip_yaml_comments(text: str) -> str:
    return re.sub(r"(?m)^\s*#.*$", "", text)


def _extract_yaml_blocks(text: str, key: str) -> list[str]:
    """Extract inline or indented block bodies for top-level/step YAML keys."""
    lines = text.splitlines()
    blocks: list[str] = []
    pattern = re.compile(rf"^(\s*)(?:-\s+)?{re.escape(key)}:\s*(.*)$")
    i = 0
    while i < len(lines):
        match = pattern.match(lines[i])
        if not match:
            i += 1
            continue
        base_indent = len(match.group(1))
        value = match.group(2).strip()
        if value in ("", "|", "|-", "|+", ">", ">-", ">+"):
            body: list[str] = []
            j = i + 1
            while j < len(lines):
                line = lines[j]
                if line.strip() == "":
                    body.append(line)
                    j += 1
                    continue
                if len(line) - len(line.lstrip()) <= base_indent:
                    break
                body.append(line)
                j += 1
            blocks.append("\n".join(body))
            i = j
        else:
            blocks.append(value)
            i += 1
    return blocks


class TestGitignoreAndTrackedArtifacts(unittest.TestCase):
    """Contract 1: .gitignore rules for artifacts/secrets and clean git index."""

    REQUIRED_IGNORED_PATHS = (
        "__pycache__/",
        "__pycache__/guess.cpython-312.pyc",
        "__pycache__/Guess.cpython-312.pyc",
        "__pycache__/test_guess.cpython-312.pyc",
        "__pycache__/guess_test.cpython-312.pyc",
        "sub/mod.pyc",
        ".coverage",
        ".coverage.local",
        "htmlcov/",
        "htmlcov/index.html",
        ".env",
        ".env.local",
        "secrets.pem",
        "server.pem",
        "private.key",
        "app.key",
        "cert.p12",
        "cert.pfx",
        "credentials.json",
        "client_secret.json",
    )

    REQUIRED_NOT_IGNORED_PATHS = (
        "guess.py",
        "test_guess.py",
        "AGENTS.md",
        ".github/workflows/python-tests.yml",
        ".vscode/settings.json",
    )

    def test_gitignore_ignores_generated_artifacts_and_secrets(self) -> None:
        gitignore = REPO_ROOT / ".gitignore"
        self.assertTrue(gitignore.is_file(), f"Missing {gitignore}")

        for rel_path in self.REQUIRED_IGNORED_PATHS:
            with self.subTest(ignored=rel_path):
                proc = _run(["git", "check-ignore", "--no-index", rel_path])
                self.assertEqual(
                    proc.returncode,
                    0,
                    f"Expected {rel_path!r} to be ignored by .gitignore "
                    f"(exit={proc.returncode}, stdout={proc.stdout!r}, stderr={proc.stderr!r})",
                )

    def test_source_files_are_not_ignored(self) -> None:
        gitignore = REPO_ROOT / ".gitignore"
        self.assertTrue(
            gitignore.is_file(),
            "Missing .gitignore at repo root; cannot validate non-ignored source paths.",
        )

        for rel_path in self.REQUIRED_NOT_IGNORED_PATHS:
            with self.subTest(not_ignored=rel_path):
                proc = _run(["git", "check-ignore", "--no-index", rel_path])
                self.assertNotEqual(
                    proc.returncode,
                    0,
                    f"Expected source/config file {rel_path!r} NOT to be ignored by .gitignore",
                )

    def test_no_generated_artifacts_tracked(self) -> None:
        proc = _run(["git", "ls-files"])
        self.assertEqual(proc.returncode, 0, f"git ls-files failed: {proc.stderr}")

        tracked = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
        offending = [
            path
            for path in tracked
            if (
                path.startswith("__pycache__/")
                or "/__pycache__/" in path
                or path.endswith((".pyc", ".pyo", ".pyd"))
                or path == ".coverage"
                or path.endswith("/.coverage")
                or path.startswith("htmlcov/")
                or "/htmlcov/" in path
            )
        ]
        self.assertEqual(
            offending,
            [],
            f"Generated artifacts must not be tracked in git: {offending}",
        )


class TestVSCodeUnittestDiscovery(unittest.TestCase):
    """Contract 2 (2B): .vscode/settings.json discovers test_guess.py correctly."""

    def test_vscode_unittest_discovery_config(self) -> None:
        settings_path = REPO_ROOT / ".vscode" / "settings.json"
        self.assertTrue(settings_path.is_file(), f"Missing {settings_path}")

        settings = json.loads(settings_path.read_text(encoding="utf-8"))
        self.assertIs(
            settings.get("python.testing.unittestEnabled"),
            True,
            "Expected python.testing.unittestEnabled to be True",
        )
        self.assertIs(
            settings.get("python.testing.pytestEnabled"),
            False,
            "Expected python.testing.pytestEnabled to be False",
        )

        args = settings.get("python.testing.unittestArgs")
        self.assertIsInstance(args, list, "Expected python.testing.unittestArgs to be a list")
        self.assertIn("-p", args, "Expected '-p' in python.testing.unittestArgs")

        p_idx = args.index("-p")
        self.assertLess(p_idx + 1, len(args), "Expected a pattern value after '-p'")
        pattern = args[p_idx + 1]
        self.assertNotEqual(pattern, "*test.py", "Pattern must not be '*test.py'")
        self.assertEqual(pattern, "test_*.py", "Expected pattern after '-p' to be 'test_*.py'")

        self.assertTrue(
            fnmatch.fnmatch("test_guess.py", pattern),
            f"Pattern {pattern!r} should match 'test_guess.py'",
        )
        self.assertFalse(
            fnmatch.fnmatch("guess.py", pattern),
            f"Pattern {pattern!r} must not match 'guess.py'",
        )

        self.assertIn("-s", args, "Expected '-s' in python.testing.unittestArgs")
        s_idx = args.index("-s")
        self.assertLess(s_idx + 1, len(args), "Expected a start directory after '-s'")
        start_dir = args[s_idx + 1]

        # Note: tests/acceptance/ stays package-less (no __init__.py) so discovery from '.' does not recurse into itself.
        discover_cmd = [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-v",
            "-s",
            start_dir,
            "-p",
            pattern,
        ]
        proc = _run(discover_cmd)
        combined = proc.stdout + "\n" + proc.stderr
        self.assertEqual(
            proc.returncode,
            0,
            f"unittest discover failed (exit={proc.returncode}):\n{combined}",
        )
        self.assertIn(
            "test_play_game_all_outcomes",
            combined,
            f"Expected TestGamePlay.test_play_game_all_outcomes to be discovered:\n{combined}",
        )
        self.assertIn(
            "TestGamePlay",
            combined,
            f"Expected TestGamePlay to be discovered:\n{combined}",
        )


class TestWorkflowHardening(unittest.TestCase):
    """Contract 3 (1A + 3A): python-tests.yml hardening and Python 3.12 consistency."""

    def test_python_tests_workflow_permissions_actions_and_version(self) -> None:
        python_tests_path = REPO_ROOT / ".github" / "workflows" / "python-tests.yml"
        acceptance_check_path = REPO_ROOT / ".github" / "workflows" / "acceptance-check.yml"
        agents_md_path = REPO_ROOT / "AGENTS.md"

        workflow_text = _strip_yaml_comments(python_tests_path.read_text(encoding="utf-8"))
        acceptance_text = _strip_yaml_comments(acceptance_check_path.read_text(encoding="utf-8"))
        agents_text = agents_md_path.read_text(encoding="utf-8")

        self.assertRegex(
            workflow_text,
            r"(?ms)^permissions:[ \t]*\n+\s+contents:\s*read\b",
            "python-tests.yml must declare top-level permissions with 'contents: read'",
        )
        self.assertNotRegex(
            workflow_text,
            r"@v[34567]\b",
            "python-tests.yml must not use mutable action tag refs (@v3-@v7)",
        )
        self.assertRegex(
            workflow_text,
            r"(?m)^\s*(?:-\s+)?uses:\s+actions/checkout@[0-9a-f]{40}\b",
            "python-tests.yml must pin actions/checkout to a 40-char lowercase hex commit SHA",
        )
        self.assertRegex(
            workflow_text,
            r"(?m)^\s*(?:-\s+)?uses:\s+actions/setup-python@[0-9a-f]{40}\b",
            "python-tests.yml must pin actions/setup-python to a 40-char lowercase hex commit SHA",
        )

        # 3A: Combined Python 3.12 consistency invariant
        version_pattern = r"""python-version:\s*['"]3\.12['"]"""
        self.assertRegex(
            workflow_text,
            version_pattern,
            "python-tests.yml must pin python-version: '3.12' (or \"3.12\")",
        )
        self.assertRegex(
            acceptance_text,
            version_pattern,
            "acceptance-check.yml must pin python-version: '3.12' (or \"3.12\")",
        )
        self.assertIn(
            "Python 3.12",
            agents_text,
            "AGENTS.md must reference Python 3.12",
        )

    def test_python_tests_workflow_generates_coverage_html_before_upload(self) -> None:
        python_tests_path = REPO_ROOT / ".github" / "workflows" / "python-tests.yml"
        workflow_text = _strip_yaml_comments(python_tests_path.read_text(encoding="utf-8"))

        run_cmd = "coverage run -m unittest discover -v"
        run_idx = workflow_text.find(run_cmd)
        self.assertNotEqual(
            run_idx,
            -1,
            f"python-tests.yml must run '{run_cmd}'",
        )
        self.assertIn(
            "coverage report -m",
            workflow_text,
            "python-tests.yml must run 'coverage report -m'",
        )

        html_idx = workflow_text.find("coverage html")
        upload_match = re.search(
            r"(?m)^\s*(?:-\s+)?uses:\s+actions/upload-artifact@[0-9a-f]{40}\b",
            workflow_text,
        )
        self.assertNotEqual(
            html_idx,
            -1,
            "python-tests.yml must invoke 'coverage html' before uploading htmlcov/",
        )
        self.assertIsNotNone(
            upload_match,
            "python-tests.yml must pin actions/upload-artifact to a 40-char lowercase hex commit SHA",
        )
        upload_idx = upload_match.start()
        self.assertLess(
            run_idx,
            html_idx,
            "python-tests.yml must run 'coverage run -m unittest discover -v' before 'coverage html'",
        )
        self.assertLess(
            html_idx,
            upload_idx,
            "python-tests.yml must invoke 'coverage html' before SHA-pinned actions/upload-artifact",
        )
        self.assertRegex(
            workflow_text[upload_idx:],
            r"(?m)^\s+path:\s*htmlcov/\s*$",
            "upload-artifact step in python-tests.yml must specify 'path: htmlcov/'",
        )

    def test_acceptance_check_workflow_passes_shas_via_env(self) -> None:
        acceptance_check_path = REPO_ROOT / ".github" / "workflows" / "acceptance-check.yml"
        workflow_text = _strip_yaml_comments(acceptance_check_path.read_text(encoding="utf-8"))

        run_blocks = _extract_yaml_blocks(workflow_text, "run")
        self.assertTrue(run_blocks, "acceptance-check.yml must contain at least one run: block")

        sha_expr = r"\$\{\{\s*github\.event\.pull_request\.[^}]*\.sha\s*\}\}"
        for idx, block in enumerate(run_blocks, start=1):
            with self.subTest(run_block=idx):
                self.assertNotRegex(
                    block,
                    sha_expr,
                    "acceptance-check.yml must not interpolate github.event.pull_request.*.sha "
                    "directly inside run: blocks; pass SHAs via env: instead",
                )

        env_text = "\n".join(_extract_yaml_blocks(workflow_text, "env"))
        self.assertRegex(
            env_text,
            r"\$\{\{\s*github\.event\.pull_request\.base\.sha\s*\}\}",
            "acceptance-check.yml must pass github.event.pull_request.base.sha via env:",
        )
        self.assertRegex(
            env_text,
            r"\$\{\{\s*github\.event\.pull_request\.head\.sha\s*\}\}",
            "acceptance-check.yml must pass github.event.pull_request.head.sha via env:",
        )

    def test_python_tests_workflow_pins_coverage_and_skips_pip_upgrade(self) -> None:
        python_tests_path = REPO_ROOT / ".github" / "workflows" / "python-tests.yml"
        workflow_text = _strip_yaml_comments(python_tests_path.read_text(encoding="utf-8"))

        self.assertNotRegex(
            workflow_text,
            r"\bpip\s+install\s+--upgrade\s+pip\b",
            "python-tests.yml must not run unnecessary 'pip install --upgrade pip'",
        )
        self.assertRegex(
            workflow_text,
            r"""\bpip\s+install\s+['"]?coverage(?:>=\d+(?:\.\d+)*,<\d+|==\d+(?:\.\d+)*|~=\d+\.\d+)['"]?""",
            "python-tests.yml must install a major-pinned coverage package (e.g. 'coverage>=7,<8')",
        )

    def test_python_tests_workflow_enforces_coverage_floor_90(self) -> None:
        python_tests_path = REPO_ROOT / ".github" / "workflows" / "python-tests.yml"
        workflow_text = _strip_yaml_comments(python_tests_path.read_text(encoding="utf-8"))

        run_cmd = "coverage run -m unittest discover -v"
        html_cmd = "coverage html"
        report_pattern = r"(?m)^\s*coverage\s+report\s+-m\s+--fail-under=90[ \t]*$"

        run_idx = workflow_text.find(run_cmd)
        self.assertNotEqual(
            run_idx,
            -1,
            f"python-tests.yml must run '{run_cmd}'",
        )
        html_idx = workflow_text.find(html_cmd)
        self.assertNotEqual(
            html_idx,
            -1,
            f"python-tests.yml must invoke '{html_cmd}'",
        )

        report_match = re.search(report_pattern, workflow_text)
        self.assertIsNotNone(
            report_match,
            "python-tests.yml must invoke 'coverage report -m --fail-under=90' "
            "(uncommented, exact integer 90)",
        )
        self.assertLess(
            run_idx,
            report_match.start(),
            "python-tests.yml must run 'coverage run -m unittest discover -v' before "
            "'coverage report -m --fail-under=90'",
        )
        self.assertLess(
            report_match.start(),
            html_idx,
            "python-tests.yml must invoke 'coverage report -m --fail-under=90' before "
            "'coverage html'",
        )

    def test_workflows_pin_all_actions_to_commit_shas_with_v7_comments(self) -> None:
        workflow_paths = (
            REPO_ROOT / ".github" / "workflows" / "python-tests.yml",
            REPO_ROOT / ".github" / "workflows" / "acceptance-check.yml",
        )
        sha_uses_pattern = re.compile(
            r"^\s*(?:-\s+)?uses:\s+[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+@[0-9a-f]{40}$"
        )
        mutable_tag_pattern = re.compile(r"@v[34567]\b")
        versioned_actions = (
            "actions/checkout",
            "actions/setup-python",
            "actions/upload-artifact",
        )
        action_name_pattern = re.compile(
            r"^\s*(?:-\s+)?uses:\s+([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)@"
        )
        v7_comment_pattern = re.compile(
            r"^\s*(?:-\s+)?uses:\s+[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+@[0-9a-f]{40}\s+#\s*v7(?:\.\d+)*\b"
        )

        for wf_path in workflow_paths:
            workflow_text = _strip_yaml_comments(wf_path.read_text(encoding="utf-8"))
            uses_lines = [
                line
                for line in workflow_text.splitlines()
                if re.match(r"^\s*(?:-\s+)?uses:\s+", line)
            ]
            self.assertTrue(uses_lines, f"{wf_path.name} must contain at least one uses: line")

            for line in uses_lines:
                code_part = line.split("#", 1)[0].rstrip()
                with self.subTest(workflow=wf_path.name, uses_line=line.strip()):
                    self.assertNotRegex(
                        code_part,
                        mutable_tag_pattern,
                        f"{wf_path.name} must not use mutable tag refs (@v3-@v7): {line.strip()!r}",
                    )
                    self.assertRegex(
                        code_part,
                        sha_uses_pattern,
                        f"{wf_path.name} must pin uses: to a 40-char lowercase hex SHA: {line.strip()!r}",
                    )
                    name_match = action_name_pattern.match(code_part)
                    if name_match and name_match.group(1) in versioned_actions:
                        self.assertRegex(
                            line,
                            v7_comment_pattern,
                            f"{wf_path.name} must include an inline '# v7' version comment on "
                            f"{name_match.group(1)}: {line.strip()!r}",
                        )


if __name__ == "__main__":
    unittest.main()
