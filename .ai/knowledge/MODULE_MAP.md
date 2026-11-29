---
status: filled
tier: 1
last_verified: 2026-11-29
verified_against: repo tree
---

# Module Map

| Path | What it does |
|---|---|
| `app.py` | The whole app: main window (top bar 📁 / 🧠 / ✋ / ⚙, chat, input), settings dialog, running the brain CLI with `QProcess`, parsing its output |
| `app.py: brain_args()` | Non-interactive flags per CLI (prompt, JSON output, allowed tools, resume) |
| `app.py: Window.aider_env()` | Configures Aider only through `AIDER_*` env vars + the provider's key/base env var, and puts `.venv` and `node_modules/.bin` first on PATH |
| `app.py: ev_gemini / ev_claude / ev_codex / line()` | Output parsers: Gemini stream-json, Claude stream-json (also Qwen Code), Codex `exec --json`, plain text (OpenCode, custom) |
| `app.py: problems() / refresh_bar() / welcome()` | What is missing (project, CLI, key, Aider) → ✅/⚠ on the top bar and the first-run steps |
| `catalog.py` | Data only: `BRAINS` (CLIs: npm package, exe, output format, login args) and `CODERS` (Aider providers: model prefix, key env var, base env var, suggested models) |
| `run.sh` / `run.bat` | First run: pick Python 3.10–3.12, create `.venv`, `pip install -r requirements.txt`; then start the app |
| `requirements.txt` | PySide6, aider-chat |
