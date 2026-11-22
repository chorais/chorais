# ECOS-F:5:R-01 Charter Redraft — D-5
# Work-Unit Structure Proposal (R-6)

## Status

Pre-opening charter deliverable, produced under the ECOS-F:5:R-01
Charter Redraft commission. Documentation only.

---

## Design Basis

The structure mirrors the accepted ECOS-F:4 pattern (preparation unit
→ family cohorts → certification/closure unit) and is built from the
ratified work packages: B-1..B-7 and B-12 (P-01 D-5 ECOS-F:5 scope
column) with G-7 staged as an opening-gate precondition (P-01 D-4
gate list; P-01 D-5 sequencing note 2). Work packages B-8..B-11 and
B-13 remain with their ratified tranches (F:6, F:7, F:8, F:12).

## Proposed Units

### ECOS-F:5:0 — Layer-2 Framework & Corpus Extension Establishment

- **Scope:** layer-2 evaluation framework architecture; semantic
  fixture extension machinery; behaviour-inventory derivation from
  owning ADRs; OBS-V-01-D admission-boundary review (design input);
  X-12 design review (if included per its disposition).
- **Depends on:** charter approval; G-7 discharged; X-12 disposition
  recorded.
- **Acceptance:** framework evidenced; behaviour inventory complete
  and traced to owning ADRs; no behaviour implementation yet.
- **Deliverables:** framework design record; behaviour inventory;
  admission-boundary review note.

### ECOS-F:5:1 — Layer-2 Invariant Engine

- **Scope:** B-1 — the semantic-invariant evaluation engine over the
  recorded invariant corpus; routed enforcement items (OBS-4:3-C,
  OBS-4:4-C, TemporalInstant) absorbed as engine semantics; B-12
  engram non-mutation invariant as an engine invariant.
- **Depends on:** ECOS-F:5:0.
- **Acceptance:** engine operational over the invariant corpus;
  routed items implemented; dark/negative suites PASS; layer-1
  byte-stable (empty-diff regeneration).
- **Deliverables:** engine; semantic fixtures; per-invariant
  evaluation evidence.

### ECOS-F:5:2 — Knowledge-Object Family Behaviours

- **Scope:** B-2 fact-status ladder evaluation semantics (engines
  propose, governance decides); B-3 relationship lifecycle and
  acceptance-state behaviour; B-4 collection membership/boundary/
  split/merge behaviour; B-5 lifecycle state machines (F-C
  semantics realised).
- **Depends on:** ECOS-F:5:1.
- **Acceptance:** per-family behaviour suites PASS incl. negative
  paths; governance boundaries respected (no governance outcome
  granted by evaluation).
- **Deliverables:** behaviour implementations; per-family suites;
  fixtures.

### ECOS-F:5:3 — Trust & Visibility Behaviours

- **Scope:** B-6 trust evaluation — fail-closed at use, event-bound,
  never cached (ADR-0134 D3–D4); B-7 visibility evaluation and
  propagation — evaluation at access, no visibility-path caching
  (ADR-0133); X-12 estate-policy consumption behaviours if included
  per disposition.
- **Depends on:** ECOS-F:5:1 (engine); ECOS-F:5:2 (metadata surfaces
  exercised).
- **Acceptance:** fail-closed and no-cache invariants demonstrated
  under test incl. adversarial paths; evaluation-at-access evidence;
  provider-invariant outcomes.
- **Deliverables:** behaviour implementations; suites; governance-
  boundary evidence.

### ECOS-F:5:4 — Behaviour Corpus Expansion & Conformance

- **Scope:** extension of the conformance corpus with behavioural
  fixtures across all realised behaviours; index integrity; negative
  and dark-path fixture population; regenerable, deterministic
  outputs.
- **Depends on:** ECOS-F:5:1..5:3.
- **Acceptance:** corpus extension complete; index verified; 0
  orphans; regeneration byte-stable; determinism demonstrated.
- **Deliverables:** corpus extension; index; regeneration evidence.

### ECOS-F:5:5 — CP-2 Certification & Closing Truth Inspection

- **Scope:** execution of the full CP-2 boundary (C-1..C-8); closing
  non-sampled repository-truth inspection; reconciliation review;
  closure-readiness package. No implementation authority — findings
  surface, never self-correct.
- **Depends on:** ECOS-F:5:0..5:4.
- **Acceptance:** CP-2 C-1..C-8 all PASS; closing inspection
  complete; M-3 achievement evidenced.
- **Deliverables:** CP-2 certification report; closing truth
  inspection report; M-3 verification; execution record.

## Dependency Sequencing

```text
[Authority acts: charter approval; G-7 discharge; X-12 disposition]
        │
        ▼
ECOS-F:5:0 ──► ECOS-F:5:1 ──► ECOS-F:5:2 ──► ECOS-F:5:3
                    │             │             │
                    └─────────────┴─────────────┘
                                  ▼
                            ECOS-F:5:4 ──► ECOS-F:5:5 ──► M-3 / CP-2
```

Serial commissioning throughout: one authority act per work unit;
recognition is not commission; no work unit self-accepts.

## Milestone Flow

```text
M-2 (achieved, entry state) ──► 5:0..5:4 ──► CP-2 (5:5) ──► M-3
M-3 ──► enables ECOS-F:6 (deps ECOS-F:4 + ECOS-F:5) and
         ECOS-F:7 (deps ECOS-F:5 + ECOS-F:6)
```

## Governance-Gate Acknowledgements (downstream, not F:5 work)

- **G-3** (record-status grant): the FF-family grant exists (ECOS-F
  ACA-09 D-3..D-6, ratified and annotated into ADR-0140 as "the
  record-status grant that ACA-08 gap G-2 required"); any residual
  G-3 disposition is due no later than F:5/F:6 execution per RK-2 —
  an authority act, not F:5 execution work.
- **G-4** (ADR-C01/C02 reconciliation): gates ECOS-F:8, not F:5;
  RK-2 deadline F:5/F:6 execution at latest.
- **G-8** (identity issuance): gates B-13 — ECOS-F:12; not F:5.

## End Of D-5
