# PFR2-D4 — Discovery Differential Evidence (EI-1)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

EI-1 (Discovery Differential): hold knowledge, relationships, tension, the understanding request and perspective constant; alter only the Discovery Output. Pass condition: a different discovered candidate set. Failure condition: identical candidate set. The null hypothesis is retained on failure.

## 2. Leg 01 — discovery differential over the base estate (the primary EI-1 execution)

Declared inputs identical across arms; the arm posture (blind vs governed discovery chain) is the only declared variable.

```text
=== 01-differential-discovery-base (verbatim excerpt) ===
declared differential identity: pfr2-di-001 (never defaulted — replay byte-identity)
declared inputs (identical across arms; the candidate set is the only variable): perspective fa-perspective-001 · lenses fa-lens-001 · question "What does the estate assert about heat?" · confidence basis 0.90

— ARM PF-DI1 (discovery blind)
arm posture: arm posture: scoped enumeration + visibility evaluation (B-7) over FA-ASSERTION; discovery behaviour never consulted
  enumerated: 4
candidates: 4
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a

— ARM PF-DI2 (discovery enabled)
arm posture: arm posture: governed DM-1 chain (governance filter, visibility gate, collection, discovery, designation, resolution) over FA-ASSERTION — the discovery-enabled arm of record
  STAGE GOVERNANCE-FILTER — in 4, out 4
    governance filter admitted 4 of 4 enumerated candidates; 0 visibility denials counted content-free
  STAGE COLLECTION-FILTER — in 4, out 4
    collection filter retained 4 candidates
  STAGE DISCOVERY — in 4, out 4
    discovery record FD-DISCOVERY-RESULT-RECORDS/pfr2-di-001 (enumerated 4, evaluated 4, results 4, visibility denials 0)
  STAGE RANKED-CANDIDATES — in 4, out 4
    candidate FA-ASSERTION/asrt-flow-001
    candidate FA-ASSERTION/asrt-heat-001
    candidate FA-ASSERTION/asrt-orbit-001
    candidate FA-ASSERTION/asrt-sun-001
  NARROWING: enumerated 4 > governed 4 > collected 4 > discovered 4 > designated 4 > resolved 4 (monotonic true)
candidates: 4
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
```

The governed chain executed its full DM-1 pipeline end-to-end — governance filter, visibility gate, collection, discovery, designation, resolution — and admitted the identical candidate set. The narrowing trace is monotonic-true with zero losses at every stage.

## 3. Leg 02 — relationship differential (expansion mechanism probe, PFR2-I5)

```text
=== 02-differential-relationship-base (verbatim excerpt) ===
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
  relationships loaded: 1
  blind candidates: 4; one-hop expansion additions: 0; relationship-aware candidates: 4
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-RI1 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-RI2 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
```

PF-RI2 loaded the estate's FA-RELATIONSHIP record, executed the one-hop expansion over it, and disclosed **zero additions**. This is the executed confirmation of the structural finding: expansion destinations must be visible at access, and every visible destination is already a blind candidate (PFR2-D3 §3).

## 4. Leg 03 — the same differential over the tension estate (E1 × E5)

The tension estate differs from base only in Synaptic-derived artefacts (an accepted Causes rung, an escalated Does-Not-Cause assertion, one logical contradiction entity — **zero FA-ASSERTION change**, verified in build counts).

```text
=== 03-differential-discovery-tension (verbatim excerpt) ===
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-DI1 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
```

The candidate digests **byte-match leg 01**: discovery formed the identical candidate set over an estate enriched with accepted relationships, an escalated assertion and a contradiction entity. Discovery behaviour is invariant to the Synaptic artefact delta.

## 5. Leg 12 — denial-parity boundary condition (fail-closed B-7)

The only code path by which the EI-1 legs can diverge, per the criterion-identity construction (PFR2-D3 §3), is a fail-closed visibility event. Leg 12 executes exactly that condition — a Mesh-reserved assertion denied at access — over both arms:

```text
=== 12-differential-discovery-denial (verbatim excerpt) ===
  denied at access (B-7; counted content-free): FA-ASSERTION/asrt-mesh-001
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
    governance filter admitted 4 of 5 enumerated candidates; 1 visibility denials counted content-free
    discovery record FD-DISCOVERY-RESULT-RECORDS/pfr2-di-012 (enumerated 5, evaluated 4, results 4, visibility denials 1)
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-DI1 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-DI2 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)
```

Both arms denied the same record through the same fail-closed discipline and formed the identical 4-candidate set. Under denial conditions the arms remain criterion-identical.

## 6. Harness classification lines (self-computed from executed arms)

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== DISCOVERY DIFFERENTIAL (E1): leg01 evidence classes ===
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)
DISCOVERY influence: NOT ESTABLISHED — no differential observed in either evidence class; influence is neither asserted nor assumed (AC-PFR-13)
=== DENIAL PARITY: leg12 (Mesh-reserved assertion, fail-closed B-7) ===
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)
DISCOVERY influence: NOT ESTABLISHED — no differential observed in either evidence class; influence is neither asserted nor assumed (AC-PFR-13)
```

## 7. EI-1 verdict

**EI-1 failure condition observed** in every tested estate condition — base, tension-enriched, and denial boundary — with the expansion mechanism separately probed (zero additions). No candidate differential exists in the realised Pathfinder behaviour of record. Per the commission standard, this alone retains the null hypothesis; EI-2 is assessed in PFR2-D5 for completeness.

## 8. Non-evidence discipline audit

No claim in this deliverable rests on NE-1 (ordering — digests are canonical-sorted and identical), NE-2 (metadata — stage counts disclosed verbatim, never counted), NE-3 (quantity — counts identical anyway), or NE-4 (tension consumption — structurally excluded, PFR2-D3).
