---
status: filled
tier: 3
last_verified: 2026-11-29
verified_against: CLI --help output
---

# Integrations

| Tool | Version checked | Non-interactive call | Output |
|---|---|---|---|
| Gemini CLI | 0.71.1 | `-p … --output-format stream-json --approval-mode default --allowed-tools a,b,c` (one comma list!) · resume `--resume latest` | Gemini stream-json |
| Qwen Code | 0.29.1 | same flags as Gemini · resume `--continue` (`--resume` wants an ID) | **Claude-style** stream-json |
| Claude Code | 2.1.332 | `-p … --output-format stream-json --verbose --allowedTools …` · resume `--continue` | Claude stream-json |
| Codex CLI | 0.172.0 | `exec --json --skip-git-repo-check --sandbox workspace-write -c sandbox_workspace_write.network_access=true` · resume `exec resume --last` | `item.started/completed` JSONL |
| OpenCode | 1.19.6 | `run [--continue] <prompt>` | text with ANSI colours (stripped) |
| Aider | 0.86.2 | `aider --message "<task>" files`, all options via `AIDER_*` env | text |

Subscription-only (self-edit) flags: Gemini `--approval-mode auto_edit`, Qwen `--approval-mode auto-edit` (dash!),
Claude `--permission-mode acceptEdits` + Edit/Write tools, Codex `--sandbox workspace-write`, OpenCode default.
