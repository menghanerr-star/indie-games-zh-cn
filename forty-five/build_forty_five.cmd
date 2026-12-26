@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
call patch\prepare.cmd || goto failed
"patch\.venv\Scripts\python.exe" patch\forty_five.py || goto failed
pause
exit /b 0
:failed
echo Check README.md and the message above.
pause
exit /b 1
