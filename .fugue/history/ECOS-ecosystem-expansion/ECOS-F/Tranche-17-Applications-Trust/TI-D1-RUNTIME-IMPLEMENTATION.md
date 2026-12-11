# TI-D1 — Runtime Implementation

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D1 (Runtime Implementation)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the realisation of the Tension primitive runtime
package `internal/tension` exactly as accepted in
TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01 (TDI-PD-1..TDI-PD-5) and
constrained by ADR-0160 and TENSION-DEFINITION-01-DISPOSITION-01. The
package realises the five-contract runtime model of record with no
authoritative persistence, no governance coupling and no record class.

## 2. Package of Record

`internal/tension` — created, standard library only, five files matching
the accepted reference decomposition (TDI-PD-1):

| File | Lines | Content |
|---|---|---|
| `model.go` | 105 | `TensionScore`, `TensionBand`, the five-band taxonomy (`NONE`/`LOW`/`MODERATE`/`HIGH`/`CRITICAL`), `BandFor`, band floor/ceiling combinators |
| `contracts.go` | 127 | `TensionContributor`, `TensionSignal`, `TensionAssessment`, `DigestResolver`, `Policy`, `DefaultPolicy`, `AxisRelationship`, the closed driver set |
| `assessment.go` | 178 | `Assess`, contributor validation, the score function of record, distinct-driver disclosure, deterministic identity derivation |
| `derive.go` | 151 | The closed side namespace, `ValidateSide`, contradiction-side and provenance-only scope detection, side weight-sum resolution, contributor deduplication and deterministic ordering |
| `replay.go` | 93 | `Replay` (R1 Deterministic Recompute) and `Witness` (R2 Witnessed Disclosure) |

No sixth file, no store import, no serialisation layer. The
`DigestResolver` contract keeps the store plane out of the primitive plane:
derivation surfaces resolve content digests; the assessment plane never
retrieves content.

## 3. Runtime Contract of Record (TDI-PD-2)

`TensionAssessment` carries: `Revision` (derivation revision participation),
`Scope`, `Axis`, `Score`, `Band`, `Identity` (deterministic content-scoped
identity), `Contributors` (the complete derivation witness, deduplicated and
deterministically ordered) and `Drivers` (distinct drivers, sorted). No
serial identities exist anywhere in the primitive; identity is derived at
assessment time.

## 4. Scoring Realisation (TI-2)

`Assess` is a pure deterministic function: no wall clock, no randomness, no
environment dependence, no provider interaction.

- **Score of record** over the top two distinct side weight-sums `W1 ≥ W2`:
  `score = (2·W2/(W1+W2)) · min(1, (W1+W2)/2)`, clamped to [0, 1]. Fewer
  than two distinct sides is not tension — agreement, however loud, scores 0.
- **Bands of record**: `NONE = 0`, `LOW ∈ (0, 0.20]`, `MODERATE ∈ (0.20, 0.50]`,
  `HIGH ∈ (0.50, 0.75]`, `CRITICAL ∈ (0.75, 1]`.
- **Band adjustments** (TDI-D6 matrix enforcement): any contradiction-side
  contributor forces a `MODERATE` floor — a surfaced conflict is never
  assessed below the band that makes it visible; a provenance-only scope
  carries a `MODERATE` ceiling.
- **Identity of record**: sha256 over `revision \0 scope \0 axis \0` plus the
  sorted, deduplicated contributor set serialised as
  `type \0 id \0 digest \0 side \0 weight` (weight via
  `strconv.FormatFloat(w, 'f', -1, 64)`), NUL-joined. Equivalent inputs
  produce an identical identity; acceptable variance is none.
- **Fail-closed validation**: unknown sides, unknown drivers, non-positive
  or out-of-range weights, and empty provenance actors are typed refusals,
  never silent defaults.

The derivation revision is pinned at `tension-derivation-r1`
(`DefaultPolicy().Revision`), pinned to the Synaptic surface declaration by
test (`TestTensionDerivationRevisionPinned`). Revision `r1` is retained: no
disposition has yet accepted any assessment of record, so no revision bump
is warranted; the rung-reduction semantics amendment recorded in TI-D2 §5 is
a derivation-surface correction within the same revision, disclosed in the
session log.

## 5. Doctrine Preservation

- **Derived Only (CAV-3)**: no `FA-TENSION` record class exists; the
  primitive performs no writes of any kind; no store dependency.
- **Advisory Signal (CAV-4)**: the primitive has no governance surface and
  no decision interface. `CRITICAL` is a visibility band, not a trigger.
- **Contradiction separation (CAV-6)**: contradiction sides are derivation
  inputs to tension; the primitive cannot create, merge or modify a
  contradiction artefact (one-way influence per TDI-PD-4).

## 6. Evidence

Determinism suite (TIT-1/TIT-2), replay suite (TIT-3), score/band mapping,
band-floor/ceiling, deduplication, fail-closed refusals and witness
determinism are proven in `internal/tension/tension_test.go` (14 tests, all
passing — see TI-D4, TI-D7).
