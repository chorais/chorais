# WS-1 Burn-In Evidence — Live Operator Origin Validation

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-1 — CAND-0146 P1 (Authentication Plane) + P2 (Unified Security Policy Module)
**Date:** 2026-11-24
**Authority basis:** session-log §9 — WS-1 declared IMPLEMENTATION COMPLETE / BURN-IN REQUIRED; "Evaluate WS1-AC-1 through WS1-AC-6 against live behaviour."
**Harness:** `WS1-BURN-IN.py` (in this directory) — real `SutartiRuntime`, real uvicorn origin on a dedicated port (`127.0.0.1:8792`, never the operator's `:8377`), real HTTP requests and real WebSocket handshakes via `websockets` — not TestClient.
**Machine evidence:** `WS1-BURN-IN.json` (per-check expected/observed/at) · `WS1-BURN-IN.log` (timestamped run transcript)

---

## Result

```text
BURN-IN RESULT: 24/24 checks passed
Run: 2026-11-24T10:26:00Z
```

Every WS-1 acceptance criterion was evaluated against **observed live behaviour**;
no check was satisfied by inspection alone.

## Acceptance criteria → live observations

### WS1-AC-1 — Unauthenticated operator access is not authoritative
- `GET /api/runtime/summary` → **401** `{"detail":"Authentication required"}` (AC1-API-401)
- `GET /api/security/policy` → **401** (AC1-POLICY-401)
- `GET /api/live/runtime_summary` → **401** (AC1-LIVE-401)
- Exempt probe `GET /api/health` → **200** (B-EXEMPT-HEALTH)
- Unauthenticated `/ws/live` handshake → **rejected 403** (WS-REJECT)

### WS1-AC-2 — `/api/shutdown` + `/api/cluster/proxy` behind the governed path
- Unauthenticated: both → **401** (AC2-SHUTDOWN-401, AC2-PROXY-401)
- Governed (session + valid CSRF): shutdown → **200**; proxy (unknown peer) → **500** runtime outcome — both past the security gate (AC2-SHUTDOWN-GOVERNED, AC2-PROXY-GOVERNED)

### WS1-AC-3 — One session model
- Login issues exactly **{`session_id` (HttpOnly), `csrf_token` (JS-readable)}** — no other cookies (AC3-COOKIE-MODEL, AC5-LOGIN-200)
- `GET /auth/me` with cookie → **200** admin identity (AC3-ME-200)
- `POST /auth/logout` → **200**; subsequent `/auth/me` → **401** — revocation (AC3-LOGOUT-REVOKE)

### WS1-AC-4 — One CSRF model
- Mutating call without header → **403** `Missing CSRF token in header` (AC4-CSRF-403)
- Forged token → **403** (AC4-CSRF-FORGED-403)
- Valid synchroniser token → passes gate (AC4-CSRF-VALID-PASSES)

### WS1-AC-5 — One authentication authority
- Wrong password → **401** (AC5-BAD-CRED-401)
- Correct login → **200**, Presence wire contract body (`{csrf_token, status: ok, user: admin}`) (AC5-LOGIN-200)

### WS1-AC-6 — Runtime/Policy/Evidence traceability
- `GET /api/security/policy` → **200** with **8 mechanisms, all carrying non-empty runtime + policy + evidence traces**, and the effective policy as data (AC6-MECH-TRACE, AC6-POLICY-DATA)
- Live rate limit: **429 after 434 unauthenticated requests**, `Retry-After=52`, `X-RateLimit-Limit=450`, `Remaining=0` — the engine reports the **effective** limit (300 × burst 1.5 = 450); exempt `/api/health` stayed probeable while the IP tier was limited (AC6-RL-429, AC6-RL-EXEMPT)
- Security headers on live responses: `nosniff` / `SAMEORIGIN` / `no-referrer-when-downgrade` (HDRS-LIVE)
- CORS preflight `OPTIONS /api/execute` from the Presence origin → **200** with `allow-origin: http://127.0.0.1:5173` and `allow-credentials: true`, answered before the auth gate (CORS-PREFLIGHT)
- Authenticated `/ws/live` handshake with the session cookie → **accepted** (WS-ACCEPT)

## Harness corrections during burn-in (transparent record)

Two initial check failures were **harness expectation errors**, not estate defects;
both are recorded because the corrections themselves demonstrate live behaviour:

1. **Rate-limit cap.** The probe first expected the configured `300` limit; the engine
   correctly reports and enforces the **effective** limit including the burst
   multiplier (300 × 1.5 = 450). Expectation corrected.
2. **Check ordering.** The logout-revocation check originally ran after the
   rate-limit hammer and received **429** — correct engine behaviour (exhausted IP
   tier denies everything non-exempt) but unusable for the check. Reordered before
   the hammer.

## Remaining human-operator validation (UI path)

The harness validates the operator origin directly. One hop is validated by
configuration rather than live browser traffic: the **vite proxy** now routes
`/auth`, `/api` and `/ws` to the single sutarti origin (burn-in finding B-1,
`presence/vite.config.ts`). The operator should confirm once via the UI:

```text
1. Restart presence preview (proxy config loads at startup)
2. Log in as admin
3. Confirm in the sutarti log:
   POST /auth/login 200        (on :8377 — no longer silent)
   GET /api/runtime/* 200
   WebSocket /ws/live 101      (not "connection rejected (403)")
```

## Posture notes (truthful)

- `WS-ACCEPT` recorded "connected; no frame within 8s window": the handshake and
  subscribe succeeded; the live manager sends channel frames on events. Handshake
  authentication is the criterion under test — it passed.
- Governed-path shutdown returned 200 against an unstarted harness runtime; the
  gate behaviour (not runtime lifecycle) is the criterion under test.
- Burn-in ran on a dedicated harness origin (`:8792`); the operator's `:8377`
  instance behaviour was independently observed live in session-log §8.
