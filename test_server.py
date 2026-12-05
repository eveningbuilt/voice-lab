#!/usr/bin/env python3
"""Checks that Voice Lab's guards hold.

    python3 test_server.py

The real request handler is served on a free port of this machine and sent requests
that name another host or another site, or that write without a JSON body: each one
must be refused. The server must listen on 127.0.0.1 only.

The command an answer would start is caught before it runs and read: the session must
load no settings file, be denied every file that usually holds a secret, have read-only
tools and no way to ask for more. A project's notes must be read only from inside its
folder. Python standard library only; Claude Code is never started, and nothing is
written outside a temporary folder.
"""
import contextlib
import http.client
import io
import json
import os
import shutil
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from unittest import mock

sys.dont_write_bytecode = True   # leave no __pycache__ beside the server
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import server  # noqa: E402

# The files a session must never read. Written out here rather than read from the server,
# so that a pattern dropped from the server's list turns this check red.
SECRET_PATTERNS = [".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "id_rsa*", "id_ed25519*",
                   "id_ecdsa*", ".netrc", ".git-credentials", "secrets/**", ".ssh/**", ".aws/**"]


class FakeProcess:
    """Stands in for Claude Code: records how it was started and says nothing."""
    calls = []

    def __init__(self, cmd, **kwargs):
        FakeProcess.calls.append((list(cmd), kwargs))
        self.stdin = io.StringIO()
        self.stdout = io.StringIO("")

    def wait(self):
        return 0

    def poll(self):
        return 0

    def kill(self):
        pass


class Guards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.httpd.daemon_threads = True
        cls.port = cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        # The guard compares the Host header's text with the configured port, not with
        # the socket, so the header is built from server.PORT while the socket is ours.
        cls.host = f"127.0.0.1:{server.PORT}"

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def request(self, method, path, headers, body=None):
        """Send one request and return its status, after reading the whole response."""
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        try:
            conn.putrequest(method, path, skip_host=True, skip_accept_encoding=True)
            for name, value in headers.items():
                conn.putheader(name, value)
            data = body.encode("utf-8") if body is not None else b""
            if method == "POST":
                conn.putheader("Content-Length", str(len(data)))
            conn.endheaders(data or None)
            response = conn.getresponse()
            response.read()
            return response.status
        finally:
            conn.close()

    def test_foreign_host_is_refused(self):
        self.assertEqual(self.request("GET", "/", {"Host": "example.com"}), 403)
        self.assertEqual(self.request("GET", "/", {"Host": f"127.0.0.1:{server.PORT}"}), 200)
        self.assertEqual(self.request("GET", "/", {"Host": f"localhost:{server.PORT}"}), 200)

    def test_foreign_origin_is_refused(self):
        headers = {"Host": self.host, "Content-Type": "application/json"}
        # a refused request is sent with no body: the guard refuses on its headers alone
        refused = dict(headers, Origin="http://example.com")
        self.assertEqual(self.request("POST", "/api/preview", refused), 403)
        own = dict(headers, Origin=f"http://127.0.0.1:{server.PORT}")
        self.assertEqual(self.request("POST", "/api/preview", own, '{"style": "00-no-style-rules"}'), 200)

    def test_write_not_sent_as_json_is_refused(self):
        headers = {"Host": self.host, "Content-Type": "text/plain"}
        self.assertEqual(self.request("POST", "/api/preview", headers), 403)

    @contextlib.contextmanager
    def sandbox(self):
        """Every file the server reads or writes moved into a temporary folder, and Claude Code
        replaced by FakeProcess, so a request a broken guard lets through changes nothing real."""
        with tempfile.TemporaryDirectory() as tmp:
            data = os.path.join(tmp, "data")
            styles = os.path.join(tmp, "styles")
            frame = os.path.join(tmp, "frame.md")
            shutil.copytree(server.STYLES, styles)
            shutil.copyfile(server.FRAME, frame)
            os.makedirs(os.path.join(tmp, "projects", "planted"))
            FakeProcess.calls = []
            with mock.patch.object(server, "PROJECTS_ROOT", os.path.join(tmp, "projects")), \
                    mock.patch.object(server, "DATA", data), \
                    mock.patch.object(server, "VERSIONS", os.path.join(data, "versions")), \
                    mock.patch.object(server, "ANSWERS", os.path.join(data, "answers.jsonl")), \
                    mock.patch.object(server, "RATINGS", os.path.join(data, "ratings.jsonl")), \
                    mock.patch.object(server, "USAGE", os.path.join(data, "usage.jsonl")), \
                    mock.patch.object(server, "STYLES", styles), \
                    mock.patch.object(server, "FRAME", frame), \
                    mock.patch.object(server.subprocess, "Popen", FakeProcess):
                yield tmp

    def test_every_route_refuses_a_request_from_elsewhere(self):
        json_type = {"Content-Type": "application/json"}
        # What a page on another site can send. A DNS-rebinding page names the server's own port
        # under its own name, so the Host is checked whole, not by its port or its first letters.
        from_elsewhere = [
            {"Host": "example.com"},
            {"Host": f"example.com:{server.PORT}"},
            {"Host": f"localhost.example.com:{server.PORT}"},
            {"Host": f"127.0.0.1:{server.PORT}.example.com"},
            {},
            {"Host": self.host, "Origin": "http://example.com"},
            {"Host": self.host, "Origin": "null"},
        ]
        not_json = [{}, {"Content-Type": "text/plain"},
                    {"Content-Type": "application/x-www-form-urlencoded"}, {"Content-Type": "multipart/form-data"}]
        with self.sandbox():
            for path in ("/", "/api/state", "/api/version?hash=000000000000"):
                for headers in from_elsewhere:
                    with self.subTest(method="GET", path=path, headers=headers):
                        self.assertEqual(self.request("GET", path, headers), 403)
            for path in ("/api/ask", "/api/rate", "/api/style", "/api/frame", "/api/preview"):
                for headers in from_elsewhere:
                    with self.subTest(method="POST", path=path, headers=headers):
                        self.assertEqual(self.request("POST", path, dict(headers, **json_type)), 403)
                for headers in not_json:
                    with self.subTest(method="POST", path=path, headers=headers):
                        self.assertEqual(self.request("POST", path, dict(headers, Host=self.host)), 403)
            self.assertEqual(FakeProcess.calls, [])

    def test_listens_on_127_0_0_1_only(self):
        bound = []

        class FakeServer:
            def __init__(self, address, handler):
                bound.append(address)

            def serve_forever(self):
                raise KeyboardInterrupt

        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(server, "ThreadingHTTPServer", FakeServer), \
                mock.patch.object(server, "DATA", tmp), \
                mock.patch("sys.stdout", io.StringIO()):
            server.main()
        self.assertEqual(bound[0][0], "127.0.0.1")

    def asked(self, project, harness):
        """Ask one question and return how the answer's session would have been started:
        its command, its folder and its environment."""
        with self.sandbox() as tmp, mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "planted"}):
            body = json.dumps({"question": "q", "style": "00-no-style-rules", "project": project,
                               "harness": harness})
            headers = {"Host": self.host, "Content-Type": "application/json"}
            # the status is read with the whole response, so the session is recorded by now
            self.assertEqual(self.request("POST", "/api/ask", headers, body), 200)
            projects = server.PROJECTS_ROOT
        self.assertEqual(len(FakeProcess.calls), 1)
        cmd, kwargs = FakeProcess.calls[0]
        return cmd, kwargs["cwd"], kwargs["env"], projects

    def value_after(self, cmd, flag):
        # a flag given twice could widen the session the second time, so each is given once
        self.assertEqual(cmd.count(flag), 1, flag)
        return cmd[cmd.index(flag) + 1]

    def test_answer_command_loads_no_settings_and_denies_secrets(self):
        # both harness choices on the page: the guards hold whichever one writes the answer
        for harness in ("clean", "claude-code"):
            with self.subTest(harness=harness):
                cmd, cwd, env, projects = self.asked("planted", harness)
                self.assertEqual(self.value_after(cmd, "--setting-sources"), "")
                settings = json.loads(self.value_after(cmd, "--settings"))
                self.assertIs(settings["disableAllHooks"], True)
                # deny rules only: no allow rule, and no mode that skips them
                self.assertEqual(list(settings["permissions"]), ["deny"])
                for pattern in SECRET_PATTERNS:
                    self.assertIn(f"Read(**/{pattern})", settings["permissions"]["deny"])
                self.assertEqual(self.value_after(cmd, "--tools"), "Read,Glob,Grep")
                self.assertEqual(self.value_after(cmd, "--permission-prompts"), "none")
                self.assertIn("--strict-mcp-config", cmd)
                self.assertEqual(self.value_after(cmd, "--disallowedTools"), "mcp__*")
                for widening in ("--add-dir", "--allowedTools", "--permission-mode",
                                 "--dangerously-skip-permissions"):
                    self.assertNotIn(widening, cmd)
                self.assertEqual(cwd, os.path.join(projects, "planted"))
                self.assertNotIn("ANTHROPIC_API_KEY", env)

    def test_general_question_has_no_tools(self):
        for harness in ("clean", "claude-code"):
            with self.subTest(harness=harness):
                cmd, cwd, env, projects = self.asked("", harness)
                self.assertEqual(self.value_after(cmd, "--tools"), "")
                # a fresh empty folder of its own, never the home folder or a project
                self.assertEqual(os.path.dirname(cwd), tempfile.gettempdir())
                self.assertTrue(os.path.basename(cwd).startswith("voice-lab-"))

    def test_missing_claude_is_named_and_leaves_no_scratch_folder(self):
        def no_claude(cmd, **kwargs):
            # what Popen raises when the command is not on the server's PATH
            raise FileNotFoundError(2, "No such file or directory", cmd[0])

        made = []

        def mkdtemp(**kwargs):
            made.append(real_mkdtemp(**kwargs))
            return made[-1]

        real_mkdtemp = tempfile.mkdtemp
        for project in ("", "planted"):
            with self.subTest(project=project):
                made.clear()
                with self.sandbox(), mock.patch.object(server.subprocess, "Popen", no_claude), \
                        mock.patch.object(server.tempfile, "mkdtemp", mkdtemp):
                    conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
                    try:
                        conn.request("POST", "/api/ask", json.dumps(
                            {"question": "q", "style": "00-no-style-rules", "project": project}),
                            {"Host": self.host, "Content-Type": "application/json"})
                        stream = conn.getresponse().read().decode("utf-8")
                    finally:
                        conn.close()
                self.assertIn("event: error", stream)
                self.assertIn("Claude Code", stream)
                self.assertIn("PATH", stream)
                self.assertIn("restart", stream)
                self.assertEqual(len(made), 0 if project else 1)
                for folder in made:
                    self.assertFalse(os.path.exists(folder), folder)

    def test_project_notes_stay_inside_the_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            outside = os.path.join(tmp, "outside.md")
            with open(outside, "w", encoding="utf-8") as fh:
                fh.write("OUTSIDE-MARKER")
            rules = os.path.join(tmp, "projects", "planted", ".claude", "rules")
            os.makedirs(rules)
            with open(os.path.join(rules, "inside.md"), "w", encoding="utf-8") as fh:
                fh.write("INSIDE-MARKER")
            # links planted in the project that point at a file elsewhere on the machine
            os.symlink(outside, os.path.join(tmp, "projects", "planted", "CLAUDE.md"))
            os.symlink(outside, os.path.join(rules, "linked.md"))
            with mock.patch.object(server, "PROJECTS_ROOT", os.path.join(tmp, "projects")):
                notes = server.project_notes("planted")
        self.assertIn("INSIDE-MARKER", notes)
        self.assertNotIn("OUTSIDE-MARKER", notes)


if __name__ == "__main__":
    unittest.main()
