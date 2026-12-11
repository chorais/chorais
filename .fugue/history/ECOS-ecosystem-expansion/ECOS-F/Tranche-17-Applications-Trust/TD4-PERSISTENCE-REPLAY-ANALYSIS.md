# TD4 — Persistence and Replay Analysis

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP7 (Persistence Investigation)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Determine whether Tension should be Persisted (P-1), Derived (P-2), Cached
(P-3) or Recreated On Demand (P-4), and establish the replay and recovery
doctrine that follows.

## 2. Determination

**Persistence Doctrine: P-2 Derived — recreated on demand from authoritative
record state. Tension is never a persisted authoritative record. Stored
snapshots of derived tension, where operationally useful, are evidence
artefacts only — never authority.**

This follows the two precedents of record:

- **Repository Index (IDX):** "a derived, non-authoritative, rebuildable
  artefact... The index never becomes a record."
- **Contradiction Entity disclosure:** the estate already labels derived
  first-class analytical artefacts as such ("contradiction entity: derived,
  first-class, both claims retained").

It also honours SYN-TP1's binding conditions: derived and recreatable only;
governance-side registration remains authoritative; data-only proposals
(ADR-0124 D-3).

## 3. Evaluation Against Criteria

| Criterion | Assessment under P-2 |
|---|---|
| **Replay** | Strongest possible. Derivation is a pure function of persisted inputs; replay recomputes the tension byte-stably from the same store state. No replay object depends on a tension record existing. |
| **Recovery** | Strongest possible. Recovery = restore record state; tension self-reconstitutes on next derivation. A lost/corrupted derived snapshot costs nothing authoritative. |
| **Auditability** | Strong. The tension's provenance field carries the full derivation inputs (record references + digests) and the derivation function identity + revision, so *how* a magnitude was produced is always reconstructible. |
| **Determinism** | Required. Derivation functions must be deterministic over declared inputs — the same inputs produce the same magnitude, always. Non-deterministic inputs are invalid derivation inputs (TD5). |
| **Governance burden** | Minimal. Governance reviews records, not derived signals. A tension signal can never be "accepted" — only the underlying opposition can be adjudicated, which resolves the tension as a side effect. |
| **Storage cost** | Zero authoritative cost. Optional materialised snapshots (P-3 caching) are permitted as operational convenience/evidence, carrying no authority and never required for correctness. |

## 4. Why Not the Alternatives

**P-1 Persisted (authoritative record class):** would create a new record
class — not authorised by this act and not warranted by the evidence. It
would also invert resolution: under P-1, tension could persist after the
underlying opposition is adjudicated (the record outliving its cause), or
disappear while the opposition persists. P-2 makes resolution definitionally
state-driven (TD1 §5). A persisted authoritative tension would also need its
own admission, governance and preservation treatment — cost without benefit,
since it is fully recomputable.

**P-3 Cached as primary:** caching is permitted only as a *secondary*
optimisation of P-2 (evidence-grade snapshots). A cache that cannot be
rebuilt is not doctrine.

**P-4 Recreated On Demand (as distinct posture):** subsumed — P-2 *is*
recreation on demand, stated with the derivation-function discipline that
P-4 alone does not require.

## 5. Replay Doctrine

Two replay postures apply, mirroring the ratified two-tier model (DESIGN-04
D-7):

**R1 — Deterministic recompute (the default).** All four operational axes
(Assertion, Relationship, Understanding-state, Governance-state) derive
tension deterministically from record state. Replay = recompute; the result
must be byte-stable for the same inputs and the same derivation revision.
The derivation revision lives in the tension's provenance field, so a
historical magnitude is always explainable against the function version that
produced it.

**R2 — Witnessed disclosure (live provider surfaces only).** The
Understanding axis includes provider-facing tension disclosure
(`provider_llm.go:173`). A live provider's *disclosed* tension is witnessed
evidence (part of the materialised request/response evidence set per
IMPLEMENTATION-04 doctrine), not recomputed content. No provider is required
to be deterministic to participate in R2. Replay object: the witnessed
disclosure as recorded.

## 6. Interaction With Existing Doctrine

- **Replay doctrine (IMPLEMENTATION-04):** unchanged. Tension adds no replay
  obligations to existing fixtures; derived recomputation is additive.
- **Recovery doctrine:** unchanged. Recovery never depends on derived state.
- **Iceberg preservation:** unchanged. Nothing tension-shaped is preserved,
  because nothing authoritative is created. Evidence snapshots, if emitted,
  enter through the certified admission pipeline as records of evidence —
  and would require separate authorisation (not granted here).
- **Governance doctrine:** unchanged (TD6).
- **ADR-0124 D-3 (propose/decide):** preserved. Deriving services may propose
  tension signals data-only.

AC-T5 (persistence doctrine determined): SATISFIED — P-2.
Replay requirements determined: SATISFIED — §5 (feeds ADR-T7 of the ADR).
