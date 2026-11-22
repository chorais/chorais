# ECOS-F:6:4 D-6 — CP-3 Evidence Consolidation Report

Execution deliverable, produced under the ECOS-F:6:4 commission (S-6).
Populates and reconciles evidence destinations for CP3-C1..C8 using
actual implementation artefacts, per the ECOS-F:6:0 D-7 planning
matrix. Consolidation only: **no certification is executed here** —
CP-3 execution (including fresh re-execution of the floors and the
restart chain) remains the ECOS-F:6:5 obligation. Submitted for the
ECOS-F:6:4 Disposition Review; no self-acceptance occurs.

---

# 1. Standing Rules Restated (from ECOS-F:6:0 D-7 §1)

Executed once over the complete population, no sampling; every
component PASS; CP-1/CP-2 standing floors; discovery-only authority;
fresh execution only — **no prior result reused without
re-verification**.

# 2. Consolidation Matrix

| ID | Component | Evidence consolidated by ECOS-F:6:4 | Destination | State |
|---|---|---|---|---|
| CP3-C1 | Discovery & query realisation completeness | Per-surface realisation inventory confirmed live: B8-1..B8-4, B8-7 via corpus estate (D-1 §4); Q9-1..Q9-14 via corpus estate (D-2 §4); invocation-surface realisation (INV-1 query command, INV-2 discovery) carried from 6:1/6:2/6:3 acceptances | CP-3 determination → ECOS-F:6 closure evidence | CONSOLIDATED |
| CP3-C2 | Semantic correctness | 89 fail-closed/dark fixtures with rule identity (D-1 §4.1, D-2 §4.5, D-4); outcome-vs-model comparison per IA-04 row (D-3 §2); clause-level fresh re-execution remains CP-3's obligation | CP-3 determination | CONSOLIDATED (fresh execution outstanding) |
| CP3-C3 | Behaviour corpus expansion | 90-fixture corpus estate (28 discovery + 62 query) with orphan-free indexes; **estate-location reconciliation**: planned at `tests/fixtures/generated/behaviour/`, realised at `tests/fixtures/{discovery,query}/` under WP-04/GE-1 discipline (D-1 §1, D-2 §1); Rule → Code → Test → Fixture → Outcome traceability in D-3 | CP-3 determination | CONSOLIDATED (location reconciliation requires disposition) |
| CP3-C4 | Layer-boundary integrity | Layer-1 and Register Revision 11 byte-stability: `registergen -verify` PASS (empty diff), `behaviourgen -verify` PASS (0 orphans); §11 non-mutation evidenced per-fixture by the population invariant (D-3 §2 §11 row); no governance/semantic authority introduced (no production-code change this unit — C-10) | CP-3 determination | CONSOLIDATED (byte-stability re-verification at CP-3 remains) |
| CP3-C5 | Structural floor revalidation | Floors verified passing this unit (D-7 §2: CP-1 PASS, 1293/1293 tests) — **fresh re-execution at CP-3 remains CP-3's own obligation; no result reuse** | CP-3 determination | PREPARED — re-execution outstanding |
| CP3-C6 | Persistence, provider and restart stability | Three-provider corpus equivalence (D-5 §1); SD-1 chain 3×7 phases PASS (D-5 §2); four compare phases AGREE ×3 pairs (D-5 §3); R-1 SATISFIED (D-5 §4) — **fresh chain re-execution at CP-3 remains CP-3's obligation** | CP-3 determination | CONSOLIDATED (fresh re-execution outstanding) |
| CP3-C7 | Runtime-governance evidence | Trust Never Cached (`TR-EVAL-AT-USE` asserted per evaluated outcome; 6:3 no-cache tests unchanged); Visibility Evaluated At Access (`VIS-EVAL-AT-ACCESS` asserted; both denial forms covered — D-4 cat.3); no grant paths (proposal-detected trust resolution only — OBS-6:3-C adopted); non-mutation via population invariant | CP-3 determination | CONSOLIDATED |
| CP3-C8 | Closing repository truth | Repository-truth conformance verified this unit (D-7 §4): every implementation claim maps to executable code/tests/fixtures/results; documentation never implementation; shadow-implementation posture unchanged from 6:3 acceptance | ECOS-F:6 closure determination | PREPARED — closing inspection is CP-3's obligation |

# 3. Explicit Non-Reuse Statement

All floors, chains and gates recorded in D-7 were executed fresh during
ECOS-F:6:4 and are offered as **consolidated evidence**, not as
pre-executed CP-3 results. CP-3 execution shall re-run its battery
fresh per the standing rules; nothing in this work unit discharges
that obligation.

# 4. Completeness Statement

All eight CP-3 components possess consolidated evidence destinations
with sources identified; CP3-C5/C6 re-execution and the CP3-C8 closing
inspection remain explicitly, visibly outstanding for ECOS-F:6:5 —
nothing implicit.

End of D-6.
