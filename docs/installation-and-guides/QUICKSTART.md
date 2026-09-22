# Getting Started with Chorais

Welcome! Follow these steps to get Chorais running on your machine.

## ⚡ Quick Start (30 seconds)

### Linux / macOS

```bash
# Clone repository (if needed)
cd chorais

# Run installation
bash install.sh

# Activate environment
source .venv/bin/activate

# Verify
chord --help
```

### Windows (cmd.exe)

```batch
cd chorais
install.bat
.venv\Scripts\activate.bat
chord --help
```

### Windows (PowerShell)

```powershell
cd chorais
.\install.ps1
.\venv\Scripts\Activate.ps1
chord --help
```

### macOS with Make

```bash
cd chorais
make install
```

---

## 📋 What Installation Does

The install scripts automatically:

✅ Detect your operating system  
✅ Check Python 3.10+ is installed  
✅ Create a virtual environment  
✅ Install uv (fast package manager)  
✅ Install all Chorais dependencies  
✅ Wire up CLI commands (chord, chorais, sutarti, etc.)  
✅ Verify all commands are available  

---

## 🎯 Available Commands After Installation

| Command | Purpose |
|---------|---------|
| `chord` | Chord compiler and runtime |
| `chorais` | Main Chorais execution engine |
| `sutarti` | Distributed runtime coordination |
| `cognition` | Cognition engine for AI tasks |
| `cognition-ui` | Web UI for cognition engine |
| `chorais-web` | Web dashboard (Presence) |
| `chord-sanity` | Sanity checks for Chord programs |
| `chord-test-all` | Run comprehensive Chord tests |

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| **[INSTALL.md](INSTALL.md)** | Complete installation guide with troubleshooting |
| **[README.md](README.md)** | Project overview and features |
| **[Makefile](Makefile)** | Build automation commands |
| **[docker/README.md](docker/README.md)** | Docker deployment guide |
| **[DOCUMENTATION_GUIDE.md](DOCUMENTATION_GUIDE.md)** | How to navigate project docs |
| **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** | Complete directory structure |

---

## 🚀 Next Steps

### 1. Run Your First Chord Program

```bash
chord run examples/chord/basic.chord
```

### 2. Start the Web Dashboard

```bash
chorais-web
```

Then visit: `http://127.0.0.1:8080`

### 3. Try Cognition Engine

```bash
cognition --query "What is AI?" --provider local
```

### 4. Deploy with Docker

```bash
make docker-build
make docker-up
```

---

## ⚙️ Make Commands

```bash
# Installation
make install              # Install for current OS
make install-linux        # Linux-specific install
make install-macos        # macOS-specific install
make venv                  # Create virtual environment only

# Docker
make docker-build         # Build all Docker images
make docker-up            # Start Docker containers
make docker-down          # Stop Docker containers
make docker-logs          # View Docker logs

# Development
make test                  # Run test suite
make lint                  # Run code linters
make format               # Format code
make clean                # Clean build artifacts
make canon-status         # Check canonicalization status

# Help
make help                 # Show all available commands
```

---

## 🔧 Troubleshooting

### "Python not found"

→ Install Python 3.12+:
- **Linux:** `sudo apt-get install python3.12 python3.12-venv`
- **macOS:** `brew install python@3.12`
- **Windows:** https://www.python.org/downloads/

### "Virtual environment creation failed"

→ Install development headers:
- **Ubuntu:** `sudo apt-get install python3.12-dev`
- **Fedora:** `sudo dnf install python3.12-devel`

### "CLI commands not found"

→ Ensure virtual environment is activated:
- **Linux/macOS:** `source .venv/bin/activate`
- **Windows:** `.venv\Scripts\activate.bat` or `.\venv\Scripts\Activate.ps1`

### "Permission denied on install.sh"

→ Fix permissions:
```bash
chmod +x install.sh
bash install.sh
```

**For more help**, see [INSTALL.md](INSTALL.md) troubleshooting section.

---

## 📦 System Requirements

- **Python:** 3.10+ (3.12+ recommended)
- **OS:** Linux, macOS, Windows 10/11
- **Disk:** ~700 MB (venv + dependencies)
- **Internet:** Required for initial installation

---

## 🐳 Docker Alternative

If you prefer Docker:

```bash
# Build images
make docker-build

# Start services
make docker-up

# Services available:
#   - Presence frontend: http://localhost:3000
#   - Presence dev: http://localhost:5173
#   - Chorais runtime
#   - Chord compiler
#   - Sutarti distributed runtime

# Stop services
make docker-down
```

See [docker/README.md](docker/README.md) for details.

---

## 💡 Pro Tips

1. **Use shell alias for faster activation:**
   ```bash
   # After install, add to ~/.bashrc or ~/.zshrc
   alias chorais-env="source $(pwd)/.venv/bin/activate"
   
   # Then use: chorais-env
   ```

2. **Set Python version (if you have multiple):**
   ```bash
   bash install.sh --python-version 3.12
   ```

3. **Skip uv installation (use pip only):**
   ```bash
   bash install.sh --no-uv
   ```

4. **Update dependencies later:**
   ```bash
   source .venv/bin/activate
   uv sync --upgrade
   ```

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

---

## 📞 Getting Help

1. Check [INSTALL.md](INSTALL.md) troubleshooting section
2. Review [DOCUMENTATION_GUIDE.md](DOCUMENTATION_GUIDE.md)
3. Explore [docs/](docs/) for detailed documentation
4. Run `make help` for available commands

---

## 🎓 Learning Resources

After installation, explore:

- **[docs/chord/](docs/chord/)** — Chord language documentation
- **[docs/runtime/](docs/runtime/)** — Runtime concepts
- **[docs/design/](docs/design/)** — Architecture and design decisions
- **[examples/chord/](examples/chord/)** — Runnable examples
- **[conversation_history/](conversation_history/)** — Session logs and deep-dives

---

**Ready to go!** 🚀

If you run into any issues, check [INSTALL.md](INSTALL.md) or create an issue in the repository.

Happy coding with Chorais!
