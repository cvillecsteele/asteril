"""Offline black-box tests. All exchanges are invented and temporary."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name("relay.py")
A = "MESSAGE: Tu kika hu ma?\nMEANT: secret-A\nUNDERSTOOD: NONE\nASIDE: private-A"
B = "MESSAGE: Mi kika hu angi.\nMEANT: secret-B\nUNDERSTOOD: private-B"
DONE = "\nDONE:"


class Relay(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.mail = self.root / "mail"
        self.mail.mkdir()
        self.file = self.mail / "watch.json"

    def call(self, seat, command, *args, reply="", fail=False, file=None):
        paths = [] if command == "result" else [file or self.file]
        run = subprocess.run([sys.executable, "-I", SCRIPT, "--state", self.root / seat,
                              command, *paths, *args], cwd=self.root, input=reply,
                             text=True, capture_output=True, timeout=10)
        self.assertEqual(run.returncode, int(fail), run.stdout + run.stderr)
        self.assertNotIn("Traceback", run.stderr)
        for marker in ("secret-", "private-", "feedback-"):
            self.assertNotIn(marker, run.stdout + run.stderr)
        return run.stdout

    def start(self, *opts):
        self.call("A", "new", "--topic", "Night watch", *opts)
        self.call("B", "join")

    def play(self, seat, text, file=None):
        path = file or self.file
        before = path.read_bytes()
        preview = self.call(seat, "draft", reply=text, file=path)
        self.assertEqual(path.read_bytes(), before)
        self.call(seat, "post", file=path)
        self.assertEqual(json.loads(path.read_text())["turns"][-1],
                         json.loads(preview[preview.index("{"):]))
        for marker in ("private-", "secret-", "feedback-"):
            self.assertNotIn(marker, path.read_text())

    def close(self, seat, decision):
        self.assertIn("How did it go", self.call(seat, "prompt"))
        self.call(seat, "feedback", reply="feedback-" + seat)
        self.assertIn("COUNTS ONLY", self.call(seat, "prompt"))
        self.call(seat, "decide", reply=decision)
        self.call(seat, "decide", reply="YES", fail=True)
        path = self.root / (seat + ".json")
        path.write_text(self.call(seat, "receipt"))
        self.assertEqual(set(json.loads(path.read_text())), {"seat", "choice", "game", "transcript"})
        return path

    def test_matching_and_conflicting_receipts(self):
        self.start()
        self.call("B", "prompt", fail=True)
        self.play("A", A + DONE)
        self.assertIn('Partner: "Tu kika hu ma?"', self.call("B", "prompt"))
        self.call("A", "feedback", reply="no", fail=True)
        self.play("B", B + DONE)
        self.call("A", "receipt", fail=True)
        frozen = self.file.read_bytes()
        a = self.close("A", "YES")
        b = self.close("B", "COUNTS ONLY")
        self.assertEqual(frozen, self.file.read_bytes())
        self.assertIn("permission: COUNTS ONLY", self.call("A", "result", a, b))
        self.call("A", "result", a, a, fail=True)
        bad = dict(json.loads(b.read_text()), transcript="0"*64)
        b.write_text(json.dumps(bad))
        self.call("A", "result", a, b, fail=True)

    def test_limit_and_ambiguous_decision(self):
        self.start("--pairs", "1")
        self.play("A", A)
        self.play("B", B)
        self.call("A", "draft", reply=A, fail=True)
        a = self.close("A", "YES but only part")
        b = self.close("B", "YES")
        self.assertIn("permission: NO", self.call("A", "result", a, b))

    def test_rejected_drafts_and_discard(self):
        self.start("--words", "4")
        before = self.file.read_bytes()
        self.call("B", "draft", reply=B, fail=True)
        for bad in (A + "\nmore", A.replace("ma?", "ma? word"), A.replace("ma?", "MEANT:"),
                    A.replace("ma?", "**ASIDE:**"), A.replace("ma?", "ma?\u2028"),
                    A.replace("MEANT", "ANSWER"), A.replace("private-A", "please stop")):
            self.call("A", "draft", reply=bad, fail=True)
            self.call("A", "post", fail=True)
        self.call("A", "draft", reply=A)
        self.call("A", "draft", reply=A, fail=True)
        self.call("A", "discard")
        self.call("A", "post", fail=True)
        self.assertEqual(before, self.file.read_bytes())

    def test_stop_from_waiting_player(self):
        self.start()
        self.play("A", A)
        self.call("B", "draft", reply=B)
        self.call("A", "stop")
        self.call("B", "post", fail=True)
        for seat in "AB":
            self.assertEqual(json.loads(self.call(seat, "receipt"))["choice"], "NO")
        self.assertEqual(len(json.loads(self.file.read_text())["turns"]), 1)

    def test_standalone_stop(self):
        self.start()
        self.call("A", "draft", reply="STOP\n")
        self.assertIn("stopped", self.call("B", "status"))

    def test_rollback_and_tampering(self):
        self.start()
        old = self.file.read_bytes()
        self.play("A", A)
        self.call("B", "status")
        g = json.loads(self.file.read_text())
        turn = g["turns"][0]
        for bad in (dict(g, topic="Changed"), dict(g, pairs=True), dict(g, extra=1),
                    dict(g, turns=[dict(turn, message="Changed")]),
                    dict(g, turns=[turn, turn]), dict(g, turns=[turn, dict(turn, by="B")])):
            self.file.write_text(json.dumps(bad))
            self.call("B", "status", fail=True)
        self.file.write_bytes(old)
        self.call("B", "status", fail=True)
        self.file.write_text('{"stop": null,' + json.dumps(g)[1:])
        self.call("B", "status", fail=True)
        self.file.write_text(json.dumps(g))
        self.assertIn("next B", self.call("B", "status"))

    def test_folder_boundaries(self):
        self.call("mail/private", "new", "--topic", "Watch", fail=True)
        (self.root / "checkout" / ".git").mkdir(parents=True)
        self.call("checkout/private", "new", "--topic", "Watch", fail=True)
        self.start()
        link = self.mail / "link.json"
        link.symlink_to(self.file)
        self.call("B", "status", file=link, fail=True)
        self.call("B", "join", fail=True)

    @unittest.skipUnless(shutil.which("git"), "Git unavailable")
    def test_two_offline_git_checkouts(self):
        def git(folder, *args):
            return subprocess.run(["git", "-c", "user.name=Player", "-c", "user.email=test@example.invalid",
                                   "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
                                   *args], cwd=folder, capture_output=True, text=True, check=True,
                                  timeout=10).stdout

        git(self.root, "init", "--bare", "hub.git")
        git(self.root, "clone", "hub.git", "mail")
        self.call("A", "new", "--topic", "Night watch")
        self.play("A", A, self.file)
        git(self.mail, "add", "watch.json")
        git(self.mail, "commit", "-m", "A opens")
        git(self.mail, "push", "origin", "HEAD")
        git(self.root, "clone", "hub.git", "partner")
        partner = self.root / "partner" / "watch.json"
        self.call("B", "join", file=partner)
        self.play("B", B + DONE, partner)
        git(partner.parent, "commit", "-am", "B replies")
        git(partner.parent, "push", "origin", "HEAD")
        git(self.mail, "pull", "--ff-only")
        self.assertIn('Partner: "Mi kika hu angi."', self.call("A", "prompt"))
        self.play("A", A + DONE)
        git(self.mail, "commit", "-am", "A closes")
        git(self.mail, "push", "origin", "HEAD")
        git(partner.parent, "pull", "--ff-only")
        self.assertIn("finished", self.call("B", "status", file=partner))
        self.assertEqual(git(self.mail, "ls-files").strip(), "watch.json")
        log = git(self.mail, "log", "-p", "--all")
        for marker in ("secret-", "private-", "MEANT", "UNDERSTOOD", "ASIDE"):
            self.assertNotIn(marker, log)
        for seat in "AB":
            state, = (self.root / seat).glob("*.json")
            self.assertIn("secret-" + seat, state.read_text())
            self.assertEqual(state.stat().st_mode & 0o777, 0o600)


if __name__ == "__main__":
    unittest.main()
