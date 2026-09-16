# Docker Web Backend

Python FastAPI backend for Chorais web interface.

## Components

**Dockerfile** — Multi-stage build for Chorais web backend

Stages:
- `base` — Python 3.11 slim with dependencies
- `production` — Production image with security hardening
- `development` — Development image with test dependencies

## Features

- FastAPI web framework
- Presence static assets (SvelteKit build)
- TLS/HTTPS support
- Plugin system support
- Non-root user execution (UID 1000)
- Health check endpoint
- Configurable port (default: 8000)

## Building

```bash
# Production build
docker build -f docker/web/Dockerfile -t chorais-web:latest --target production .

# Development build
docker build -f docker/web/Dockerfile -t chorais-web:dev --target development .
```

## Running

```bash
# Production
docker run -p 8000:8000 \
  -e WEB_PORT=8000 \
  -e WEB_MODE=production \
  -v ./config:/etc/chorais:ro \
  -v ./plugins:/app/plugins:ro \
  chorais-web:latest

# Development (with reload)
docker run -p 8000:8000 \
  -e WEB_MODE=development \
  -v ./chorais:/app/chorais \
  chorais-web:dev
```

## Environment Variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `WEB_PORT` | 8000 | Server port |
| `WEB_MODE` | production | production or development |
| `WEB_TLS_ENABLED` | false | Enable TLS |
| `WEB_TLS_CERT_FILE` | /etc/ssl/certs/chorais.crt | TLS certificate path |
| `WEB_TLS_KEY_FILE` | /etc/ssl/private/chorais.key | TLS key path |
| `WEB_PLUGIN_ROOT` | /app/plugins | Plugin directory |
| `CHORAIS_CONFIG` | /etc/chorais/config.yaml | Config file path |

## Volumes

| Path | Purpose |
|------|---------|
| `/app/presence/build` | SvelteKit build artifacts |
| `/etc/chorais` | Configuration files (read-only) |
| `/app/plugins` | Plugin directory |
| `/etc/ssl/certs` | TLS certificates (read-only) |
| `/etc/ssl/private` | TLS private keys (read-only) |

## Docker Compose

```yaml
chorais-web:
  build:
    context: .
    dockerfile: docker/web/Dockerfile
    target: production
  ports:
    - "8000:8000"
  environment:
    WEB_MODE: production
  depends_on:
    - presence-build
```

## Health Check

```bash
curl http://localhost:8000/health
```

## Security

✅ Non-root user (UID 1000)  
✅ TLS/HTTPS support  
✅ Security headers  
✅ Plugin sandboxing  
✅ Configuration separation  

---

See [../README.md](../README.md) for Docker setup overview.
