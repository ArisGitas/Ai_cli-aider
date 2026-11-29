---
name: code-quality
description: Use when writing or improving code, to make it clean, simple, correct and easy to maintain.
note: Rules for clean, simple, correct code - names, functions, errors, comments, what to avoid.
keywords: [code, function, class, method, script, improve, clean, quality, best practice, readable]
enabled: true
always: false
---
# Writing good code

Code is read many more times than it is written. Write code a tired person understands quickly.

## Names
- Names say what a thing is or does: user_count, load_config(), is_valid_email().
- No unclear names (x, tmp, data2, doIt), except i, j in short loops.
- Booleans read like yes/no questions: is_active, has_errors, can_edit.
- Use the language and project naming style (Python snake_case, JavaScript camelCase, C# PascalCase methods).

## Functions
- One function does one thing. If you need "and" to describe it, split it.
- Keep functions short, about 40 lines or less.
- Up to 4 parameters. More? Group them in an object or dataclass.
- Return early instead of deep nesting:
  Bad:  if user: if user.active: if user.email: send(user)
  Good: if not user or not user.active or not user.email: return
        send(user)

## Simplicity
- Write the simplest code that fully solves the problem.
- No extra features, options, layers or "future-proof" abstractions nobody asked for.
- Same 3+ lines in two places? Make a function. Do not merge things that only look similar.
- No magic numbers: MAX_RETRIES = 3 instead of a bare 3.
- Delete replaced code. Do not leave old code commented out.

## Errors
- Check what can fail: files, network, user input, parsing, empty lists, None/null, division by zero.
- Catch specific errors (FileNotFoundError, ValueError), not everything.
- Never hide errors with an empty except/catch. At least log them.
- Error messages say what went wrong and what to do: "Config file not found: settings.json. Copy settings.example.json."
- Validate input at the edges (user input, API requests, files). Inside, trust your own data.

## Data and state
- Avoid global variables that change. Pass values as parameters.
- Do not change a function's input objects unless that is its clear purpose.
- Close what you open: with (Python), using (C#), try/finally.

## Comments
- Comment WHY, not WHAT.
- Match how much the project comments. Not a comment on every line.
- Update comments when you change the code.

## Before you finish
- No unused variables, imports or functions. No leftover debug prints.
- Works for normal input, empty input, wrong input and very large input.
