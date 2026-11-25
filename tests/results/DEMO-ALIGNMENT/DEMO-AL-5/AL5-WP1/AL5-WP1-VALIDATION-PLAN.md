# AL5-WP1 — Validation Plan

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01 (verbatim `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AL5-WP1-COMMISSION-01.md`; initial commission AD-DEMO-AL5-OPEN-01 Part III)
**Controls:** DA-P1 Truthfulness; AL3-P6 / AL3-P7 / AL3-P12 / AL3-P13
**Authority Model:** FM-M7 — plan executed under delegated authority; "Record First, Fix Second"
**Status:** EXECUTED (this document records the plan as executed; acceptance is evaluated in `AL5-WP1-ACCEPTANCE.md`)

---

## 1. Validation Question

Does the demonstrated estate reflect the actual estate — `Narrative =
Demonstration = Runtime Reality` — under operator-led execution, with every
claim traceable to runtime state, recorded evidence or an authority record?

## 2. Entry Baseline (SI-1)

- AL:3 runtime-alignment baseline: 68 capabilities (41 ALIGNED / 17 PARTIAL /
  8 MISALIGNED / 2 UNKNOWN), runtime map, 27-risk register
  (`tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-1/`).
- AL:3 correction + completion records (WP-2, WP-3): identity plane governed;
  truthful-unknown conventions; governed CLI token mechanism (Stream A);
  chord run evidence parity (Stream B); AL4 presentation consumers (Stream C).
- Programme baselines: telemetry (AL4-WP-1), fabric (AL4-WP-4), performance
  (AL4-WP-5), governance & provenance (DPI-WP-1), narrative register (AL:2).

## 3. Validation Method

Evidence classes (all captured under `evidence/` beside this plan):

| Class | Method | Surfaces |
|---|---|---|
| E-LIVE | Hermetic live runtime: `sutarti start` with redirected `HOME` + `SUTARTI_*` env overrides (no writes to real `~/.chorais` / `~/.sutarti`), requests captured verbatim | governed REST surfaces, auth plane |
| E-CLI | Real CLI executions captured verbatim (stdout/stderr/exit codes) | chord, sutarti, chorais CLI |
| E-TEST | Test-suite runs captured verbatim | invariant families (below) |
| E-BUILD | presence production build | presentation estate |
| E-STATIC | Static cross-check of narrative claims against observed behaviour (docs vs E-LIVE/E-CLI outputs) | Stream C |

Discovery inputs (read-only, executor-recorded): serving-origin mechanics
(`sutarti/cli/main.py:515-627`, `sutarti/web/api.py`, `sutarti/web/security.py`),
CLI command surface (`chord/cli.py`, `sutarti/cli/main.py`,
`chorais/cli/main.py`, `chord/test_runner/evidence.py`), test estate
(`tests/unit/` families, `presence/package.json`), narrative materials
(`docs/cli/*`, `docs/user/*`, `docs/guides/*`, `examples/demo/README.md`).

## 4. Scenario → Stream Matrix (DS-1..DS-6)

| Scenario | Streams | Method | Validation target |
|---|---|---|---|
| DS-1 Operator Startup Journey | A, B | E-LIVE: server bring-up → health → `sutarti login` → governed reads → `sutarti logout` | single-operator-origin auth; governed token mechanism end-to-end |
| DS-2 Chord Authoring & Execution | A, B, D | E-CLI: `chord visualise` / `test` / `run` on `examples/chord/basic.chord`; `sutarti exec` against live runtime | execution real; run evidence (`chord_run_trace`) persists to `outputs/traces/`; server-side execute path |
| DS-3 Registry & Fabric Visibility | B, D | E-LIVE: `/api/mesh/topology`, `/api/registry/inspect`, `/api/registry/distributed`; truthful-unknown rendering with no mesh peers | topology authority (SutartiRuntime); truthful unknown; registry truthful-absence (501 surfaces) |
| DS-4 Telemetry & Performance Review | B, D | E-LIVE: `/api/telemetry/summary`, `/api/performance/summary`, `/api/observe` before/after real execution | metrics derive from observed runtime activity; unknown where producers absent |
| DS-5 Authority & Governance Exercise | A, B, D | E-LIVE: `/auth/me`, RBAC gating (401/403 paths), `/api/governance/index`, `/api/provenance/traces` (+ trace detail → on-disk artefact cross-check) | WS-3 enforcement; DPI surfaces over `.fugue/` corpus and real trace artefacts |
| DS-6 Lattice / Distributed Fabric Story | D | E-LIVE/E-CLI + disposition | distributed fabric behaviour where technically available; remainder explicitly dispositioned (network-dependent demo kit recorded, not executed) |

Traceability proof (cross-cutting): a chord-run execution → evidence artefact
on disk → visible through `/api/provenance/traces` → governance surface. The
demonstrated chain `Demonstrated → Runtime → Evidence → Provenance` is
exercised, not asserted.

## 5. Test-Suite Evidence Plan (E-TEST)

| Suite | Command (from repo root) | Expected |
|---|---|---|
| AL3-WP-3 invariant suite (200) | `.venv/bin/python -m pytest tests/unit/test_sutarti_operator_authorisation_x146.py tests/unit/test_sutarti_operator_security_x146.py tests/unit/test_auth_rbac_x27.py tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py tests/unit/test_sutarti_fabric_surface_al4wp4.py tests/unit/test_sutarti_telemetry_surface_al4wp1.py tests/unit/test_sutarti_performance_surface_al4wp5.py tests/unit/test_sutarti_p6_surface_truthfulness_x146.py tests/unit/test_sutarti_cli_token_mechanism_al3wp3.py tests/unit/test_chord_run_evidence_al3wp3.py` | 200 passed |
| Chord fastlane determinism (7) | `.venv/bin/python -m pytest tests/fastlane/cli_unification/test_cli_unification_fastlane.py` | 7 passed |
| Operator live + truthfulness (80) | `.venv/bin/python -m pytest tests/unit/test_alpha_demo_02_operator_live.py tests/unit/test_sutarti_fabric_surface_al4wp4.py tests/unit/test_sutarti_performance_surface_al4wp5.py tests/unit/test_sutarti_p6_surface_truthfulness_x146.py` | 80 passed |
| HITL-2 websocket estate (17) | `.venv/bin/python -m pytest tests/test_hitl_2_presence_websockets.py` | 17 passed (archived WS estate disposition) |
| Presence build | `npm run build` in `presence/` | exit 0 |

Out of scope for live execution (dispositioned, not silently skipped): presence
Playwright e2e (infrastructure-dependent: requires browsers + built/served
bundle — disposition recorded in risk register); `examples/demo/` kit beats
requiring external Ollama at `192.168.68.86:11434` (network-dependent; DP-7
boundary — dispositioned as demonstration-environment dependency).

## 6. Execution Order

```text
1. E-LIVE session: hermetic server up → DS-1 auth journey → DS-3/DS-4/DS-5
   governed reads (pre-execution state) → DS-2 server-side exec via CLI
   → DS-4 post-execution telemetry/performance → DS-5 provenance cross-check
   → server down. All requests/responses captured verbatim.
2. E-CLI: chord authoring surface (visualise/test/run/lint/explain/inspect/
   inheritance) + chorais cognition deterministic journey (trace artefact).
3. E-TEST: invariant suites + fastlane + HITL-2.
4. E-BUILD: presence production build.
5. E-STATIC: narrative cross-check (docs claims vs captured behaviour).
6. Deliverables: journeys, scenarios, evidence, narrative review, risk
   register, confidence assessment, acceptance, completion.
```

## 7. Rules of Engagement

- No implementation changes. Gaps are **recorded** in the risk register with
  disposition; fixes require separate authority ("Record First, Fix Second").
- No fabricated evidence: every claim in the deliverables cites a captured
  artefact under `evidence/` or a verifiable on-disk state.
- Unknown is a valid outcome and is recorded as such.
- No deletion; no archive action; capability non-regression monitored via
  AC-11 (test suites passing = baseline held).
- Hermetic containment: live runs use redirected `HOME` and `SUTARTI_*` env
  overrides; the only intentional repo writes are chord-run/cognition trace
  artefacts into `outputs/traces/` (additive runtime evidence, the substance
  of DS-2) and this evidence bundle.

## 8. Known Pre-Existing Items Carried Into Validation

- `sutarti/cli/client.py:35` recursive `_error_payload` fallback (latent
  error-path bug; flagged during discovery; recorded, not fixed).
- Default cognition persona `analyst@1.0.0` offline resolution unverified —
  the plan pins a stdlib persona if needed after `chorais cognition inspect personas`.
- Presence Playwright e2e + demo-kit Ollama dependency: environment-dependent,
  dispositioned (§5).

## 9. Success Statement

The validation is successful when the executor can state, with captured
evidence, exactly which demonstration journeys complete, which do not, and
why — independent of whether every scenario passes (commission §12).
