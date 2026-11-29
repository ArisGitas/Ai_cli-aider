---
name: project-integration
description: Use when adding a feature or new code to an existing project, so it connects correctly with the other files.
note: How new code fits into the project - where it goes and what else must be updated (imports, routes, config, tests, docs).
keywords: [add, feature, implement, integrate, connect, new function, new endpoint, new page, new command, extend]
enabled: true
always: false
---
# Make new code fit into the project

New code is finished only when it is connected to the rest of the project and nothing else broke.

## 1. Find a pattern to copy
- Find an existing feature similar to the one you add. Adding "delete user"? Find "create user".
- Follow it from start to end: where it is defined, registered, tested and documented.
- Build the new feature the same way, in the same files or in files with similar names.

## 2. Put code in the right place
- Put new code next to similar code (same folder, same module).
- Do not make a new file for a few lines that belong in an existing file.
- Make a new file when it is a separate topic and the existing file is already long,
  or when the project uses one file per item (one class or component per file).
- Name new files like the existing ones.

## 3. Reuse, do not duplicate
- Before writing a helper, grep for one (names like format, parse, validate, load, save, get_, to_).
- Use the project's own logger, config loader, database helper, HTTP client and error classes.
- Do not add a new library if the project already has one for the same job.

## 4. Wire it up: checklist
- [ ] Imports: the new code is imported where it is used. No unused imports left.
- [ ] Registration: routes/URLs, menu items, CLI commands, plugin lists, dependency injection, __init__.py, index files.
- [ ] Config: new settings have a default and are added where the other settings are (config file, .env.example).
- [ ] Dependencies: a new library is added to requirements.txt / pyproject.toml / package.json / .csproj.
- [ ] Database: schema changes have a migration, if the project uses migrations.
- [ ] Callers: changed a name, parameters or return value? grep every use and update all of them.
- [ ] Tests: add or update tests.
- [ ] Docs: update README or docs if user-visible behavior changed.

## 5. Check nothing else broke
- Run the whole test suite, not only the new test.
- No tests? Run the program or the build.
- After a rename, grep the old name. It must return nothing.
