---
status: filled
tier: 1
last_verified: 2026-11-29
verified_against: run.sh, manual checks
---

# Development Workflow

- Run: `./run.sh` (Linux) / `run.bat` (Windows). Dev without Aider: `python app.py` with PySide6 installed.
- Check after a change: `python -m py_compile app.py catalog.py`.
- Headless UI check (no display): `QT_QPA_PLATFORM=offscreen python -c "..."` creating `app.Window()`;
  `w.grab().save("x.png")` for a screenshot.
- Checking a brain CLI: install it into a scratch folder with npm, run `brain_args(...)` against it with a
  temporary HOME. Without login it must reach an auth error, not a usage/flag error.
- Adding a CLI: add it to `BRAINS` in `catalog.py`, add its flags to `brain_args()`, and if its output is a
  new format add an `ev_<name>` parser and dispatch it in `line()`.
- Adding an Aider provider: one entry in `CODERS` (prefix = Aider/LiteLLM provider prefix).
- Git: work on a branch, merge into `main` and push both.
