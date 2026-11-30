q		qw	q	q	qwwew	qqw	q		q		qw	qw	q		qqw	q		qwe	qwe.PHONY: help install install-linux install-macos install-windows docker-build docker-build-presence docker-build-base docker-up docker-down docker-logs clean test lint format venv canon-status canon-check

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[1;33m
NC := \033[0m # No Color

PYTHON_VERSION ?= 3.12
VENV_DIR ?= .venv
DOCKER_IMAGE_BASE ?= chorais:latest
DOCKER_IMAGE_PRESENCE ?= chorais-presence:latest

help:
	@echo "$(BLUE)╔════════════════════════════════════════════════╗$(NC)"
	@echo "$(BLUE)║         Chorais Project - Makefile             ║$(NC)"
	@echo "$(BLUE)║  Governance-first Execution Engine             ║$(NC)"
	@echo "$(BLUE)╚════════════════════════════════════════════════╝$(NC)"
	@echo ""
	@echo "$(YELLOW)Installation Targets:$(NC)"
	@echo "  $(GREEN)make install$(NC)              Install Chorais for current OS (Linux/macOS)"
	@echo "  $(GREEN)make install-linux$(NC)        Install Chorais on Linux"
	@echo "  $(GREEN)make install-macos$(NC)        Install Chorais on macOS"
	@echo "  $(GREEN)make install-windows$(NC)      Install Chorais on Windows (cmd.exe)"
	@echo "  $(GREEN)make install-windows-pwsh$(NC) Install Chorais on Windows (PowerShell)"
	@echo "  $(GREEN)make venv$(NC)                Create virtual environment only"
	@echo ""
	@echo "$(YELLOW)Docker Targets:$(NC)"
	@echo "  $(GREEN)make docker-build$(NC)         Build all Docker images (presence + base)"
	@echo "  $(GREEN)make docker-build-presence$(NC) Build Presence frontend Docker image"
	@echo "  $(GREEN)make docker-build-base$(NC)    Build Chorais base runtime Docker image"
	@echo "  $(GREEN)make docker-up$(NC)            Start Docker containers"
	@echo "  $(GREEN)make docker-down$(NC)          Stop Docker containers"
	@echo "  $(GREEN)make docker-logs$(NC)          View Docker container logs"
	@echo ""
	@echo "$(YELLOW)Development Targets:$(NC)"
	@echo "  $(GREEN)make test$(NC)                 Run test suite"
	@echo "  $(GREEN)make lint$(NC)                 Run code linters"
	@echo "  $(GREEN)make format$(NC)               Format code"
	@echo "  $(GREEN)make clean$(NC)                Remove build artifacts and cache"
	@echo ""
	@echo "$(YELLOW)Canonicalization Targets:$(NC)"
	@echo "  $(GREEN)make canon-status$(NC)         Check canonicalization status"
	@echo "  $(GREEN)make canon-check$(NC)          Verify canonicalization compliance"
	@echo ""

# ============================================================================
# INSTALLATION TARGETS
# ============================================================================

install: help
	@echo "$(BLUE)Running installation for current OS...$(NC)"
	@if [ "$$(uname -s)" = "Linux" ]; then \
		$(MAKE) install-linux; \
	elif [ "$$(uname -s)" = "Darwin" ]; then \
		$(MAKE) install-macos; \
	else \
		echo "$(YELLOW)Unsupported OS. Please run install.bat (Windows) or install.ps1 (PowerShell)$(NC)"; \
		exit 1; \
	fi

install-linux: venv
	@echo "$(BLUE)Installing Chorais on Linux...$(NC)"
	@bash install.sh --python-version $(PYTHON_VERSION)

install-macos: venv
	@echo "$(BLUE)Installing Chorais on macOS...$(NC)"
	@bash install.sh --python-version $(PYTHON_VERSION)

install-windows:
	@echo "$(BLUE)Installing Chorais on Windows (cmd.exe)...$(NC)"
	@echo "$(YELLOW)Running: install.bat$(NC)"
	@install.bat

install-windows-pwsh:
	@echo "$(BLUE)Installing Chorais on Windows (PowerShell)...$(NC)"
	@echo "$(YELLOW)Running: install.ps1$(NC)"
	@powershell -ExecutionPolicy RemoteSigned -File install.ps1 -PythonVersion $(PYTHON_VERSION)

venv:
	@echo "$(BLUE)Creating Python virtual environment (v$(PYTHON_VERSION))...$(NC)"
	@if [ ! -d "$(VENV_DIR)" ]; then \
		python$(PYTHON_VERSION) -m venv $(VENV_DIR) || python3 -m venv $(VENV_DIR); \
		echo "$(GREEN)✓ Virtual environment created at $(VENV_DIR)$(NC)"; \
		echo "$(YELLOW)Activate with: source $(VENV_DIR)/bin/activate$(NC)"; \
	else \
		echo "$(YELLOW)⚠ Virtual environment already exists at $(VENV_DIR)$(NC)"; \
	fi

# ============================================================================
# DOCKER TARGETS
# ============================================================================

docker-build: docker-build-presence docker-build-base docker-build-web docker-build-ingress
	@echo "$(GREEN)✓ All Docker images built successfully$(NC)"

docker-build-presence:
	@echo "$(BLUE)Building Presence frontend Docker image...$(NC)"
	@docker build \
		-f docker/presence/Dockerfile \
		-t $(DOCKER_IMAGE_PRESENCE) \
		.
	@echo "$(GREEN)✓ Built: $(DOCKER_IMAGE_PRESENCE)$(NC)"

docker-build-base:
	@echo "$(BLUE)Building Chorais base runtime Docker image...$(NC)"
	@docker build \
		-f docker/base/Dockerfile \
		-t $(DOCKER_IMAGE_BASE) \
		.
	@echo "$(GREEN)✓ Built: $(DOCKER_IMAGE_BASE)$(NC)"

docker-build-web:
	@echo "$(BLUE)Building Chorais web backend Docker image...$(NC)"
	@docker build \
		-f docker/web/Dockerfile \
		-t chorais-web:latest \
		.
	@echo "$(GREEN)✓ Built: chorais-web:latest$(NC)"

docker-build-ingress:
	@echo "$(BLUE)Building Reverse proxy Docker images (Nginx + Caddy)...$(NC)"
	@docker build \
		-f docker/ingress/Dockerfile \
		-t chorais-ingress:latest \
		.
	@echo "$(GREEN)✓ Built: chorais-ingress:latest$(NC)"

docker-up:
	@echo "$(BLUE)Starting Docker containers...$(NC)"
	@docker-compose -f docker/docker-compose.yml up -d
	@echo "$(GREEN)✓ Docker containers started$(NC)"
	@docker-compose -f docker/docker-compose.yml ps

docker-down:
	@echo "$(BLUE)Stopping Docker containers...$(NC)"
	@docker-compose -f docker/docker-compose.yml down
	@echo "$(GREEN)✓ Docker containers stopped$(NC)"

docker-logs:
	@docker-compose -f docker/docker-compose.yml logs -f

# ============================================================================
# DEVELOPMENT TARGETS
# ============================================================================

test:
	@echo "$(BLUE)Running test suite...$(NC)"
	@. $(VENV_DIR)/bin/activate; pytest tests/ -v

test-fast:
	@echo "$(BLUE)Running fast tests (excluding slow)...$(NC)"
	@. $(VENV_DIR)/bin/activate; pytest tests/ -v -m "not slow"

test-coverage:
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	@. $(VENV_DIR)/bin/activate; pytest tests/ --cov=chorais --cov=chord --cov=sutarti --cov-report=html

lint:
	@echo "$(BLUE)Running linters...$(NC)"
	@. $(VENV_DIR)/bin/activate; ruff check .

format:
	@echo "$(BLUE)Formatting code...$(NC)"
	@. $(VENV_DIR)/bin/activate; ruff format .

format-check:
	@echo "$(BLUE)Checking code format...$(NC)"
	@. $(VENV_DIR)/bin/activate; ruff format . --check

# ============================================================================
# CANONICALIZATION TARGETS
# ============================================================================

canon-status:
	@. $(VENV_DIR)/bin/activate; python scripts/generate_canon_status.py --update-log --json

canon-check:
	@. $(VENV_DIR)/bin/activate; python scripts/generate_canon_status.py --verify-log --json

# ============================================================================
# CLEANUP TARGETS
# ============================================================================

clean:
	@echo "$(BLUE)Cleaning up build artifacts...$(NC)"
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@rm -rf build/ dist/ htmlcov/ .coverage
	@echo "$(GREEN)✓ Cleanup complete$(NC)"

clean-all: clean
	@echo "$(YELLOW)Removing virtual environment...$(NC)"
	@rm -rf $(VENV_DIR)
	@echo "$(GREEN)✓ Full cleanup complete$(NC)"

clean-docker:
	@echo "$(BLUE)Cleaning up Docker images...$(NC)"
	@docker rmi $(DOCKER_IMAGE_PRESENCE) $(DOCKER_IMAGE_BASE) 2>/dev/null || true
	@echo "$(GREEN)✓ Docker cleanup complete$(NC)"

# ============================================================================
# UTILITY TARGETS
# ============================================================================

.DEFAULT_GOAL := help

.PHONY: help
