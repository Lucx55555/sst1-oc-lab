@echo off
setlocal
cd /d "%~dp0"
call scripts\preparar_ambiente.bat
if errorlevel 1 (
    echo.
    pause
    exit /b 1
)

echo.
echo Abrindo o SST-1 OC Lab no navegador...
.venv\Scripts\python.exe -m streamlit run app.py --browser.gatherUsageStats false
if errorlevel 1 (
    echo.
    echo A aplicacao foi encerrada com um erro. Confira as mensagens acima.
    pause
)
