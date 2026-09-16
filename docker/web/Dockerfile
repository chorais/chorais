# Multi-stage build for Chorais Web Interface backend
# Includes FastAPI, Presence static assets, and security hardening

FROM python:3.11-slim as base

LABEL maintainer="Chorais Team"
LABEL description="Chorais Web Interface Backend (FastAPI + Presence)"

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir uvicorn[standard] gunicorn

# Production stage
FROM base as production

# Copy application code
COPY chorais/ /app/chorais/
COPY presence/build/ /app/presence/build/

# Create non-root user for security
RUN useradd -m -u 1000 chorais && \
    chown -R chorais:chorais /app

USER chorais

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:${WEB_PORT:-8000}/health || exit 1

# Configuration
ENV CHORAIS_CONFIG=${CHORAIS_CONFIG:-/etc/chorais/config.yaml}
ENV WEB_PORT=${WEB_PORT:-8000}
ENV WEB_MODE=${WEB_MODE:-production}
ENV WEB_LOGO_PATH=${WEB_LOGO_PATH:-/app/presence/build/logo.png}
ENV WEB_PLUGIN_ROOT=${WEB_PLUGIN_ROOT:-/app/plugins}
ENV WEB_TLS_ENABLED=${WEB_TLS_ENABLED:-false}
ENV WEB_TLS_CERT_FILE=${WEB_TLS_CERT_FILE:-/etc/ssl/certs/chorais.crt}
ENV WEB_TLS_KEY_FILE=${WEB_TLS_KEY_FILE:-/etc/ssl/private/chorais.key}

# Expose ports
EXPOSE ${WEB_PORT:-8000}

# Run FastAPI via uvicorn
CMD ["python", "-m", "uvicorn", \
     "chorais.web.app:app", \
     "--host", "0.0.0.0", \
     "--port", "${WEB_PORT:-8000}", \
     "--workers", "4"]

# Development stage (includes test dependencies)
FROM base as development

RUN pip install --no-cache-dir pytest pytest-asyncio pytest-cov

COPY . /app/

RUN chown -R 1000:1000 /app

USER chorais

ENV WEB_MODE=development

CMD ["python", "-m", "uvicorn", \
     "chorais.web.app:app", \
     "--host", "0.0.0.0", \
     "--port", "${WEB_PORT:-8000}", \
     "--reload"]
