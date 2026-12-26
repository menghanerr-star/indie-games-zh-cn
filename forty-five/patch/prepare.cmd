@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if not exist ".venv\Scripts\python.exe" (
  py -3.12 -V >nul 2>&1
  if errorlevel 1 (
    python -c "import sys; sys.exit(sys.version_info[:2] != (3,12))" || goto missing
    python -m venv .venv || exit /b 1
  ) else (
    py -3.12 -m venv .venv || exit /b 1
  )
)
if not exist ".venv\zh-ready" (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt || exit /b 1
  echo ok> ".venv\zh-ready"
)
exit /b 0
:missing
echo Install Python 3.12 with the py launcher or add Python 3.12 to PATH.
exit /b 1
