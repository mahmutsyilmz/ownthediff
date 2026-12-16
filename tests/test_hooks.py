import unittest

from sandbox import SandboxTest


class NoProjectTest(SandboxTest):
    def test_every_event_is_silent(self):
        for event in (
            {"hook_event_name": "SessionStart"},
            {"hook_event_name": "UserPromptSubmit", "prompt": "review my diff"},
            {"hook_event_name": "PostToolUse", "tool_input": {"file_path": "app.py"}},
        ):
            with self.subTest(event=event["hook_event_name"]):
                self.assertIsNone(self.hook(event))

    def test_bad_input_never_interrupts_the_learner(self):
        for stdin in ("", "not json", "[]", '{"hook_event_name": 3}'):
            with self.subTest(stdin=stdin):
                result = self.run_script("hooks.py", stdin=stdin)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertEqual(result.stderr, "")


class ActiveTicketTest(SandboxTest):
    def setUp(self):
        super().setUp()
        self.ticket("start", "new", self.project)
        self.ticket("new")
        self.home = self.project_home()

    def prompt(self, text):
        return self.hook({"hook_event_name": "UserPromptSubmit", "prompt": text})

    def edit(self, tool_input, cwd=None):
        event = {"hook_event_name": "PostToolUse", "tool_input": tool_input}
        event["cwd"] = str(cwd or self.project)
        return self.hook(event)

    def test_session_start_points_to_notes(self):
        hint = self.hook({"hook_event_name": "SessionStart"})
        self.assertIn("project.md", hint)
        self.assertIn("001.md", hint)

    def test_wrap_up_phrases(self):
        for text in ("Let's call it a day", "OK, I'm done for today", "Bugünlük bu kadar",
                     "Burada bırakalım", "WRAP UP please", "Bugünlük bitti"):
            with self.subTest(text=text):
                self.assertIn("handoff", self.prompt(text))

    def test_review_phrases_mention_unrun_cases(self):
        for text in ("Can you review my diff?", "Let's demo", "İncele lütfen", "pr aç",
                     "I think it's done", "Can we close the ticket?", "Bence bitti",
                     "Kartı kapatalım mı?"):
            with self.subTest(text=text):
                hint = self.prompt(text)
                self.assertIn("otd-review", hint)
                self.assertIn("unrun case", hint)

    def test_review_without_unrun_cases(self):
        ticket = self.home / "001.md"
        ticket.write_text(
            ticket.read_text(encoding="utf-8").replace("Not run", "Passed"), encoding="utf-8"
        )
        hint = self.prompt("review please")
        self.assertIn("otd-review", hint)
        self.assertNotIn("unrun case", hint)

    def test_stand_up_phrases(self):
        for text in ("Let's rehearse the stand-up", "daily time", "Günlük toplantı yapalım"):
            with self.subTest(text=text):
                self.assertIn("otd-pm", self.prompt(text))

    def test_ordinary_prompts_are_silent(self):
        for text in ("How do I write a loop?", "Show me a preview", "the demonstration"):
            with self.subTest(text=text):
                self.assertIsNone(self.prompt(text))

    def test_prompts_are_silent_once_the_ticket_is_done(self):
        self.set_status(self.home / "001.md", "Done")
        self.assertIsNone(self.prompt("review my diff"))

    def test_edit_inside_the_project_asks_for_a_recheck(self):
        hint = self.edit({"file_path": str(self.project / "src" / "app.py")})
        self.assertIn("Check the diff", hint)

    def test_relative_edit_uses_the_event_cwd(self):
        self.assertIn("Check the diff", self.edit({"filePath": "app.py"}))

    def test_apply_patch_paths_are_parsed(self):
        patch = "*** Begin Patch\n*** Update File: src/queue.py\n@@\n-a\n+b\n*** End Patch\n"
        self.assertIn("Check the diff", self.edit({"patch": patch}))
        self.assertIn("Check the diff", self.edit(patch))

    def test_coaching_and_outside_files_are_ignored(self):
        for path in (self.project / ".otd" / "x.md", self.project / ".git" / "HEAD",
                     self.project.parent / "elsewhere.py"):
            with self.subTest(path=path):
                self.assertIsNone(self.edit({"file_path": str(path)}))

    def test_tool_input_without_a_path_is_ignored(self):
        self.assertIsNone(self.edit({"command": "ls"}))


if __name__ == "__main__":
    unittest.main()
