# Architecture Decisions

## ADR-1: Two AIs, brain + hands (2026-11-29)
The brain CLI plans and reviews; Aider writes code. Reason: strong reasoning models (Gemini, Claude, GPT)
are good planners and reviewers, while Aider has the best tested edit formats and auto-commits, so every
change is a small, reviewable, undoable commit.

## ADR-2: Aider configured only through environment variables
The brain types a plain `aider --message "..." files`. Model, key, base URL and flags come from `AIDER_*`
and the provider's env vars set on the brain process. Reason: the prompt stays the same for every model,
and the brain cannot pick another model or leak the key into the command line.

## ADR-3: Tools installed inside the app folder
Aider in `.venv`, brain CLIs in `node_modules` (npm `--prefix`). Reason: copy the folder to any PC and it works;
nothing global changes.

## ADR-4: One file UI, data in catalog.py
All UI in `app.py`, all options in `catalog.py`. Adding a CLI or a provider is a data change plus, rarely, one
parser. Reason: small public project, easy to read and to contribute to.
