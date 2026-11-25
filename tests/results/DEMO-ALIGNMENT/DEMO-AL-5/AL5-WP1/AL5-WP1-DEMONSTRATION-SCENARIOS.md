# AL5-WP1-DEMONSTRATION-SCENARIOS — Canonical Scenario Validation

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01 (§5 DS-1..DS-6)
**Controls:** DA-P1 · AL3-P6 · AL3-P7 · AL3-P12 · AL3-P13
**Status:** COMPLETE

---

Each commissioned scenario was executed and dispositioned. Evidence files live
under `evidence/`. "Executed" means actually run during this validation under
FM-M7 — no scenario is asserted without a capture.

---

## DS-1 — Operator Startup Journey — EXECUTED, PASS

Full startup → health → authentication → status sequence performed live.
Startup, health, governed auth and CLI login all succeeded without
undocumented intervention.

Evidence: `e-live-1-health.json`, `e-live-3-token-issued.json`,
`e-live-3-cli-login.txt`, `e-live-3-cli-status.txt`.

## DS-2 — Chord Authoring and Execution — EXECUTED, PASS

| Command | Exit | Evidence |
|---------|------|----------|
| `chord visualise examples/chord/basic.chord` | 0 | `e-cli-visualise-basic.txt` — mermaid plan, labelled "plan only, not an execution record" (AL:2 truthful labelling honoured) |
| `chord test examples/chord/basic.chord` | 0 | `e-cli-test-basic.txt` — full pipeline incl. replay hash; golden absence reported truthfully as warning |
| `chord run examples/chord/basic.chord` | 0 | `e-cli-run-basic.txt` — completed AND persisted 11.7 KB `chord_run_trace` artefact to `outputs/traces/` |
| `chord lint` | 0 | `e-cli-lint-basic.txt` |
| `chord fmt` (on /tmp copy) | 0 | `e-cli-fmt.txt` — output already canonical |
| `chord explain` | 0 | `e-cli-explain-basic.txt` |
| `chord inspect {scena,ir,effective-ir,assembly}` | 0 ×4 | `e-cli-inspect-*.txt` |
| `chord inheritance {scena,assembly}` | 0 ×2 | `e-cli-inheritance-*.txt` |

Chorais cognition: `cognition run "…"` succeeded with default persona
`analyst@1.0.0`, produced a real delegation response envelope and persisted a
111,520-byte `cognition_run_trace` artefact (`e-cli-cognition-run-default.txt`;
`outputs/traces/a3acf54f-….json`). Variance: `cognition inspect personas`
reports 0 entries while the persona executes (R-06).

## DS-3 — Registry and Fabric Visibility — EXECUTED, PASS

- `GET /api/registry/inspect`, `/api/registry/distributed` → 200 live registry
  evidence (`e-live-registry-inspect.json`, `e-live-registry-distributed.json`).
- `GET /api/mesh/topology` → truthful single-node topology; `edges_absent_reason:
  "no routing-edge producer exists at runtime; edges are never invented"`;
  `topology_authority: SutartiRuntime` (`e-live-mesh-topology.json`).
- `sutarti registry snapshot` works; `export`/`merge` are governed 501
  truthful-absence (`e-cli-registry-snapshot.txt`, `e-cli-registry-export.txt`,
  `e-cli-registry-merge.txt`).

## DS-4 — Telemetry and Performance Review — EXECUTED, PASS

`e-live-telemetry-summary.json`, `e-live-performance-summary.json`,
`e-live-telemetry-post-exec.json`, `e-live-performance-post-exec.json`.
Both surfaces fully evidence-derived with explicit unavailable registers.

## DS-5 — Authority & Governance Exercise — EXECUTED, PASS

- 401 denial paths, governed token issue, RBAC role resolution live
  (`e-live-3-*.txt/json`).
- `GET /api/security/policy` → 200, 6.7 KB effective policy as configuration
  evidence (`e-live-security-policy.json`).
- `GET /api/governance/index` → 200; corpus total 2,194 records; truthfulness
  rules T-1..T-5 declared on-surface; read-only visibility class
  (`e-live-governance-index.json`).
- `GET /api/provenance/traces` → 200; 151-trace corpus rendered verbatim
  (`e-live-provenance-traces-full.json`).

## DS-6 — Lattice / Distributed Fabric Story — PARTIALLY EXECUTABLE

- Mesh topology surface validated live and truthful (single-node standalone;
  edges truthfully absent) — demonstrable.
- Full multi-node distributed demonstration requires mesh peers; none were
  commissioned or available in the validation environment. The fabric test
  suite (`test_sutarti_fabric_surface_al4wp4.py`, 30 tests) passes and
  provides offline fabric-surface evidence.
- Presence SPA rendering of the distributed story was validated at build
  level (E-BUILD) only; browser-level e2e remains infra-dependent
  (see `AL5-WP1-RISK-REGISTER.md` R-11).

Disposition: **PARTIAL — distributed story demonstrable as truthful
single-node topology; multi-peer demonstration is a successor scenario.**

## External-Dependency Disposition

`examples/demo/` (six-beat ALPHA-DEMO kit) and `examples/chord/sky_blue.chord`
declare an external Ollama provider (`192.168.68.86:11434`). Per the
validation plan's offline containment rule these were **not executed**; they
are dispositioned as external-dependency scenarios for a networked
demonstration environment, not validation failures.

## Provenance

- Raw captures: `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/evidence/`
- Journeys: `AL5-WP1-OPERATOR-JOURNEYS.md`
- Narrative cross-check: `AL5-WP1-NARRATIVE-REVIEW.md`
