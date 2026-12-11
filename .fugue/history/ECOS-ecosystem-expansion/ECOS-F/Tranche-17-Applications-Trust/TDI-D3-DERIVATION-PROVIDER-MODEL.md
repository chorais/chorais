# TDI-D3 — Tension Derivation Provider Model

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D3 (Derivation Provider Model)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable specifies how provider services contribute tension
derivations to the primitive while preserving the ratified ownership
model — **derivation without ownership** (ADR-0160 §5). It defines the
provider contract, the initial provider set, the extension model, and the
verification that no provider acquires ownership of the primitive.

## 2. The Provider Principle

> A derivation provider observes its own recorded state, decides that
> opposing influence exists within a scope, and emits a TensionSignal. The
> provider never scores, bands, identifies, persists or adjudicates
> tension.

This principle is enforced by the contract split in TDI-D1 §3: providers
produce `TensionSignal` (description of opposition); the tension plane
produces `TensionAssessment` (measurement). A provider that computes a
TensionScore violates the contract (T-I4).

## 3. Provider Contract (reference design)

```
// Provider-facing surface, declared in internal/tension/contracts.go.
// Providers construct signals; the plane assesses them.
type SignalBuilder struct{ /* scope/axis/derivation-revision binding */ }

func (b SignalBuilder) Add(recordType, recordID, digest, side string, weight float64) error
func (b SignalBuilder) Signal() (TensionSignal, error)   // errors if < 2 opposing contributors

// Consumer-facing surface (see TDI-D4).
type Assessor interface {
    Assess(signal TensionSignal) (TensionAssessment, error)
}
```

Contract properties:

- The builder validates the TDI-D6 derivation matrix: a contributor whose
  axis/record-type/input combination is **Rejected** by the matrix cannot
  enter a signal.
- The builder refuses signals with fewer than two opposing contributors
  (certainty is not tension — TD1 non-characteristics).
- `DerivationRevision` is bound at builder construction, so a signal can
  never be scored under a revision other than the one it was formed under.

## 4. Initial Provider Set

| Provider | Axis | Derivation source of record | Emission points |
|---|---|---|---|
| `internal/synaptic` | Relationship | Relationship records, contradiction entities, confidence state, provenance chains | Post-classification in the relate pipeline (`classifyAgainstGraph`, graph.go) and post-promotion (`persistContradictionEntities`, promote.go:158); on read via `ListContradictions` (trace.go:180) and `NegationOf`/`NegationPairs` (vocabulary.go:172) |
| `internal/synthesis` | Understanding | Understanding formation divergence-of-record | `Formulate` (synthesis.go:164) and `replay.go` digest comparison — competing candidate digests over the same formation scope constitute understanding opposition |
| Governance estate (`internal/reeval`) | Governance | Governance routing outcomes and repeated evaluation activity | `governanceRouting` (reeval/governance.go:34) as a data-only routing payload — routing outcomes that repeatedly place the same subject under conflicting classifications constitute governance opposition |

Notes per provider:

- **Synaptic** is the natural first provider: relationship tension was the
  historically observed form (SYN-TP1, scoped to the relationship plane)
  and all derivation inputs it needs already exist as recorded state —
  contradiction entities, `AcceptanceFloor`/`ReversalDelta` policy
  constants (synaptic.go:85–86), rung state (Proposed→Supposed→Accepted),
  conflict types (Logical, Temporal, Source, Semantic, Classification).
- **Synthesis** derives understanding tension from digest divergence of
  record — the same divergence discipline exercised by the influence legs
  of the I05 battery (candidate digests `0a645d04…` vs `d3a46e3d…` under
  changed declared inputs). Engram candidates are **never directly
  consumed** (DESIGN-04 D-6): understanding tension is derived from
  understandings of record and their divergence, not from engram
  candidates.
- **Governance** derives governance tension from routing/evaluation state
  only. Governance consumes tension as advisory signal (ADR-0160 §9) but
  its own derivation surface reads recorded governance activity, not
  decisions-in-flight.

## 5. Provider Matrix (producer / consumer / steward)

| Service | Producer | Consumer | Steward | Notes |
|---|---|---|---|---|
| RegistryHub | No | Possible | No | May expose definitional records; definitional tension (TR-8 historical sense) is not an implementation axis under this design |
| Pathfinder | Possible (future) | Yes | No | Discovery pressure may surface tension candidates as discovery results |
| Synaptic | Yes | Yes | Possible (scoped: relationship-tension derivation surface) | Primary initial provider |
| Synthesis | Yes | Yes | Possible (scoped: understanding-tension derivation surface) | Derives from divergence-of-record only |
| Governance estate | Yes | Yes | No | Derives governance tension; consumes tension as advisory input only — never driven by it (ADR-0160 §9) |
| Lattice | No | Possible | No | Hosts underlying records only |
| Iceberg | No | Possible | No | Preservation/replay support for witnessed derivations (R2, TDI-D5) |

This table carries forward the TD-7 matrix and the candidate matrix of the
TD-WS-01 workspace, adjusted only to reflect ratified doctrine (no service
stewards the primitive; "steward" entries denote scoped derivation-surface
custody of their own emissions).

## 6. Extension Model

1. **New provider.** A future service imports `internal/tension`, binds a
   SignalBuilder to its scope and a valid axis, and emits signals from its
   own recorded state. No change to the tension package is required unless
   a new axis is needed.
2. **New axis.** Adding an axis (e.g. a future Definitional axis) is a
   policy-constant and taxonomy addition under a new DerivationRevision;
   the provider matrix is updated by the implementing commission. Axes
   cannot be added by providers unilaterally — the axis set is part of the
   ratified taxonomy (ADR-0160 §4).
3. **New derivation input.** Governed by the TDI-D6 matrix: Valid inputs
   may be adopted; Conditional inputs require explicit condition
   satisfaction; Rejected inputs are refused by the builder. Changes
   produce a new DerivationRevision, never a mutation of an existing one.
4. **Provider removal.** A provider ceasing to emit signals leaves all
   historical derivations intact — they remain recomputable from recorded
   state under their DerivationRevision.

## 7. Derivation-Without-Ownership Verification

| Ownership risk | Control | Status |
|---|---|---|
| Provider computes its own score/band | TensionSignal carries no score/band fields; T-I4 contract rule | Designed out |
| Provider records tension as a record of record | TensionSignal is a derivation input artefact; FA-TENSION not authorised; no tension persistence exists anywhere in the design | Designed out |
| Provider claims primitive vocabulary (band meanings) | Band mapping is a shared policy function in the tension plane (TDI-D7) | Designed out |
| Provider advertises another service's records as its contributors | Contributors must reference records the provider itself derives from; cross-service contributor sourcing would require a service-to-service import, which the import discipline prohibits (TDI-D2 §4.2) | Designed out |
| Tension plane reaches into provider state | `internal/tension` imports only `contract/gen` + `store` (TDI-D2 §4.1) | Designed out |

## 8. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D3-1 | Providers must describe opposition without measuring it | ADR-0160 §5; TDI-D1 T-I4 | Signal/Assessment split; builder enforces ≥2 opposing contributors | Providers cannot smuggle scoring in |
| TR-D3-2 | Relationship tension derivation inputs already exist as recorded state | `persistContradictionEntities` (promote.go:158), `ListContradictions` (trace.go:180), `NegationOf` (vocabulary.go:172), policy constants (synaptic.go:85–86) | Synaptic is a valid first provider with no new state requirements | Initial provider set is implementable without new records |
| TR-D3-3 | Understanding divergence is already digest-measurable | `Formulate`/`replay.go` divergence-of-record; I05 influence-leg digests `0a645d04…` vs `d3a46e3d…` | Synthesis derives Understanding tension from divergence-of-record | Engram candidates excluded per DESIGN-04 D-6 |
| TR-D3-4 | Governance tension must not become a governance trigger | ADR-0160 §9 (advisory only); CAV-4 | Governance provider emits from recorded routing/evaluation state; tension consumption remains advisory | No auto-accept/reject/escalation via tension |
| TR-D3-5 | Provider set must extend without package restructurings | TD-WP4 extensibility dimension | §6 extension model: signals need no package change; axes/inputs are revisioned policy | Extension is a governance act, not a code fork |
| TR-D3-6 | "Steward" in service matrices must not imply primitive ownership | CAV-7 (I05 closed); ADR-0160 §5 | §5 note: steward entries are scoped derivation-surface custody only | Terminology cannot re-open ownership |

## 9. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: provider emission is state-reading only; scoring is plane-side and pure |
| A-2 | Replay requirements are achievable | Verified: every contributor carries digest; providers emit from records of record |
| A-3 | All derivation providers share a common contract | Verified by §3 single builder/assessor design |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) |
| A-5 | Existing service boundaries remain valid | Verify at implementation: provider matrix assumes no service-to-service imports |

## 10. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
