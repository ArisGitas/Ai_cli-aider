---
name: refactoring
description: Use when restructuring, renaming, splitting or cleaning up code without changing what it does.
note: Refactoring without changing behavior - small steps, tests after each step, rename everywhere.
keywords: [refactor, clean up, cleanup, rename, reorganize, split, duplicate, duplication, simplify, restructure]
enabled: true
always: false
---
# Refactoring: change the structure, keep the behavior

## Rules
- Refactoring must NOT change what the program does. Same inputs, same outputs.
- Do not mix refactoring with new features or bug fixes. One, then the other.
- Small steps. After each step the code works and the tests pass.

## Before you start
1. Tests must exist for the code you change. Run them, they must pass.
2. No tests? First write a few simple tests that capture the current behavior.

## Common refactorings
- Rename: grep the name in ALL files (code, tests, config, docs, templates, strings). Update every use. grep again: zero left.
- Extract function: move a block into a well-named function, pass the values it needs, call it.
- Remove duplication: same logic in 2+ places becomes one function used everywhere.
- Split a big file: move one topic to a new module, update all imports, check for circular imports.
- Simplify conditions: early returns, clear boolean names, remove impossible branches.
- Delete dead code: grep first to be sure nothing uses it.

## After
- Run all tests.
- Read the full diff. Any behavior change? Undo that part.
- Tell the user what changed and how you checked the behavior is the same.
