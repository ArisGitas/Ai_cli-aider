---
name: explore-project
description: Use at the start of work on an unknown project, or to find where something is in the code.
note: How to learn a project before changing it - which files to read first and how to find code.
keywords: [project structure, codebase, where is, where does, explain, understand, how does, overview]
enabled: true
always: false
---
# Explore a project before you change it

## First look (once per project)
1. list_dir with depth 2 to see the structure: {"path": ".", "depth": 2}
2. Read the files that describe the project, if they exist:
   - README.md, CONTRIBUTING.md, docs/
   - Python: pyproject.toml, requirements.txt, setup.py
   - JavaScript/TypeScript: package.json (look at "scripts" and "dependencies"), tsconfig.json
   - C#/.NET: *.sln, *.csproj
   - Other: Makefile, Dockerfile, .env.example, config files
   - Notes for developers or AI: everything in .ai/ (instructions and notes.md), CLAUDE.md, AGENTS.md
3. Find the entry point: main.py, app.py, __main__.py, index.js, src/main.ts, Program.cs.
4. Find the tests: tests/ or test/ folder, test_*.py, *.test.js, *.spec.ts, *.Tests.csproj.
5. Note for yourself: language, framework, how to run, how to test, where the main code is.

## Find where something is
- Want where a name is defined? find_definition: {"name": "UserCard"}
- Want where a name is used? grep it: {"pattern": "UserCard", "glob": "*.{ts,tsx}"}
- Know a text the user sees (message, button label, error)? grep that exact text.
- Know part of a file name? glob: {"pattern": "**/*user*.py"}
- Found a function? grep its name to see who calls it. Use "output": "files" for a short list.
- Too many results? Add "path" (e.g. "src/components") or a narrower "glob".
- Several related files? Read them in ONE call: read_file {"paths": ["a.ts", "b.ts"]} or {"pattern": "src/cart/*.ts"}.
- Big file? read_file with offset and limit to read only the part you need.

## Learn the project's style before writing code
- Open 2 or 3 files similar to the one you will create or change.
- Notice: naming (snake_case/camelCase), indentation, quotes, import order, error handling, logging, comments, test style.
- Write your code the same way.

## Rules
- Do not read the whole project. Read only what the task needs.
- Skip node_modules, .venv, venv, dist, build, .git. They are not project code.
- After 3 searches without success, tell the user what you searched and ask.
