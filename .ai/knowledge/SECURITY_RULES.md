---
status: filled
tier: 3
last_verified: 2026-11-29
verified_against: app.py
---

# Security Rules

- API keys: only in `~/.tandem.json` (outside the repo) and in the environment of the brain process. Never log them.
- The brain may only run `aider`, `git` and read tools (allow-lists in `brain_args()`); Codex runs in the
  `workspace-write` sandbox with network on (Aider needs its API).
- The prompt forbids push, force, secrets, and deploy/delete without asking the user.
