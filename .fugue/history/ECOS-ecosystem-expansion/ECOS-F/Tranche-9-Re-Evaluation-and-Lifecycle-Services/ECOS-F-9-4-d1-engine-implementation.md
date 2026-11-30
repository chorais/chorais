# ECOS-F:9:4 — D-1: RE-EVALUATE Engine Implementation

> Deliverable of ECOS-F:9:4 (commission §4 D-1; realisation of S-1
> RE-EVALUATE Engine only — S-2/S-3 lifecycle machinery remains :9:5
> scope). Executor: Fugue agent · Date: 2026-11-27. Commission
> objectives served: §3 Realisation Objectives (AC-9-4-1, AC-9-4-5,
> AC-9-4-6, AC-9-4-11..15, AC-9-4-17).
>
> **Status: REALISATION CANDIDATE** — executable, committed, gated; not
> ratified. Produced inside the ratified perimeter (S-1..S-4,
> BX-9-1..BX-9-9, SR-1..SR-7, M7-1..M7-10) consuming the accepted :9:2
> and :9:3 estates without modification.

## 0. Position in the estate

D-1 realises **S-1 (RE-EVALUATE Engine)** as an executable capability:
the first code-writing work unit of ECOS-F:9. The engine consumes
accepted Understanding artefacts and certified estate records (M7-2)
and produces governed re-evaluation outcomes as durable ECOS-REEVAL
records — routing data only, never grants (SR-1). The engine implements
REQ-9-01..REQ-9-10 (accepted :9:2 estate) and honours INV-9-1..INV-9-17
(the F-ECOS-REEVAL family contract, registered at Revision 14 additive
in-14).

## 1. Package layout

`lattice/internal/reeval/` — one package, the engine and its direct
contracts:

| File | Content |
|---|---|
| `identity.go` | Identity tuple (`ecos/reeval`, name, version), `Identity`/`IdentityOf`, canonical digest over the digest-input surface |
| `outcomes.go` | The closed outcome space RO-1..RO-5; prohibited-outcome posture (PO-1..PO-10); `isOutcomeClass`/`outcomeClasses` |
| `inputs.go` | Closed typed target set; pause vocabulary (A-7); input classification |
| `trust.go` | Trust-marker vocabulary (the must-not-travel set, verbatim); machinery vocabulary |
| `admission.go` | Grade-2 admissibility (`checkGradeTwo`, `checkReferenceFrame`); carriage scans (`scanKeys`, `scanAllCarriage`); provenance-element checks |
| `artefact.go` | The ECOS-REEVAL persistence `Path`: Construct → Ingest → Validate → Arbitrate → Coerce through the certified admission pipeline (INV-9-17); wire envelope render/decode |
| `engine.go` | `Engine`, `Request`, `Outcome`, `Deficiency`; `Evaluate` (trust gate → grade-2 → derive → construct → admit); `derive` (A-1/A-7 grade-1, E1/E2/E3); `construct` (deterministic record construction) |
| `governance.go` | `governanceRouting` — the data-only routing payload (REQ-9-04); routing kinds; `routingDestination` |
| `replay.go` | `Replay` P-1..P-4 (carriage pinning validation, deterministic re-execution, trust re-evaluation at the replay use point, comparison); FM-1..FM-5 posture |
| `evidence.go` | The conditional evidence builders EV-9-B-1..B-3, EV-9-X-4, EV-9-C-2 (ratified :9:3 evidence IDs) |
| `reeval_test.go` | The full verification corpus T-GOLD-1..3, T-DARK-1..5, T-INT-1..5 (D-7) |

## 2. The engine surface

```go
type Engine struct { /* store, reeval *Path, understanding *understanding.Path,
                        assertion *assertion.Path, registerRevision */ }
func NewEngine(provider, revision) (*Engine, error)
type Request struct {
    Trigger Reference            // one typed reference (the trigger origin)
    Inputs  []Reference          // the ordered pinned input set
    Scope   map[string]any       // the requested scope (non-empty mapping)
}
type Outcome struct {
    Class      string            // exactly one of RO-1..RO-5
    Record     gen.Reeval        // the admitted durable record
    Deficiency *Deficiency       // RO-5 only: typed deficiency code
}
func (e *Engine) Evaluate(req Request, useInputs understanding.EvaluationInputs) (Outcome, error)
func (e *Engine) Replay(rec gen.Reeval, useInputs understanding.EvaluationInputs) (ReplayReport, error)
```

The constructor is `NewEngine` (`New` is taken by the artefact path).
The engine consumes the certified fs provider, the Registry Seam
Revision 14, and the certified understanding and assertion persistence
paths — it builds no persistence, admission or determination machinery
of its own (REQ-9-01; INV-9-2).

## 3. The evaluation pipeline (REQ-9-01..REQ-9-10 realisation)

`Evaluate` executes four stages, every one fail-closed typed:

1. **Trust gate** — Layer-B evaluation at use through
   `understanding.EvaluateAtUse` (REQ-9-07; M7-5). A denial resolves to
   the certified FF-10 typed refusal; nothing is persisted (INV-9-8).
2. **Grade-2 admissibility** (`checkGradeTwo`) — request-shape
   conditions under which no admissible record could exist: zero pinned
   inputs (A-5), untyped or out-of-set reference classes and
   discovery-expression identifiers (A-2; INV-9-2/INV-9-15), empty
   requested scope (the class contract requires a non-empty mapping),
   trust vocabulary in scope keys (A-3; INV-9-13 posture) and machinery
   vocabulary in scope keys (A-6; INV-9-14 posture). All resolve to
   typed failures (ff8/ff9) with zero persistence.
3. **Derive** (`derive`) — grade-1 classification against the estate:
   A-1 existence (every trigger and input must exist; dangling → RO-5
   `DEF-A-1-EXISTENCE`), A-7 pause respect (pause-gated vocabulary →
   RO-5 `DEF-A-7-PAUSE`), then the deterministic estate-grounded rules
   in order: **E1** successor detection (E2-before-E1 never occurs;
   inputs only, not the trigger), **E2** review-due (a non-empty
   `review` scope element), **E3** the default no-reconsideration
   finding (REQ-9-10). Derivation is read-only (A-4).
4. **Construct and admit** (`construct` → `reeval.Admit`) — the
   deterministic record enters exclusively through the certified
   admission pipeline Construct → Ingest → Validate → Arbitrate →
   Coerce (INV-9-17). A re-evaluation of an identical request against
   the unchanged estate produces the identical record identity, so the
   certified ET-1 duplicate refusal is the intended fail-closed posture.

| REQ | Realisation |
|---|---|
| REQ-9-01 | Certified estate only; certified paths consumed, none built |
| REQ-9-02 | Typed references bound in provenance (INV-9-3); never inline values |
| REQ-9-03 | Record = pure function of request + certified state (INV-9-4); T-GOLD-2 byte-identical across fresh roots |
| REQ-9-04 | `governanceRouting` on every outcome (INV-9-5); D-5 |
| REQ-9-05 | Zero grant paths structural (INV-9-6); D-5 §3 |
| REQ-9-06 | Append-only provenance; lineage to predecessor; CR-5/`AppendOnlyLineage` (INV-9-7) |
| REQ-9-07 | Trust gate at use; refusal persists nothing (INV-9-8) |
| REQ-9-08 | `Replay` P-1..P-4 over fully pinned context (INV-9-9/INV-9-16); D-6 |
| REQ-9-09 | Governed consumption of distributedly-originating artefacts; no distributed machinery of any kind (INV-9-10) |
| REQ-9-10 | Closed outcome space + typed deficiency for uncovered conditions (INV-9-11/INV-9-12) |

## 4. Zero-grant structural posture (REQ-9-05; SR-1)

No exported method of the package mutates status, determination,
lifecycle, governance or authority state. The routing record is
descriptive data carried in the admitted record: every payload names
the certified governance path destination with `grants: false`,
`executes: false`, `executed: false`. Reconsideration remains
exclusively a governance act (AUTHORITY-ECOS-F-9-2-REVIEW-01 AD-8): no
RE-EVALUATE output enacts it. The lineage Assessment-Never-Grants →
Re-Evaluation-Never-Grants → Governance-Determines is preserved
structurally, not by convention.

## 5. Verification anchors

- **T-GOLD-1..3** — golden-path, determinism and governance-safety
  corpora (all PASS; D-7).
- **T-DARK-1..5** — admissibility, replay-corruption, trust-violation,
  boundary-violation and undefined-outcome corpora (all PASS; D-7).
- **T-INT-1..5** — Understanding, determination, governance-routing,
  provenance and replay-compatibility integration corpora (all PASS;
  D-7).
- **`go run ./cmd/reeval`** — the live demonstration (D-8).

## 6. Finding

**F-9-4-D1-1.** S-1 is realised at executable grade inside the ratified
perimeter: the engine demonstrates determinism, replayability,
traceability, governance safety and fail-closed behaviour as the
commission's §3 Realisation Objectives require, with M-7 technically
achievable on the realised substrate (M7-1..M7-10 each carrying
available :9:4-grade evidence; D-8 §3).
