# Voice Lab

Ask one question and read it answered in different writing styles. Rate the answers, and the scoreboard shows which style you want Claude to write in.

It runs on your own computer. Every answer is written by Claude Code under your own login.

## What you need

- Python 3.9 or later. Nothing to install on top of it.
- [Claude Code](https://claude.com/claude-code), installed and signed in. Checked with version 2.1.335.
- A Mac. Linux should work the same way. Windows is untried.

## Start it

```
git clone https://github.com/eveningbuilt/voice-lab.git
cd voice-lab
python3 server.py
```

Then open http://127.0.0.1:8777 in a browser.

## Use it

1. Write a question.
2. Pick a project if the question is about one, or leave it on "No project".
3. Click a style in the shelf on the left. The answer streams in.
4. Click another style to get the same question answered differently. Repeat as often as you like.
5. Rate each answer from 1 to 10 on the seven rows under it. Hover a row to see what a low and a high score mean.

The Scoreboard tab ranks the styles by your ratings. Past questions keeps every question with its answers.

## Your projects

The project menu lists the folders inside `~/_Projects`. To use another folder, start the server with:

```
VOICE_LAB_PROJECTS=~/code python3 server.py
```

With a project picked, Claude Code runs inside that folder and can read its files to answer. It can only read: it has no tools to edit files or run commands. Files that usually hold secrets are refused, so they cannot end up in an answer: `.env` files (including `.env.example`), private keys and certificates, `.netrc`, `.git-credentials`, and anything inside a folder named `secrets`, `.ssh` or `.aws`.

## What happens on each answer

- A fresh Claude Code session starts, so one answer never colours the next.
- Your own user-level instructions (`~/.claude/CLAUDE.md`, `~/.claude/rules`), auto-memory, hooks, plugins and connectors are left out. The style under test is the only writing guidance in the session.
- The project's own `CLAUDE.md` and the files in `.claude/rules` are passed along as reference text, so answers know the project.
- The project's settings files are not loaded. A settings file can name commands to run, so a folder you did not write yourself cannot make this tool run anything.
- The answer counts against your Claude plan like any other Claude Code use. The Model menu picks which model writes it.

## The styles

Thirty styles in eight families, plus a baseline with no style rules:

| Family | Styles |
|---|---|
| Published kits against AI-sounding prose | Humanizer, Stop Slop, No AI Slop, AI tropes to avoid, Specific over general, Plain-spoken editor |
| Terse modes | Be brief, Caveman, Terse engineer |
| Writing teachers | Orwell's six rules, Classic style, GOV.UK plain English, Write like you talk, For busy readers |
| Answer shapes | Bottom line up front, Fifty words then depth, Smart Brevity, The consultant's pyramid, Your questions in order, Claim, evidence, how sure |
| Journalists | Wire report, Weekly newsmagazine |
| Explainers | Physicist at the blackboard, Wonder with restraint |
| Business and engineering | Owner's letter, Terse memo, Evidence-first engineer |
| Storytellers and wits | Narrative historian, Deadpan, Short sentences |

### Read and change a style

The Styles tab shows everything Claude is told for a style, split into named pieces. You can rewrite, rename, add or remove pieces. "Save changes" rewrites the style. "Save as a new style" makes a copy next to the original, which keeps the two apart on the scoreboard.

The first entry in that tab, "The frame", is the text sent around every style: that this is a single reply, how to use a project, and the length and reader dials.

### Add a style

A style is one file in `styles/`. Drop a file in and it appears on the next page load.

```
---
name: Plain and warm
family: My styles
summary: One line shown in the shelf.
source: Where it comes from
url: https://example.com
---
<!-- piece: Instructions -->
Write the way you would explain this to a friend over coffee.

<!-- piece: Length -->
Stay under 200 words unless asked for more.
```

Only the text of the pieces is sent to Claude. The piece titles are labels for you.

### Add your own current instructions as a baseline

To compare the styles against what you use today, save this as `styles/01-my-current-rules.md` and point `files` at your own instruction files. They are read fresh on every answer. Git ignores this file, so it stays on your machine.

```
---
name: My current rules
family: Baselines
kind: baseline
summary: My own instructions as they stand today, read fresh each time.
files: ~/.claude/CLAUDE.md, ~/.claude/rules/writing.md
---
```

## Keep it running on a Mac

To have the address work after every login without starting the server by hand, save this as `~/Library/LaunchAgents/com.voice-lab.server.plist`. Replace both paths with the folder you cloned into, and check the Python path with `which python3`.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.voice-lab.server</string>
  <key>ProgramArguments</key>
  <array>
    <string>/opt/homebrew/bin/python3</string>
    <string>/path/to/voice-lab/server.py</string>
  </array>
  <key>WorkingDirectory</key><string>/path/to/voice-lab</string>
  <key>EnvironmentVariables</key>
  <dict><key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string></dict>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
</dict>
</plist>
```

Then load it once:

```
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.voice-lab.server.plist
```

After changing `server.py`, restart it with `launchctl kickstart -k gui/$(id -u)/com.voice-lab.server`. The `PATH` line must include the folder where `claude` is installed; without it, every question ends on an error saying Voice Lab could not start `claude`. `kickstart -k` keeps the `PATH` the agent was loaded with, so after changing the `PATH` line, load the agent again:

```
launchctl bootout gui/$(id -u)/com.voice-lab.server
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.voice-lab.server.plist
```

## Your data

Questions, answers and ratings are kept as plain text in `data/` inside this folder. Git ignores that folder. Nothing is sent anywhere except the question itself, which goes to Claude through Claude Code.

## The research behind the styles

`research/00-summary.md` is the short version: what marks text as AI-written, what measurably changes a model's style, and where each style comes from. The six files next to it hold the sources.

## Check the guards

`test_server.py` checks these guards: the server listens on 127.0.0.1 only, and refuses a request that names another address, that carries another website's address as its origin, or that writes without JSON. Each answer's session loads no settings file, is denied the files that usually hold secrets, can only read, and gets a project's notes only from inside the project's folder. Claude Code is not started, and nothing is written outside a temporary folder. From this folder:

```
python3 test_server.py
```

## Other people's work and licence

Voice Lab is released under the MIT licence: see `LICENSE`.

Five styles reproduce instruction sets that other authors published under open licences, word for word: Humanizer, Stop Slop, No AI Slop, Caveman and AI tropes to avoid. Each stays under its author's licence. `THIRD-PARTY-NOTICES.md` lists the authors, sources and licences, and the licence texts are in `licenses/`.
