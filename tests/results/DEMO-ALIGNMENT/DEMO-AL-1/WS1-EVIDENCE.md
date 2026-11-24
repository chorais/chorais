# WS-1 Evidence — Governed Security Estate (CAND-0146 P1 + P2)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-1 — Authentication Plane (P1) + Unified Security Policy Module (P2), single evidence-producing stream
**Date:** 2026-11-24
**Authority:** AD-DA-01 (pre-promotion execution authorised), AD-DA-02 (baseline frozen; admission rule), AD-DA-03 (canonical DEMO-AL identifiers), authority guidance recorded in `session-log.md` §6
**Governing principles:** AP-1 Truthfulness · DA-P1 Demonstrations Must Be True

---

## 1. Delivered Estate

ONE of each security primitive on the sutarti operator origin, all
policy-driven, consolidated in `chorais/sutarti/web/security.py` and wired
additively into `create_sutarti_api` (`chorais/sutarti/web/api.py`):

| Primitive | Runtime enforcement | Policy keys |
|---|---|---|
| ONE session model | `OperatorSessionStore` + `OperatorAuthMiddleware._refresh_cookies` | `session.*` |
| ONE CSRF model | `OperatorAuthMiddleware._validate_csrf` (synchroniser token vs session record, failure lockout) | `csrf.*` |
| ONE authentication authority | `OperatorAuthService.authenticate` (admin, bcrypt file) | `auth.*` |
| ONE rate-limit engine | `RateLimitEngine` (algorithm = policy: `sliding_window` \| `token_bucket`) | `rate_limit.*` |
| ONE middleware | `OperatorAuthMiddleware.dispatch` (gate → CSRF → rate limit → headers) | all |
| WebSocket handshake gate | `authenticate_websocket` called by every `/ws/*` endpoint | `session.*` |

Policy source chain: code defaults ← `~/.chorais/security.yaml` (strict
schema; unknown keys fail loudly) ← `SUTARTI_SECURITY_POLICY` (file-location
override) ← `SUTARTI_ADMIN_PASSWORD_FILE` (credential-file override) ←
`SUTARTI_CORS_ORIGINS` (origin compat override; wildcard force-disables
credentials).

### Wire-in points (`chorais/sutarti/web/api.py`)

- `create_sutarti_api` — `load_security_policy()` / `OperatorSessionStore` /
  `OperatorAuthService` / `RateLimitEngine`; `OperatorAuthMiddleware` added
  first, `CORSMiddleware` added after it (last-added = outermost in Starlette,
  so OPTIONS preflight is answered before the auth gate).
- `GET /api/security/policy` — auth-gated Configuration Evidence surface:
  effective policy + `describe_security_mechanisms()` trace.
- `POST /auth/login|logout`, `GET /auth/me` — `build_auth_router` (Presence
  wire contract parity: cookies `session_id`/`csrf_token`, header
  `X-CSRF-Token`, response `{csrf_token, status, user}`).
- `/ws/live`, `/ws/presence`, `/ws/observability`, `/ws/registry`,
  `/ws/cluster` — `authenticate_websocket(...)` before `accept()`; rejected
  handshakes close 1008 (`BaseHTTPMiddleware` does not intercept websocket
  scopes — the gate is explicit at each endpoint).

---

## 2. Acceptance Criteria → Runtime + Test Evidence

Tests: `tests/unit/test_sutarti_operator_security_x146.py` (27 passed).
Recorded output: `WS1-test-output.txt`.

### WS1-AC-1 — Unauthenticated operator access is no longer authoritative

- Runtime: `OperatorAuthMiddleware.dispatch` authorisation gate over
  `/api/`, `/auth/`, `/ws/` except policy-exempt paths (`exempt_paths`).
- Tests: `test_unauthenticated_api_rejected`, `test_invalid_credentials_rejected`,
  `test_exempt_paths_reachable_unauthenticated`, `test_websocket_requires_session`.

### WS1-AC-2 — `/api/shutdown` and `/api/cluster/proxy` protected by the governed path

- Runtime: the authorisation gate covers every `/api/` path; neither endpoint
  is exempt under any policy state (`exempt_paths` is a fixed policy set that
  contains only `/auth/login`, `/auth/logout`, `/api/health`, `/api/ready`).
- Tests: `test_shutdown_and_proxy_require_auth`.

### WS1-AC-3 — One session model

- Runtime: `OperatorSessionStore` (sliding expiry, revocation-not-hiding,
  optional `ip_ua` fingerprint binding). ONE flag policy for cookies — the
  endpoint/middleware drift of the source estate is structurally impossible
  (both read `policy.session`).
- Tests: `test_session_sliding_expiry`, `test_fingerprint_binding`,
  `test_single_session_model_on_the_origin`.
- Defect found and fixed during this stream: the login router did not bind
  the client fingerprint at session creation (`request_fingerprint` shared
  helper now used by middleware and router) — the binding policy would have
  silently never engaged.

### WS1-AC-4 — One CSRF model

- Runtime: `OperatorAuthMiddleware._validate_csrf` — synchroniser token
  compared to the server-side session record (`secrets.compare_digest`),
  delivered via the readable `csrf_token` cookie and echoed in the
  `X-CSRF-Token` header; failure lockout after `csrf.max_validation_failures`.
- Tests: `test_mutating_requires_csrf`, `test_mutating_with_valid_csrf_passes_gate`,
  `test_csrf_lockout`.

### WS1-AC-5 — One authentication authority

- Runtime: `OperatorAuthService` (admin-only, bcrypt password file, lazy
  credential materialisation — app construction generates no credentials).
- Tests: `test_login_and_authenticated_access`, `test_invalid_credentials_rejected`,
  `test_app_construction_does_not_generate_credentials`.

### WS1-AC-6 — Each protection mechanism traceable to Runtime / Policy / Evidence

- Runtime: `GET /api/security/policy` returns `describe_security_mechanisms()`
  — every mechanism names its enforcement point, governing policy keys and
  evidence location, at runtime, to the authenticated operator.
- Tests: `test_security_policy_view_is_auth_gated`, `test_mechanism_catalog_is_nonempty`,
  plus `test_rate_limit_policy_algorithms`, `test_cors_policy_wildcard_disables_credentials`,
  `test_strict_policy_schema_fails_loudly`, `test_security_headers_applied`,
  `test_preflight_answered_before_auth_gate`.

### Supporting alignment evidence

- `test_rate_limit_429` — 429 with `Retry-After` / `X-RateLimit-*`; exempt
  paths stay probeable.
- `test_websocket_live_accepts_authenticated_session`,
  `test_websocket_accepts_authenticated_session` — authenticated WS handshakes.
- `test_logout_revokes_session` — revocation.
- Pre-existing demonstration suites aligned to the governed origin (AD-DA-02
  category: Alignment Correction): `tests/unit/test_alpha_demo_02_congregation_endpoint.py`
  and `tests/unit/test_alpha_demo_02_operator_live.py` fixtures now
  authenticate the operator and carry CSRF/WS-session automatically
  (`_OperatorClient`). Combined run: 79 passed.

---

## 3. Evidence Categories (per authority guidance)

### Runtime Evidence

- 27 WS-1 tests + 52 aligned-suite tests, all passing (recorded output:
  `WS1-test-output.txt`; combined 79-pass run recorded in session log).
- Enforcement behaviour observable on the live origin: 401 unauthenticated,
  403 CSRF, 429 rate limit, 1008 WS rejection, lockout revocation.

### Configuration Evidence

- `GET /api/security/policy` returns the complete effective policy as data
  (`SecurityPolicy.to_dict()`), self-describing at runtime.
- Strict-schema YAML: unknown keys or bad values fail loudly
  (`test_strict_policy_schema_fails_loudly`); misconfiguration never
  silently falls back.
- Rate-limit algorithm and per-tier limits are policy, not literals.

### Operator Evidence

- First-run admin password generation is shown exactly once (warning log)
  and only at first authentication attempt; hashed in a 0o600 file.
- `/auth/me` confirms operator identity to the surface.
- Credential file location and policy file location are deployment-configurable
  (environment overrides); defaults unchanged.

### Governance Evidence

- WS-1 executed under AD-DA-01 pre-promotion execution authority; no ADR
  promotion implied or performed (CAND-0146 remains DRAFT).
- Admission-rule compliance: every change traces to WS1-AC-1..AC-6
  (Truthfulness Correction / Alignment Correction / Evidence Generation).
- Not-ported inventory (below) records fabrication avoidance decisions.
- Registry `INDEX.md` DEMO-ALIGNMENT row intentionally untouched (parked by
  authority as Governance Preservation Opportunity until the next
  registry-affecting act).

---

## 4. Not-Ported Inventory (fabrication avoidance — DA-R2: do not port the unneeded)

| Source estate item | Disposition | Reason |
|---|---|---|
| `chorais/web/security/csrf.py` literal-`"token"` protector | Not ported | Returned a constant — a fabricated CSRF guarantee |
| Email-login placeholder (`chorais/web/auth`) | Not ported | Always rejected; no user-password store exists — porting would fabricate a capability |
| Orphaned per-session-hash CSRF protector (`chorais/web/security/`) | Not ported | Never mounted; parallel model |
| Orphaned security middlewares with split cookie names (`session` vs `session_id`) | Not ported | Never mounted; flag drift between login endpoint (`secure=False, lax`) and middleware (`secure=True, strict`) is eliminated by ONE flag policy |
| Dual rate-limit implementations (`rate_limit.py` first-config-wins singleton; `rate_limit_unification.py` sliding window) | Not ported | Algorithm is now a policy choice of ONE engine; the silent first-config-wins singleton defect is not carried over |
| `chorais/web/security/session.py` hollow stub | Not ported | No behaviour to preserve |

---

## 5. Known Posture Boundaries (truthful statements, not caveats)

- `/api/cluster/proxy` peer-to-peer calls now require operator authentication
  and CSRF on the operator origin. Service-to-service (node-to-node)
  authentication is future work, out of WS-1 scope; the operator-cookie path
  is complete and truthful.
- `/ws/live` continues to pass `session=None` into the shared live machinery
  (RBAC subscription check skipped) — RBAC is P3/WS-3 scope. The handshake
  itself is authenticated; the remaining posture is documented here rather
  than disguised.
- Session store is in-memory (single-process operator origin). Multi-worker
  session sharing is out of WS-1 scope.
- Rate-limit counters are in-memory per process (policy-selected algorithm);
  distributed limiting is future work.

---

## 6. Verification Commands

```bash
# WS-1 suite
python -m pytest tests/unit/test_sutarti_operator_security_x146.py -q
# Aligned demonstration suites
python -m pytest tests/unit/test_alpha_demo_02_congregation_endpoint.py \
                  tests/unit/test_alpha_demo_02_operator_live.py -q
```

Manual burn-in checklist (operator): restart sutarti (:8377) and the Presence
dev surface (:5173); log in as `admin`; confirm the SPA loads, `/auth/me`
resolves, and an unauthenticated API probe returns 401 with the governed
detail message.
