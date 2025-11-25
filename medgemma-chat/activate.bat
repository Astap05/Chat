@echo off
REM Скрипт активации проекта Medgemma Chat (Batch версия)
REM Запускает PowerShell скрипт с правильными параметрами

setlocal

REM Проверка наличия PowerShell
where powershell >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ОШИБКА: PowerShell не найден!
    exit /b 1
)

REM Запуск PowerShell скрипта
powershell.exe -ExecutionPolicy Bypass -File "%~dp0activate.ps1" %*

endlocal

