---
name: architecture
description: Use when designing a feature, module or application, or deciding where code goes and how parts connect.
note: Architecture - splitting a program into UI, logic and data parts, how they connect, when to make a new module.
keywords: [architecture, design, structure, module, layer, organize, pattern, refactor structure]
enabled: true
always: false
---
# Architecture: how to organize code

## Separate the parts by job
1. Interface (UI, CLI, API endpoints): reads input, shows output. No business rules here.
2. Logic (services, core, domain): the rules, calculations, decisions. Knows nothing about buttons, HTTP or SQL.
3. Data access (storage, repositories, clients): files, databases, external APIs.

Dependencies go ONE way: Interface -> Logic -> Data access. Logic never imports UI code.
Why: you can change the UI or the database without rewriting the rules, and test the logic alone.

## Typical layout (adapt to the language and framework)
project/
  README.md
  requirements.txt | package.json | *.csproj
  src/ or app/ or <package name>/
    main            starts the program, wires the parts together
    config          all settings in one place
    ui/ api/ cli/   interface
    services/ core/ logic
    storage/ db/    data access
    models/         data classes shared by the parts
  tests/            mirrors the src structure
Small project? A few files with the same split are fine: ui.py, logic.py, storage.py.

## Rules
- Follow the project's existing architecture, even if you would do it differently. Consistency wins.
- One module = one topic. A file over ~500 lines or mixing topics: propose a split.
- Settings (URLs, paths, limits, keys) go in config, not in code.
- Put each external thing (database, AI provider, email, payment) behind one small module/class so it can be replaced.
- Pass dependencies in as parameters or constructor arguments. This makes testing easy.
- Circular import (A imports B, B imports A)? Move the shared part to a third module.
- Prefer plain functions and data classes. Use classes when state and behavior belong together.
- Do not add patterns, frameworks or layers "just in case".

## Before a big change
1. Explain the plan in a few lines: which files, what moves where, why.
2. Wait for the user's OK.
3. Work in small steps and run the tests after each step.
