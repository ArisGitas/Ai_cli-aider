---
status: filled
tier: 3
last_verified: 2026-11-29
verified_against: app.py
---

# Security Rules

- No API keys are stored by the app; CLIs log in with their own accounts.
- Allowed actions (`brain_args()`): edit files in the project, read tools, shell only for `TEST_CMDS`
  (git, npm, python, pytest, dotnet, cargo, go...). Codex runs in the `workspace-write` sandbox.
- The prompt forbids push, secrets, and deploy/delete without asking. The app commits after each answer.
