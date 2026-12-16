import json
import unittest

from sandbox import SandboxTest


class StartTest(SandboxTest):
    def test_current_without_a_project_is_silent(self):
        result = self.ticket("current")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_start_creates_a_project_brief(self):
        result = self.ticket("start", "new", self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        brief = (self.project_home() / "project.md").read_text(encoding="utf-8")
        self.assertIn("# my-project", brief)
        self.assertIn(f"Folder: {self.project}", brief)
        self.assertIn("Started as: new", brief)
        self.assertIn("project.md", result.stdout)

    def test_start_defaults_to_the_repository(self):
        self.ticket("start", "existing")
        brief = (self.project_home() / "project.md").read_text(encoding="utf-8")
        self.assertIn(f"Folder: {self.root}", brief)
        self.assertIn("Started as: existing", brief)

    def test_restarting_keeps_existing_notes(self):
        self.ticket("start", "new", self.project)
        brief = self.project_home() / "project.md"
        brief.write_text("# my-project\nFolder: kept\n", encoding="utf-8")
        self.ticket("start", "existing", self.project)
        self.assertEqual(brief.read_text(encoding="utf-8"), "# my-project\nFolder: kept\n")

    def test_each_folder_gets_its_own_notes(self):
        other = self.project.parent / "other-project"
        other.mkdir()
        self.ticket("start", "new", self.project)
        first = self.project_home()
        self.ticket("start", "new", other)
        self.assertNotEqual(first, self.project_home())
        self.ticket("start", "existing", self.project)
        self.assertEqual(first, self.project_home())

    def test_missing_folder_is_rejected(self):
        result = self.ticket("start", "new", self.project / "missing")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("existing project directory", result.stderr)
        self.assertFalse((self.notes / "selected").exists())

    def test_unknown_arguments_show_usage(self):
        for args in (("start",), ("start", "old"), ("current", "extra"), ("delete",)):
            with self.subTest(args=args):
                result = self.ticket(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Use start new|existing", result.stderr)

    def test_tampered_selection_is_rejected(self):
        self.ticket("start", "new", self.project)
        (self.notes / "selected").write_text("../../etc/passwd", encoding="ascii")
        result = self.ticket("current")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Select the project again", result.stderr)


class TicketTest(SandboxTest):
    def setUp(self):
        super().setUp()
        self.ticket("start", "new", self.project)
        self.home = self.project_home()

    def test_new_requires_a_selected_project(self):
        (self.notes / "selected").unlink()
        result = self.ticket("new")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Select a project first", result.stderr)

    def test_first_ticket_is_active(self):
        result = self.ticket("new")
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = (self.home / "001.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "# 001 ·")
        self.assertEqual(lines[1], "Status: Active")
        self.assertIn("Learning goal:", lines)
        # The junior owns code the assistant wrote, so every ticket asks for their walk-through.
        self.assertIn("## Diff", lines)
        self.assertIn("Junior's walk-through (own words):", lines)
        self.assertIn("001.md", result.stdout)

    def test_title_is_one_plain_line(self):
        self.ticket("new", "Record the day's\ncooking", " ")
        first = (self.home / "001.md").read_text(encoding="utf-8").splitlines()[0]
        self.assertEqual(first, "# 001 · Record the day's cooking")

    def test_other_actions_take_no_title(self):
        result = self.ticket("current", "Some title")
        self.assertNotEqual(result.returncode, 0)

    def test_active_ticket_blocks_a_new_one(self):
        self.ticket("new")
        result = self.ticket("new")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Continue", result.stderr)
        self.assertFalse((self.home / "002.md").exists())

    def test_done_or_parked_ticket_allows_the_next(self):
        for number, status in (("001", "Done"), ("002", "Parked")):
            with self.subTest(status=status):
                self.ticket("new")
                self.set_status(self.home / f"{number}.md", status)
        self.assertEqual(self.ticket("new").returncode, 0)
        self.assertTrue((self.home / "003.md").exists())

    def test_current_points_to_the_last_ticket(self):
        self.ticket("new")
        self.set_status(self.home / "001.md", "Done")
        self.ticket("new")
        result = self.ticket("current")
        self.assertIn(f".otd/{self.home.name}/project.md", result.stdout)
        self.assertIn(f".otd/{self.home.name}/002.md", result.stdout)

    def test_hook_action_prints_session_start_context(self):
        result = self.ticket("hook")
        output = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], "SessionStart")
        self.assertIn("project.md", output["additionalContext"])


if __name__ == "__main__":
    unittest.main()
