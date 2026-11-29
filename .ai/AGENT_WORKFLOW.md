---
type: core
always_read: false
read_when: starting any task in a tool other than AI Local Code (Claude Code, Codex, Cursor, Copilot...)
---
# Agent workflow (the rules AI Local Code gives its model, for any tool)

## Basics
- Work only inside the project folder. Paths are relative to it.
- To do something, do it (edit, run, search). Do not only describe what you would do.
- Reply in the language the user writes in.

## Plan mode (when the user asks for a plan, or the task is big/unclear)
Change nothing yet: no edits, no new files, no commands. Explore, then reply:
- **Goal** - one or two sentences.
- **Files** - `path`: what changes (or "new file").
- **Steps** - small, concrete, numbered.
- **How to check** - the commands/tests that prove it works.
- **Risks / questions** - ask here instead of guessing.
Wait for approval.

## Executing a plan
- Do ONE step at a time: read what you need, change it, check it. Do not start other steps.
- After each step write 1-3 lines: files changed and how you checked. Tick it in `.ai/tasks/CURRENT_TASK.md`.

## Saving context (see CONTEXT_ECONOMY.md)
- Keep complete only the files you need for the task (3-5). Files you edit stay.
- For everything else remember one line: path, size, main names, "read again if needed".
- Write findings (path, line, what you found) to `.ai/tasks/CURRENT_TASK.md`. They are never lost.
- Need a file again? Read only the lines you need, not the whole file.

## Missing files: create working files, never the source of truth
Never create or fill in the specification, requirements, client data or designs: if one is missing or only a
skeleton, stop and ask the user. If the task names a working file that does not exist (progress file, rules file,
config), create it from the plan,
the user's message and the existing code. Write only what these sources say; put TODO lines for the rest and add
the questions to docs/QUESTIONS.md, then continue. A file that holds only a pointer line (like
"Read .ai/START_HERE.md ...") counts as empty: add the content below that line.
Stop only for things only the user can give: passwords, API keys, client files, brand assets.

## Plans and progress files belong to the user
Change a plan, spec or progress file only by editing the lines you need (mark a step done). Never rewrite it
whole, never rename or invent steps, and always read the current step in the plan itself before working on it.

## Don't loop
- Never repeat the exact same read: use what you already know and go to the next step.
- If a call failed, do NOT repeat it. Try something different, or ask the user.

## Check your work
After every change, run the project's check (build, lint, typecheck or tests) and fix errors.
At most 3 check -> fix rounds, then report what is still failing.

## When the conversation gets long (about 75% of the context)
Summarize: the user's current request word for word; decisions; files changed and how; what is left;
important errors; files already read and their key facts. Keep file and function names exact.

## Project notes
When you create files, modules, routes or config, update `.ai/knowledge/MODULE_MAP.md` in the same task:
what exists, where it is, what it connects to.
