# DPI-WP-1 — Completion Evidence Package

**Programme:** DEMO-ALIGNMENT
**Work Package:** DPI-WP-1 — Demonstration Provenance Integrity (Governance & Provenance Surface)
**Authority Basis:** DPI-WP-1-COMMISSION-01
**Date:** 2026-11-24
**Status:** COMPLETE (FM-M7 delegated acceptance; no exception triggers fired)

---

## 1. Deliverables Register

| Commission Requirement | Deliverable | Location |
|---|---|---|
| DPI-W1 Governance Inventory | `DPI-GOVERNANCE-INVENTORY.md` | `tests/results/DEMO-ALIGNMENT/DPI-WP-1/` |
| DPI-W2 Trace Inventory | `DPI-PROVENANCE-INVENTORY.md` | `tests/results/DEMO-ALIGNMENT/DPI-WP-1/` |
| DPI-W3 Surface Design | `DPI-SURFACE-DESIGN.md` | `tests/results/DEMO-ALIGNMENT/DPI-WP-1/` |
| DPI-W4 Evidence Mapping | `DPI-EVIDENCE-MAP.md` (+ served as data at `GET /api/governance/evidence-map`) | `tests/results/DEMO-ALIGNMENT/DPI-WP-1/` |
| DPI-W5 Implementation & Verification | `DPI-IMPLEMENTATION-EVIDENCE.md` | `tests/results/DEMO-ALIGNMENT/DPI-WP-1/` |
| Session record | `session-log.md` (§1 commission receipt, §2–§6 execution records) | `.fugue/history/DEMO-ALIGNMENT/DPI-WP-1/` |
| Completion package | `DPI-WP-1-EVIDENCE.md`, `DPI-WP-1-ACCEPTANCE.md`, `DPI-WP-1-CLOSURE-BRIEF.md` | `tests/results/DEMO-ALIGNMENT/DPI-WP-1/` |

## 2. Implementation Register

| Artefact | Change |
|---|---|
| `sutarti/web/governance.py` | NEW — read-only governance/provenance visibility module (`GovernanceSurface`, `EVIDENCE_CHAINS`, `evidence_map`, `SURFACE_METADATA`). |
| `sutarti/web/api.py` | Six DPI routes mounted in `create_sutarti_api` (+ `governance_dir` parameter); structured 404s. |
| `sutarti/web/authorisation.py` | Six `ROUTE_PERMISSIONS` READ entries (published at `GET /api/security/policy`). |
| `presence/src/routes/personas/+page.svelte` | DPI-D tagline aligned to evidence (DPI-AC-7). |
| `chorais/web/static/**` | Presence build regenerated (by-design, disclosed, E-4 precedent). |
| `tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py` | NEW — 30-test verification suite; DPI-AC names asserted by name. |

## 3. Verification Register

| Run | Command / Runner | Result | Evidence |
|---|---|---|---|
| DPI suite | `chord-test-all --pattern "*test_sutarti_dpi*.py"` | 30/30 PASS | `DPI-test-output.txt` |
| Inherited invariants | pytest direct (`test_sutarti_operator_authorisation_x146.py`, `test_sutarti_p6_surface_truthfulness_x146.py`) | 35/35 PASS | `DPI-inherited-invariants-output.txt` |
| Live corpus serving | dev-session probes against real `.fugue` + `outputs/traces` | verbatim records served; 129/129 traces indexed; all 6 chain authority legs resolved | W5 §2.3 |
| Immutability survey | git status + suite `TestHistoricalIntegrity` | no pre-existing `.fugue/history/**` file modified or deleted | this package §4 |

Runner note: `chord-test-all` enforces a 30s per-file timeout; the
inherited invariant file runs ~42s, so its evidence is recorded via
pytest direct invocation. The DPI suite passes under both runners.

## 4. Immutability Attestation (DPI-AC-6)

- The only additions under `.fugue/` are this work package's own
  append-only records: `.fugue/history/DEMO-ALIGNMENT/DPI-WP-1/`.
- No pre-existing file under `.fugue/history/**` was modified, renamed,
  or deleted. No file under `outputs/` was modified.
- The suite enforces this at runtime: corpus byte digests are unchanged
  across every served endpoint (`TestHistoricalIntegrity`).

## 5. Governance Estate Additions

```text
.fugue/history/DEMO-ALIGNMENT/DPI-WP-1/
├── session-log.md            (§1 receipt + §2–§6 execution records)
tests/results/DEMO-ALIGNMENT/DPI-WP-1/
├── DPI-GOVERNANCE-INVENTORY.md
├── DPI-PROVENANCE-INVENTORY.md
├── DPI-SURFACE-DESIGN.md
├── DPI-EVIDENCE-MAP.md
├── DPI-IMPLEMENTATION-EVIDENCE.md
├── DPI-test-output.txt
├── DPI-inherited-invariants-output.txt
├── DPI-WP-1-EVIDENCE.md      (this record)
├── DPI-WP-1-ACCEPTANCE.md
└── DPI-WP-1-CLOSURE-BRIEF.md
```

---

**END OF EVIDENCE PACKAGE**
