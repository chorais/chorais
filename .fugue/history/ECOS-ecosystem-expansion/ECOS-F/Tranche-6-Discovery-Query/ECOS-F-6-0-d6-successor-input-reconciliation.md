# ECOS-F:6:0 D-6 — Successor Input Reconciliation

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-6). Reconciles SI-1..SI-6 (from
`Tranche-5-Behaviour-Invariants/SUCCESSOR_INPUTS.md`, incorporated by
the approved charter §Successor Inputs Incorporation) against the
execution model established by this work unit. Nothing remains
implicit; every inherited obligation receives a destination. No
implementation performed. Submitted for the ECOS-F:6:0 Disposition
Review; no self-acceptance occurs.

---

# 1. Reconciliation Matrix

## SI-1 — Production Invocation Surface (OBS-V01-A inheritance)

```text
Inherited statement: behaviours B-2..B-7, B-12 and X-12 exist as
executable runtime code exercised by tests and the behavioural corpus
runtime gate (class-complete), but the production invocation surface
is not wired; cmd/lattice remains the declared placeholder; successor
work must account for the invocation-surface gap before designing
runtime consumption.
```

| Disposition element | Destination |
|---|---|
| Gap accounting | D-4 (Invocation Surface Definition) — the gap is explicitly positioned: INV-1 (discovery/query portion of `cmd/lattice`) and INV-2 (internal runtime API) are the owned entry points; consumed behaviours identified with their realised surfaces |
| Scope of wiring authorised here | Only what M-4 requires (visibility-gated discovery, trust posture, semantic evaluation, discovery-record persistence) — nothing beyond (charter E-2/E-3) |
| Residual ownership | B-2 residual + B-11 → ECOS-F:7 (G-6); B-10 → ECOS-F:8 (G-4); B-13 → ECOS-F:12 (G-8); platform packaging → ECOS-F:10 — ECOS-F:7/8/10/12 ownership preserved (D-4 §5) |
| Status | **DISPOSITIONED** — positioned, not silently resolved (DI-1 satisfied) |

## SI-2 — Kind-Complete Corpus Coverage (OBS-V01-B inheritance)

```text
Inherited statement: corpus is class-complete but not kind-complete
(7 of 23 runtime-declared action kinds); kind-complete coverage is a
certification-quality opportunity, explicitly not a deficiency.
```

| Disposition element | Destination |
|---|---|
| Positioning | Charter §Included — Behavioural Corpus Expansion: optional strengthening, "may be executed if commissioned — not required for CP-3; its absence is not a deficiency" |
| Execution model fit | The runtime declaration architecture (Runtime Action / Runtime Parameters / Runtime Expected Outcome) makes kind expansion a mechanical extension; compatible with discovery/query corpus work |
| Disposition for ECOS-F:6 | **NOT COMMISSIONED by ECOS-F:6:0** (serial commissioning; this is an establishment unit). Candidate for a future corpus work unit if the Authority commissions it. Discovery/query fixtures are mandatory corpus expansion regardless (charter Included) |
| Status | **DISPOSITIONED** — explicitly optional, explicitly not silently omitted (DI-2 satisfied) |

## SI-3 — Recorded Operational Behaviours (OBS-V01-C / R-1 inheritance)

```text
Inherited statement: SD-1 BINDING with the R-1 PostgreSQL-availability
precondition carried; OBS-V01-C (restartcheck sqlite storage-root
precondition) remains recorded fail-closed behaviour.
```

| Disposition element | Destination |
|---|---|
| SD-1 | Binding wherever store read semantics change → D-5 §8 (mandatory re-execution, all three providers, fresh roots/processes) and CP3-C6 planning (D-7) |
| R-1 precondition | Standing verification precondition carried alongside SD-1; status recorded in execution evidence at the implementation and certification units |
| OBS-V01-C | Recorded operational behaviour; no corrective action; the sqlite storage-root precondition remains documented and fail-closed; relevant to CP3-C6 restart evidence |
| Status | **DISPOSITIONED** — recorded (DI-3 satisfied) |

## SI-4 — Design Inputs DI-1..DI-4 / OBS-V-01-A/B/C/F

| Design input | Execution-model positioning | Status |
|---|---|---|
| DI-1 / OBS-V-01-A (invocation-surface inheritance; graph-separation constraints acknowledged/preserved) | Positioned at D-4 (see SI-1 row); graph-separation constraints remain preserved — never altered or reclassified | **CARRIED** |
| DI-2 / OBS-V-01-B (untyped-reference posture; kind-complete opportunity) | Posture preserved; opportunity dispositioned at SI-2 row | **CARRIED** |
| DI-3 / OBS-V-01-C (multiplicity posture; operational behaviour inheritance) | Posture honoured; operational behaviour recorded at SI-3 row | **CARRIED** |
| DI-4 / OBS-V-01-F (generator/store direct-test rule) | BINDING; live trigger identified — enumeration requires `internal/store` modification → direct provider tests mandatory (D-5 §4) | **CARRIED, LIVE** |

All four remain mandatory design inputs at every ECOS-F:6 commission;
they are restated at the tranche-map ECOS-F:6 entry and shall be
re-acknowledged in each future commission act.

## SI-5 — Excluded Behaviour Destinations

| Excluded item | Destination | Execution-model confirmation |
|---|---|---|
| B-8 / B-9 | ECOS-F:6 | Owned — this tranche (now OPEN) |
| B-2 residual + B-11 | ECOS-F:7 (G-6) | Preserved; no wiring (D-4 §5) |
| B-10 | ECOS-F:8 (G-4) | Preserved; no wiring (D-4 §5) |
| B-13 | ECOS-F:12 (G-8) | Preserved; no wiring (D-4 §5) |
| OP-1/OP-2/OP-4/OP-5; general enumeration | ECOS-F:11 | Preserved (D-5 §7) |
| Distributed discovery | ECOS-F:9 (M-7) | Preserved (charter E-5; B8-10) |
| Synaptic IA-09 traversal | No ECOS-F:6 routing | Preserved (charter E-6) |
| Understanding/engram surfaces (IA-05) | ECOS-F:8 | Preserved (charter E-7) |
| Knowledge evolution / record-status grants | ECOS-F:7 (G-3) | Preserved — discovery and query never grant (charter E-8) |

Status: **DISPOSITIONED** — honoured and explicit; AC-10/AC-11
satisfied by construction.

## SI-6 — Methodology and Governance Facts

| Methodology element | Execution-model carriage |
|---|---|
| EBR/FBR executable-behaviour posture (behaviour = code + tests + repository truth) | Governs all future ECOS-F:6 implementation claims (M-4 evidence model) |
| Coverage-gap discipline (Gap → Test → Re-run → Evidence Updated) | Binding for discovery/query corpus work |
| Fresh-execution equivalence | Binding at CP3-C5/CP3-C6 (fresh batteries, fresh roots, no result reuse) |
| Certification under discovery-only authority | Binding at the CP-3 work unit (no implementation, remediation or self-acceptance authority) |
| CP-2 evidence estate as regression baseline | Traceability matrix, corpus index and certification reports are the preservation baseline CP3-C5 verifies |

Status: **DISPOSITIONED** — carried as established practice.

# 2. Completeness Statement

SI-1..SI-6 are reconciled against the execution model; no successor
input remains implicit; every inherited obligation carries an explicit
destination. Nothing was dropped, nothing silently resolved, nothing
re-litigated.

End of D-6.
