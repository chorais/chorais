# F18-3-D2 — Admission and Authentication Implementation

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Stages:** F18-3.1 (+ F18-3.2 boundary interaction) · **Gates served:** AC-02, AC-03, AC-04, AC-05, AC-06, AC-11, AC-14 · **Evidence:** ADM-01..06 (+01b/04b), SVC-01..06, SEC3-01..08

## 1. Admission configuration — explicit and fail-closed (AC-02, AC-03)

`service.New(cfg Config)` validates in a fixed order and fails closed with typed refusals:

1. `BindAddress` empty → typed refusal (ET-1 class) naming the undeclared surface — **no implicit default binding exists anywhere** (ADM-01/ADM-06: default configuration produces no listener at all).
2. Non-loopback `BindAddress` → refusal naming AC-03/R-1 — the R-1 LAN-IP posture is projected to the service boundary; the service **cannot** bind an externally reachable address by construction.
3. `Environment` must be `test` or `production` (closed set).
4. Identity and trust stores must be non-nil (fail-closed wiring).
5. `AuditRoot` non-empty, with co-location checks against the identity and trust roots (storage separation preserved).
6. `ProfileIntegration` refused unless `Environment=test` (SEC3-02: test-only configuration cannot activate in production).

Loopback acceptance set: `127.0.0.1`, `localhost`, `::1` only.

## 2. ServeHTTP edge pipeline — order of record

```
empty secret                         → 401 unauthenticated (uniform)
mode parse:
  absent | "as-service"              → as-service
  "on-behalf-of-user"                → requires Lattice-Delegation-ID header else 400 bad-request
  unknown mode                       → 400 bad-request
RawQuery non-empty                   → 400 bad-request
ContentLength > 0                    → 400 bad-request
resolve()                            → 401 | 403 | 200
path != /v1/attribution              → 404 unknown-endpoint   (AFTER authentication)
method != GET                        → 405 method-not-allowed
```

**Closed edge-envelope refusals (byte-exact):**

| Status | Body |
|---|---|
| 401 | `{"status":"refused","disposition":"unauthenticated"}` — uniform across ALL authentication-stage causes |
| 403 | `{"status":"refused","disposition":"execution-refused"}` |
| 400 | `{"status":"refused","disposition":"bad-request"}` |
| 404 | `{"status":"refused","disposition":"unknown-endpoint"}` |
| 405 | `{"status":"refused","disposition":"method-not-allowed"}` |

The 401/403 **stage split is mandatory**: an authentication-stage failure is NEVER folded into a 403. This is directly asserted by ADM-04 (a revoked-credential request and a wrong-secret request both produce the identical 401 envelope — the precise internal cause is attributed only in the audit stream). ADM-05 asserts authentication precedes path dispatch: an unauthenticated request to an unknown path receives 401, not 404, so no surface information is disclosed pre-authentication.

## 3. Service-principal authentication — F18-1 projection unchanged (AC-05, AC-06)

`resolve()` verifies the presented credential through the accepted F18-1 authentication boundary exactly as it stands (`identity.Authenticate`, the corrected `PasswordVerificationResult{Verified, NeedsRehash}` contract untouched, uniform typed refusal folding preserved). The service adds NO authentication logic of its own.

- SVC-01: valid service credential authenticates its principal (`KindService`).
- SVC-02/03: unknown principal / invalid credential → uniform 401.
- SVC-04: expired credential → uniform 401.
- SVC-05: revoked credential → uniform 401.
- SVC-06: suspended principal (`identity.StatusSuspended` via `SetPrincipalStatus`) → uniform 401.

No anonymous privileged fallback exists (SEC3-01); no production-test bypass exists (SEC3-02); diagnostics and edge responses carry zero credential material (ATTR-01, SEC3-07).

## 4. Test evidence (internal/service populations, all PASS)

| Population | Tests | Result |
|---|---|---|
| Admission | ADM-01 (undeclared config refuses), ADM-01b (non-loopback listener refused), ADM-02 (explicit binding honoured on 127.0.0.1:0 real listener), ADM-03 (typed unauthenticated disposition), ADM-04 (no internal failure reason in envelope; stage split), ADM-04b (expired credential uniform refusal), ADM-05 (auth precedes dispatch), ADM-06 (no default binding under default config) | 9/9 PASS |
| Service authentication | SVC-01..06 | 6/6 PASS |
| Security-negative (boundary) | SEC3-01..08 | 8/8 PASS |

Fixture note: the harness uses a REAL listener on `127.0.0.1:0` and the REAL `internal/identity` and `internal/trustfabric` stores — there are no test doubles on any authentication path, and no reduced-work-factor or bypass substitution anywhere.

## 5. Transport posture (AC-14)

- Listener: standard-library `net/http` over an explicitly configured loopback bind — no new external dependency, no TLS improvisation, no unaccepted transport mechanism. The commission's transport STOP condition was not triggered.
- Client: `service.NewClient` requires an explicit absolute `http` URL on a loopback host; `https` and non-loopback endpoints are refused; `Timeout > 0` required.
- Exposure posture: external/transport exposure remains RESERVED to successor milestones; the implemented surface is loopback-by-construction.

## 6. Outstanding concerns

None on this surface. The uniform 401 envelope intentionally denies an external observer any distinction between unknown, invalid, expired, revoked and suspended credentials; the precise cause is available only to the operator via the 0600 audit stream.
