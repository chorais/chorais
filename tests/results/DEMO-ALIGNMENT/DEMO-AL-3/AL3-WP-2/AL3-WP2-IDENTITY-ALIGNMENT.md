# AL3-WP2-IDENTITY-ALIGNMENT.md

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-2 Runtime Alignment Corrections — Track A (Identity & Authority Alignment)
**Authority basis:** AL3-WP2-COMMISSION-01; AD-AL3-WP1-REVIEW-01 (Q1); AD-DEMO-AL3-OPEN-01-A1 (RA-C4)
**Controls honoured:** AL3-P6 (no deletion), AL3-P7 (archive routing), AL3-P11 (supersession ≠ deletion), AL3-P12 (non-regression)

---

## A-1 — `/auth/me` classification (R-17)

| Item | Record |
|---|---|
| Action | Classified `(GET, /auth/me) → Permission.READ` in the authoritative map |
| Runtime evidence | `sutarti/web/authorisation.py:136-143` (AL3-WP-2 comment block + map entry) |
| Enforcement evidence | `sutarti/web/security.py:977-995` — the `/me` route now carries `dependencies=[Depends(require_permission(Permission.READ))]`, declared from the same map (WS3-AC-1/AC-5 parity) |
| Scope boundary | `/auth/login` and `/auth/logout` remain deliberately unclassified: they are authentication mechanics (credential exchange / session teardown), not operator capability. Recorded in the test constant `EXEMPT_ROUTES` (`tests/unit/test_sutarti_operator_authorisation_x146.py:44-46`) |
| Net capability | IMPROVED — identity plane is now classified, gated and inspectable |

Discovery correction recorded during execution: the identity plane mounts as a nested `_IncludedRouter` (`original_router`), not as top-level `APIRoute`s. The WS-3 parity test's route walker was widened to recurse into the included router so `/auth/*` routes are observable by the same one-authority checks (`tests/unit/test_sutarti_operator_authorisation_x146.py:107-129`). Without this, the identity plane was invisible to the parity suite — a genuine WS-3 observability defect now corrected.

## A-2 — Q1 classify-or-archive: HITL-2 WebSocket channels (R-01, R-02)

Ruling executed: **ARCHIVE**. The four channels had no runtime producer and no
strategic consumer; classify-and-gate would have preserved an unwired surface
falsely implying capability. Archive preserves the estate for future
producer-led recovery (AL3-P7/P13).

| Channel | Disposition |
|---|---|
| `/ws/presence` | ARCHIVED (`sutarti/web/websocket_handlers.py` → `archive/DEMO-ALIGNMENT/sutarti/web/websocket_handlers.py`) |
| `/ws/observability` | ARCHIVED (same estate) |
| `/ws/registry` | ARCHIVED (same estate) |
| `/ws/cluster` | ARCHIVED (same estate) |

| Item | Record |
|---|---|
| Live-tree reconciliation | `sutarti/web/api.py:41` and `:967` — the handler import block and the "WebSocket Endpoints (HITL-2)" registration block were removed and replaced with pointer comments citing the Q1 archive destination |
| Retained surface | `/ws/live` retained: classified `(WS, /ws/live) → READ` with real producers via the live manager |
| Test reconciliation | `tests/test_hitl_2_presence_websockets.py` — the `TestWebSocketEndpoints` class (sole importer of the archived module) retired with a provenance comment; the class is preserved verbatim in `AL3-WP2-ARCHIVE-REGISTER.md` |
| Test reconciliation | `tests/unit/test_sutarti_operator_security_x146.py` — WS route parametrization reduced to `/ws/live` (the only mounted WS route) |
| No deletion | The handler module was moved verbatim; nothing was destroyed |

Net capability: UNCHANGED — the archived channels had no producers; no
consumer-facing behaviour changed (17/17 HITL-2 tests pass;
`verify-hitl2-websockets-test-output.txt`).

## A-3 — Cluster proxy authority path (R-03, with B-4/R-13 error fidelity)

| Item | Record |
|---|---|
| Defect | `proxy_request` forwarded neither credentials nor CSRF material to the peer and rewrapped deliberate 4xx responses as 500 |
| Correction | `sutarti/web/api.py:883-925` — forwards incoming `cookie` + `x-csrf-token` headers; returns 401 when neither is present (no anonymous proxying); `except HTTPException: raise` before the blanket handler so deliberate 404/400 responses retain their fidelity |
| Security posture | IMPROVED — the proxy can no longer be exercised without an authenticated, CSRF-valid session; error surfaces no longer mask deliberate denial responses as server faults |
| Existing tests | Proxy tests exercise the unknown-peer (404) and pre-gate (401) paths; both remain valid under the corrected fidelity behaviour |

## Acceptance evidence

```text
tests/unit/test_sutarti_operator_authorisation_x146.py  47 passed
tests/unit/test_sutarti_operator_security_x146.py       (combined run above)
Evidence file: verify-authorisation-test-output.txt
Import smoke:  verify-import-smoke.txt
```

Track A produces no REDUCED capability findings (see `AL3-WP2-CAPABILITY-LEDGER.md`).
