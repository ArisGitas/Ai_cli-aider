---
name: python
description: Python conventions and pitfalls. Use when writing or changing Python code.
note: Python rules - style, type hints, pathlib, utf-8 encoding, venv, pytest, common mistakes.
keywords: [python, pip, django, flask, fastapi, pandas, pyside, pyqt, tkinter, pytest]
project_files: [pyproject.toml, requirements.txt, setup.py, setup.cfg, Pipfile, "*.py"]
enabled: true
always: false
---
# Python

## Style
- PEP 8, and the project's tools (ruff, black, flake8, isort settings in pyproject.toml or setup.cfg).
- 4 spaces. snake_case functions and variables, PascalCase classes, UPPER_CASE constants.
- Type hints if the project uses them: def load_users(path: Path) -> list[User]:
- f-strings: f"Hello {name}"
- Imports at the top: standard library, third-party, project.

## Files and text
- ALWAYS set the encoding: open(path, encoding="utf-8"), path.read_text(encoding="utf-8").
  Windows uses another default encoding and text breaks.
- pathlib for paths: Path("data") / "users.json". Do not join paths with + or "\\".
- Open files with "with" so they always close.

## Good habits
- Scripts: if __name__ == "__main__": main()
- logging for programs, print only for simple scripts and CLI output.
- dataclasses for simple data objects.
- Specific exceptions: except FileNotFoundError, never a bare except:.
- No mutable default arguments: def f(items=None): then items = items or []
- enumerate() instead of range(len(x)), zip() for parallel lists, dict.get(key, default).
- Comprehensions for simple transforms: [u.name for u in users if u.active]. Not for complex logic.

## Packages
- Virtual environment: python -m venv .venv
- Install with python -m pip install name, add to requirements.txt with a version (name>=1.2).
- Check the standard library first: json, csv, sqlite3, pathlib, datetime, re, logging, argparse, unittest.

## Tests
- pytest if the project uses it, else unittest. Files tests/test_<module>.py, functions test_<behavior>.
- tmp_path (pytest) or tempfile for files in tests.

## Quick checks
- Syntax: python -m py_compile file.py
- Run a module: python -m package.module
