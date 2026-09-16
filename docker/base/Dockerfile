# Base Python runtime for Chorais
# This image provides the core Python environment for running Chorais
# It includes:
# - Python 3.12 runtime
# - uv package manager (fast dependency installation)
# - All Chorais CLI tools (chord, chorais, sutarti, cognition, etc.)

FROM python:3.12-slim

LABEL maintainer="Chorais Team"
LABEL description="Chorais Base Runtime (Python)"

WORKDIR /app

# Install system dependencies for build
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv (fast Python package installer)
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:$PATH"

# Copy project files
COPY . /app

# Install Python dependencies with uv
RUN uv sync --frozen

# Create symlinks for CLI commands (if not already in PATH via pip)
RUN python -m pip install -e .

# Verify CLI commands are available
RUN chord --help && chorais --help && sutarti --help

# Default to Python shell - can override with command
CMD ["python"]
