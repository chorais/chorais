#!/bin/bash
# Chorais Installation Script
# Installs Chorais CLI tools with automatic Python venv setup
# Supports: Linux, macOS
# Usage: ./install.sh [--python-version 3.12] [--no-uv]

set -e

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
PYTHON_VERSION="${1:---python-version}"
PYTHON_VERSION="${PYTHON_VERSION#*=}"
PYTHON_VERSION="${PYTHON_VERSION:-3.12}"
VENV_DIR="${VENV_DIR:-.venv}"
USE_UV="${USE_UV:-true}"
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Functions
print_header() {
    echo -e "${BLUE}▶ $1${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "linux"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        echo "macos"
    else
        echo "unknown"
    fi
}

check_python() {
    local os=$1
    
    print_header "Checking Python installation..."
    
    # Try to find Python 3.12+ specifically
    local python_cmd=""
    for cmd in python${PYTHON_VERSION} python3.${PYTHON_VERSION##*.} python3 python; do
        if command -v "$cmd" &> /dev/null; then
            local version=$("$cmd" --version 2>&1 | awk '{print $2}')
            print_success "Found $cmd (version $version)"
            python_cmd="$cmd"
            break
        fi
    done
    
    if [ -z "$python_cmd" ]; then
        print_error "Python ${PYTHON_VERSION} or later not found"
        echo
        echo "Installation instructions:"
        case $os in
            linux)
                echo "  Ubuntu/Debian: sudo apt-get install python${PYTHON_VERSION} python${PYTHON_VERSION}-venv"
                echo "  Fedora/RHEL: sudo dnf install python${PYTHON_VERSION} python${PYTHON_VERSION}-venv"
                ;;
            macos)
                echo "  Using Homebrew: brew install python@${PYTHON_VERSION}"
                echo "  Or download from: https://www.python.org/downloads/"
                ;;
        esac
        exit 1
    fi
    
    echo "$python_cmd"
}

install_uv() {
    print_header "Installing uv (fast Python package manager)..."
    
    if command -v uv &> /dev/null; then
        print_success "uv is already installed"
        return 0
    fi
    
    if command -v curl &> /dev/null; then
        curl -LsSf https://astral.sh/uv/install.sh | sh
        print_success "uv installed successfully"
    else
        print_warning "curl not found, skipping uv installation"
        print_warning "uv can speed up installation significantly"
        USE_UV=false
    fi
}

create_venv() {
    local python_cmd=$1
    
    print_header "Creating Python virtual environment..."
    
    if [ -d "$VENV_DIR" ]; then
        print_warning "Virtual environment already exists at $VENV_DIR"
        read -p "Recreate? (y/n) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            rm -rf "$VENV_DIR"
        else
            return 0
        fi
    fi
    
    "$python_cmd" -m venv "$VENV_DIR"
    print_success "Virtual environment created at $VENV_DIR"
}

activate_and_install() {
    print_header "Installing Chorais and CLI tools..."
    
    # Source the activation script
    source "$VENV_DIR/bin/activate"
    
    # Upgrade pip
    python -m pip install --upgrade pip setuptools wheel
    
    if [ "$USE_UV" = true ] && command -v uv &> /dev/null; then
        print_header "Using uv for fast dependency installation..."
        uv sync --frozen
        uv pip install -e .
    else
        print_header "Installing dependencies with pip..."
        if [ -f requirements.txt ]; then
            pip install -r requirements.txt
        fi
        pip install -e .
    fi
    
    print_success "Chorais and CLI tools installed"
}

create_shell_aliases() {
    local shell_rc=""
    local os=$1
    
    print_header "Setting up shell aliases..."
    
    case "$os" in
        linux|macos)
            # Detect shell
            if [ -n "$ZSH_VERSION" ]; then
                shell_rc="$HOME/.zshrc"
            elif [ -n "$BASH_VERSION" ]; then
                shell_rc="$HOME/.bashrc"
            else
                shell_rc="$HOME/.bashrc"
            fi
            
            # Create activation helper script
            local activation_script="$SCRIPT_DIR/activate.sh"
            cat > "$activation_script" << 'EOF'
#!/bin/bash
# Chorais environment activation helper
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
VENV_DIR="${SCRIPT_DIR}/.venv"

if [ -d "$VENV_DIR" ]; then
    source "$VENV_DIR/bin/activate"
    echo "Chorais environment activated"
else
    echo "Error: Virtual environment not found at $VENV_DIR"
    echo "Run: ./install.sh"
    exit 1
fi
EOF
            chmod +x "$activation_script"
            
            # Check if alias already exists
            if ! grep -q "chorais-env" "$shell_rc"; then
                cat >> "$shell_rc" << EOF

# Chorais environment
alias chorais-env="source $activation_script"
EOF
                print_success "Added 'chorais-env' alias to $shell_rc"
                print_warning "Run: source $shell_rc"
            else
                print_success "Chorais alias already configured"
            fi
            ;;
    esac
}

verify_installation() {
    print_header "Verifying CLI commands..."
    
    source "$VENV_DIR/bin/activate"
    
    local commands=("chord" "chorais" "sutarti" "cognition" "chord-sanity" "chord-test-all" "chorais-web" "cognition-ui")
    local all_found=true
    
    for cmd in "${commands[@]}"; do
        if command -v "$cmd" &> /dev/null; then
            print_success "$cmd available"
        else
            print_warning "$cmd not found (may be optional)"
            all_found=false
        fi
    done
    
    if [ "$all_found" = true ]; then
        echo
        print_success "All CLI commands available!"
    fi
}

print_next_steps() {
    echo
    echo -e "${BLUE}════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}Installation Complete!${NC}"
    echo -e "${BLUE}════════════════════════════════════════════════${NC}"
    echo
    echo "Next steps:"
    echo
    echo "1. Activate the environment:"
    echo -e "   ${YELLOW}source .venv/bin/activate${NC}"
    echo
    echo "2. Or use the alias (if added to shell):"
    echo -e "   ${YELLOW}chorais-env${NC}"
    echo
    echo "3. Verify installation:"
    echo -e "   ${YELLOW}chord --help${NC}"
    echo -e "   ${YELLOW}chorais --help${NC}"
    echo -e "   ${YELLOW}sutarti --help${NC}"
    echo
    echo "4. Start the web dashboard:"
    echo -e "   ${YELLOW}chorais-web${NC}"
    echo
    echo "5. Run a Chord program:"
    echo -e "   ${YELLOW}chord run examples/chord/basic.chord${NC}"
    echo
}

main() {
    echo -e "${BLUE}"
    echo "╔═════════════════════════════════════════╗"
    echo "║    Chorais Installation Script          ║"
    echo "║    Governance-first Execution Engine    ║"
    echo "╚═════════════════════════════════════════╝"
    echo -e "${NC}"
    echo
    
    # Change to script directory
    cd "$SCRIPT_DIR"
    
    # Detect OS
    local os=$(detect_os)
    
    if [ "$os" = "unknown" ]; then
        print_error "Unsupported operating system"
        exit 1
    fi
    
    print_success "Detected OS: $os"
    
    # Check Python
    local python_cmd=$(check_python "$os")
    echo
    
    # Install uv if requested
    if [ "$USE_UV" = true ]; then
        install_uv
        echo
    fi
    
    # Create virtual environment
    create_venv "$python_cmd"
    echo
    
    # Install packages
    activate_and_install
    echo
    
    # Create shell aliases
    create_shell_aliases "$os"
    echo
    
    # Verify
    verify_installation
    echo
    
    # Show next steps
    print_next_steps
}

main "$@"
