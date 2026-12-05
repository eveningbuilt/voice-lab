#!/usr/bin/env python3
"""Voice Lab: ask one question, hear it answered in different writing styles.

    python3 server.py        then open http://127.0.0.1:8777

Every answer is written by a fresh headless Claude Code session (`claude -p`),
run read-only inside the project folder you pick, with one style file from
./styles as its writing instructions. Answers, ratings and token usage are kept
as plain JSON lines under ./data. Python standard library only.

Environment:
  VOICE_LAB_PROJECTS   folder whose sub-folders are offered as projects (default ~/_Projects)
  VOICE_LAB_PORT       port to listen on (default 8777)
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
STYLES = os.path.join(ROOT, "styles")
DATA = os.path.join(ROOT, "data")
ANSWERS = os.path.join(DATA, "answers.jsonl")
RATINGS = os.path.join(DATA, "ratings.jsonl")
USAGE = os.path.join(DATA, "usage.jsonl")
VERSIONS = os.path.join(DATA, "versions")
FRAME = os.path.join(ROOT, "frame.md")
PROJECTS_ROOT = os.environ.get("VOICE_LAB_PROJECTS", os.path.expanduser("~/_Projects"))
PORT = int(os.environ.get("VOICE_LAB_PORT", "8777"))
CLAUDE = shutil.which("claude") or "claude"
MODELS = ["fable", "opus", "sonnet", "haiku"]
LENGTHS = {"": None, "50": 50, "150": 150, "500": 500, "1500": 1500, "5000": 5000}
READERS = {"child": "Reader: a ten-year-old", "newcomer": "Reader: new to the subject", "expert": "Reader: works in the field"}
# A style file, and the frame file, are split into named pieces by lines like this one.
# Only the text of the pieces is sent to Claude; the titles are labels for the editor.
PIECE = re.compile(r"^<!-- piece: (.*?) -->[ \t]*$", re.M)
STYLE_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,80}")
META_KEYS = ("name", "family", "kind", "summary", "source", "url", "files")
# Settings every answer runs with, so the style under test is the only voice in the room:
# the project's own CLAUDE.md and rules still load (facts about the project), while the
# user-level CLAUDE.md and rules, auto-memory and every hook stay out. Each of these was
# checked against a real run on Claude Code 2.1.335 (2026-12-03).
HOME = os.path.expanduser("~")
# Files that usually hold secrets. No question about writing style needs one, and an answer
# that quoted one would be saved in plain text under ./data. The rules stop the read, search
# and list tools alike: checked on a project of planted secrets, none came back (2026-12-03).
SECRET_FILES = [".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "id_rsa*", "id_ed25519*", "id_ecdsa*",
                ".netrc", ".git-credentials", "secrets/**", ".ssh/**", ".aws/**"]
SESSION_SETTINGS = {
    "disableAllHooks": True,
    "autoMemoryEnabled": False,
    "claudeMdExcludes": [f"{HOME}/.claude/CLAUDE.md", f"{HOME}/.claude/rules/**", "**/CLAUDE.local.md"],
    "permissions": {"deny": [f"Read(**/{pattern})" for pattern in SECRET_FILES]},
}
LOCK = threading.Lock()
# The page is only ever opened at one of these addresses. A request that names any other
# host, or that another website's page sent, is refused: without this, a site open in the
# same browser could ask questions about local projects or rewrite the styles.
HOSTS = {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}
ORIGINS = {"http://" + h for h in HOSTS}


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_lines(path):
    rows = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    pass
    return rows


def append_line(path, row):
    os.makedirs(DATA, exist_ok=True)
    with LOCK, open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def split_pieces(body):
    parts = PIECE.split(body)
    pieces = [{"title": "Instructions", "text": parts[0].strip()}] if parts[0].strip() else []
    for i in range(1, len(parts), 2):
        pieces.append({"title": parts[i].strip(), "text": parts[i + 1].strip()})
    return pieces


def join_pieces(pieces):
    return "\n\n".join(p["text"].strip() for p in pieces if p["text"].strip())


def load_frame():
    with open(FRAME, encoding="utf-8") as fh:
        return split_pieces(fh.read())


def load_styles():
    """One style per .md file: `key: value` lines between --- markers, then its pieces."""
    styles = []
    for name in sorted(os.listdir(STYLES), key=lambda n: n[:-3]):   # a copy sorts right after its original
        if not name.endswith(".md"):
            continue
        with open(os.path.join(STYLES, name), encoding="utf-8") as fh:
            raw = fh.read()
        meta, body = {}, raw
        if raw.startswith("---\n"):
            head, _, body = raw[4:].partition("\n---\n")
            for line in head.splitlines():
                key, sep, value = line.partition(":")
                if sep:
                    meta[key.strip()] = value.strip()
        pieces = split_pieces(body)
        # `files:` adds pieces read from other files at ask time, so a style can track
        # rules that live elsewhere on this machine. Those pieces are read-only here.
        for path in [p.strip() for p in meta.get("files", "").split(",") if p.strip()]:
            try:
                with open(os.path.expanduser(path), encoding="utf-8") as fh:
                    text = fh.read().strip()
            except OSError as err:
                text = f"[could not read {path}: {err.strerror}]"
            pieces.append({"title": os.path.basename(path), "text": text, "file": path})
        text = join_pieces(pieces)
        styles.append({
            "id": name[:-3],
            "name": meta.get("name", name[:-3]),
            "family": meta.get("family", "Other"),
            "summary": meta.get("summary", ""),
            "source": meta.get("source", ""),
            "url": http_url(meta.get("url", "")),
            "kind": meta.get("kind", ""),
            "files": meta.get("files", ""),
            "pieces": pieces,
            "text": text,
            "hash": hashlib.sha256(text.encode("utf-8")).hexdigest()[:12],
        })
    return styles


def http_url(value):
    """A style's link is shown as something to click, so only web addresses are kept."""
    return value if urlparse(value).scheme in ("http", "https") else ""


def one_line(value):
    return " ".join(str(value or "").replace("-->", "").split())


def pieces_text(pieces):
    return "\n\n".join(f"<!-- piece: {one_line(p.get('title')) or 'Instructions'} -->\n{str(p.get('text', '')).strip()}"
                       for p in pieces) + "\n"


def save_style(body):
    """Write a style's label and pieces back to its file, or to a new file beside it."""
    styles = load_styles()
    old = next((s for s in styles if s["id"] == body.get("id")), None)
    if not old or not STYLE_ID.fullmatch(old["id"]):
        raise ValueError("No such style.")
    meta = {k: one_line((body.get("meta") or {}).get(k, old.get(k, ""))) for k in ("name", "family", "summary", "source", "url")}
    meta["kind"], meta["files"], meta["url"] = old["kind"], old["files"], http_url(meta["url"])
    pieces = [p for p in body.get("pieces") or [] if isinstance(p, dict)]
    sid = old["id"]
    if body.get("as_new"):
        # a copy stands alone: pieces that were read from other files become its own text
        n = 2
        while os.path.exists(os.path.join(STYLES, f"{old['id']}-v{n}.md")):
            n += 1
        sid, meta["kind"], meta["files"] = f"{old['id']}-v{n}", "edited", ""
        if meta["name"] == old["name"]:
            meta["name"] = f"{old['name']} (version {n})"
    else:
        pieces = [p for p in pieces if not p.get("file")]
    head = "".join(f"{k}: {meta[k]}\n" for k in META_KEYS if meta.get(k))
    with LOCK, open(os.path.join(STYLES, sid + ".md"), "w", encoding="utf-8") as fh:
        fh.write(f"---\n{head}---\n" + (pieces_text(pieces) if pieces else ""))
    return sid


def list_projects():
    try:
        names = [n for n in os.listdir(PROJECTS_ROOT)
                 if not n.startswith(".") and os.path.isdir(os.path.join(PROJECTS_ROOT, n))]
    except OSError:
        names = []
    return sorted(names, key=str.lower)


NOTES_LIMIT = 60000   # characters of project notes passed along; the rest can still be read on request


def project_notes(project):
    """The project's own CLAUDE.md and rules, read as plain text.

    Only files that really live inside the project folder are read, so a link planted in a
    folder somebody else wrote cannot pull in a file from elsewhere on this machine.
    """
    folder = os.path.realpath(os.path.join(PROJECTS_ROOT, project))
    paths = [os.path.join(folder, "CLAUDE.md"), os.path.join(folder, ".claude", "CLAUDE.md")]
    rules = os.path.join(folder, ".claude", "rules")
    if os.path.isdir(rules):
        paths += sorted(os.path.join(rules, n) for n in os.listdir(rules) if n.endswith(".md"))
    parts, room = [], NOTES_LIMIT
    for path in paths:
        real = os.path.realpath(path)
        if room <= 0 or not real.startswith(folder + os.sep) or not os.path.isfile(real):
            continue
        with open(real, encoding="utf-8", errors="replace") as fh:
            text = fh.read().strip()
        if text:
            parts.append(f"File: {os.path.relpath(path, folder)}\n\n{text[:room]}")
            room -= len(text)
    return "\n\n".join(parts)


def build_prompt(style, project, length, reader):
    """The whole system prompt for one answer: pieces of the frame, with the style in the middle."""
    frame = {p["title"]: p["text"] for p in load_frame()}
    parts = [frame.get("Every answer", "")]
    if project:
        parts.append(frame.get("When a project is picked", "").replace("{project}", project))
        notes = project_notes(project)
        if notes:
            parts.append(frame.get("Before the project's notes", "") + "\n\n<project-notes>\n" + notes + "\n</project-notes>")
    if style["text"]:
        parts.append(frame.get("Before the style", "") + "\n\n<writing-style>\n" + style["text"] + "\n</writing-style>")
    if LENGTHS.get(length):
        parts.append(frame.get("Length dial", "").replace("{words}", str(LENGTHS[length])))
    if reader in READERS:
        parts.append(frame.get(READERS[reader], ""))
    return "\n\n".join(p for p in parts if p.strip())


class Handler(BaseHTTPRequestHandler):
    server_version = "VoiceLab/1"

    def log_message(self, *args):
        pass

    def send_json(self, obj, status=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_body(self):
        length = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            return {}

    def from_this_page(self, writing):
        if self.headers.get("Host") not in HOSTS:
            return False
        origin = self.headers.get("Origin")
        if origin is not None and origin not in ORIGINS:
            return False
        # a JSON body cannot be sent from another site without the browser asking first
        return not writing or self.headers.get("Content-Type", "").split(";")[0].strip() == "application/json"

    def do_GET(self):
        if not self.from_this_page(writing=False):
            return self.send_json({"error": "Open Voice Lab at its own address."}, 403)
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            with open(os.path.join(ROOT, "index.html"), "rb") as fh:
                body = fh.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
        elif path == "/api/state":
            with open(os.path.join(ROOT, "dimensions.json"), encoding="utf-8") as fh:
                dimensions = json.load(fh)
            ratings = {}
            for row in read_lines(RATINGS):
                ratings[row["answer_id"]] = row
            self.send_json({
                "projects": list_projects(),
                "projects_root": PROJECTS_ROOT,
                "styles": load_styles(),
                "frame": load_frame(),
                "dimensions": dimensions,
                "models": MODELS,
                "answers": read_lines(ANSWERS),
                "ratings": ratings,
            })
        elif path == "/api/version":
            # the instructions a past answer was written with, kept when it was asked
            name = self.path.partition("hash=")[2][:12]
            target = os.path.join(VERSIONS, name + ".txt")
            if re.fullmatch(r"[0-9a-f]{12}", name) and os.path.exists(target):
                with open(target, encoding="utf-8") as fh:
                    return self.send_json({"text": fh.read()})
            self.send_json({"error": "That version was not kept."}, 404)
        else:
            self.send_json({"error": "Nothing here."}, 404)

    def do_POST(self):
        if not self.from_this_page(writing=True):
            return self.send_json({"error": "Open Voice Lab at its own address."}, 403)
        path = self.path.split("?")[0]
        body = self.read_body()
        if path == "/api/ask":
            self.ask(body)
        elif path == "/api/rate":
            scores = {k: int(v) for k, v in (body.get("scores") or {}).items()
                      if isinstance(v, (int, float)) and 1 <= v <= 10}
            row = {"answer_id": str(body.get("answer_id", "")), "ts": now(), "scores": scores,
                   "note": str(body.get("note", ""))[:2000]}
            append_line(RATINGS, row)
            self.send_json(row)
        elif path == "/api/style":
            try:
                self.send_json({"id": save_style(body)})
            except (ValueError, OSError) as err:
                self.send_json({"error": str(err)}, 400)
        elif path == "/api/frame":
            known = [p["title"] for p in load_frame()]
            texts = {one_line(p.get("title")): str(p.get("text", "")) for p in body.get("pieces") or [] if isinstance(p, dict)}
            with LOCK, open(FRAME, "w", encoding="utf-8") as fh:
                fh.write(pieces_text([{"title": t, "text": texts.get(t, "")} for t in known]))
            self.send_json({"ok": True})
        elif path == "/api/preview":
            style = next((s for s in load_styles() if s["id"] == body.get("style")), None)
            if not style:
                return self.send_json({"error": "No such style."}, 400)
            project = str(body.get("project", ""))
            if project and project not in list_projects():
                return self.send_json({"error": f"No project folder named {project}."}, 400)
            self.send_json({"prompt": build_prompt(style, project, str(body.get("length", "")), str(body.get("reader", "")))})
        else:
            self.send_json({"error": "Nothing here."}, 404)

    # -- one answer, streamed to the page as server-sent events ---------------------------------

    def event(self, name, data):
        self.wfile.write(f"event: {name}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n".encode("utf-8"))
        self.wfile.flush()

    def ask(self, body):
        question = str(body.get("question", "")).strip()
        style = next((s for s in load_styles() if s["id"] == body.get("style")), None)
        project = str(body.get("project", ""))
        model = body.get("model") if body.get("model") in MODELS else MODELS[0]
        length = str(body.get("length", ""))
        reader = str(body.get("reader", ""))
        harness = "claude-code" if body.get("harness") == "claude-code" else "clean"
        if not question or not style:
            return self.send_json({"error": "A question and a style are both needed."}, 400)
        if project and project not in list_projects():
            return self.send_json({"error": f"No project folder named {project}."}, 400)

        scratch = None
        if project:
            cwd, tools = os.path.join(PROJECTS_ROOT, project), "Read,Glob,Grep"
        else:
            # a general question runs in a fresh, private, empty folder that is removed afterwards
            scratch = tempfile.mkdtemp(prefix="voice-lab-")
            cwd, tools = scratch, ""
        prompt = build_prompt(style, project, length, reader)
        os.makedirs(VERSIONS, exist_ok=True)
        version = os.path.join(VERSIONS, style["hash"] + ".txt")
        if not os.path.exists(version):
            with open(version, "w", encoding="utf-8") as fh:
                fh.write(style["text"])
        cmd = [CLAUDE, "-p", "--model", model,
               "--output-format", "stream-json", "--verbose", "--include-partial-messages",
               "--no-session-persistence",          # nothing carries over between answers
               # No settings files at all, the project's included: a settings file can name commands
               # to run, and the folder asked about may be one somebody else wrote. This also stops
               # Claude Code loading the project's CLAUDE.md, so project_notes() passes it in as text.
               "--setting-sources", "",
               "--settings", json.dumps(SESSION_SETTINGS),
               "--strict-mcp-config", "--disable-slash-commands",
               "--permission-prompts", "none",      # anything beyond the read-only tools is refused
               "--system-prompt" if harness == "clean" else "--append-system-prompt", prompt,
               "--disallowedTools", "mcp__*",       # no connectors
               "--tools", tools]
        env = dict(os.environ, CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
        env.pop("ANTHROPIC_API_KEY", None)          # stay on the plan; a stray key would bill the API

        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Accel-Buffering", "no")
        self.end_headers()

        started = datetime.datetime.now()
        proc = None
        result, meter, noise, wrote_text, thinking = None, {}, [], False, False
        try:
            try:
                proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
            except FileNotFoundError:
                # the 200 is already sent, so the page hears why in the stream, not as a status
                # Voice Lab reads its PATH once, when it starts, so a changed PATH needs a restart
                return self.event("error", {"message": "Voice Lab could not start the claude command. "
                                            "Install Claude Code, or add the folder where claude is "
                                            "installed to the PATH Voice Lab runs with, then restart "
                                            "Voice Lab."})
            proc.stdin.write(question)
            proc.stdin.close()
            for line in proc.stdout:
                line = line.strip()
                if not line:
                    continue
                try:
                    d = json.loads(line)
                except ValueError:
                    noise.append(line)
                    continue
                kind = d.get("type")
                if kind == "stream_event":
                    ev = d.get("event") or {}
                    et = ev.get("type")
                    if et == "message_start" and wrote_text:
                        # the model spoke, then went to read files: what it said was not the answer
                        self.event("reset", {})
                        wrote_text = False
                    elif et == "content_block_start" and (ev.get("content_block") or {}).get("type") == "tool_use":
                        self.event("status", {"text": "Reading the project"})
                    elif et == "content_block_delta":
                        delta = ev.get("delta") or {}
                        if delta.get("type") == "text_delta":
                            wrote_text = True
                            self.event("delta", {"text": delta.get("text", "")})
                        elif delta.get("type") == "thinking_delta" and not thinking:
                            thinking = True
                            self.event("status", {"text": "Thinking"})
                elif kind == "rate_limit_event":
                    for name, w in ((d.get("rate_limit_info") or {}).get("unifiedWindows") or {}).items():
                        meter[name] = w.get("utilization")
                elif kind == "result":
                    result = d
            proc.wait()
            if not result or result.get("is_error") or not result.get("result"):
                message = (result or {}).get("result") or " ".join(noise[-3:]) or "Claude Code returned nothing."
                return self.event("error", {"message": str(message)[:600]})
            text = result["result"]
            answer = {
                "id": uuid.uuid4().hex[:12], "ts": now(), "question": question, "project": project,
                "style": style["id"], "style_name": style["name"], "family": style["family"],
                "style_hash": style["hash"],
                "model": model, "length": length, "reader": reader, "harness": harness,
                "text": text, "words": len(text.split()),
                "seconds": round((datetime.datetime.now() - started).total_seconds(), 1),
                "turns": result.get("num_turns"), "modelUsage": result.get("modelUsage") or {},
                "meter": meter,
            }
            append_line(ANSWERS, answer)
            append_line(USAGE, {"ts": answer["ts"], "source": "answer", "modelUsage": answer["modelUsage"]})
            self.event("done", answer)
        except (BrokenPipeError, ConnectionResetError):
            pass  # the page stopped listening: the answer is abandoned
        finally:
            if proc and proc.poll() is None:
                proc.kill()
            if scratch:
                shutil.rmtree(scratch, ignore_errors=True)


def main():
    os.makedirs(DATA, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    server.daemon_threads = True
    print(f"Voice Lab is listening on http://127.0.0.1:{PORT}  (Ctrl-C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
