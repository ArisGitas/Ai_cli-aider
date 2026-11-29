---
status: filled
tier: 1
last_verified: 2026-11-29
verified_against: app.py, catalog.py, run.sh, run.bat
---

# Project Overview

## What this project is
**Tandem**: a small desktop app (Python 3.10–3.12 + PySide6) that pairs two AIs on a code project:
- **Brain** = any AI coding CLI (Gemini CLI, Claude Code, Codex CLI, Qwen Code, OpenCode, or a custom command).
  It plans, reads code, runs `git`/tests and reviews. It is told NOT to edit files itself.
- **Hands** = **Aider**, run by the brain as `aider --message "<task>" <files>`. Aider writes the code with
  any model (Gemini, OpenAI, Anthropic, DeepSeek, OpenRouter, Groq, Mistral, xAI, OpenAI-compatible, Ollama)
  and commits every change.
- **Subscription-only mode (default, coder = "self")**: no Aider, no API key. The CLI edits files itself with the
  user's subscription (\`SELF_PROMPT\`, edit tools allowed in \`brain_args(self_edit=True)\`), and the app commits
  after every answer (\`commit_changes()\`).
No local GPU is needed. Public project; UI is Greek only, prompts to the AIs are English.

## Who uses it / how
Desktop user on Windows or Linux. Start with `run.bat` / `run.sh` (creates `.venv` with PySide6 + aider-chat).
Brain CLIs are installed from inside the app (npm, into `node_modules/` of the app folder).

## Key constraints
- Aider does not install on Python 3.13 (checked): scripts look for 3.12 / 3.11 / 3.10.
- Brain CLIs change their flags often: every flag in `brain_args()` was checked against the CLI's `--help`
  and a real unauthenticated run (versions in `../STATUS.md`).
- Settings and API keys live in `~/.tandem.json` (chmod 600 on Linux), never in the repo.
