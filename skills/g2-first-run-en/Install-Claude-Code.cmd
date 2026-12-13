@echo off
setlocal
chcp 65001 >nul
set PYTHONUTF8=1
py -3 -B -c "import sys;sys.exit(sys.version_info[:2] < (3,8))" >nul 2>nul
if not errorlevel 1 goto usepy
python -B -c "import sys;sys.exit(sys.version_info[:2] < (3,8))" >nul 2>nul
if errorlevel 1 goto missing
python -B "%~dp0scripts\install.py" --agent claude-code
goto finish
:usepy
py -3 -B "%~dp0scripts\install.py" --agent claude-code
:finish
set "rc=%errorlevel%"
pause
exit /b %rc%
:missing
echo Please install Python 3.8 or later.
pause
exit /b 2
