---
name: security
description: Use when code handles passwords, users, logins, tokens, API keys, uploads, databases, web requests or untrusted input.
note: Security basics - secrets out of code, input validation, parameterized SQL, password hashing.
keywords: [security, secure, password, login, auth, authentication, authorization, token, api key, secret, encrypt, hash, permission, upload, vulnerability]
enabled: true
always: false
---
# Security basics

## Secrets
- Never put passwords, API keys or tokens in code or in files that go into git.
- Read them from environment variables or a config file listed in .gitignore (e.g. .env). Provide .env.example with empty values.
- Never print or log secrets. Never put them in URLs.

## Untrusted input
Everything from users, files, network or other programs is untrusted.
- Validate type, length, range and format. Reject bad input with a clear message.
- SQL: ALWAYS use parameters, never string formatting.
  Bad:  cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")
  Good: cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
- Shell: never put user input in a shell string. Python: subprocess.run(["git", "log", value]) without shell=True.
- File paths from users: resolve the full path and check it is inside the allowed folder (block "../").
- HTML: escape user text before showing it. Templates do this; do not turn it off.
- Never eval(), exec() or pickle.load() untrusted data.

## Passwords and users
- Store passwords only as a slow hash: bcrypt, argon2 or PBKDF2. Never plain text, never MD5/SHA1.
- Check permissions on the server for every action, not only by hiding buttons.
- Use the framework's login, session and CSRF features instead of your own.

## Network
- HTTPS for external calls. Never verify=False.
- Timeouts on network calls.
- Users get simple error messages. Details (stack traces, SQL, paths) go to the logs.

## Dependencies
- Use well-known, maintained libraries.
