@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
set "PY=py -3.12"
%PY% -I -B -c "import sys;sys.exit(sys.version_info[:2] != (3, 12))" >nul 2>&1
if not errorlevel 1 goto main
set "PY=python"
%PY% -I -B -c "import sys;sys.exit(sys.version_info[:2] != (3, 12))" >nul 2>&1
if not errorlevel 1 goto main
echo Please install Python 3.12 with the Windows launcher. See README.md.
goto error

:main
if exist "Zero-K-Codex.html" goto build
%PY% -I -B -X utf8 "patch\reader.py"
if errorlevel 1 goto error
:build
%PY% -I -B -X utf8 "patch\build.py"
if errorlevel 1 goto error
echo Ready. See README.md for offline play and the campaign reader.
popd
pause
exit /b 0

:error
echo Build stopped. Existing files were left in place.
popd
pause
exit /b 1
