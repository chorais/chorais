"""Reverse Proxy WebSocket Testing Specification (CEIT-2.8.4.7)

Purpose: Verify Nginx/Caddy properly routes and secures WebSocket connections

## Reverse Proxy WebSocket Architecture

### Nginx Configuration
```nginx
upstream backend {
    server backend:8000;
    keepalive 32;
}

server {
    listen 443 ssl http2;
    
    location /api/runtime/live {
        proxy_pass http://backend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket-specific settings
        proxy_read_timeout 3600s;
        proxy_send_timeout 3600s;
        proxy_buffering off;
        
        # Rate limiting at proxy
        limit_req zone=ws_limit burst=10 nodelay;
    }
}
```

### Caddy Configuration
```caddy
example.com {
    route /api/runtime/live {
        websocket {
            backend:8000
        }
    }
}
```

## Test Scenarios

### 1. Upgrade Request Routing
- Client sends upgrade request to `/api/runtime/live`
- Proxy intercepts and validates headers
- Proxy forwards to backend with Upgrade headers
- Backend receives request and upgrades
- Connection established through proxy

### 2. Upgrade Header Preservation
- Client: `Upgrade: websocket`
- Proxy passes through unchanged
- Backend receives correct header
- Connection: `Upgrade` header preserved
- Proxy doesn't strip or modify

### 3. HTTP/2 Handling
- Client connects via HTTP/2
- Proxy downgrades to HTTP/1.1 for WebSocket
- Upgrade proceeds normally
- Connection established
- Connection stays HTTP/1.1 after upgrade

### 4. Header Propagation
- X-Real-IP: Shows original client IP
- X-Forwarded-For: Chain of IPs preserved
- X-Forwarded-Proto: https propagated
- Host header: Original host preserved
- Authorization: Passed through unmodified

### 5. Keep-Alive Through Proxy
- Client sends ping
- Proxy forwards to backend
- Backend sends pong
- Proxy forwards back to client
- Connection stays alive

### 6. Long-Running Connections
- Connection established successfully
- Idle for extended period (>60s)
- Proxy keeps connection open
- No timeout/disconnect
- Messages still received

### 7. Rate Limiting at Proxy
- Rapid connection attempts
- Proxy enforces limit_req
- Returns 429 Too Many Requests
- Retry-After header present
- Connection refused until limit resets

### 8. Connection Limits
- Multiple WebSocket connections
- Proxy tracks per-IP limit
- Enforces max connections per IP
- New connections rejected if exceeded
- Existing connections stay open

### 9. Buffering Disabled
- Large message sent from client
- Proxy doesn't buffer (proxy_buffering off)
- Message forwarded immediately
- Backend receives promptly
- Response sent back without buffering

### 10. Timeouts
- Read timeout: 3600s (1 hour)
- Send timeout: 3600s (1 hour)
- Connection stays open without data
- Timeout doesn't trigger on idle
- Only triggers on actual read/write

### 11. TLS/SSL Termination
- Client connects via HTTPS
- Proxy terminates TLS
- Converts to WebSocket upgrade
- Proxy connects to backend via HTTP
- X-Forwarded-Proto: https propagated

### 12. Close Code Propagation
- Backend sends close with code 1008
- Proxy forwards code unchanged
- Client receives code 1008
- Reason message preserved
- Connection properly closed

## Expected Behaviors

### Success Path
1. Client initiates HTTPS WebSocket upgrade
2. Proxy accepts and validates headers
3. Proxy connects to backend
4. Backend accepts upgrade
5. 101 Switching Protocols sent through proxy
6. Bi-directional communication
7. Ping/pong keep-alive works
8. Graceful close propagated

### Performance Characteristics
- Connection setup: <50ms (proxy overhead)
- Message latency: <10ms overhead
- Memory per connection: <100KB proxy overhead
- Max concurrent via proxy: 1000+
- Throughput: >10Mbps per connection

### Failure Paths
1. Invalid upgrade headers → 400
2. Backend timeout → connection closed
3. Rate limit exceeded → 429
4. Connection limit hit → 429
5. SSL error → 502 Bad Gateway
6. Backend down → 502
7. Proxy memory limit → 503
8. Invalid message → connection closed

## Running Tests

```bash
# All proxy tests
npx playwright test --grep "@proxy"

# WebSocket via proxy
npx playwright test --grep "proxy.*websocket"

# Rate limiting at proxy
npx playwright test --grep "proxy.*rate"

# Debug proxy issues
npx playwright test --debug --grep proxy
```

## Validating Test Results

1. WebSocket upgrade succeeds
2. Headers preserved through proxy
3. Long-running connections stay open
4. Rate limiting enforced
5. Keep-alive works
6. Close codes preserved
7. TLS terminated properly
8. Backend receives correct client IP

## Dark Tests (Edge Cases)

1. Malformed upgrade headers → rejected
2. Missing Upgrade header → rejected
3. Protocol downgrade attempt → rejected
4. Large message through proxy → handled
5. Rapid connects → rate limited
6. Connection drops mid-upgrade → handled
7. Proxy misconfiguration → errors detected
8. Backend timeout → graceful close

## Nginx Configuration Checklist

- [ ] proxy_http_version 1.1 set
- [ ] Upgrade header passed
- [ ] Connection header passed
- [ ] proxy_buffering off
- [ ] Timeouts configured (3600s)
- [ ] Rate limiting configured
- [ ] X-Forwarded headers set
- [ ] keepalive 32 configured
- [ ] SSL/TLS configured
- [ ] Gzip disabled for WebSocket

## Caddy Configuration Checklist

- [ ] websocket directive used
- [ ] Backend specified correctly
- [ ] Rate limiting configured
- [ ] Headers middleware applied
- [ ] TLS enabled
- [ ] Timeouts appropriate
- [ ] Reverse proxy logging enabled
- [ ] Error handling configured

## Monitoring Points

- WebSocket connection count per IP
- Message rate per connection
- Connection duration distribution
- Upgrade rejection rate
- Rate limit hit rate
- Backend response time
- Memory usage by proxy
- CPU usage by proxy
- Error/close code frequency

## Security Considerations

1. IP spoofing: Validate X-Forwarded-For chain
2. Header injection: Sanitize custom headers
3. DoS: Rate limiting and connection limits
4. Man-in-the-middle: TLS termination at proxy
5. Token leakage: Don't log tokens
6. Resource exhaustion: Memory/CPU limits
7. Protocol downgrade: Only allow WebSocket
8. Timeout abuse: Enforce reasonable timeouts
"""

import sys

if __name__ == "__main__":
    print(__doc__)
