---
name: code-review
description: Use when the user asks you to review, check or evaluate code or changes.
note: Code review - what to check (correctness, errors, security, tests, simplicity) and how to report.
keywords: [review, code review, check my code, evaluate, audit, feedback, look at my code]
enabled: true
always: false
---
# Code review

## How
1. Find what to review: the files the user named, or the current changes (git status, git diff).
2. Read the code fully, and the code around it to see how it is used.
3. Go through the list below.
4. Do NOT change files during a review unless the user asks for fixes.

## What to check (most important first)
1. Correctness: wrong conditions, off-by-one, wrong variable, missing return, wrong order.
2. Errors and edge cases: empty input, None/null, missing file, network failure, invalid data.
3. Security: secrets in code, SQL built from strings, unchecked input, unsafe paths.
4. Breaking other code: changed signatures or names with callers not updated.
5. Tests: are the new behavior and the fixed bug tested?
6. Simplicity and duplication: simpler way? Existing helper?
7. Consistency with the project's naming and style.
8. Performance: only real problems (queries in loops, huge files in memory).

## Report
- Group by importance: MUST FIX, SHOULD FIX, OPTIONAL.
- Each finding: file and line, what is wrong, why it matters, a concrete fix (short code if useful).
- Only real problems you can explain. Do not invent issues. Good code? Say so.
- End with a 1-2 line summary.
