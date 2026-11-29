---
status: filled
tier: 1
last_verified: 2026-11-29
verified_against: app.py, catalog.py, run.sh, run.bat
---

# Project Overview

## What this project is
**CodeDeck**: a small desktop app (Python 3.10+ / PySide6, UI in Greek) that drives any AI coding CLI on a
project with the user's **subscription** (no API keys): Gemini CLI, Claude Code, Codex CLI, Qwen Code, OpenCode,
or a custom command. The CLI edits files itself; the app commits after every answer (`commit_changes()`), so
every change can be undone. Public project. Prompts to the AIs are English. Roadmap: `../../PLAN.md`.

## Key constraints
- CLI flags change often: every flag in `brain_args()` was checked against a real install (see `INTEGRATIONS.md`).
- The CLI may only edit files in the project and run git + test/build commands (`TEST_CMDS`).
- Settings live in `~/.codedeck.json`, never in the repo. CLIs are installed into the app's `node_modules/`.
