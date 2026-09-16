# Docker Ingress Layer (Reverse Proxies)

Contains reverse proxy configurations for TLS termination, WebSocket support, rate limiting, and security headers.

## Components

### Nginx

**File:** `Dockerfile`
**Config:** `nginx.conf`

Features:
- TLS termination
- HTTP/2 support
- Gzip compression
- Rate limiting (API: 30 req/s, WebSocket: 10 req/s)
- Security headers
- Static asset caching
- Upstream load balancing

Usage:
```bash
docker build -f docker/ingress/Dockerfile -t chorais-ingress:latest .
docker run -p 80:80 -p 443:443 \
  -v $(pwd)/docker/ingress/nginx.conf:/etc/nginx/nginx.conf:ro \
  -v $(pwd)/certs:/etc/nginx/certs:ro \
  chorais-ingress:latest
```

### Caddy

**File:** `Caddyfile`

Features:
- Automatic HTTPS (Let's Encrypt)
- WebSocket upgrade
- Rate limiting
- Security headers (automatic)
- Auto certificate renewal
- Admin API (disabled in production)

Usage:
```bash
docker run -p 80:80 -p 443:443 \
  -v $(pwd)/docker/ingress/Caddyfile:/etc/caddy/Caddyfile:ro \
  -v caddy-data:/data \
  -v caddy-config:/config \
  caddy:latest
```

## Configuration

### Environment Variables

**Nginx:**
```bash
WEB_PORT=8000           # Backend port
```

**Caddy:**
```bash
DOMAIN=chorais.local    # Domain name
```

### Certificates

For production use, provide TLS certificates:

```bash
mkdir -p certs
cp /path/to/cert.crt certs/
cp /path/to/key.key certs/
```

## Docker Compose

Both are configured in `docker/docker-compose.yml`:

```bash
make docker-up          # Start all services
make docker-down        # Stop all services
```

Services:
- `reverse-proxy-nginx` — Nginx on ports 80, 443
- `reverse-proxy-caddy` — Caddy on ports 8080, 8443
- `chorais-web` — Backend service

## Security Considerations

✅ Rate limiting enabled on all endpoints  
✅ Security headers applied  
✅ TLS enforcement recommended  
✅ Non-root user for Nginx  
✅ Read-only config mounts  

---

See [../README.md](../README.md) for Docker setup overview.
