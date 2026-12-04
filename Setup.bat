@echo off
echo Installing Python...
winget install --id Python.Python.3.13 -e --accept-package-agreements --accept-source-agreements
if %errorlevel% neq 0 (
    echo Failed to install Python.
    pause
    exit /b 1
)

echo Refreshing environment variables...
set "PY_LAUNCHER=%LOCALAPPDATA%\Programs\Python\Launcher\py.exe"
if not exist "%PY_LAUNCHER%" set "PY_LAUNCHER=%SystemRoot%\py.exe"

"%PY_LAUNCHER%" -m pip install --upgrade pip
"%PY_LAUNCHER%" -m pip install pygame-ce questionary

if %errorlevel% neq 0 (
    echo Failed to install Python packages.
    pause
    exit /b 1
)

echo Success! Python, pygame-ce and questionary have been installed successfully.
pause