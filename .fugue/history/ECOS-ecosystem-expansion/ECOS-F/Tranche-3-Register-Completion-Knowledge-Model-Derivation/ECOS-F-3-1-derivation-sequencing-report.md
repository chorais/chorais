# ECOS-F:3:1 — Derivation Sequencing Report (D-5)

**Work unit:** ECOS-F:3:1 — Register Audit & Derivation Baseline
**Date:** 2026-11-19
**Status:** Sequencing recommendation produced under the audit mandate. Derivation itself requires separate commissioned work units (serial commissioning discipline; tranche DECOR §Constraints).

---

## 1. Sequencing Principles

1. **Dependency order first** — a class is sequenced after the classes its derivation consumes (Dependency Map D1–D11).
2. **Shared-owning-record cohesion** — classes sharing an owning determination are derived in the same work unit or in one fixed order, to keep the derived field surfaces coherent.
3. **Clarification before derivation** — the F-F cohort's architecture-record blocker is resolved inside its own work unit before any field model is written.
4. **Standing pauses are not sequencing gates** — implementation pauses do not delay model derivation (tranche mandate).
5. **No-derivation determinations are sequenced outputs** — CCR-STAGE-40's explicit determination is recorded in the work unit that closes the FABRIC cohort.

## 2. Authoritative Derivation Order

| Order | Cohort | Staging refs | Rationale |
|---|---|---|---|
| 1 | **F-A core: Relationship chain** | S1 → S2 | D1: the aggregate derives from the relationship surface; S1 is the derivation root of the entire dependency graph |
| 2 | **F-A core: Engram → Understanding chain** | S6 → S7 | D2: Understanding Event co-cites ADR-0122 |
| 3 | **F-A understanding cohort** | S4, S5 (after S7) | D3/D4: Perspectives and Lenses are exercised through Understanding Events |
| 4 | **F-A Collection** | S3 | Independent within F-A; benefits from the completed reference-typing precedent of order 1–3 |
| 5 | **F-C Lifecycle & Preservation** | S15, S16 → S17–S23 | S15/S16 (ADR-0136) supply the handling surface consumed by FB-GOVERNANCE-RECORDS (D5); the seven ADR-0137 recovery classes follow as a single-table cohort |
| 6 | **F-B Governance, Trust & Bridge + FABRIC** | S8 (after S15); S41, S42; S9–S11, S12–S14 (after S41/S42); **S40 no-derivation-owed determination** | D5: governance needs lifecycle handling notes; D6/D7: trust and bridge classes carry mesh/federation operational coupling to the FABRIC classes; S40's explicit determination closes the cohort |
| 7 | **F-D Discovery & Exchange + F-E Observation & Health** | S24–S29; S30–S32 | No inbound register dependencies (D-map §4); ADR-0127 shared-owning-record precedent (D8) already exercised by the derived FA-ASSERTION Visibility Classification field |
| 8 | **F-F Evolution, Maturity & Dissonance** | S33–S39 | Sequenced last: architecture-record clarification must be resolved first (blocker), and the maturity/dissonance lineage cites IA-08 (Engram Lifecycle), whose derivation-relevant surface is informed by the completed FA-ENGRAM (S6) model |

**Critical-path classes (AC18):** CCR-STAGE-1 (FA-RELATIONSHIP — root of the derivation graph), CCR-STAGE-6 (FA-ENGRAM — feeds Understanding cohort and informs F-F maturity lineage), CCR-STAGE-15 (FC-LIFECYCLE-STATE-RECORDS — feeds FB-GOVERNANCE-RECORDS), CCR-STAGE-41 (FABRIC-FF-B — feeds the trust/bridge operational cohort).

**High-risk areas (AC19):**

- **Family F-F (S33–S39)** — highest derivation-quality risk: field surface must be reconstructed from architecture records under a clarification determination; risk of elaborating beyond what ACA-09 ratified (D2-2 breach).
- **ADR-0137 recovery cohort (S17–S23)** — seven classes from one responsibility table; risk of table-granularity mismatch (multiple classes per table) producing uneven field coverage.
- **Trust/bridge cohort (S9–S14)** — mesh/federation coupling recorded as deferral text; risk of deriving contract structure that presumes unratified operational surfaces.
- **Cross-family constraint derivation** — collections/relationships may require typed reference targets into other families' classes once derived; typed-target changes regenerate the validator and fixtures (regeneration coupling risk, tranche DECOR).

## 3. Batching

The order above collapses into six natural work-unit batches — see D-6 (Proposed Work Unit Catalogue). Batching follows shared-owning-record and dependency boundaries; no batch crosses an unrecorded dependency edge.

## 4. What This Sequence Supports

Completion of orders 1–8 dispositions all 42 staging refs (34 derivations + 7 clarifications→derivations + 1 explicit no-derivation determination) and discharges IC-1, enabling successor capability work — collection persistence, relationship persistence, discovery, understanding — to proceed from completed specifications rather than staged concepts (tranche SC-4/SC-5).
