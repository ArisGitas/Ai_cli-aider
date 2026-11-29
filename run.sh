#!/usr/bin/env bash
# Tandem σε Linux/macOS. Την πρώτη φορά εγκαθιστά μέσα στον φάκελο το .venv (PySide6 + Aider).
# Τα CLI (Gemini, Claude Code, Codex...) τα εγκαθιστά η εφαρμογή στο node_modules με ένα κουμπί.
cd "$(dirname "$(readlink -f "$0")")" || exit 1

if ! .venv/bin/python -c "import PySide6" 2>/dev/null || [ ! -x .venv/bin/aider ]; then
    PY=""
    for c in python3.12 python3.11 python3.10 python3; do
        if command -v "$c" >/dev/null && "$c" -c 'import sys; sys.exit(not (3,10) <= sys.version_info[:2] <= (3,12))'; then
            PY="$c"; break
        fi
    done
    if [ -z "$PY" ]; then
        echo "Το Aider θέλει Python 3.10, 3.11 ή 3.12. Εγκατάσταση π.χ.: sudo apt install -y python3.12 python3.12-venv"
        exit 1
    fi
    echo "Εγκατάσταση PySide6 και Aider με $PY (μερικά λεπτά την πρώτη φορά)..."
    rm -rf .venv
    "$PY" -m venv .venv && .venv/bin/python -m pip install -q --upgrade pip \
        && .venv/bin/python -m pip install -r requirements.txt || { echo "Η εγκατάσταση απέτυχε."; exit 1; }
fi

exec .venv/bin/python app.py "$@"
