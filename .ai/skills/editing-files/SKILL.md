---
name: editing-files
description: Detailed rules and examples for edit_file and write_file. Use when an edit fails or before big edits.
note: Detailed rules for safe file edits and how to recover when an edit fails.
enabled: true
always: false
---
# Editing files: rules, examples, recovery

## Choose the tool
- Change part of an existing file: edit_file.
- Changes in several files (or several places) that belong together: edit_files, one call.
  Each item: {"path", "old_string", "new_string"} for an edit, or {"path", "content"} for a whole file.
  Edits to the same file run in order, so the second edit sees the result of the first.
  If any item fails, NO file changes: fix that item (the error says which number) and send the call again.
- New file: write_file.
- Rewrite a whole small file (under ~100 lines): write_file is OK, but write the COMPLETE file.
- Never use write_file on a big existing file to change a few lines.

## A correct edit_file call
1. read_file the file (or the part you need with offset/limit).
2. Copy the lines to change WITHOUT the line numbers.
   read_file shows:  "   12<TAB>def total(items):"
   The real line is: "def total(items):"
3. Add 1-3 unchanged lines before or after so old_string appears only once.
4. new_string = the same lines with your change, same indentation.
5. One edit_file call = one place. Three places = three calls.

Example. read_file shows:
   10	def greet(name):
   11	    return "Hello " + name
Good call:
{"name": "edit_file", "arguments": {"path": "app.py", "old_string": "def greet(name):\n    return \"Hello \" + name", "new_string": "def greet(name, greeting=\"Hello\"):\n    return greeting + \" \" + name"}}

## When edit_file fails
- "old_string was not found":
  1. The tool shows the most similar text. If it is the right place, copy it exactly.
  2. Otherwise read_file again (the file may have changed).
  3. Check tabs vs spaces, number of spaces, ' vs ", trailing spaces.
- "old_string appears N times": add more lines around it, or set replace_all to true if all must change.
- Failed 3 times? If the file is small, read it fully and write_file the COMPLETE new content. Else ask the user.

## Never
- Never put "...", "# rest of code", "// existing code" in new_string or write_file content. It breaks the file.
- Never change code you were not asked to change.
- Never reformat a whole file. It hides your real change.
- Never edit node_modules, dist, build, .venv or lock files (package-lock.json, poetry.lock). Use the package manager.

## After editing
- Not sure? read_file the changed lines again.
- Python syntax check: python -m py_compile path/to/file.py
- Renamed or changed something? grep for every use and update it.
