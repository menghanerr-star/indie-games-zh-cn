@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
set "PY=.venv\Scripts\python.exe"
if not exist "%PY%" (
  py -3.12 -m venv .venv || goto failed
)
if not exist ".venv\armcom-ready" (
  "%PY%" -m pip install -r requirements.txt || goto failed
  echo ok> ".venv\armcom-ready"
)
if not exist "ArmCom2-zh\armcom2.py" (
  if exist "armcom2.zip" (
    "%PY%" armcom2.py armcom2.zip || goto failed
  ) else (
    "%PY%" armcom2.py --download || goto failed
  )
)
cd ArmCom2-zh || goto failed
"..\%PY%" armcom2.py || goto failed
exit /b 0
:failed
echo Setup or launch failed. Check README.md and the message above.
pause
exit /b 1
