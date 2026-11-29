---
name: documentation
description: Use when writing or updating README files, documentation, docstrings or code comments.
note: Documentation - what goes in a README, docstrings, comments, keeping docs in sync.
keywords: [readme, documentation, docs, document, comment, comments, docstring, manual, changelog, guide]
enabled: true
always: false
---
# Documentation

## README.md (every project needs one)
Only what applies, in this order:
1. What the project is (1-3 sentences).
2. Requirements (Python 3.11, Node 20, .NET 8 ...).
3. Install steps (exact commands).
4. How to run (exact commands), with an example.
5. Configuration (settings, environment variables, example .env).
6. How to run the tests.
7. Short folder list for bigger projects.

## Rules
- Write for a new person who knows nothing about the project.
- Exact commands that can be copied. Check that they work.
- Changed behavior, options, commands or settings? Update the docs in the same task.
- Keep it short. Remove outdated parts.

## Docstrings and comments
- Public functions/classes: short docstring - what it does, key parameters, return value, errors raised.
  Follow the project's docstring style (Google, NumPy, reST, JSDoc, XML docs).
- Comments explain WHY (a reason, a trap, a business rule), not WHAT the next line does.
- No unexplained TODOs. No commented-out code.
