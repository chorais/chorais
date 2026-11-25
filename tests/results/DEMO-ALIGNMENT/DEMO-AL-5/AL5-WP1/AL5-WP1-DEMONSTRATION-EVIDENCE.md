# AL5-WP1-DEMONSTRATION-EVIDENCE — Evidence Bundle Index

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01 (§6 — no trust-me validation)
**Controls:** DA-P1 · AL3-P6 · AL3-P7 · AL3-P12 · AL3-P13
**Status:** COMPLETE

---

## 1. Bundle Contents

63 raw capture files under `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/evidence/`.
Every claim in the WP-1 deliverables cites one of these captures.

## 2. Evidence Register — E-LIVE (live runtime, hermetic)

| Capture | Observation recorded |
|---------|---------------------|
| `server-startup.log`, `server-restart.log` | Startup banner: STANDALONE, healthy, endpoint 18099 |
| `e-live-1-health.json` | Health 200: registry initialised, observability enabled, truthful convergence state |
| `e-live-2-stop-output.txt` | `sutarti stop` → 404 `Peer node local not found`; runtime unaffected |
| `e-live-2-direct-shutdown.txt` | Governed `POST /api/shutdown` → 200 `shutting_down` |
| `e-live-2-after-shutdown.txt` | Health still serving with `health_status: shutting_down` — process never exits |
| `e-live-3-unauth-401.txt` / `e-live-3-badpass-401.txt` | 401 denial paths (deny-by-default confirmed live) |
| `e-live-3-token-issued.json` | Governed token issued; `roles: ["admin"]` |
| `e-live-3-cli-login.txt` / `-status.txt` / `-health.txt` | CLI login → 0600 token store; governed CLI status/health succeed |
| `e-live-auth-me.json` | `/auth/me` classified, enforced, 200 |
| `e-live-registry-inspect.json` / `-distributed.json` | Registry surfaces 200 with live evidence |
| `e-live-registry-local.json` | 501 truthful absence citing AD-P7-REVIEW-01 D-D |
| `e-live-registry-export.json` / `-merge.json` (HTTP) | 404 direct API; CLI path → 501 truthful absence citing AD-DEMO-AL2-COMPOSITE-01 Q4 |
| `e-live-presence.json` | Presence from runtime state; stale `initializing` variance captured |
| `e-live-telemetry-summary.json` | All values `source: runtime_state`; engine telemetry truthful unknown with authority |
| `e-live-telemetry-post-exec.json` | Execution counters 0 → 1 → 2 observed |
| `e-live-performance-summary.json` / `-post-exec.json` | Evidence-derived; `unavailable[]` register; durations observed 1 → 2, active 0 |
| `e-live-mesh-topology.json` | Truthful single-node topology; edges never invented |
| `e-live-governance-index.json` | 2,194-record corpus; T-1..T-5 declared; read-only visibility |
| `e-live-provenance-traces.json` / `-full.json` / `-post-exec.json` | 151-trace corpus; **no new artefact after runtime exec** |
| `e-live-exec-basic-chord.txt` / `e-live-exec-2.txt` | Runtime exec completed ×2 (3 stages, 0 policy violations each) |
| `e-live-health-post-exec.json` / `-2.json` | `active_executions` 1 → 2 across completed executions (accumulation variance) |
| `e-live-runtime-summary.json`, `e-live-observe.json` | Runtime summary + observability feed captured |
| `e-live-2-before-shutdown.txt` | Pre-shutdown health baseline |

## 3. Evidence Register — E-CLI

| Capture | Observation recorded |
|---------|---------------------|
| `e-cli-visualise-basic.txt` | Mermaid plan output with truthful "plan only" labelling |
| `e-cli-test-basic.txt` | Full pipeline; replay hash; truthful golden-absence warning |
| `e-cli-run-basic.txt` | `chord run` completed; **11,713-byte `chord_run_trace` persisted** to `outputs/traces/basic-chord-20261124T234147060818.json` |
| `e-cli-lint-basic.txt`, `e-cli-fmt.txt` | Lint clean; canonical formatting idempotent |
| `e-cli-explain-basic.txt` | Diagnostic artefact explanation |
| `e-cli-inspect-{scena,ir,effective-ir,assembly}.txt` | All four inspection targets exit 0 |
| `e-cli-inheritance-{scena,assembly}.txt` | Origin provenance rendering |
| `e-cli-cognition-personas.txt` | Registry inspection returns 0 entries (variance vs executing persona) |
| `e-cli-cognition-run-default.txt` | Delegation response envelope; `analyst@1.0.0`; governance evaluated |
| `outputs/traces/a3acf54f-….json` | 111,520-byte cognition run trace persisted |
| `e-cli-registry-export.txt` / `-merge.txt` / `-snapshot.txt` | CLI registry subcommand behaviour incl. truthful 501s and exit-0-on-error variance |

## 4. Evidence Register — E-BUILD

| Capture | Observation recorded |
|---------|---------------------|
| `e-build-presence.txt` | `npm run build` exit 0; SvelteKit build 2.43s; static bundle written to `chorais/web/static/` |

## 5. Evidence Register — E-TEST

| Capture | Result |
|---------|--------|
| `e-test-invariant-200.txt` | **200 passed** in 73.30s — 10 invariant suites (authorisation, security, RBAC, DPI provenance, fabric, telemetry, performance, P6 truthfulness, CLI token mechanism, chord run evidence) |
| `e-test-fastlane.txt` | **7 passed** in 0.37s — CLI unification fastlane |
| `e-test-operator-live.txt` | **80 passed** in 18.14s — operator-live + fabric + performance + P6 |
| `e-test-hitl2.txt` | **17 passed** in 0.70s — HITL-2 presence websockets |

**Total: 304 passed, 0 failed, 0 skipped-unknown.**

## 6. Repo Artefacts Produced by Validation (additive only)

| Artefact | Origin |
|----------|--------|
| `outputs/traces/basic-chord-20261124T234147060818.json` | `chord run` during DS-2 (default-on evidence persistence) |
| `outputs/traces/a3acf54f-897c-4cb4-9a41-2311229f6669.json` | `chorais cognition run` during DS-2 |
| `chorais/web/static/*` | Presence build output (E-BUILD; build target directory) |
| `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/**` | This WP-1 estate |

No source, documentation, route, or configuration file was modified. No
deletion occurred (AL3-P6). The real `~/.chorais` / `~/.sutarti` estate was
never read or written (all live work ran under `HOME=/tmp/al5wp1/home`).

## Provenance

- Commission: `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AL5-WP1-COMMISSION-01.md`
- Method definition: `AL5-WP1-VALIDATION-PLAN.md`
