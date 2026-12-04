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
