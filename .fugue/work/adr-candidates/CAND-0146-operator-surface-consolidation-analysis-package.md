# CAND-0146 — Architecture Analysis Package (condensed sidecar)

**Candidate:** CAND-0146-operator-surface-consolidation-into-sutarti
**Created:** 2026-11-23
**Provenance:** Produced as a strategic-work sidecar. The underlying investigation was performed
in-session (2026-11-23) via six parallel evidence-gathering reports against the live repository at
commit baseline `C-1 ALPHA-D3`. Claims below carry file:line locators recorded at investigation
time; locators should be re-verified at promotion time if the code has moved.
**Evidence taxonomy:** E-1 = direct code evidence (locator given) · E-2 = recorded governance
artefact · E-3 = recorded programme evidence · A = assumption, labelled.

---

## 1. Context Package summary

### Two HTTP surfaces, one platform

| Surface | Port | Character | Auth |
|---|---|---|---|
| `chorais web` (`chorais/web`) | 8080 | 13,395 LOC; auth plane; fabricated operator routes; ~7,700 LOC dead in production | Sessions + CSRF (in-memory) |
| `sutarti` (`sutarti/web`) | 8377 | Real runtime API (executions, summary, artifacts, cluster); single worker; serves the same built Presence SPA | None — recorded demo posture |

Evidence: E-1. `sutarti/web/api.py:285–288` — CORS `*`, `allow_credentials=False`, `session=None`
at `/ws/live` (recorded demo posture). `sutarti/web/api.py:835–842` — serves the built SPA at `/`.

### ADR-0081 boundary clause under tension

`docs/adr/0081-cli-boundary-split.md:47`: "`sutarti` must remain runtime-distributed only and
contract-consumptive." (E-2) The de facto operator role of sutarti (serving the SPA, executions
channel, presence cluster API) already exceeds that clause. (E-1 + E-3)

### Recorded drift toward a single origin

`.fugue/history/ALPHA-DEMO/ALPHA-02/session-log.md` (L221/225) records sutarti as the single
operator origin for the demonstration. (E-3)

### Fabrication and dead code in `chorais web`

- Fabricated routes mounted: `chorais/web/routes/runtime.py:51–56,117–153,179–183` — hardcoded
  `0.95` confidence, `"abc123def456"` trace ids. (E-1)
- Unmounted dead code: `web/mesh/` (3,251 LOC), `web/plugins/endpoints.py`,
  `web/api/routing_endpoints.py`, telemetry endpoints, ~2,400 LOC unmounted `web/security/` stack. (E-1)
- Triplicated startup: `unified/embedded/standalone.py`. (E-1)
- Broken docker CMD: `uvicorn chorais.web.app:app` — no module-level `app` exists. (E-1)

### Security stack fragmentation (three CSRF, two RBAC, multiple rate limiters)

- CSRF: `auth/csrf.py`, `csrf/protector.py` (expiry/rotation/lockout), `security/csrf.py`
  (returns literal `"token"`; zero importers — hazard). (E-1)
- Sessions: `auth/sessions.py`, `session/manager.py` (fingerprint binding), and
  `SessionFingerprintMiddleware` in `security/middleware.py` — third fingerprint impl. (E-1)
- RBAC: `web/rbac/enforcer.py` (`enforce_permission(required_permission, raise_on_failure)`,
  `enforcer.py:269`) vs ~117 call sites invoking the wrong signature
  (`enforce_permission(envelope, "MONITOR")`). (E-1)
- Rate limiting: multiple strategy implementations plus `rate_limit_unification.py`
  (tier/config/multi-tier machinery). (E-1)
- `security/middleware.py:109–180` contains an orphaned CSRF body (class header deleted) and
  `SecurityHeadersMiddleware` (~18 LOC, salvageable — app sets no security headers today). (E-1)
- `envelope.py` carries caller-asserted unverified roles — retire at surface in favour of
  session-derived RBAC. (E-1)

### Orphaned-but-aligned capabilities (unwired, not worthless)

- Presence adapters already exist and target exact paths: `presence/src/lib/mesh/adapter.ts`,
  `performance/adapter.ts`, `chaos/adapter.ts` — UI lights up if sutarti mounts the endpoints. (E-1)
- Known wire-time defects: chaos engine passes plain dicts where `ChaosEventMetadata.to_dict()`
  is expected (`engine.py:142` vs `runtime/chaos/telemetry.py:130–138`); broken wrappers
  `chaos_endpoints.py:443–457` raise `NameError`; UI calls `GET /api/mesh/chaos/events` (route
  does not exist) and `WS /api/chaos/events` (handler unmounted); RBAC strings differ across mesh
  routers (`"MONITOR"` / `"read"` / `"mesh:telemetry:read"`); nothing calls
  `set_current_mesh_topology()` in production. (E-1)
- `/api/presence/cluster` registered twice in sutarti (`api.py:523`, `:767`). (E-1)
- Unauthenticated `POST /api/shutdown` and open `/api/cluster/proxy` in sutarti. (E-1)

### Real-data posture (Part B residual)

- sutarti `summary`/`artifacts` are already real — no work. (E-1)
- Presence operator page (`presence/src/routes/operator/+page.svelte`, AD2-WP3.4) already consumes
  the real `GET /api/runtime/summary` and the live `executions` channel via `/ws/live`; the
  fabricated `GET /api/runtime/operator` (chorais web `routes/runtime.py`) has no Presence
  consumer. (E-1)
- Residual fabrication: chorais-web `story` twin; `performance/certification_endpoints.py`
  (`/load/test`, `/stress/test`, `/distributed/metrics` return fabricated success — do not port). (E-1)
- Presence `operator` also appears as RBAC role vocabulary (`'viewer'|'operator'|'admin'`) in
  `lib/security/envelope.ts:271` and `lib/plugins/{types,loader}.ts:249` — a third role
  vocabulary for the map. (E-1)

### Governance state of the owning programme

ALPHA-DEMO is CLOSED · COMPLETE · SUCCESS (Programme Success Assessment 2026-11-23,
`.fugue/history/ALPHA-DEMO/programme-map.md`); tranches :1–:3 closed; no successor commissioned —
future work is independent follow-on. (E-3) This candidate therefore originates as strategic work.

## 2. Options analysed

1. **Keep both surfaces; route auth through chorais web proxying to sutarti.**
   Retains fabrication, two security planes, dead code; the proxy layer becomes permanent glue.
2. **Consolidate into sutarti (staged).** Port the auth plane and genuinely useful endpoints;
   do not port fabrication/dead routes; retire `chorais web` after burn-in. Security
   consolidation (one CSRF/session module, enforcer-only RBAC, policy-selected rate limiting)
   lands before endpoint wiring.
3. **Make chorais web the operator surface; strip sutarti to internal-only.** Requires porting
   the real runtime API *into* the 13k-LOC surface — larger change, wrong direction, contradicts
   recorded drift.

## 3. Recommendation

Option 2, staged P1→P7 (auth → security module → RBAC → wiring → real data → burn-in → retire),
amending the ADR-0081 boundary clause at promotion time.

## 4. Constraints inherited

- AP-1 truthfulness: topology/telemetry must render real state (e.g. `node_health=UNKNOWN`) —
  never fabricated values.
- Certification evidence (AD2-D1/AD2-WP35/AD3-SCC scripts) rides on sutarti `/api/execute` —
  additive changes only; re-runs never edit past records.
- Interim rule: nothing deleted; unneeded routes simply not ported.
