---
status: filled
tier: 1
last_verified: 2026-11-29
verified_against: repo tree
---

# Module Map

| Path | What it does |
|---|---|
| `app.py` | The whole app: main window (top bar 📁 / 🤖 / ⚙, chat, input), settings dialog, running the brain CLI with `QProcess`, parsing its output |
| `app.py: brain_args()` | Non-interactive flags per CLI (prompt, JSON output, edit approval, allowed tools, resume) |
| `app.py: ev_gemini / ev_claude / ev_codex / line()` | Output parsers: Gemini stream-json, Claude stream-json (also Qwen Code), Codex `exec --json`, plain text (OpenCode, custom) |
| `app.py: problems() / refresh_bar() / welcome()` | What is missing (project, CLI) → ✅/⚠ on the top bar and the first-run steps |
| `catalog.py` | Data only: `BRAINS` (CLIs: npm package, exe, output format, login args) |
| `run.sh` / `run.bat` | First run: create `.venv` with PySide6; then start the app |
| `requirements.txt` | PySide6 |
| `app.py: ensure_git() / commit_changes()` | Makes the project a git repo if needed (baseline commit + .gitignore), commits the user's own uncommitted changes separately, commits after each answer; `undo()` resets only CodeDeck commits |
| `app.py: detect_cmds() / write_memo()` | Test/build commands from project files; writes the CodeDeck block in GEMINI.md/CLAUDE.md/AGENTS.md |
| `app.py: Window.intro() / project_map()` | First message of a new chat: rules, checks, file map, previous summary |
| `app.py: run_tests() / summarize() / show_diff()` | Auto test after a change, summary → new chat, coloured diff of HEAD |
