# ECOS-F:6:4 D-8 — Execution Record & Recommendations

Execution deliverable, produced under the ECOS-F:6:4 commission
(D-8). Records the execution, the acceptance-criteria assessment, the
exclusion posture, observations requiring Authority disposition, and
recommendations. Submitted for the ECOS-F:6:4 Disposition Review; no
self-acceptance occurs.

---

# 1. Execution Record

- **Corpus estate built (90 fixtures + 10 seeds + 2 indexes):**
  discovery 28 fixtures / 2 seeds (`tests/fixtures/discovery/`); query
  62 fixtures / 8 seeds (`tests/fixtures/query/`). Hand-authored,
  deliberately outside `tests/fixtures/generated/` (WP-04/GE-1) —
  planning reconciliation vs ECOS-F:6:0 D-7 CP3-C3 recorded in D-1 §1
  and D-2 §1.
- **Runners added:** `internal/discovery/corpus_test.go` (3 gates),
  `internal/query/corpus_test.go` (4 gates). All gates PASS; query
  gates passed on first calibration with no relaxed expectation.
- **Population-invariant design note:** the invariant snapshots the
  **same store** after seeding and before execution, then re-snapshots
  after execution. An earlier store-0-vs-execution-store sketch was
  corrected before submission (seeded fixtures legitimately populate
  knowledge classes); the shipped design is the same-store form.
- **IA-04 traceability:** §1–§18 complete, clause → behaviour → code →
  test → fixture → outcome → CP-3 component (D-3).
- **SD-1 restart chain re-executed fresh:** 3 providers × 7 phases
  PASS; 4 compare phases AGREE ×3 pairs; R-1 SATISFIED (D-5).
- **Battery:** build/vet PASS; `go test ./...` 1293/1293; registergen
  `-verify` PASS; behaviourgen `-verify` PASS (0 orphans); CP-1 PASS
  (D-7 §2).
- **Scope discipline:** no production code modified (C-10); new Go
  limited to the two corpus runners; no fixture placed inside
  `tests/fixtures/generated/`; ECOS-F:6:5 not commenced (serial
  commissioning).

# 2. Acceptance-Criteria Assessment (AC-1..AC-36)

| Group | Criteria | Assessment |
|---|---|---|
| Corpus | AC-1..AC-5 | SATISFIED — D-1 §7, D-2 §7 (28 + 62 fixtures, no surface omitted, no orphan) |
| Traceability | AC-6..AC-9 | SATISFIED — D-3 (§1–§18 complete; discovery/query traceability in D-1/D-2; every certification claim traced) |
| Coverage | AC-10..AC-16 | SATISFIED — D-1 §6, D-2 §6, D-4 (positive/negative/boundary/dark-path/fail-closed; trust and visibility consumption covered; traceability over percentages, CD-6) |
| Provider & restart | AC-17..AC-22 | SATISFIED — D-5 (three providers certified through the single conformance estate; equivalence, ordering equivalence, restart equivalence demonstrated) |
| Certification preparation | AC-23..AC-30 | SATISFIED — D-6 (CP3-C1..C8 consolidated with explicit destinations; C5/C6 fresh re-execution and C8 closing inspection recorded as CP-3's outstanding obligations, nothing implicit) |
| Preservation | AC-31..AC-35 | SATISFIED — D-7 §2 (CP-1 PASS; CP-2 corpus posture within 1293/1293; Register Revision 11 unchanged; layer-1 unchanged; all thirteen pauses unlifted — none lifted by this unit) |
| Completion | AC-36 | See §4 completion statement |

No acceptance criterion has been identified as unmet.

# 3. Observations for Authority Disposition

## OBS-6:4-A — Vacuous `TestQueryNonMutation` invariant (RECORDED)

`internal/query/query_test.go` `TestQueryNonMutation` (the 6:3 D-2 §11
evidence) enumerates `classScheme` **keys** (URI schemes) rather than
**values** (realised class IDs), so its population-before/after
invariant does not actually span realised records; its non-mutation
assertion is vacuous as written. **Supersession:** the ECOS-F:6:4
corpus population invariant (`TestQueryCorpusConformance`, both
estates) enumerates `classScheme` values across every fixture store
before/after execution and is the operative §11 non-mutation evidence.
C-10 (no existing-test modification) prevented altering the legacy
test in this unit. **Recommendation:** a future work unit should
either correct the legacy test to enumerate class IDs or retire it in
favour of the corpus invariant; recorded here rather than silently
carried.

## OBS-6:4-B — CP3-C3 estate-location reconciliation (RECORDED)

Planned location `tests/fixtures/generated/behaviour/` (6:0 D-7)
realised as `tests/fixtures/{discovery,query}/` under WP-04/GE-1
generated-contract discipline; orphan-freedom preserved via integrity
gates and `behaviourgen -verify`. Recorded in D-1 §1 / D-2 §1 / D-6
CP3-C3 for explicit Authority disposition — not silent drift.

## OBS-6:4-C — Discovery estate governance/semantic pointer fields (RECORDED)

`corpusExpect` in the discovery runner carries three optional pointer
fields (`governance_proposals`, `semantic_violations`,
`semantic_observations`) — nil means unasserted; no fixture declares
them. Added for future proof symmetry with the query runner; no
behaviour implied. Recorded to keep the runner surface transparent.

# 4. Completion Statement Review

The commissioned completion statement required: discovery and query
behaviours possess certification-grade corpus coverage; IA-04
traceability is complete; trust and visibility consumption fully
evidenced; provider, ordering and restart equivalence demonstrated;
CP-3 evidence consolidated across C-1..C-8; repository-truth
inspection confirms implementation claims; CP-1 and CP-2 preserved;
and sufficient evidence for ECOS-F:6:5 CP-3 Certification & Closing
Truth Inspection.

Assessment: **demonstrably true** — per D-1..D-7 and the battery
results; floors preserved; no new behaviour scope invented; no
implementation authority exercised beyond the commission.

# 5. Exclusion Posture

No exclusion violated: no B-8/B-9 behaviour change, no indexing,
pagination, mutation or governance authority; no OP-1/2/4/5 ownership;
no Register Revision 11 or layer-1 modification; no ECOS-F:11 scope
absorbed; no new behaviour scope invented (C-10).

# 6. Recommendations to the Authority

1. Disposition OBS-6:4-A (legacy non-mutation test supersession).
2. Disposition OBS-6:4-B (CP3-C3 estate location reconciliation).
3. Note OBS-6:4-C (runner pointer fields, inert).
4. Commission **ECOS-F:6:5 — CP-3 Certification & Closing Truth
   Inspection** as the next work unit (fresh re-execution of floors,
   chains and the certification battery; closing truth inspection;
   serial commissioning preserved).

# 7. Programme Position (as executed — not an authority determination)

ECOS-F OPEN · ACTIVE-TRANCHE. Active tranche ECOS-F:6 (Discovery &
Query). ECOS-F:6:0..6:3 ACCEPTED & CLOSED under prior authority acts;
ECOS-F:6:4 execution is COMPLETE and submitted for the ECOS-F:6:4
Disposition Review. All thirteen standing pauses remain unlifted.

End of D-8.
