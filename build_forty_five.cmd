@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
call prepare.cmd || goto failed
".venv\Scripts\python.exe" forty_five.py || goto failed
pause
exit /b 0
:failed
echo Check README.md and the message above.
pause
exit /b 1
