# Docker Build Configuration

Complete containerized deployment setup for Chorais with all services.

## Directory Structure

```
docker/
├── base/             Python runtime (CLI tools, core services)
├── presence/         SvelteKit web dashboard frontend
├── web/              FastAPI web backend (Presence + API)
├── ingress/          Reverse proxy layer (Nginx + Caddy)
├── docker-compose.yml    Complete service orchestration
└── README.md         This file
```

## Overview

| Directory | Purpose | Images |
|-----------|---------|--------|
| `base/` | Python 3.12 runtime for CLI and core services | chorais:latest |
| `presence/` | SvelteKit frontend for web dashboard | chorais-presence:latest |
| `web/` | FastAPI backend (Presence + plugins) | chorais-web:latest |
| `ingress/` | TLS termination, load balancing, rate limiting | chorais-ingress:latest |

## Building Images

### Build All Images

```bash
make docker-build
```

Builds all four images:
- `docker-build-base` → Python runtime
- `docker-build-presence` → SvelteKit frontend
- `docker-build-web` → FastAPI backend
- `docker-build-ingress` → Reverse proxy

### Build Individual Images

```bash
make docker-build-base
make docker-build-presence
make docker-build-web
make docker-build-ingress
```

### Manual Docker Build

```bash
# Python runtime
docker build -f docker/base/Dockerfile -t chorais:latest .

# SvelteKit frontend
docker build -f docker/presence/Dockerfile -t chorais-presence:latest .

# FastAPI backend
docker build -f docker/web/Dockerfile -t chorais-web:latest .

# Reverse proxy
docker build -f docker/ingress/Dockerfile -t chorais-ingress:latest .
```

## Running Containers

### Complete Stack (All Services)

```bash
# Start all services
make docker-up

# View logs
make docker-logs

# Stop all services
make docker-down
```

### Available Services

| Service | Ports | Purpose |
|---------|-------|---------|
| `presence` | 3000 | SvelteKit frontend (production) |
| `presence-dev` | 5173 | SvelteKit frontend (dev with hot reload) |
| `chorais` | - | Chorais CLI runtime |
| `chord` | - | Chord compiler/runtime |
| `sutarti` | - | Distributed runtime |
| `chorais-web` | 8000, 8443 | FastAPI backend + Presence |
| `reverse-proxy-nginx` | 80, 443 | Nginx reverse proxy |
| `reverse-proxy-caddy` | 8080, 8443 | Caddy reverse proxy |

### Access Points

- **SvelteKit Frontend:** http://localhost:3000
- **SvelteKit Dev:** http://localhost:5173 (with hot reload)
- **Web Backend API:** http://localhost:8000
- **Nginx Reverse Proxy:** http://localhost:80, https://localhost:443
- **Caddy Reverse Proxy:** http://localhost:8080, https://localhost:8443

### Individual Service Examples

**Run Python CLI container:**
```bash
docker run chorais:latest chord --help
```

**Run web backend only:**
```bash
docker run -p 8000:8000 chorais-web:latest
```

**Run reverse proxy:**
```bash
docker run -p 80:80 -p 443:443 \
  -v $(pwd)/docker/ingress/nginx.conf:/etc/nginx/nginx.conf:ro \
  chorais-ingress:latest
```

## Detailed Guides

See individual component documentation:

- **[ingress/README.md](ingress/README.md)** — Nginx & Caddy reverse proxies
- **[web/README.md](web/README.md)** — FastAPI backend with Presence

## Image Specifications

### Base Image (Python)

**Base:** `python:3.12-slim`

**Includes:**
- Python 3.12 runtime
- uv package manager (fast dependency installation)
- Build essentials for compilation
- All Chorais CLI tools (chord, chorais, sutarti, cognition, etc.)

**Ports:** None (CLI/runtime container)

**Environment:**
- `PYTHONUNBUFFERED=1` - Unbuffered output
- `PYTHONDONTWRITEBYTECODE=1` - No .pyc files

### Presence Image (SvelteKit)

**Base:** `node:20-alpine`

**Stages:**
- `builder` - Builds the SvelteKit app
- `production` - Minimal production image
- `development` - Full dev environment with hot reload
- `artifacts` - Extracts build output

**Ports:** 3000 (production), 5173 (development)

**Environment:**
- `NODE_ENV` - production or development
- `BODY_SIZE_LIMIT` - Request body size limit

### Web Image (FastAPI)

**Base:** `python:3.11-slim`

**Stages:**
- `base` - Python dependencies
- `production` - Production backend
- `development` - Development with test tools

**Ports:** 8000 (default)

**Environment:**
- `WEB_PORT` - Server port
- `WEB_MODE` - production or development
- `WEB_TLS_ENABLED` - TLS support
- `CHORAIS_CONFIG` - Config file path

### Ingress Image (Reverse Proxy)

**Base:** `nginx:1.25-alpine`

**Features:**
- TLS termination
- Rate limiting
- Security headers
- WebSocket support
- HTTP/2 support

**Ports:** 80 (HTTP), 443 (HTTPS)

## Configuration

### Environment Variables

Create `.env` file in project root:

```env
# Web backend
WEB_PORT=8000
WEB_MODE=production
WEB_TLS_ENABLED=false

# Nginx
WEB_PORT=8000

# Python
PYTHONUNBUFFERED=1
PYTHONDONTWRITEBYTECODE=1
```

## Networking

Services communicate over internal `chorais` Docker network:

```bash
# In docker-compose.yml
curl http://chorais-web:8000/api/endpoint
curl http://presence:3000/
```
```

### Expose to Host

Edit `docker/docker-compose.yml`:

```yaml
services:
  chorais:
    ports:
      - "5000:8000"  # Expose port 5000 on host, 8000 in container
```

## Persistent Storage

### Volume Mounts

For development with live code updates:

```bash
docker run -v $(pwd)/chorais:/app/chorais chorais:latest
```

In `docker-compose.yml`:

```yaml
services:
  chorais-dev:
    volumes:
      - ./chorais:/app/chorais
      - ./chord:/app/chord
```

## Troubleshooting

### Image Build Fails

```bash
# Check Docker daemon
docker ps

# View build output
docker build -f docker/base/Dockerfile --progress=plain .

# Clean and rebuild
docker system prune
make docker-build
```

### Container Won't Start

```bash
# Check logs
docker logs <container_id>

# Run with debug shell
docker run -it chorais:latest /bin/bash

# Check exposed ports
docker port <container_id>
```

### Network Issues

```bash
# List networks
docker network ls

# Inspect network
docker network inspect docker_default

# Check container network
docker inspect <container_id> | grep -A 20 NetworkSettings
```

## Security Considerations

- ✅ Minimal base images (alpine, slim)
- ✅ No root user in production images
- ✅ Environment secrets in `.env` (not in Dockerfile)
- ⚠️ Review `Dockerfile` for security before production use

## Performance Optimization

- **Multi-stage builds** reduce final image size
- **Alpine base** keeps images small (<500 MB)
- **Layer caching** speeds up rebuild
- **uv package manager** accelerates Python dependency installation

## CI/CD Integration

```yaml
# Example GitHub Actions workflow
- name: Build Docker images
  run: make docker-build

- name: Push to registry
  run: |
    docker tag chorais:latest myregistry/chorais:latest
    docker push myregistry/chorais:latest
```

---

For more information, see:
- [README.md](../README.md) - Project overview
- [INSTALL.md](../INSTALL.md) - Installation guide
- [docker-compose.yml](./docker-compose.yml) - Service definitions
