# CLAUDE.md

Read .ai/START_HERE.md before any task and follow it. Then read PLAN.md (the roadmap).

## How to work in this repo (always)
- Work in small steps; after each step a 1–3 line update in English.
- UI text is Greek only; prompts sent to the AIs stay English.
- Git: after committing and pushing the work branch, ALWAYS merge it into `main` and push `main` too.
- Check: `python -m py_compile app.py catalog.py`; headless UI with `QT_QPA_PLATFORM=offscreen`.
- To check a CLI's flags: `npm install --prefix <scratch> <package>` and run `brain_args(...)` against it with a
  temporary HOME: without login it must reach an auth error, not a usage error. Real runs need the user's login.
