@echo off
rem CodeDeck στα Windows. Την πρώτη φορά φτιάχνει το .venv (PySide6).
rem Τα AI CLI (Gemini, Claude Code, Codex...) τα εγκαθιστά η εφαρμογή στο node_modules με ένα κουμπί.
chcp 65001 >nul
cd /d "%~dp0"
.venv\Scripts\python.exe -c "import PySide6" 2>nul && goto start
echo Πρώτη εκκίνηση: εγκατάσταση PySide6...
if exist .venv rmdir /s /q .venv
py -3 -m venv .venv 2>nul || python -m venv .venv || (echo Χρειάζεται Python 3.10+: winget install Python.Python.3.12 & pause & exit /b 1)
.venv\Scripts\python.exe -m pip install -q --upgrade pip
.venv\Scripts\python.exe -m pip install -q -r requirements.txt || (echo Η εγκατάσταση απέτυχε. & pause & exit /b 1)
:start
start "" .venv\Scripts\pythonw.exe app.py
