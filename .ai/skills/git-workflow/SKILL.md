---
name: git-workflow
description: Use when working with git - commits, branches, merges, reviewing changes.
note: Good git habits - check before commit, small commits, good messages, what never goes in git.
keywords: [git, commit, branch, merge, push, pull, rebase, pull request, repository, gitignore]
enabled: true
always: false
---
# Git

## Before you commit
1. git status: see what changed.
2. git diff: read your own changes. Remove debug code and unrelated changes.
3. Make sure tests pass.
4. Commit only when the user asked you to.

## Good commits
- One commit = one logical change (one feature, one fix).
- First line: short (up to ~72 characters), imperative, says what the commit does.
  Good: "Add CSV export to the reports page"
  Good: "Fix crash when the config file is empty"
  Bad: "changes", "fix", "update files", "wip"
- If needed: empty line, then 1-3 lines explaining WHY.
- Always use -m: git commit -m "message" (without -m git waits for an editor).

## Never commit
- Passwords, API keys, tokens, .env files with real values.
- node_modules/, .venv/, dist/, build/, bin/, obj/, __pycache__/
- Large binary files, unless the project does this on purpose.
Add such paths to .gitignore.

## Safety
- Never git push --force, git reset --hard, git clean, or rewrite history unless the user asked for exactly that.
- Do not push unless asked. Do not change git config unless asked.
- Merge conflict: show the user the files. Resolve only when the right result is clear, keeping both sides' intent.

## Read-only commands
git status, git diff, git diff --staged, git log --oneline -20, git show <commit>, git branch
