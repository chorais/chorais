"""WebSocket Security Testing Specification (CEIT-2.8.4.7)

Purpose: Verify WebSocket (/api/runtime/live) security with authentication, authorization, rate limiting

## WebSocket Security Architecture

### Connection Setup
1. Client initiates WebSocket upgrade to `/api/runtime/live`
2. Backend validates Upgrade and Connection headers
3. Checks Authorization header (Bearer token)
4. Validates session fingerprint (IP, UA)
5. Checks RBAC permissions (operator+)
6. Establishes WebSocket connection
7. Backend sends initial message with rate limit info

### Authentication & Authorization
- Unauthenticated requests rejected: 401
- Invalid token rejected: 401
- Insufficient permissions rejected: 403
- Session fingerprint mismatch: 401
- Rate limit exceeded: disconnect with reason

### Rate Limiting for WebSocket
- Per-user connection limit (max 5)
- Message rate limit (60 messages/min)
- Bandwidth limit (1MB/min)
- Connection-level metrics tracked
- Rate limit info sent in initial message
- Disconnect on limit exceeded

### Message Flow
1. Client connects and authenticates
2. Server sends: `{type: "auth_success", limits: {...}}`
3. Client can send messages (rate limited)
4. Server sends: `{type: "live_event", data: {...}}`
5. Client sends: `{type: "ping"}` (keeps alive)
6. Server responds: `{type: "pong"}`

## Test Scenarios

### 1. Successful Connection
- Client connects with valid token
- Server accepts upgrade
- Sends authentication success message
- Connection stays open
- Client can send and receive messages

### 2. Upgrade Header Validation
- Connection header must contain "Upgrade"
- Upgrade header must be "websocket"
- Sec-WebSocket-Key present
- Sec-WebSocket-Version: 13
- Missing headers: 400 Bad Request

### 3. Authentication Tests
- No token: 401 Unauthorized
- Invalid token format: 401
- Expired token: 401
- Token from different user: 401
- Valid token: 101 Switching Protocols

### 4. Authorization Tests
- Viewer role attempts connect: 403 Forbidden
- Operator role connects: 101 Switching Protocols
- Admin role connects: 101 Switching Protocols
- Check RBAC on initial message
- Permission change during connection: disconnect

### 5. Rate Limiting
- Normal rate: messages accepted
- Exceed message rate: throttled/dropped
- Bandwidth exceeded: disconnect
- Per-user connection limit: new connections rejected
- Rate limit reset on reconnect

### 6. Session Fingerprint
- IP changes: disconnect with 1008 (policy violation)
- User-Agent changes: disconnect
- Original fingerprint preserved on reconnect
- Fingerprint validated on every message

### 7. Keep-Alive & Ping/Pong
- Server sends ping every 30 seconds
- Client responds with pong
- Connection closes if pong not received
- Client can initiate ping
- Pong resets inactivity timer

### 8. Graceful Disconnect
- Client initiates close: 1000 (normal)
- Server timeout: 1000 (going away)
- Rate limit exceeded: 1008 (policy violation)
- Authorization lost: 1008 (policy violation)
- Server restart: 1001 (endpoint unavailable)

### 9. Error Handling
- Malformed JSON: disconnect with 1003 (unsupported data)
- Unknown message type: ignored or error
- Missing required fields: error response
- Invalid message data: validation error

### 10. Concurrent Connections
- Multiple connections from same user limited
- Different users can have separate connections
- Rate limits apply per-user, not per-connection
- Broadcasting doesn't count against individual limits

## Expected Behaviors

### Connection Success Path
1. Client: WebSocket upgrade request with token
2. Server: Validates headers and token
3. Server: 101 Switching Protocols
4. Server: Sends auth_success message with limits
5. Client: Can send live commands
6. Server: Responds with live events
7. Periodic: Ping/pong keep-alive
8. Client: Graceful close with 1000

### Security Failure Paths
1. No token → 401, connection rejected
2. Token expires mid-connection → close 1008
3. IP changes → close 1008
4. Rate limit hit → close 1008
5. Permission revoked → close 1008
6. Invalid message → close 1003

### Performance Characteristics
- Connection setup: <100ms
- Message round-trip: <50ms
- Memory per connection: <1MB
- Max concurrent: 10,000 (configurable)
- Message size: <1MB (configurable)

## Running Tests

```bash
# All WebSocket tests
npx playwright test security*.spec.ts

# WebSocket-specific tests
npx playwright test --grep "@websocket"

# Rate limiting tests
npx playwright test --grep "rate.limit"

# Debug WebSocket
npx playwright test --debug --grep websocket
```

## Validating Test Results

1. Connection upgrade succeeds with valid token
2. 401 on missing/invalid token
3. 403 on insufficient permissions
4. 1008 close code on policy violation
5. Rate limit headers present
6. Ping/pong keep-alive works
7. Graceful close on timeout
8. Multiple connections limited per user

## Dark Tests (Attack Scenarios)

1. Upgrade without token: rejected
2. Token from different user: rejected
3. Rapid connect/disconnect: rate limited
4. Large message: rejected (size limit)
5. Invalid JSON: close 1003
6. Ping flood: rate limited
7. Protocol downgrade: rejected
8. Proxy bypass attempts: validated

## Integration Points

- Backend: `/api/runtime/live` endpoint
- Proxy: WebSocket upgrade validation (Nginx/Caddy)
- Security: Token validation, RBAC, fingerprint
- Rate Limiting: Per-user message and connection limits
- Monitoring: Connection metrics, error tracking

## Security Checklist

- [ ] Upgrade headers validated
- [ ] Token authentication required
- [ ] RBAC authorization enforced
- [ ] Session fingerprint checked
- [ ] Rate limiting applied
- [ ] Message size limited
- [ ] JSON parsing validates
- [ ] Graceful error handling
- [ ] Keep-alive mechanism working
- [ ] Timeout enforcement
"""

import sys

if __name__ == "__main__":
    print(__doc__)
