# Chorais Installation Script for Windows (PowerShell)
# Installs Chorais CLI tools with automatic Python venv setup
# Usage: .\install.ps1 -PythonVersion 3.12 -NoUv
#
# Note: You may need to allow script execution first:
#   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

param(
    [string]$PythonVersion = "3.12",
    [switch]$NoUv = $false
)

# Configuration
$VenvDir = ".venv"
$UseUv = -not $NoUv
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Color functions
function Write-Header {
    param([string]$Message)
    Write-Host "▶ $Message" -ForegroundColor Cyan
}

function Write-Success {
    param([string]$Message)
    Write-Host "✓ $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "⚠ $Message" -ForegroundColor Yellow
}

function Write-Error-Custom {
    param([string]$Message)
    Write-Host "✗ $Message" -ForegroundColor Red
}

# Main installation functions
function Check-Python {
    Write-Header "Checking Python installation..."
    
    $pythonCmd = $null
    
    # Try to find Python
    $pythonExe = Get-Command python -ErrorAction SilentlyContinue
    if ($pythonExe) {
        $pythonCmd = $pythonExe.Source
    } else {
        $pythonExe = Get-Command python3 -ErrorAction SilentlyContinue
        if ($pythonExe) {
            $pythonCmd = $pythonExe.Source
        }
    }
    
    if (-not $pythonCmd) {
        Write-Error-Custom "Python not found in PATH"
        Write-Host ""
        Write-Host "Installation instructions:"
        Write-Host "  1. Download Python 3.12+ from https://www.python.org/downloads/"
        Write-Host "  2. During installation, check 'Add Python to PATH'"
        Write-Host "  3. Run this script again"
        exit 1
    }
    
    $version = & $pythonCmd --version 2>&1
    Write-Success "Found Python: $version"
    return $pythonCmd
}

function Install-Uv {
    Write-Header "Installing uv (fast Python package manager)..."
    
    $uv = Get-Command uv -ErrorAction SilentlyContinue
    if ($uv) {
        Write-Success "uv is already installed"
        return
    }
    
    Write-Host "Installing uv via pip..."
    & python -m pip install uv
    
    if ($LASTEXITCODE -eq 0) {
        Write-Success "uv installed successfully"
    } else {
        Write-Warning "Failed to install uv, continuing without it"
        $script:UseUv = $false
    }
}

function Create-Venv {
    Write-Header "Creating Python virtual environment..."
    
    if (Test-Path $VenvDir) {
        Write-Warning "Virtual environment already exists at $VenvDir"
        $response = Read-Host "Recreate? (y/n)"
        if ($response -ne "y" -and $response -ne "Y") {
            return
        }
        Remove-Item -Path $VenvDir -Recurse -Force
    }
    
    & python -m venv $VenvDir
    if ($LASTEXITCODE -ne 0) {
        Write-Error-Custom "Failed to create virtual environment"
        exit 1
    }
    
    Write-Success "Virtual environment created at $VenvDir"
}

function Activate-And-Install {
    Write-Header "Installing Chorais and CLI tools..."
    
    # Activate venv
    & ".\$VenvDir\Scripts\Activate.ps1"
    
    # Upgrade pip
    Write-Host "Upgrading pip, setuptools, and wheel..."
    python -m pip install --upgrade pip setuptools wheel
    if ($LASTEXITCODE -ne 0) {
        Write-Error-Custom "Failed to upgrade pip"
        exit 1
    }
    
    if ($UseUv -and (Get-Command uv -ErrorAction SilentlyContinue)) {
        Write-Header "Using uv for fast dependency installation..."
        uv sync --frozen
        uv pip install -e .
    } else {
        Write-Header "Installing dependencies with pip..."
        if (Test-Path "requirements.txt") {
            pip install -r requirements.txt
        }
        pip install -e .
    }
    
    if ($LASTEXITCODE -ne 0) {
        Write-Error-Custom "Failed to install dependencies"
        exit 1
    }
    
    Write-Success "Chorais and CLI tools installed"
}

function Verify-Installation {
    Write-Header "Verifying CLI commands..."
    
    # Activate venv
    & ".\$VenvDir\Scripts\Activate.ps1"
    
    $commands = @("chord", "chorais", "sutarti", "cognition", "chord-sanity", "chord-test-all", "chorais-web", "cognition-ui")
    $allFound = $true
    
    foreach ($cmd in $commands) {
        if (Get-Command $cmd -ErrorAction SilentlyContinue) {
            Write-Success "$cmd available"
        } else {
            Write-Warning "$cmd not found (may be optional)"
            $allFound = $false
        }
    }
    
    if ($allFound) {
        Write-Host ""
        Write-Success "All CLI commands available!"
    }
}

function Print-NextSteps {
    Write-Host ""
    Write-Host "════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "Installation Complete!" -ForegroundColor Green
    Write-Host "════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Next steps:"
    Write-Host ""
    Write-Host "1. Activate the environment:" -ForegroundColor White
    Write-Host "   .\$VenvDir\Scripts\Activate.ps1" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "2. Verify installation:" -ForegroundColor White
    Write-Host "   chord --help" -ForegroundColor Yellow
    Write-Host "   chorais --help" -ForegroundColor Yellow
    Write-Host "   sutarti --help" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "3. Start the web dashboard:" -ForegroundColor White
    Write-Host "   chorais-web" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "4. Run a Chord program:" -ForegroundColor White
    Write-Host "   chord run examples/chord/basic.chord" -ForegroundColor Yellow
    Write-Host ""
}

# Main
Write-Host ""
Write-Host "╔═════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║    Chorais Installation Script          ║" -ForegroundColor Cyan
Write-Host "║    Governance-first Execution Engine    ║" -ForegroundColor Cyan
Write-Host "╚═════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Change to script directory
Set-Location $ScriptDir

# Check Python
$pythonCmd = Check-Python
Write-Host ""

# Install uv if requested
if ($UseUv) {
    Install-Uv
    Write-Host ""
}

# Create venv
Create-Venv
Write-Host ""

# Install packages
Activate-And-Install
Write-Host ""

# Verify
Verify-Installation
Write-Host ""

# Show next steps
Print-NextSteps
