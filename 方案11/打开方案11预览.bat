@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 serve-preview.py
) else (
  python serve-preview.py
)
echo.
echo 预览已停止。
pause
