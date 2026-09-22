# Chorais Installation Guide

Complete guide for installing Chorais on Linux, macOS, and Windows.

## Quick Start

### Linux / macOS

```bash
# Clone or download the repository
cd chorais

# Run the install script
bash install.sh

# Activate the environment
source .venv/bin/activate

# Verify installation
chord --help
chorais --help
```

### Windows (cmd.exe)

```batch
# Navigate to chorais directory
cd chorais

# Run the installer
install.bat

# Activate the environment
.venv\Scripts\activate.bat

# Verify installation
chord --help
```

### Windows (PowerShell)

```powershell
# Navigate to chorais directory
cd chorais

# Allow script execution (first time only)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Run the installer
.\install.ps1

# Activate the environment
.\venv\Scripts\Activate.ps1

# Verify installation
chord --help
```

---

## Installation Methods

Choose the method that works best for your setup:

### Method 1: Automatic Installation (Recommended)

The installation scripts handle everything automatically:
- Detect Python version
- Create virtual environment
- Install uv (fast package manager)
- Install all dependencies
- Wire up CLI commands

#### Linux / macOS
```bash
bash install.sh
```

Options:
```bash
# Specify Python version (default: 3.12)
bash install.sh --python-version 3.11

# Skip uv installation (use pip only)
bash install.sh --no-uv
```

#### Windows (cmd.exe)
```batch
install.bat
```

Options:
```batch
# Specify Python version (default: 3.12)
install.bat --python-version 3.11

# Skip uv installation (use pip only)
install.bat --no-uv
```

#### Windows (PowerShell)
```powershell
.\install.ps1
```

Options:
```powershell
# Specify Python version (default: 3.12)
.\install.ps1 -PythonVersion 3.11

# Skip uv installation (use pip only)
.\install.ps1 -NoUv
```

### Method 2: Makefile (Linux / macOS)

```bash
make install
```

This automatically detects your OS and runs the appropriate installation.

Individual commands:
```bash
make install-linux
make install-macos
make venv           # Create venv only
```

### Method 3: Manual Installation

#### Step 1: Create virtual environment

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (cmd.exe):**
```batch
python -m venv .venv
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\venv\Scripts\Activate.ps1
```

#### Step 2: Upgrade pip

**Linux / macOS / Windows (cmd.exe):**
```bash
python -m pip install --upgrade pip setuptools wheel
```

**Windows (PowerShell):**
```powershell
python -m pip install --upgrade pip setuptools wheel
```

#### Step 3: Install dependencies

**Option A: Using uv (faster)**

```bash
# Install uv
python -m pip install uv

# Sync dependencies
uv sync --frozen

# Install editable version
uv pip install -e .
```

**Option B: Using pip**

```bash
pip install -r requirements.txt
pip install -e .
```

#### Step 4: Verify

```bash
chord --help
chorais --help
sutarti --help
```

---

## System Requirements

### Python Version
- **Minimum:** Python 3.10
- **Recommended:** Python 3.12+

### Operating Systems
- ✅ Linux (Ubuntu, Debian, Fedora, etc.)
- ✅ macOS (Intel & Apple Silicon)
- ✅ Windows 10/11 (cmd.exe or PowerShell)

### Disk Space
- Installation: ~500 MB
- Virtual environment: ~200 MB
- Total: ~700 MB

### Network
- Internet connection required for initial installation
- No internet required for running Chorais

---

## Troubleshooting

### Python Not Found

**Error:** `Python not found in PATH`

**Solution:**
1. Install Python 3.12+:
   - **Linux:** `sudo apt-get install python3.12 python3.12-venv`
   - **macOS:** `brew install python@3.12`
   - **Windows:** Download from [python.org](https://www.python.org/downloads/)

2. Verify installation:
   ```bash
   python3 --version  # or python --version on Windows
   ```

### Virtual Environment Creation Failed

**Error:** `Failed to create virtual environment`

**Solution:**
1. Ensure Python development headers are installed:
   - **Ubuntu:** `sudo apt-get install python3.12-dev python3.12-venv`
   - **Fedora:** `sudo dnf install python3.12-devel`

2. Try manual creation:
   ```bash
   python3 -m venv .venv
   ```

### uv Installation Failed

**Error:** `Failed to install uv`

**Solution:**
The installation script will automatically fall back to pip. uv is optional and improves performance but isn't required.

To install uv manually:
```bash
python -m pip install uv
```

### CLI Commands Not Found

**Error:** `Command not found: chord`

**Solution:**
1. Ensure virtual environment is activated:
   ```bash
   source .venv/bin/activate  # Linux/macOS
   .venv\Scripts\activate.bat  # Windows cmd
   .\venv\Scripts\Activate.ps1 # Windows PowerShell
   ```

2. Verify installation:
   ```bash
   pip list | grep chorus
   which chord  # Linux/macOS
   where chord  # Windows
   ```

3. Reinstall if needed:
   ```bash
   pip install -e .
   ```

### Permission Denied (Linux/macOS)

**Error:** `Permission denied: ./install.sh`

**Solution:**
```bash
chmod +x install.sh
bash install.sh
```

### PowerShell Execution Policy (Windows)

**Error:** `cannot be loaded because running scripts is disabled`

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## Post-Installation Setup

### 1. Create Shell Alias (Optional)

The install script automatically adds a `chorais-env` alias. To use it:

```bash
source ~/.bashrc  # or ~/.zshrc
chorais-env       # Activates the environment
```

### 2. Configure IDE

#### VS Code

Create `.vscode/settings.json`:
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": false
}
```

#### PyCharm

1. Go to: Preferences → Project → Python Interpreter
2. Click ⚙️ → Add
3. Select: Existing Environment
4. Browse to: `.venv/bin/python` (Linux/macOS) or `.venv\Scripts\python.exe` (Windows)

### 3. Environment Variables

Create `.env` for local overrides:

```bash
# Example: .env
PYTHON_VERSION=3.12
CHORAIS_ENV=development
CHORAIS_LOG_LEVEL=debug
```

**Note:** Never commit `.env` to version control!

---

## Docker Installation

### Build Docker Images

```bash
make docker-build
```

Or individually:
```bash
make docker-build-presence  # SvelteKit frontend
make docker-build-base      # Python runtime
```

### Run with Docker Compose

```bash
# Start all services
make docker-up

# View logs
make docker-logs

# Stop services
make docker-down
```

Services available:
- **presence:** Web UI (port 3000)
- **presence-dev:** Development UI with hot reload (port 5173)
- **chorais:** Chorais runtime
- **chord:** Chord compiler/runtime
- **sutarti:** Distributed runtime

---

## Updating Chorais

### Update Dependencies

```bash
source .venv/bin/activate
uv sync --upgrade  # or pip install -U -r requirements.txt
```

### Update Chorais Package

```bash
source .venv/bin/activate
pip install --upgrade -e .
```

### Clean and Reinstall

```bash
make clean-all
make install
```

---

## Uninstalling Chorais

### Remove Virtual Environment

**Linux / macOS:**
```bash
rm -rf .venv
```

**Windows:**
```batch
rmdir /s .venv
```

### Remove Global Install (if installed globally)

```bash
pip uninstall chorais
```

---

## Getting Help

### Check Installation

```bash
# Verify all CLI commands
chord --help
chorais --help
sutarti --help
cognition --help
chord-sanity --help
chord-test-all --help
chorais-web --help
cognition-ui --help
```

### View Makefile Targets

```bash
make help
```

### Check Project Status

```bash
# Canonicalization status
make canon-status

# Canonicalization verification
make canon-check
```

---

## Next Steps

1. **Run examples:**
   ```bash
   chord run examples/chord/basic.chord
   ```

2. **Start the web dashboard:**
   ```bash
   chorais-web
   ```

3. **Read documentation:**
   - [README.md](README.md) - Project overview
   - [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - Directory guide
   - [DOCUMENTATION_GUIDE.md](DOCUMENTATION_GUIDE.md) - How to find things
   - [docs/](docs/) - Complete documentation

4. **Join the community:**
   - See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines

---

## Support

For issues or questions:
1. Check this guide's troubleshooting section
2. Review the [DOCUMENTATION_GUIDE.md](DOCUMENTATION_GUIDE.md)
3. Check existing issues in the repository
4. Create a new issue with detailed information

---

**Happy coding with Chorais!** 🚀
