@echo off
setlocal
cd /d "%~dp0"
call scripts\preparar_ambiente.bat
if errorlevel 1 (
    echo.
    pause
    exit /b 1
)
.venv\Scripts\python.exe scripts\popular_banco.py
if errorlevel 1 (
    echo.
    pause
    exit /b 1
)
echo.
pause
