"""Check the skill pack's local references and starter settings without a network."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]
KB = ROOT / "knowledge"
INDEX = KB / "index.md"
TEMPLATES = ROOT / "templates"
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
ARTICLES = set(KB.rglob("*.md"))


def links(document):
    text = document.read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        path = link.split("#", 1)[0]
        if path and not re.match(r"[a-zA-Z]+:", path):
            yield (document.parent / path).resolve()


class KnowledgeTest(unittest.TestCase):
    def test_local_references(self):
        documents = [ROOT / "AGENTS.md", *ARTICLES, *(ROOT / "skills").rglob("*.md")]
        for document in documents:
            for path in links(document):
                with self.subTest(source=document.relative_to(ROOT), name=path.name):
                    self.assertTrue(path.is_relative_to(ROOT))
                    self.assertTrue(path.is_file())

    def test_each_skill_reaches_relevant_knowledge_through_both_paths(self):
        reached = set()
        for skill in SKILLS:
            with self.subTest(role=skill.parent.name):
                registered = ROOT / ".agents" / skill.relative_to(ROOT)
                targets = ARTICLES.intersection(links(skill)) - {INDEX}
                self.assertTrue(targets, "Missing a direct topic reference")
                self.assertEqual(set(links(registered)), set(links(skill)))
                reached.update(targets)
        self.assertSetEqual(reached, ARTICLES - {INDEX})
        self.assertSetEqual(ARTICLES.intersection(links(INDEX)), ARTICLES - {INDEX})

    def test_starter_settings_are_linked_and_parseable(self):
        convention = KB / "quality/convention.md"
        paths = {p for p in links(convention) if p.is_relative_to(TEMPLATES)}
        self.assertSetEqual(paths, {p.resolve() for p in TEMPLATES.rglob("*") if p.is_file()})
        ts = json.loads((TEMPLATES / "typescript/tsconfig.base.json").read_text())
        prettier = json.loads((TEMPLATES / "prettier/.prettierrc.json").read_text())
        ruff = tomllib.loads((TEMPLATES / "python/ruff.toml").read_text())
        self.assertTrue(ts["compilerOptions"]["strict"])
        self.assertGreater(prettier["tabWidth"], 0)
        self.assertIn("F", ruff["lint"]["select"])

    @unittest.skipUnless(shutil.which("node"), "ESLint template syntax check needs Node.js")
    def test_eslint_module_syntax(self):
        subprocess.run(["node", "--check", TEMPLATES / "eslint/eslint.config.mjs"], check=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
