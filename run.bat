@echo off
rem Tandem στα Windows. Την πρώτη φορά εγκαθιστά μέσα στον φάκελο το .venv (PySide6 + Aider).
rem Τα CLI (Gemini, Claude Code, Codex...) τα εγκαθιστά η εφαρμογή στο node_modules με ένα κουμπί.
chcp 65001 >nul
cd /d "%~dp0"

if not exist .venv\Scripts\aider.exe goto install
.venv\Scripts\python.exe -c "import PySide6" 2>nul || goto install
goto start

:install
set PY=
for %%v in (3.12 3.11 3.10) do (
    if not defined PY ( py -%%v -c "1" >nul 2>&1 && set PY=py -%%v )
)
if not defined PY (
    echo Το Aider θέλει Python 3.10, 3.11 ή 3.12. Κατέβασέ την από https://www.python.org/downloads/
    echo ^(ή: winget install Python.Python.3.12^) και ξανάτρεξε αυτό το αρχείο.
    pause & exit /b 1
)
echo Εγκατάσταση PySide6 και Aider (μερικά λεπτά την πρώτη φορά)...
if exist .venv rmdir /s /q .venv
%PY% -m venv .venv || (echo Δεν φτιάχτηκε το .venv. & pause & exit /b 1)
.venv\Scripts\python.exe -m pip install -q --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt || (echo Η εγκατάσταση απέτυχε. & pause & exit /b 1)

:start
start "" .venv\Scripts\pythonw.exe app.py
