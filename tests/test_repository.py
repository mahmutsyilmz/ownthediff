"""Conventions contributors are likely to break by accident."""

import json
import re
import unittest
from pathlib import Path

from sandbox import REPO

SKILLS = REPO / ".agents" / "skills"
LINK = re.compile(r"\]\(([^)\s]+)\)")
TURKISH_ONLY_LETTERS = re.compile(r"[ğĞşŞıİ]")


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


class SkillTest(unittest.TestCase):
    def skill_files(self):
        files = sorted(SKILLS.glob("*/SKILL.md"))
        self.assertGreaterEqual(len(files), 6)
        return files

    def test_frontmatter_is_valid(self):
        for path in self.skill_files():
            with self.subTest(skill=path.parent.name):
                fields = frontmatter(path)
                self.assertIsNotNone(fields, "missing frontmatter")
                self.assertEqual(fields.get("name"), path.parent.name)
                description = fields.get("description", "")
                self.assertTrue(description, "missing description")
                self.assertLessEqual(len(description), 1024)

    def test_skills_are_written_in_english(self):
        for path in [*self.skill_files(), SKILLS / "otd" / "team.md"]:
            with self.subTest(file=path.relative_to(REPO).as_posix()):
                found = TURKISH_ONLY_LETTERS.findall(path.read_text(encoding="utf-8"))
                self.assertEqual(found, [], "translate this file to English")


class LinkTest(unittest.TestCase):
    def test_relative_links_resolve(self):
        documents = [*REPO.glob("*.md"), *SKILLS.rglob("*.md"), *REPO.glob(".github/*.md")]
        for document in documents:
            text = document.read_text(encoding="utf-8")
            for target in LINK.findall(text):
                if re.match(r"[a-z]+:", target) or target.startswith(("#", "../../")):
                    continue
                with self.subTest(document=document.name, link=target):
                    path = (document.parent / target.split("#")[0]).resolve()
                    self.assertTrue(path.exists(), f"{target} does not exist")


class AdapterTest(unittest.TestCase):
    def test_claude_and_codex_hook_the_same_events(self):
        claude = json.loads((REPO / ".claude" / "settings.json").read_text(encoding="utf-8"))
        codex = json.loads((REPO / ".codex" / "hooks.json").read_text(encoding="utf-8"))

        def shape(hooks):
            return {event: [group.get("matcher") for group in groups]
                    for event, groups in hooks.items()}

        self.assertEqual(shape(claude["hooks"]), shape(codex["hooks"]))

    def test_claude_hooks_survive_a_changed_directory(self):
        # The assistant may cd into the learner's project; hooks must not depend on the cwd.
        settings = (REPO / ".claude" / "settings.json").read_text(encoding="utf-8")
        hooks = json.loads(settings)["hooks"]
        for groups in hooks.values():
            for group in groups:
                for hook in group["hooks"]:
                    self.assertIn("$CLAUDE_PROJECT_DIR/", hook["command"])

    def test_commands_load_the_entry_skill(self):
        for path in (REPO / ".claude" / "commands" / "otd.md",
                     REPO / ".opencode" / "commands" / "otd.md"):
            with self.subTest(command=path.parent.parent.name):
                self.assertIn(".agents/skills/otd/SKILL.md", path.read_text(encoding="utf-8"))

    def test_notes_are_ignored_by_git(self):
        ignored = (REPO / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn(".otd/", ignored)


if __name__ == "__main__":
    unittest.main()
