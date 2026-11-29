---
name: running-commands
description: Use before running shell commands - installs, builds, scripts - especially on Windows cmd.exe.
note: Safe command usage (mainly Windows cmd) - which commands, venv, what never to run.
keywords: [command, run, install, pip, npm, build, terminal, cmd, powershell, venv, virtualenv, execute, shell]
enabled: true
always: false
---
# Running commands safely

## Basics
- run_command runs in the project folder and returns "[exit code N]" and the output.
- 0 = success. Any other number = failure. Read the error output.
- The "run_command uses" line at the top of this prompt tells you the shell. On Windows it is cmd.exe.

## Use tools, not commands, for files
- Read a file: read_file (not type/cat). Find files: glob (not dir/find). Search text: grep (not findstr).
- Create or change files: write_file / edit_file (not echo > file).

## Windows cmd.exe
- Chain with &&: cd sub && python app.py (the second part runs only if the first worked).
- Quote paths with spaces: python "my folder\script.py"
- Backslashes for Windows programs: .venv\Scripts\python
- dir = list, type = show file, del = delete file.
- Variable for one command: set NAME=value && python app.py

## Python
- Use "python -m pip install name", not just "pip".
- Project has .venv or venv? Use its Python:
  Windows: .venv\Scripts\python -m pytest
  Linux/macOS: .venv/bin/python -m pytest
- After installing a package, add it to requirements.txt (or pyproject.toml) with a version.

## Node.js
- Use the project's package manager: package-lock.json = npm, yarn.lock = yarn, pnpm-lock.yaml = pnpm.
- Install: npm install name. Scripts: npm run build, npm test.

## Never run commands that wait or never end (they time out)
- Interactive: python or node without a file, editors, pause, set /p.
- Questions: npm init (use npm init -y), git commit without -m.
- Servers and watchers: npm run dev, flask run, manage.py runserver, --watch.
  If the user needs a server, tell them the command to run it themselves.

## Dangerous: only if the user asked for exactly that
- Deleting folders or many files: rmdir /s, del /s, rm -rf
- git reset --hard, git clean -fd, git push --force, git checkout -- .
- System settings, global installs, registry edits, format.
