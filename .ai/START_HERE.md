# START HERE (for any AI agent: Claude Code, Codex, Cursor, Copilot, Gemini...)

This project uses the AI Operating System in this `.ai/` folder. Before any task:

1. Read `.ai/AI_OPERATING_SYSTEM.md` (rules + routing table) and `.ai/STATUS.md`.
2. Follow `.ai/TASK_PROTOCOL.md` and `.ai/AGENT_WORKFLOW.md` (plan mode, steps, checks, no loops) for every task.
3. Save context as in `.ai/CONTEXT_ECONOMY.md`. On big tasks keep notes in `.ai/tasks/CURRENT_TASK.md`.
4. Coding rules: `.ai/AGENT_INSTRUCTIONS.md` (if present). Skills: `.ai/skills/<name>/SKILL.md` -
   read one only when the task matches it (index: the folder names).
5. New feature you have not built before? Follow `.ai/RESEARCH_PROTOCOL.md` (saved playbooks in
   `.ai/playbooks/` first).
6. If `.ai/STATUS.md` is still empty, run `.ai/PROJECT_INIT.md` first to fill the knowledge files.
7. Update the knowledge files as `.ai/MEMORY_UPDATE_RULES.md` says.

## First-time setup (do this once if the files below are missing)
- Create `CLAUDE.md` and `AGENTS.md` in the project root with one line:
  "Read .ai/START_HERE.md before any task and follow it."
- Claude Code only: copy `.ai/skills/*` to `.claude/skills/`.
Never overwrite existing content in these files; add the line at the end.
