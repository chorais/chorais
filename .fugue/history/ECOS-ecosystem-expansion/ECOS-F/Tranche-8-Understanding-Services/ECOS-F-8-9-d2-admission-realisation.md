# ECOS-F:8:9 D-2 — Admission Realisation

> Work unit: **ECOS-F:8:9** (AUTHORITY-ECOS-F-8-9-COMMISSION-01 §5 D-2;
> UUC-1 → REAL-1 admission row).
> Status: **IMPLEMENTED — V-1..V-9 EXECUTABLE; F-1..F-12 DEMONSTRATED
> FAIL-CLOSED.**

## 1. What was realised

Executable implementation of the accepted admission contract
(ECOS-F:8:1 D-4 §3; validation obligations ECOS-F:8:3 D-2 §3) inside
`internal/understanding/artefact.go` (`Path.Admit`) and
`internal/understanding/admission.go`. The certified pipeline itself —
Construct → Ingest → Validate → Arbitrate → Coerce (ADR-0154 D-2),
contract conformance, arbitration, Layer-A authority-trust gate — is
consumed **unchanged** inside the provider (`fs.Provider.Persist` wraps
`admission.Pipeline{Arbitration, AuthorityTrustGate: authoritytrust.AdmitGate}`).
Every class check is a typed pre-admission/coerce-posture stage attached
to the canonical stage names; no stage was altered, added or reordered.

## 2. Admission sequence (as executed by `Path.Admit`)

1. **Construct posture** — V-1 identity well-formedness
   (`checkIdentity`: namespace exactness, non-empty name/version,
   canonical tuple rendering, record identity present; F-1, FF-8).
2. **Validate posture, in binding order** (`validatePosture`; first
   failure fails typed and loud, classified exactly once at the earliest
   applicable obligation):
   - V-2 carriage floor (PR-1..PR-6 answerability; F-2 FF-9 / F-3 FF-3)
     — `provenance.go` `pr1..pr6`;
   - V-3 reference well-formedness (`checkReferences`; F-4, FF-8);
   - V-4 must-not-travel (`checkMustNotTravel` over every carriage
     surface; F-5, FF-9; INV-8-8);
   - V-5 absence guarantees (`checkAbsenceGuarantees`; F-6, FF-8;
     INV-8-15..8-17, INV-8-26);
   - V-6 lineage obligation (admission-realisable posture per the
     accepted contract: lineage element present, well-formed;
     predecessor matching is use-time, not admission — F-12 split noted
     in the delta register);
   - V-7 source completeness (`pr4Evidence`; F-9, FF-9 — nothing
     describes nothing, :8:1 D-2 §R-C1);
   - V-9 presence (integrity context present; F-11, FF-9).
3. **Certified pipeline (inside the provider)** — construct → ingest →
   validate (generated contract conformance) → arbitrate (duplicate/
   collision, F-7, ET-1 — certified classification, consumed not
   reclassified) → authority (Layer-A gate) → coerce.
4. **Coerce posture** — V-8 round-trip byte-identity of the re-read
   durable record (`roundTrip`; F-10, FF-8) and V-9 verifiability of the
   carried canonical production digest against the coerced record
   (`verifyDigests`; F-11, FF-9; INV-8-22 comparison anchor).

## 3. V-1..V-9 realisation map

| Obligation | Realisation | Failure class |
|---|---|---|
| V-1 identity | `checkIdentity` (identity.go) | F-1, FF-8 |
| V-2 carriage floor | `pr1AuthorityOrigin` (FF-3), `pr2AuthorityDomain`, `pr3Lineage`, `pr5Delegation` (FF-9) | F-2/F-3 |
| V-3 references | `checkReferences` (admission.go) | F-4, FF-8 |
| V-4 must-not-travel | `checkMustNotTravel` + `trustMarkers` scan vocabulary | F-5, FF-9 |
| V-5 absence guarantees | `checkAbsenceGuarantees` + `machineryMarkers` scan vocabulary | F-6, FF-8 |
| V-6 lineage obligation | PR-3 presence + well-formed supersedes lineage (V-3); predecessor matching = use-time | F-8, FF-9 |
| V-7 source completeness | `pr4Evidence` — ≥1 R-C1 source reference | F-9, FF-9 |
| V-8 round-trip identity | `roundTrip` (byte equality, committed vs re-read) | F-10, FF-8 |
| V-9 integrity context | `pr6IntegrityContext` (presence) + `verifyDigests` (verifiability) | F-11, FF-9 |

## 4. F-1..F-12 failure catalogue — demonstrated

Executable negative demonstrations (package test suite,
`understanding_test.go`): F-1 namespace violation (FF-8); F-2 domain and
lineage unanswerable (FF-9); F-3 producing-event unanswerable (FF-3);
F-4 untyped / locator-carrying / discovery-expression reference (FF-8);
F-5 trust content in carriage (FF-9); F-6 machinery in carriage (FF-8);
F-7 duplicate admission (ET-1, certified — also demonstrated live by the
D-9 CLI refusing a second admission of the same identity); F-9 zero
source references (FF-9); F-11 carried-but-uncomputed digest (FF-9).
F-10 (round-trip divergence) and F-12 (replay-input unpinable → FM-1)
are realised in code (`roundTrip`; `Replay` P-1) and are exercised
structurally; F-10's byte-divergence path cannot be reached without
corrupting the certified persistence path itself (by design).

All failures: typed, fail closed, conditions-never-records, **denials
persist nothing** (INV-8-13). No new failure class was introduced; every
class maps into the canonical failure registry FR-CAN-1.

## 5. Digest mechanism (PR-6 realisation choice)

`ComputeDigest` = SHA-256 (hex) over the canonical YAML rendering of the
digest-input surface — all 18 semantic fields, excluding the digest field
itself (self-reference) and `Metadata` (operational, non-semantic,
ADR-0140 D-2). Deterministic: `yaml.v3` renders map keys sorted.
Provider-independent (CP4-C6). Change-detectability requirement
(ADR-0157 D-4) satisfied; the requirement is never a mechanism — this is
the realised choice, recorded in the delta register.

## 6. Success condition

V-1..V-9 satisfied by admitted artefacts: demonstrated (AC-8-9-3;
test suite and live D-9 demonstration).

*End of D-2.*
