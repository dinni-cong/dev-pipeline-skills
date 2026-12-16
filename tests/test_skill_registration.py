"""Run with python3 tests/test_skill_registration.py. No model or account required."""

import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PM = SKILLS / "project-manager" / "SKILL.md"
NAMES = set("""
    project-manager product-planner solution-architect ui-ux-designer fde
    frontend-lead backend-lead dba devops-engineer security-engineer
    code-reviewer qa-engineer skill-evaluator
""".split())


def list_skills(workspace, directories):
    # Isolate discovery from user credentials and settings. Only stdio is used.
    env = {"PATH": os.environ["PATH"]}
    for key in ("HOME", "CODEX_HOME", "TMPDIR"):
        folder = workspace / key
        folder.mkdir()
        env[key] = str(folder)

    command = [
        "/usr/bin/sandbox-exec", "-p", "(version 1)(allow default)(deny network*)",
        "codex", "app-server", "--stdio",
    ]
    with subprocess.Popen(command, cwd=ROOT, env=env, text=True, stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as process:
        def request(method, params, number=None):
            message = {"method": method, "params": params}
            if number is not None:
                message["id"] = number
            print(json.dumps(message), file=process.stdin, flush=True)
            if number is None:
                return
            for line in process.stdout:
                reply = json.loads(line)
                if reply.get("id") == number:
                    if "error" in reply:
                        raise RuntimeError(f"{method} returned error {reply['error']['code']}")
                    return reply["result"]
            raise RuntimeError(f"No response to {method}")

        def timeout(*_):
            raise TimeoutError("Codex skill discovery timed out")

        previous = signal.signal(signal.SIGALRM, timeout)
        signal.alarm(15)
        try:
            request("initialize", {"clientInfo": {"name": "local_skill_check", "version": "1"}}, 1)
            request("initialized", {})
            params = {"cwds": [str(path) for path in directories], "forceReload": True}
            return request("skills/list", params, 2)["data"]
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
            process.stdin.close()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()


class SkillRegistrationTest(unittest.TestCase):
    def test_routing_targets(self):
        self.assertEqual({p.parent.name for p in SKILLS.glob("*/SKILL.md")}, NAMES)
        for name in NAMES:
            target = ROOT / ".agents" / "skills" / name / "SKILL.md"
            self.assertTrue(target.samefile(SKILLS / name / "SKILL.md"), name)
        for guide, expected in [(ROOT / "AGENTS.md", NAMES), (PM, NAMES - {"project-manager"})]:
            links = re.findall(r"\]\(([^)]+/SKILL\.md)\)", guide.read_text(encoding="utf-8"))
            targets = [(guide.parent / link).resolve(strict=True) for link in links]
            self.assertCountEqual(targets, [SKILLS / name / "SKILL.md" for name in expected])

    @unittest.skipUnless(Path("/usr/bin/sandbox-exec").is_file() and shutil.which("codex"),
                         "Local discovery requires macOS sandbox-exec and Codex CLI")
    def test_codex_project_scope(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory).resolve()
            outside = workspace / "outside"
            outside.mkdir()
            paths = [ROOT, SKILLS / "fde", outside]
            results = list_skills(workspace, paths)
            self.assertCountEqual([Path(row["cwd"]) for row in results], paths)
            for row in results:
                self.assertEqual(len(row["errors"]), 0)
                matches = [s for s in row["skills"] if s["name"] in NAMES]
                expected = set() if Path(row["cwd"]) == outside else NAMES
                self.assertCountEqual([s["name"] for s in matches], expected)
                for skill in matches:
                    name = skill["name"]
                    self.assertTrue(skill["enabled"], name)
                    self.assertEqual(skill["scope"], "repo", name)
                    self.assertTrue(Path(skill["path"]).samefile(SKILLS / name / "SKILL.md"), name)
                    self.assertTrue(skill["interface"]["defaultPrompt"].startswith(f"${name} "), name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
