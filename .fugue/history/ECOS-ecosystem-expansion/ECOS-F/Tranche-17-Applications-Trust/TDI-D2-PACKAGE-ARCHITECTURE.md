# TDI-D2 — Tension Package Architecture

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D2 (Package Architecture)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable assesses and specifies the structure of the future
`internal/tension` package (placement ACCEPTED as reference by
ADR-0160 §6; **no package creation is authorised by this commission**).
It defines the file decomposition, the dependency edges, the prohibited
edges, and the justification of placement against the assessment
dimensions named by Work Package TD-WP4: coupling, reuse, ownership,
testability, extensibility, dependency direction, future services, and
replay model.

## 2. Placement Verification

`internal/tension` does not exist today (verified 2026-12-11 against the
lattice tree). Placement was ratified, not implemented. The package
skeleton below is the reference design consumed by any future
TENSION-IMPLEMENTATION-01.

### Placement assessment (TD-WP4 dimensions)

| Dimension | Assessment |
|---|---|
| Coupling | Lowest of all candidates. The package depends only on the contract/store layer and never on any service. `internal/synaptic` was the nearest alternative and imports `contract/gen` + `store` + `registryseam`; placing the primitive there would make every non-Synaptic consumer depend on a relationship service |
| Reuse | Four derivation surfaces (Assertion, Relationship, Understanding, Governance) across at least three services are served by one contract (TDI-D1 §3) |
| Ownership | Cleanest expression of ADR-0160 §5: the primitive sits in its own package; services hold derivation surfaces only |
| Testability | Pure functions (weights, scoring, banding, canonicalisation) test without service fixtures; replay tests compare digests only |
| Extensibility | New axes/derivation revisions are policy-constant additions, not package restructurings |
| Dependency direction | Services → tension (consume/derive); tension → contract/store only. Never tension → service, never service → service via tension |
| Future services | WS-S Trust Fabric and any future stewardship service can consume assessments without importing any existing service |
| Replay model | Matches the derived-signal precedents: `internal/repository` IDX and `internal/understandingevent/signals.go` SignalEnvelopes are both derived-from-records artefacts with digest-anchored replay |

Rejected placements (re-affirmed from ADR-0160 §6): `internal/synaptic`
(relationship-specialised — would re-root the primitive at one axis after
TD-2B rejection of the relationship-primitive classification),
`internal/governance`, `internal/synthesis` (ownership inversion — a
consumer cannot own the primitive it advises on).

## 3. Package Skeleton (reference design)

```
internal/tension/
    model.go        — TensionScore, TensionBand, TensionContributor,
                      TensionSignal, TensionAssessment (TDI-D1 §3 types)
                      plus canonicalisation helpers
    contracts.go    — the provider-facing derivation interface (TDI-D3 §3)
                      and the consumer-facing read interface (TDI-D4 §4)
    assessment.go   — scoring + banding: pure functions
                      Assess(signal, policy) → TensionAssessment;
                      Band(score, policy) → TensionBand
    derive.go       — weight functions and derivation policy constants,
                      keyed by DerivationRevision; input validation
                      (TDI-D6 matrix enforced here)
    replay.go       — identity computation (TDI-D1 §4), recompute-against-
                      witness comparison (R1/R2 split per TDI-D5 §3),
                      digest-anchored state checks
```

Design properties of the skeleton:

- `model.go` carries no behaviour that reaches outside the package; it is
  the stable vocabulary.
- `assessment.go` and `derive.go` are pure: no store access, no wall-clock,
  no provider calls. This is what makes the determinism obligation
  (ADR-0160 §8) structurally enforceable rather than aspirational.
- `replay.go` is the only file permitted to compare digests against live
  store state, and it does so read-only.
- No file imports `internal/synaptic`, `internal/synthesis`,
  `internal/reeval`, `internal/generation`, `internal/understandingevent`,
  `cmd/lrv`, `cmd/lattice`, or any other service package.

## 4. Dependency Edges

### 4.1 Permitted edges

| From | To | Nature |
|---|---|---|
| `internal/tension` | `contract/gen` | Record type references for contributor validation (same seam `internal/synaptic` uses) |
| `internal/tension` | `store` | Read-only digest checks in `replay.go` |
| Provider services (`internal/synaptic`, `internal/synthesis`, `internal/reeval`) | `internal/tension` | Construct TensionSignals from their own recorded state; consume TensionAssessments as advisory signals |
| `internal/pathfinder` (future) | `internal/tension` | Consume assessments for discovery surfacing (per TD7 matrix: Pathfinder = possible producer, consumer) |

### 4.2 Prohibited edges

| Edge | Prohibition basis |
|---|---|
| `internal/tension` → any service package | ADR-0160 §5 (derivation without ownership); TD-WP4 dependency direction |
| `internal/tension` → `internal/generation` conditioning behaviour | C-4 LRV protection — no lens/MPV/conditioning coupling |
| Any service → another service, via `internal/tension` | Runtime discipline: sibling services never import each other (§33/§35 audit). Tension is a shared plane, not a broker |
| Any package → `internal/tension` materialised evidence as an authoritative source | ADR-0160 §7 — materialisation is evidence only (TDI-D4 §5) |
| `internal/tension` → `cmd/*` | Command surfaces consume the contract, never the reverse |

## 5. Ownership Boundaries in the Skeleton

- The **primitive** (types, scoring, banding, identity) is owned by
  `internal/tension` alone.
- **Derivation surfaces** are owned by the provider services: they decide
  *when* recorded state exhibits opposing influence and emit TensionSignals
  accordingly. The package owns *how* opposition is scored, banded and
  identified — never *whether* a service chooses to derive.
- This division is the direct runtime expression of the ratified ownership
  model: Synaptic derives Relationship tension, Synthesis derives
  Understanding tension, Governance derives Governance tension; no service
  owns Tension.

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D2-1 | Package placement was ratified but never structurally assessed | ADR-0160 §6 accepts `internal/tension` as reference placement; no skeleton existed | Skeleton specified (§3); placement re-justified against all TD-WP4 dimensions | Future implementation consumes §3–§5 directly |
| TR-D2-2 | Derived-signal precedent exists and works | `internal/understandingevent/signals.go` SignalEnvelopes; `internal/repository` IDX | A digest-anchored, derived-only, read-only plane is an established runtime pattern | Replay model matches precedent (R1/R2 in TDI-D5) |
| TR-D2-3 | Import discipline must prevent tension becoming a broker | Sibling services never import each other (§33/§35 runtime audit); synaptic imports only `contract/gen`+`store`+`registryseam` | §4.2 prohibits any service-to-service edge via tension | Services integrate with the plane, not with each other |
| TR-D2-4 | Determinism must be structural, not promised | ADR-0160 §8 | Scoring/banding live in pure files with no store or clock access (`assessment.go`, `derive.go`) | Compiler-enforceable determinism posture |
| TR-D2-5 | C-4 forbids conditioning/lens coupling | C-4 (I05 binding constraint) | §4.2 prohibits `tension → internal/generation` | Provider-LLM disclosure sense (`cmd/lrv/provider_llm.go:173`) remains outside the primitive |
| TR-D2-6 | No package creation under this commission | Commission scope: design only; ADR-0160 §6 "No package creation is authorised" | §3 is reference design only; nothing written to `internal/tension` | Implementation requires TENSION-IMPLEMENTATION-01 |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified by §3 pure-function decomposition |
| A-2 | Replay requirements are achievable | Verified: digest-check path confined to read-only `replay.go` |
| A-3 | All derivation providers share a common contract | Verified by `contracts.go` single-interface design (TDI-D3) |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) |
| A-5 | Existing service boundaries remain valid | Verify at implementation: §4.2 encodes the observed discipline as prohibited edges |

## 8. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
