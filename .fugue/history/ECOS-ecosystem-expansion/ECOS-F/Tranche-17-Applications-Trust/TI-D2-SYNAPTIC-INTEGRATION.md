# TI-D2 — Synaptic Integration

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D2 (Synaptic Integration)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the first derivation surface of record:
Relationship Tension, integrated through Synaptic under the Derivation
Without Ownership principle (TDI-D3). Synaptic derives and emits tension;
it does not own, score, redefine or persist the primitive.

## 2. Surface of Record

`internal/synaptic/tension.go` (587 lines), deriving strictly from the
estate the certified admission path produces — never from hand-crafted
estate bytes:

- `TensionDerivationRevision = "tension-derivation-r1"` — pinned to
  `tension.DefaultPolicy().Revision` by test (TDI-D1 revision participation).
- `DeriveRelationshipTensionSignals(st store.Store) ([]tension.TensionSignal, error)`
  — the read-only derivation over the loaded relationship estate.
- `AssessRelationshipTension(st store.Store) ([]tension.TensionAssessment, error)`
  — assesses every derived signal under the policy of record; `NONE`-band
  scopes are withheld from the surfaced output (an assessment of no
  opposing influence is a disclosed absence, not an artefact).
- `relationshipScope` — the scope identity of record: the sorted
  class-qualified participant pair; fewer than two participants is a typed
  failure.
- `storeDigestResolver` — the canonical `DigestResolver` implementation
  (sha256 over the store's raw record bytes); a resolution failure is a
  typed derivation failure, never a silent empty digest.

## 3. Derivation Inputs Realised (TI-4; TDI-D6 accepted set)

| Driver | Derivation |
|---|---|
| `contradiction` | Persisted contradiction entities contribute `contradiction:left` / `contradiction:right` sides; weight = declared severity base (`high` 0.9 / `medium` 0.6 / `low` 0.3) + 0.05 per evidence reference, capped at 1.0. Undeclared severities are typed refusals. |
| `support-opposition-balance` | Every relationship contributes its `balance:affirm` or `balance:oppose` side per the governed vocabulary of record (support family affirms; oppose family and governed negation spellings oppose; neutral and pending-vocabulary types declare no side). |
| `confidence-reversal` | CE-3 lineage: a dormant prior-rung claim versus a revised challenger at or above `ReversalDelta = 0.50`, contributing `reversal:prior` / `reversal:revised` sides per (scope, type, actor). |
| `provenance-divergence` | CE-7 lineage: provenance groups per (scope, type) carrying two or more distinct declared source actors contribute one `provenance:<actor>` side per actor. The actor may never be empty — no provenance is never a side. |

Temporal instability is deliberately **not** a contributor (CE-4 posture):
disjoint declared windows are temporally distinct claims, not opposing
influence (TIT-5).

## 4. Derivation Passes

1. Contradiction entities are resolved into left/right conflict sides.
2. Ordinary records (relationships and lower-rung claim records) contribute
   balance, provenance and reversal contributions.
3. Deduplication and deterministic ordering produce the assessment witness.

Claim identity for deduplication is `lower(type)#sorted-participants` —
participants compare as an unordered set, matching the pipeline's Stage 4
claim semantics.

## 5. Rung Reduction — Scoped to the Provenance Chain

The lifecycle-rung reduction of record (F3-FC1 posture: candidate,
assertion and accepted records of one claim chain are ONE claim at three
rungs; the Accepted rung speaks for the claim) is **scoped to the
provenance chain**: a lower rung reduces only when (a) its declared
confidence equals the accepted rung's confidence AND (b) its declared
source actor equals the accepted claim's actor. The scoped reduction is
recorded beside the accepted-claim confidence of the derivation.

Rationale (disclosed rather than silently corrected): a lower rung carrying
a **divergent declared actor** is a competing provenance declaration over
the claim (the CE-7 posture), never a lifecycle duplicate of it. The
original actor-blind reduction collapsed exactly those competing chains —
CE-7's divergent-actor rungs — and silently destroyed the provenance
divergence driver. Under the scoped reduction: CE-3 is unchanged (same
actor, confidence reversal intact); CE-7 now derives its provenance
contributions (EX-SUN 0.90 / EX-MOON 1.80, drivers
`[contradiction, provenance-divergence, support-opposition-balance]`,
band `CRITICAL`); CE-2 and CE-4 are unchanged. The amendment stays within
revision `r1` because no assessment has yet been accepted by any
disposition; it is disclosed in the session log per evidence discipline.

## 6. Boundaries Preserved

- Derivation is read-only: FA-RELATIONSHIP and FB-GOVERNANCE-RECORDS
  enumerations are byte-identical before and after (TIT-8, TIT-23, TI-R11).
- No governance classification, routing or escalation path reads tension:
  proven behaviourally by the twin-estate battery (TIT-20) — governance
  outcomes over a CRITICAL-derived estate are identical, record for record,
  to outcomes over the identical derivation-free estate.
- Derivation Without Ownership: Synaptic may observe, derive, emit and
  consume; it cannot persist or alter the primitive.

## 7. Evidence

`internal/synaptic/tension_test.go` (810 lines): TIT-4..TIT-8, TIT-13,
TIT-14, TIT-20, TIT-23, TI-R11 plus the vocabulary, severity and scope pins
— all passing (TI-D7).
