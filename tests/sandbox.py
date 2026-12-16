"""A throwaway copy of the helpers, so tests never touch the real .otd notes."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / ".agents" / "skills" / "otd"


class SandboxTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name).resolve()
        self.root = base / "ownthediff"
        helpers = self.root / ".agents" / "skills" / "otd"
        helpers.mkdir(parents=True)
        for name in ("ticket.py", "hooks.py"):
            shutil.copy(SKILL / name, helpers / name)
        self.project = base / "my-project"
        self.project.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def run_script(self, name, *args, stdin=None):
        script = self.root / ".agents" / "skills" / "otd" / name
        return subprocess.run(
            [sys.executable, "-I", "-B", str(script), *map(str, args)],
            cwd=self.root, input=stdin, capture_output=True, text=True,
            encoding="utf-8", timeout=30,
        )

    def ticket(self, *args):
        return self.run_script("ticket.py", *args)

    def hook(self, event):
        result = self.run_script("hooks.py", stdin=json.dumps(event))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        if not result.stdout.strip():
            return None
        output = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], event["hook_event_name"])
        return output["additionalContext"]

    @property
    def notes(self):
        return self.root / ".otd"

    def project_home(self):
        key = (self.notes / "selected").read_text(encoding="ascii")
        return self.notes / key

    def set_status(self, ticket, status):
        lines = ticket.read_text(encoding="utf-8").splitlines(keepends=True)
        lines[1] = f"Status: {status}\n"
        ticket.write_text("".join(lines), encoding="utf-8")
