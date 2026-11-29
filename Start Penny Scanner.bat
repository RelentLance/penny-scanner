@echo off
title Penny Scanner
cd /d "%~dp0"
rem Use UTF-8 for files and console output
set "PYTHONUTF8=1"

rem Find a working Python: "python" (installer with PATH ticked, or the install manager), else "py"
set "PY="
python --version >nul 2>nul && set "PY=python"
if not defined PY py --version >nul 2>nul && set "PY=py"
if not defined PY (
  echo Python is not installed.
  echo Install it from https://www.python.org/downloads/ ^(tick "Add python.exe to PATH"^), then run this again.
  pause
  exit /b 1
)

rem Serve the app on this computer only, then open it
start "" /b %PY% -m http.server 8000 --bind 127.0.0.1
timeout /t 2 /nobreak >nul
start "" http://localhost:8000/

echo.
echo Penny Scanner is open at http://localhost:8000
echo Refreshing the Home Depot, Lowe's and Dollar General penny lists (a few minutes)...
echo.
%PY% update_list.py
echo.
echo Done. Reload the page to see today's lists.
echo Leave this window open while you use Penny Scanner. Close it to stop.
pause >nul
