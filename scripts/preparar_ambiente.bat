@echo off
setlocal EnableExtensions
cd /d "%~dp0\.."

echo.
echo ================================================
echo   SST-1 OC LAB - Preparacao do ambiente
echo ================================================
echo.

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info[:2] in ((3, 15), (3, 14), (3, 13), (3, 12), (3, 11)) else 1)" >nul 2>&1
    if errorlevel 1 (
        echo O ambiente virtual existente usa uma versao incompativel.
        echo Criando um ambiente limpo com uma versao compativel...
        rmdir /s /q .venv
    )
)

if not exist ".venv\Scripts\python.exe" (
    where py >nul 2>&1
    if errorlevel 1 goto python_launcher_missing

    echo Procurando Python 3.15...
    py -3.15 -m venv .venv >nul 2>&1
    if errorlevel 1 (
        rmdir /s /q .venv >nul 2>&1
        echo Python 3.15 nao encontrado. Tentando Python 3.14...
        py -3.14 -m venv .venv >nul 2>&1
    )
    if errorlevel 1 (
        rmdir /s /q .venv >nul 2>&1
        echo Tentando Python 3.13...
        py -3.13 -m venv .venv >nul 2>&1
    )
    if errorlevel 1 (
        rmdir /s /q .venv >nul 2>&1
        echo Tentando Python 3.12...
        py -3.12 -m venv .venv >nul 2>&1
    )
    if errorlevel 1 (
        rmdir /s /q .venv >nul 2>&1
        echo Tentando Python 3.11...
        py -3.11 -m venv .venv >nul 2>&1
    )
    if errorlevel 1 goto supported_python_missing
)

".venv\Scripts\python.exe" -c "import streamlit as st, sqlalchemy, plotly, pandas, pyarrow; parts=tuple(int(x) for x in st.__version__.split('.')[:2]); raise SystemExit(0 if parts >= (1, 67) else 1)" >nul 2>&1
if errorlevel 1 (
    echo Instalando ou atualizando as bibliotecas do projeto.
    echo Isso acontece apenas na primeira execucao ou quando uma dependencia precisa ser atualizada.
    echo Uma conexao com a internet e necessaria nesta etapa.
    ".venv\Scripts\python.exe" -m pip install --upgrade pip
    if errorlevel 1 goto install_failed
    ".venv\Scripts\python.exe" -m pip install --upgrade -r requirements.txt
    if errorlevel 1 goto install_failed
)

echo.
echo Ambiente pronto.
exit /b 0

:python_launcher_missing
echo ERRO: o Python Launcher (comando py) nao foi encontrado.
echo Instale o Python 3.15 (64 bits) ou outra versao compativel e habilite o Python Launcher.
echo https://www.python.org/downloads/windows/
exit /b 1

:supported_python_missing
echo ERRO: nao encontrei Python 3.15, 3.14, 3.13, 3.12 ou 3.11.
echo Instale uma dessas versoes de 64 bits e tente novamente.
echo https://www.python.org/downloads/windows/
exit /b 1

:install_failed
echo.
echo ERRO: nao foi possivel instalar todas as dependencias.
echo Confira sua conexao com a internet e tente executar INICIAR.bat novamente.
exit /b 1
