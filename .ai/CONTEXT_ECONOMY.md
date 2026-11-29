---
type: core
always_read: false
read_when: before any task that needs more than a few files, and whenever your context feels full
---

# Context Economy

> Your context window is your working memory. Every file you read stays in it until the session ends,
> pushing out the rules and the task itself. Agents that read "everything to be safe" get slower, forget
> instructions, and start re-reading the same files in a loop. This file is how to avoid that.
> It works for any tool (Claude Code, Codex, Cursor, Copilot, local models).

## The loop: search → read → keep → note → drop

1. **Search before you read.** Use search (grep / symbol search / file name search) to find the exact files
   and line numbers. Do not open a file to find out *whether* it matters.
2. **Read narrowly.** Read the function or the line range you need, not the whole file, when the tool allows
   a range. Read whole files only for the few you will change.
3. **Decide what you keep.** As soon as you know which files the task needs, name them (to yourself or in
   the task notes): these are the files you work on. Everything else you looked at was only for orientation.
4. **Turn orientation into a one-line note.** For each file you read but do not need, keep only:
   `path (N lines) - main names - why it is not relevant`. If your tool lets you, drop the full text.
5. **Write findings down immediately.** A fact you will need later (a line number, a cause, a decision)
   goes into `.ai/tasks/CURRENT_TASK.md` the moment you learn it, in one line, with the path and line.
   Notes survive context compaction; your memory of a file does not.
6. **Re-read instead of remembering.** If you need a dropped file again, re-read the exact lines. Never
   rely on a vague memory of code you read many steps ago.

## Budgets (rules of thumb)

| Item | Budget |
|---|---|
| Files kept in full at once | 3-5, the ones you change |
| A single tool output you keep | about 15% of the context window |
| Rules + project docs loaded at session start | under 25% of the context window |
| When the context is ~75% full | summarize: keep the task, decisions, kept files, notes; drop the rest |

## Big jobs: one item at a time
For a job with several parts (e.g. 10 files), write the list first in `.ai/tasks/QUEUE.md`
(`- [ ] item`, `- [~] doing`, `- [x] done`), one item per file or part. Do one item, mark it `[x]` with a short
note the next items need, then forget its details and start the next one. After a stop, continue from the first
item that is not `[x]`. Delete the file when everything is done.

## Long tasks

- Split work into steps (`TASK_PROTOCOL.md` → PLAN). For each step, start from: the plan, the notes in
  `.ai/tasks/CURRENT_TASK.md`, and only the files that step changes.
- At the end of each step, update `CURRENT_TASK.md`: what was done (files), what is next, open questions.
- When the task is finished, move anything worth keeping to the right knowledge file
  (per `MEMORY_UPDATE_RULES.md`) and clear `CURRENT_TASK.md`.

## Never

- Never read a whole folder "to understand the project" - `knowledge/MODULE_MAP.md` and search exist for that.
- Never paste large logs or files into the conversation when the last 20 lines or one function are enough.
- Never keep two versions of the same file in context; re-read after you edit it.
- Never drop the user's request or the task's done-condition when you summarize.
