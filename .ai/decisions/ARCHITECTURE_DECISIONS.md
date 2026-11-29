# Architecture Decisions

## ADR-1: The CLI does the work, the app makes it smooth (2026-11-29)
Subscription CLIs (Gemini CLI, Claude Code, Codex) are already full coding agents. CodeDeck does not add a
second agent (an earlier version used Aider as "hands"; removed: it needs API keys and duplicates the CLI).
The app's job: easy setup (install/login buttons), safe permissions, commit after each answer, clear output.

## ADR-2: Tools installed inside the app folder
CLIs go to `node_modules` (npm `--prefix`). Copy the folder to any PC and it works; nothing global changes.

## ADR-3: One file UI, data in catalog.py
All UI in `app.py`, all CLIs in `catalog.py`. A new CLI = one entry + its flags in `brain_args()`.
