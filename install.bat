@echo off
REM Chorais Installation Script for Windows
REM Installs Chorais CLI tools with automatic Python venv setup
REM Usage: install.bat [--python-version 3.12] [--no-uv]

setlocal enabledelayedexpansion

REM Configuration
set "PYTHON_VERSION=3.12"
set "VENV_DIR=.venv"
set "USE_UV=true"

REM Parse arguments
:parse_args
if "%~1"=="" goto check_args
if "%~1"=="--python-version" (
    set "PYTHON_VERSION=%~2"
    shift
    shift
    goto parse_args
)
if "%~1"=="--no-uv" (
    set "USE_UV=false"
    shift
    goto parse_args
)
shift
goto parse_args

:check_args
REM Get script directory
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

REM Print header
echo.
echo ===============================================
echo  Chorais Installation Script
echo  Governance-first Execution Engine
echo ===============================================
echo.

REM Check Python
call :check_python
if errorlevel 1 exit /b 1

REM Install uv if requested
if "%USE_UV%"=="true" (
    call :install_uv
)

REM Create venv
call :create_venv
if errorlevel 1 exit /b 1

REM Install packages
call :activate_and_install
if errorlevel 1 exit /b 1

REM Verify installation
call :verify_installation

REM Show next steps
call :print_next_steps

goto :eof

REM ===== FUNCTIONS =====

:check_python
echo [*] Checking Python installation...
for %%I in (python.exe) do set "PYTHON_CMD=%%~$PATH:I"

if not defined PYTHON_CMD (
    echo [X] Python not found in PATH
    echo.
    echo Installation instructions:
    echo   1. Download Python 3.12+ from https://www.python.org/downloads/
    echo   2. During installation, check "Add Python to PATH"
    echo   3. Run this script again
    exit /b 1
)

for /f "tokens=2" %%I in ('%PYTHON_CMD% --version 2^>^&1') do set "PYTHON_VER=%%I"
echo [+] Found %PYTHON_CMD% (version %PYTHON_VER%)
exit /b 0

:install_uv
echo [*] Installing uv (fast Python package manager)...
where uv >nul 2>nul
if %errorlevel% equ 0 (
    echo [+] uv is already installed
    exit /b 0
)

echo [*] Downloading and installing uv...
python -m pip install uv
if errorlevel 1 (
    echo [!] Failed to install uv, continuing without it
    set "USE_UV=false"
)
exit /b 0

:create_venv
echo [*] Creating Python virtual environment...
if exist "%VENV_DIR%" (
    echo [!] Virtual environment already exists at %VENV_DIR%
    set /p recreate="Recreate? (y/n): "
    if /i not "!recreate!"=="y" exit /b 0
    rmdir /s /q "%VENV_DIR%"
)

%PYTHON_CMD% -m venv "%VENV_DIR%"
if errorlevel 1 (
    echo [X] Failed to create virtual environment
    exit /b 1
)
echo [+] Virtual environment created at %VENV_DIR%
exit /b 0

:activate_and_install
echo [*] Activating virtual environment...
call "%VENV_DIR%\Scripts\activate.bat"
if errorlevel 1 (
    echo [X] Failed to activate virtual environment
    exit /b 1
)

echo [*] Installing Chorais and CLI tools...
python -m pip install --upgrade pip setuptools wheel
if errorlevel 1 (
    echo [X] Failed to upgrade pip
    exit /b 1
)

if "%USE_UV%"=="true" (
    echo [*] Using uv for fast dependency installation...
    uv sync --frozen
    uv pip install -e .
) else (
    echo [*] Installing dependencies with pip...
    if exist "requirements.txt" (
        pip install -r requirements.txt
    )
    pip install -e .
)

if errorlevel 1 (
    echo [X] Failed to install dependencies
    exit /b 1
)
echo [+] Chorais and CLI tools installed
exit /b 0

:verify_installation
echo.
echo [*] Verifying CLI commands...
call "%VENV_DIR%\Scripts\activate.bat"

setlocal enabledelayedexpansion
set "commands=chord chorais sutarti cognition chord-sanity chord-test-all chorais-web cognition-ui"
set "all_found=true"

for %%C in (%commands%) do (
    where %%C >nul 2>nul
    if !errorlevel! equ 0 (
        echo [+] %%C available
    ) else (
        echo [!] %%C not found (may be optional^)
        set "all_found=false"
    )
)

if "%all_found%"=="true" (
    echo.
    echo [+] All CLI commands available!
)
endlocal
exit /b 0

:print_next_steps
echo.
echo ===============================================
echo  Installation Complete!
echo ===============================================
echo.
echo Next steps:
echo.
echo 1. Activate the environment (in this cmd.exe window):
echo    %VENV_DIR%\Scripts\activate.bat
echo.
echo 2. Verify installation:
echo    chord --help
echo    chorais --help
echo    sutarti --help
echo.
echo 3. Start the web dashboard:
echo    chorais-web
echo.
echo 4. Run a Chord program:
echo    chord run examples/chord/basic.chord
echo.
echo For future sessions, run: %VENV_DIR%\Scripts\activate.bat
echo.
exit /b 0
