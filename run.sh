#!/usr/bin/env bash
# CodeDeck σε Linux/macOS. Την πρώτη φορά φτιάχνει το .venv (PySide6).
# Τα AI CLI (Gemini, Claude Code, Codex...) τα εγκαθιστά η εφαρμογή στο node_modules με ένα κουμπί.
cd "$(dirname "$(readlink -f "$0")")" || exit 1
if ! .venv/bin/python -c "import PySide6" 2>/dev/null; then
    if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
        echo "Χρειάζεται Python 3.10 ή νεότερη."; exit 1
    fi
    echo "Πρώτη εκκίνηση: εγκατάσταση PySide6..."
    rm -rf .venv
    python3 -m venv .venv && .venv/bin/python -m pip install -q --upgrade pip \
        && .venv/bin/python -m pip install -q -r requirements.txt || { echo "Η εγκατάσταση απέτυχε."; exit 1; }
fi
exec .venv/bin/python app.py "$@"
