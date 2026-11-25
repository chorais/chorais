# AL5-WP1-E-LIVE — Operator Journey Validation

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01
**Execution Checklist:** AL5-WP1 EXECUTION CHECKLIST (E-LIVE)
**Controls:** DA-P1 · AL3-P6 · AL3-P7 · AL3-P12 · AL3-P13
**Status:** COMPLETE

---

## 1. Execution Environment

All live work was executed hermetically against a dedicated runtime instance:

| Parameter | Value |
|-----------|-------|
| Command | `sutarti --endpoint http://127.0.0.1:18099 start` |
| Credential estate | `/tmp/al5wp1/home/.chorais/` (redirected `HOME`; real `~/.chorais` never touched) |
| Roles store | `subjects: admin: roles: [admin]` (WS-3 schema) |
| Governance corpus | Repository `.fugue/` and `outputs/traces/` (server cwd = repo root) |
| Evidence capture | `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/evidence/` (63 files) |

Two startup variances were encountered and are recorded in the risk register
(R-15 seeding newline footgun; R-14 `--endpoint` placement). Neither blocks
the operator journey once the documented global-flag form is used.

---

## 2. Journey Table

| Journey | Status | Evidence | Notes |
|----------|----------|----------|----------|
| Startup | PASS | `evidence/e-live-1-health.json`, `evidence/server-startup.log` | Health 200 `healthy`; registry initialised; observability enabled; truthful standalone posture. |
| Shutdown | **FAIL** | `evidence/e-live-2-stop-output.txt`, `evidence/e-live-2-direct-shutdown.txt`, `evidence/e-live-2-after-shutdown.txt` | `sutarti stop` → 404 `Peer node local not found` (proxy misroute); governed `POST /api/shutdown` sets state `shutting_down` but the process never exits. No documented path actually stops the runtime. R-01, R-02. |
| Authentication | PASS | `evidence/e-live-3-unauth-401.txt`, `evidence/e-live-3-badpass-401.txt`, `evidence/e-live-3-token-issued.json`, `evidence/e-live-3-cli-login.txt` | Unauthenticated → 401; bad credentials → 401; governed token issued with `roles: ["admin"]`; CLI `login` stores 0600 token; `status`/`health` succeed as Bearer-authenticated governed commands. |
| Registry | PASS (with variances) | `evidence/e-live-registry-inspect.json`, `evidence/e-live-registry-distributed.json`, `evidence/e-live-registry-local.json`, `evidence/e-cli-registry-export.txt`, `evidence/e-cli-registry-merge.txt` | `inspect`/`distributed` 200 with live registry evidence. `local`, `export`, `merge` return **501 truthful absence with authority citations** (AD-P7-REVIEW-01 D-D; AD-DEMO-AL2-COMPOSITE-01 Q4). Variance: CLI exits 0 on error payloads (R-05). `registry snapshot` works. |
| Presence | PASS (with variance) | `evidence/e-live-presence.json` | No fabricated state; capabilities and node identity rendered from runtime. Variance: `health_status` renders `initializing` while the runtime reports `healthy` (stale snapshot, R-07). |
| Telemetry | PASS | `evidence/e-live-telemetry-summary.json`, `evidence/e-live-telemetry-post-exec.json` | Every value carries `source: runtime_state`. Engine telemetry rendered as truthful unknown with authority citation (AD-DPI-WP1 §7). Execution counters moved 0 → 1 → 2 across two live executions. |
| Performance | PASS | `evidence/e-live-performance-summary.json`, `evidence/e-live-performance-post-exec.json` | Metrics derived from runtime evidence; unavailable metrics explicitly listed in an `unavailable` register with reasons — `Unavailable != Hidden` satisfied verbatim. Post-exec duration evidence: `observed_count: 1→2`, `active: 0`. |

**Journey score: 6 PASS / 1 FAIL (Shutdown).**

---

## 3. E-LIVE Findings Carried Forward

The following live findings are recorded in `AL5-WP1-RISK-REGISTER.md`:

| ID | Finding | Severity |
|----|---------|----------|
| R-01 | `sutarti stop` proxy misroute — shutdown journey broken | HIGH |
| R-02 | `/api/shutdown` state-only; process never terminates | HIGH |
| R-03 | Runtime-mediated `sutarti exec` persists no trace artefact (CLI-direct `chord run` does) | HIGH |
| R-04 | `/api/health` `active_executions` accumulates across completed executions | MEDIUM |
| R-05 | Registry CLI exits 0 on 501 truthful-absence payloads | MEDIUM |
| R-07 | Presence renders stale `initializing` health state | MEDIUM |
| R-14 | `--endpoint` accepted only as global flag; docs examples place it after the subcommand | LOW |
| R-15 | Operator-seeded `admin.pass` with trailing newline fails bcrypt verification silently | LOW |

---

## Provenance

- Commission: `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AL5-WP1-COMMISSION-01.md`
- Raw captures: `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/evidence/`
- Companion records: `AL5-WP1-OPERATOR-JOURNEYS.md`, `AL5-WP1-RISK-REGISTER.md`
