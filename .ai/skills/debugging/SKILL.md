---
name: debugging
description: Use when something does not work - an error, a crash, a failing test or wrong output.
note: Systematic bug fixing - reproduce, read the error, find the root cause, fix, prove it.
keywords: [bug, error, doesnt work, "doesn't work", not working, crash, exception, traceback, fix, broken, fails, failing, wrong output, issue, problem]
enabled: true
always: false
---
# Debugging: find the cause, then fix it

## 1. Reproduce
- Run the command that shows the problem (program, test, build).
- Cannot reproduce? Ask the user for the exact steps and the full error message.

## 2. Read the error
- Read the WHOLE output.
- Python traceback: the LAST line is the error type and message. The most useful frame is usually the
  last one that points to a project file (not a library).
- Note: file, line number, error type, message.

## 3. Find the cause
- read_file around that line.
- Which value was wrong? Where did it come from? Follow it backwards (grep the name).
- Make ONE clear guess: "X is None because the config file is missing."
- Check the guess: read more code, run a small command, or add a temporary print/log.
- Do not change random things hoping it works.

## 4. Fix the root cause
- Fix where the problem starts, not only where it crashes.
  Example: a function returns None by mistake? Fix that function, do not add "if x is not None" everywhere.
- Keep the fix small. Remove temporary prints after.

## 5. Prove it
- Run the same command from step 1. The problem must be gone.
- Add a test that would have caught the bug, if the project has tests.
- Run the other tests too.

## Common errors
- ModuleNotFoundError / ImportError: package not installed, wrong virtual environment, wrong import path.
- NameError / ReferenceError: misspelled name, missing import or definition.
- AttributeError 'NoneType' has no attribute: a value is None. Find why it was not set.
- KeyError / IndexError: missing key or index. Check the data, use .get() or check the length.
- TypeError missing/unexpected argument: wrong call. Compare with the function definition.
- IndentationError / SyntaxError: broken code from an edit. Read the lines around the line number.
- UnicodeDecodeError: wrong encoding. Open files with encoding="utf-8".
- FileNotFoundError: wrong path or working folder. Print the absolute path.
- "is not recognized as an internal or external command": program not installed or not in PATH.

## Stuck
After 3 failed attempts: stop. Tell the user what you checked, what you think happens, and what you need.
