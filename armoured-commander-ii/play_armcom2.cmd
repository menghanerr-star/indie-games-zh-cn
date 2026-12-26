@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
set "PY=patch\.venv\Scripts\python.exe"
call patch\prepare.cmd || goto failed
if not exist "ArmCom2-zh\armcom2.py" (
  if exist "armcom2.zip" (
    "%PY%" patch\armcom2.py armcom2.zip || goto failed
  ) else (
    "%PY%" patch\armcom2.py --download || goto failed
  )
)
cd ArmCom2-zh || goto failed
"..\%PY%" armcom2.py || goto failed
exit /b 0
:failed
echo Setup or launch failed. Check README.md and the message above.
pause
exit /b 1
