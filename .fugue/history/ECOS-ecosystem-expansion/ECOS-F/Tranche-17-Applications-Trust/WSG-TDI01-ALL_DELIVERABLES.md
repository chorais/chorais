# WSG-TDI01 - Tension Implementation Design - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Byte-faithful concatenation of TDI-D1..TDI-D10. Verification hash recorded in session-log, not here.

---

# TDI-D1 — Tension Runtime Contract

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D1 (Runtime Contract)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable defines the runtime contract for the Tension primitive as
ratified doctrine requires it to exist: **derived, recreatable,
cross-domain, non-authoritative** (ADR-0160 §2, §7, §10). It specifies the
five contract types named by the commission — `TensionAssessment`,
`TensionContributor`, `TensionSignal`, `TensionBand`, `TensionScore` —
together with required fields, optional fields, identity rules and replay
requirements.

This is a design deliverable. No Go files are created and no package is
created under this commission. All Go notation below is specification
notation, not runtime code.

## 2. Binding Doctrine Inputs

| Source | Obligation carried into this contract |
|---|---|
| ADR-0160 §2 | Ratified definition: "a derived, recreatable analytical signal representing unresolved opposing influence between records of record" |
| ADR-0160 §5 | No service owns the primitive; services own derivation surfaces |
| ADR-0160 §7 | Tension is Derived (P-2); FA-TENSION not authorised; any materialisation is evidence only |
| ADR-0160 §8 | Deterministic, replayable, reconstructable; equivalent inputs → equivalent outputs |
| ADR-0160 §9 | Advisory signal; informs/highlights/prioritises/surfaces only |
| TD1 §3 | Formal tuple (id, scope, elements, axis, magnitude, …) — refined here into the runtime contract |
| TD1 taxonomy | Four axes: Assertion, Relationship, Understanding, Governance |
| DESIGN-04 D-6 | Engram candidates never directly consumed |
| C-4 (I05) | LRV protection — no provider-LLM behaviour participates in tension derivation |

## 3. Contract Types

### 3.1 TensionScore

```
TensionScore float64   // range [0.0, 1.0]
```

Required semantics:

- A pure function output of recorded state. It carries no units, no
  provenance and no authority of its own.
- `0.0` = no opposing influence observable in scope; `1.0` = maximal
  unresolved opposition expressible under the derivation revision of record.
- Monotone in the strength of opposition: holding the derivation revision
  fixed, strictly more opposing recorded influence must not decrease the
  score.

T-I1 (implication): no assessment may carry a score outside [0.0, 1.0]; a
score must always be reproducible from the contributors recorded alongside
it.

### 3.2 TensionBand

```
TensionBand string     // "NONE" | "LOW" | "MODERATE" | "HIGH" | "CRITICAL"
```

Required semantics:

- A **versioned policy constant mapping** from TensionScore to band,
  declared alongside the derivation revision (see TDI-D7 for the mapping of
  record). Bands are labels for advisory surfacing, never gates.
- Optional field on the assessment in the sense that a producer may emit a
  score alone; any emitted band must be exactly the band the versioned
  mapping yields for that score. A band that disagrees with its own score
  under the revision of record is a contract violation.

T-I2 (implication): band computation must be a pure, shared policy function,
not a per-provider interpretation. This prevents five services from
independently re-defining what "HIGH" means.

### 3.3 TensionContributor

```
TensionContributor := {
  Axis:        string   // REQUIRED — taxonomic axis (Assertion | Relationship | Understanding | Governance)
  RecordType:  string   // REQUIRED — the record class of the source record (e.g. "relationship", "understanding", "governance outcome")
  RecordID:    string   // REQUIRED — identity-of-record of the source record
  Digest:      string   // REQUIRED — content digest of the source record state at derivation time
  Side:        string   // REQUIRED — the polarity or role of this contributor within the opposition (e.g. "support", "oppose", "affirm", "deny")
  Weight:      float64  // REQUIRED — deterministic contribution weight in [0.0, 1.0], derived from recorded state (confidence, strength, count, policy constants)
}
```

Required semantics:

- Every contributor is a **reference to a record of record plus its state
  digest** — never a tension-native object. This is what makes the
  assessment recreatable: the contributor set is fully reconstructable from
  the underlying records.
- `Digest` is the state anchor for replay (TDI-D5): an assessment is valid
  for the record states whose digests it carries.
- At least two contributors with opposing `Side` values must be present for
  any emitted signal; a lone contributor expresses certainty, not tension.

T-I3 (implication): contributor identity is content-scoped
(RecordType+RecordID+Digest), not serial-scoped, which is what allows the
assessment identity rule in §4 to be deterministic.

### 3.4 TensionSignal

```
TensionSignal := {
  Scope:               string               // REQUIRED — the shared relevance scope within which opposition exists (TD1 §3 'scope')
  Axis:                string               // REQUIRED — taxonomic axis of the opposition
  Contributors:        []TensionContributor // REQUIRED — ≥ 2, opposing sides
  DerivationRevision:  string               // REQUIRED — the versioned identity of the derivation policy that produced this signal
}
```

Required semantics:

- `Scope` is the correlation key. TD1 requires opposition to be measured
  "over the same scope of relevance"; the signal carries that scope
  explicitly so that cross-service consumers can align assessments without
  importing each other.
- A TensionSignal is a **derivation input artefact**: it is what a provider
  service emits into the tension plane. It carries no score and no band —
  scoring is the tension plane's responsibility, not the provider's.
  This enforces the ADR-0160 §5 ownership model: providers describe
  opposition; the primitive assesses it.

T-I4 (implication): provider services never compute TensionScore themselves.
A service that computes a score has violated derivation-without-ownership.

### 3.5 TensionAssessment

```
TensionAssessment := {
  Scope:               string               // REQUIRED — as TensionSignal
  Axis:                string               // REQUIRED — as TensionSignal
  Contributors:        []TensionContributor // REQUIRED — the contributor set the score was computed over
  Score:               TensionScore         // REQUIRED
  Band:                TensionBand          // OPTIONAL to emit; when present must match the versioned mapping (§3.2)
  DerivationRevision:  string               // REQUIRED
  DerivedAt:           string               // OPTIONAL — advisory wall-clock stamp only; excluded from identity and replay equality
}
```

Required semantics:

- The assessment is the **output artefact** of the tension plane: the
  deterministic result of assessing a TensionSignal under a derivation
  revision.
- The assessment is **not a record of record** (ADR-0160 §2, §7). It exists
  in memory, in logs, or as evidence-grade materialisation only. No
  authoritative persistence, no FA-TENSION record class.
- `DerivedAt` is expressly excluded from identity and from replay equality
  comparison; two assessments with identical contract identity are the same
  assessment regardless of when each was derived.

T-I5 (implication): consumers may rely on the assessment as advisory
evidence but must never treat it as an admissible record. Governance
consumption remains subject to ADR-0160 §9 (inform/highlight/prioritise/
surface only).

## 4. Identity Rules

**Rule TID-ID1 (deterministic content-scoped identity).** The identity of a
TensionAssessment is:

```
identity = H(scope, axis, canonical(contributors), derivationRevision)
```

where:

- `H` is the runtime's canonical content digest function (the same digest
  discipline used across records of record);
- `canonical(contributors)` sorts contributors by
  (Axis, RecordType, RecordID, Digest, Side, Weight) before hashing, so
  contributor order never affects identity;
- no serial number, no timestamp, no provider name and no wall-clock value
  participates in identity.

**Rule TID-ID2 (no serial identity).** Tension assessments MUST NOT be
assigned serial identities. This follows from the non-authoritative
doctrine: a serial would imply a registry of tension objects, i.e. an
authoritative record class, which is expressly not authorised (ADR-0160 §7;
FA-TENSION rejected).

**Rule TID-ID3 (identity carries derivation revision).** Two assessments
over identical inputs under different derivation revisions are different
assessments. This is what allows policy evolution without silent
re-interpretation of historical evidence: an assessment is always
self-identifying as to which policy produced it.

**Rule TID-ID4 (evidence-grade materialisation identity).** Where
evidence-grade materialisation is separately authorised (TDI-D4), the
materialised artefact carries the assessment identity above plus a
materialisation provenance record. The materialised artefact is evidence of
what was derived, never the source of what is derivable.

## 5. Replay Requirements (summary; full treatment in TDI-D5)

- **Equivalent Inputs → Equivalent Outputs (ADR-0160 §8):** the same
  (scope, axis, contributors, derivationRevision) must yield the same
  (score, band) on every re-derivation, on every host, at any time.
- Determinism obligations on the derivation function: no randomness, no
  wall-clock input, no provider-LLM participation, no implicit
  environment-dependent behaviour. All weights and thresholds are policy
  constants carried by `DerivationRevision`.
- The replay split of record (R1 deterministic recompute / R2 witnessed
  disclosure) is specified in TDI-D5 §3 and binds this contract through
  `Digest` on every contributor.

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D1-1 | The primitive must be cross-domain yet owned by no service | ADR-0160 §5; TD7 service interaction matrix | The contract separates provider input (TensionSignal) from plane output (TensionAssessment) | Providers describe opposition; the primitive assesses it (T-I4) |
| TR-D1-2 | Assessments must be recreatable from records alone | ADR-0160 §2 "derived, recreatable"; ADR-0160 §8 | Contributors are record references + digests; no tension-native state | T-I3; identity is content-scoped (TID-ID1) |
| TR-D1-3 | Authoritative persistence is expressly rejected | ADR-0160 §7; FA-TENSION not authorised | No serial identities; assessments are not records of record | TID-ID2; T-I5 |
| TR-D1-4 | Historical assessments must remain interpretable under policy evolution | I05 precedent: policy constants of record (`AcceptanceFloor` synaptic.go:85, `ReversalDelta` synaptic.go:86) are versioned alongside determinations | `DerivationRevision` participates in identity | TID-ID3 |
| TR-D1-5 | Band drift between services would silently re-scale advisory pressure | Tension is advisory (ADR-0160 §9); advisory signals lose meaning if scales diverge | Band mapping is a shared versioned policy function | T-I2 (full mapping in TDI-D7) |
| TR-D1-6 | Derivation must not import provider behaviour (LRV protection) | C-4 (I05); `cmd/lrv/provider_llm.go:173` disclosure sense subsumed on implementation only | No provider-LLM field, callback or dependency exists anywhere in the contract | TDI-D5 determinism obligations |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified by contract construction (no non-deterministic inputs permitted) |
| A-2 | Replay requirements are achievable | Verified: contributors are record refs + digests; digest discipline already runtime-standard |
| A-3 | All derivation providers share a common contract | Verified by TensionSignal design; provider matrix in TDI-D3 |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — not an open assumption |
| A-5 | Existing service boundaries remain valid | Verify at implementation: contract assumes sibling services do not import each other (observed runtime discipline, §33 audit) |

## 8. Deliverable Tracking (TDI series)

| Deliverable | Not Started | In Progress | Delivered | Accepted |
|---|---|---|---|---|
| TDI-D1 Runtime Contract | — | — | ✓ | — |
| TDI-D2 Package Architecture | — | — | ✓ | — |
| TDI-D3 Derivation Provider Model | — | — | ✓ | — |
| TDI-D4 Assessment Generation Model | — | — | ✓ | — |
| TDI-D5 Replay & Determinism | — | — | ✓ | — |
| TDI-D6 Derivation Matrix | — | — | ✓ | — |
| TDI-D7 Assessment Taxonomy | — | — | ✓ | — |
| TDI-D8 Service Integration Design | — | — | ✓ | — |
| TDI-D9 Contradiction Integration | — | — | ✓ | — |
| TDI-D10 Implementation Recommendation | — | — | ✓ | — |

(Consolidated status, acceptance criteria mapping and full assumption
register in TDI-D10.)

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

# TDI-D4 — Tension Assessment Generation Model

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D4 (Assessment Generation Model)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable determines how TensionAssessments are generated: on
demand, cached, materialised for evidence, or hybrid. The recommendation
must align with the ratified persistence doctrine — **Tension is Derived
(P-2), authoritative persistence rejected, FA-TENSION not authorised; any
future materialisation is evidence only** (ADR-0160 §7; CAV-3).

## 2. Generation Options Assessed

### G-1 Generated On Demand

The assessment is computed when a consumer requests it (or when a provider
pipeline derives it as part of its own operation) and is never stored.

- **Replay:** trivially satisfied — there is nothing stored to replay
  against; every read is a re-derivation under the current
  DerivationRevision and current record digests.
- **Recovery:** trivially satisfied — nothing to recover.
- **Auditability:** satisfied through recompute: any historical assessment
  can be reconstructed by re-running the derivation over the recorded
  contributor states (R1, TDI-D5).
- **Determinism:** structurally guaranteed (pure functions, TDI-D2 §3).
- **Governance burden:** minimal — governance consumes advisory signals
  that are always current-state.
- **Storage cost:** zero.

### G-2 Cached

A transient cache of recently derived assessments keyed by content-scoped
identity (TDI-D1 §4).

- Acceptable **only** as a pure performance cache whose key is the full
  assessment identity (scope, axis, canonical contributors, revision). A
  cache hit must be indistinguishable from a recompute; cache entries
  expire when any contributor digest changes or the revision changes.
- Must never be consulted as a source of record; a cache miss always
  recomputes.

### G-3 Materialised For Evidence

Assessments written out as evidence artefacts (e.g. into a session log,
acceptance report, or fixture evidence directory) at the moment of
derivation.

- **Explicitly permitted by ratified doctrine** — "any future
  materialisation is evidence only" (ADR-0160 §7) — but only under
  separate authorisation for the specific materialisation surface.
- A materialised assessment carries its full contract identity plus
  materialisation provenance (TID-ID4). It evidences *what was derived*;
  it is never the *source* of what is derivable — recompute always wins
  over a materialised artefact when the two disagree, and the disagreement
  is itself a reportable determinism failure.

### G-4 Hybrid

On demand as primary, with (a) a pure identity-keyed cache as an optional
secondary, and (b) evidence-grade materialisation only where separately
authorised.

## 3. Determination

**RECOMMENDED: G-4 hybrid, with G-1 on-demand derivation as the primary
and default model.**

- **On demand is the primary and only default.** This is the direct
  runtime expression of P-2: tension exists as a measurement activity, not
  as stored state. A system that never materialises tension still fully
  possesses the primitive.
- **Caching (G-2) is secondary and optional**, permitted only under the
  pure-identity-key discipline in §2 G-2. It is an implementation
  optimisation, not a doctrine surface; a future implementation may omit
  it entirely.
- **Materialisation (G-3) is evidence-grade only and requires separate
  authorisation** for each surface (acceptance reports, fixture evidence,
  session logs). This commission does not authorise any materialisation
  surface.

| Option | Verdict | Governing reason |
|---|---|---|
| G-1 On demand | **Adopted — primary** | Direct expression of P-2; zero persistence; replay by recompute |
| G-2 Cache | Conditional — secondary only | Pure identity-keyed cache only; never a source of record |
| G-3 Evidence materialisation | Conditional — separate authorisation required | ADR-0160 §7 "evidence only"; not authorised by this commission |
| Authoritative persistence (FA-TENSION) | Rejected — prohibited | Ratified: FA-TENSION not authorised (ADR-0160 §7) |

## 4. Consumer and Producer Read Model

Reference read surfaces (declared in `internal/tension/contracts.go`):

```
// Derive-and-assess in one step (primary path).
Assess(signal TensionSignal) (TensionAssessment, error)

// Convenience for consumers holding records, not signals:
// the plane reconstructs the signal from recorded contributor state
// using the registered derivation functions for the axis, then assesses.
AssessScope(axis, scope string) (TensionAssessment, error)
```

Properties:

- `Assess` is pure relative to (signal, policy). `AssessScope` reads
  recorded state through the provider-registered derivation functions but
  still scores via the same pure path — no assessment path bypasses
  `assessment.go`.
- No write surface exists for assessments. The package exposes no API by
  which an assessment could become stored authoritative state. This is a
  structural guarantee aligned with CAV-3/CAV-5.

## 5. Evidence-Grade Materialisation Discipline (for future authorisation)

Where a future commission authorises an evidence surface, the materialised
artefact must:

1. carry the full contract identity (TID-ID1) and `DerivationRevision`;
2. carry materialisation provenance: who/what derived it, when, against
   which contributor digests (TID-ID4);
3. be labelled evidence, not record — never referenceable as the source of
   a tension determination;
4. yield to recompute on any disagreement, with the disagreement treated
   as a determinism defect of record.

This discipline mirrors how the programme already treats derived evidence
(SignalEnvelopes, IDX artefacts) and the I05 evidence corpus.

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D4-1 | Doctrine permits evidence-only materialisation but forbids authoritative persistence | ADR-0160 §7; CAV-3/CAV-5 | G-4 hybrid with G-1 primary; G-3 gated behind separate authorisation | No write surface exists on the package (§4) |
| TR-D4-2 | Replay-by-recompute is the natural posture for derived-only primitives | TD4 Persistence & Replay Analysis; derived-signal precedents (`internal/understandingevent/signals.go`, `internal/repository` IDX) | On-demand generation makes audit a recompute, not a lookup | R1 deterministic recompute path (TDI-D5 §3) |
| TR-D4-3 | A cache must never become a de-facto record | Identity rule TID-ID1 makes content-scoped keys exact | §2 G-2: identity-keyed, digest-invalidated, recompute-on-miss | Cache is an optimisation, omittable without doctrine loss |
| TR-D4-4 | A stale or divergent materialised artefact must not silently win | "Evidence only" doctrine; replay determinism (ADR-0160 §8) | §5 rule 4: recompute wins; divergence is a determinism defect of record | Materialised evidence is self-verifying |
| TR-D4-5 | Consumers need both signal-based and record-based entry points | Provider model (TDI-D3): providers emit signals; consumers often hold records | §4 two-path read model; both converge on the pure scoring path | No assessment path bypasses `assessment.go` |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: single pure scoring path; cache/materialisation cannot alter outputs |
| A-2 | Replay requirements are achievable | Verified: on-demand model makes every audit a deterministic recompute |
| A-3 | All derivation providers share a common contract | Verified: both read paths use the same assessor interface |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — enforced structurally (no write surface) |
| A-5 | Existing service boundaries remain valid | Verify at implementation: `AssessScope` reads recorded state via provider-registered functions only |

## 8. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).

# TDI-D5 — Tension Replay and Determinism Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D5 (Replay and Determinism)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable defines the replay obligations for the Tension primitive
under the ratified doctrine: assessments must be **deterministic,
replayable and reconstructable**, with **Equivalent Inputs → Equivalent
Outputs** as the governing principle (ADR-0160 §8). It enumerates the
deterministic inputs, identifies acceptable variance (none, in score),
and defines the replay tiers.

## 2. The Determinism Obligation

**Rule TID-DET-1.** For any (scope, axis, contributor set, derivation
revision), the function

```
Assess(signal, policy) → (TensionScore, TensionBand)
```

must return the identical score (and therefore the identical band) on
every evaluation, on every host, at any time.

Structural enforcement (per TDI-D2 §3):

- The scoring path (`assessment.go`) and weight functions (`derive.go`)
  are pure: no store access, no wall-clock, no randomness, no provider
  calls, no environment reads.
- All thresholds and weights are policy constants carried by
  `DerivationRevision` — the same discipline the runtime already applies
  to governance policy constants of record (`AcceptanceFloor`,
  `ReversalDelta`, `ExactDuplicateDelta` in `internal/synaptic/synaptic.go:84–86`,
  `PolicyOfRecord` in graph.go).

### Deterministic inputs (complete enumeration)

| Input | Source | Participates in identity? |
|---|---|---|
| Scope | Signal | Yes |
| Axis | Signal | Yes |
| Contributor record references | Signal (RecordType, RecordID) | Yes |
| Contributor state digests | Signal (Digest) | Yes |
| Contributor sides and weights | Signal (Side, Weight) — weights are deterministic functions of recorded state + policy constants | Yes |
| Derivation revision (all thresholds/weights) | Signal / policy | Yes |
| Governance admissibility state visible to the derivation scope | Recorded state (e.g. rung, acceptance state) as encoded in the digests | Indirectly — via contributor digests |

### Prohibited inputs

Wall-clock time, randomness, provider-LLM output (C-4: `cmd/lrv`
provider behaviour and lens/MPV/conditioning are protected surfaces), user
agent identity, host identity, cache state, materialised-evidence content.
None of these may affect a score. `DerivedAt` is a stamp only and is
excluded from identity and replay equality (TDI-D1 §4).

## 3. Replay Tiers

The runtime's two-tier replay distinction (established operationally by
the I05 battery and the D04 replay model) is adopted for tension:

### Tier R1 — Deterministic Recompute

The primary replay obligation. Any historical assessment is reconstructable
as:

1. recover the historical contributor set (record references + digests)
   from the assessment identity / evidence artefact;
2. verify the contributor record states match their digests in the store;
3. re-run `Assess` under the recorded `DerivationRevision`;
4. compare (score, band) to the historical values.

Pass criterion: identical score and band. Any divergence is a determinism
defect of record (and, per TDI-D4 §5, a materialised artefact never wins
over recompute — the recompute result stands and the divergence is
reported).

### Tier R2 — Witnessed Derivation Disclosure

Where derivation is witnessed during operation (e.g. an assessment
materialised into acceptance evidence under separately authorised
surfaces, or an assessment cited in a governance briefing), the witness
record carries the full contract identity and contributor digests, so that
R1 recompute remains available even after the underlying records are
revised by Iceberg-preserved later revisions. R2 makes tension replay
possible across record evolution: the witnessed digests pin the exact
record states the assessment was derived from.

### What replay does NOT require

- No regenerated response (the D04 replay principle applies by analogy:
  the replay object is the materialised inputs + witness, not a re-run of
  any generative process — tension has no generative process at all).
- No persistence of assessments for replay: on-demand recompute is the
  mechanism (TDI-D4 §3). Evidence materialisation, where authorised, is a
  witness, not a replay source.

## 4. Acceptable Variance

**None in score. None in band. None in identity.**

The only permitted presentational variance is:

- `DerivedAt` values differ between re-derivations (excluded from
  equality);
- contributors may be reordered in presentation (canonical ordering is
  applied before identity hashing; identity is unaffected);
- optional `Band` may be omitted by a producer (when present it must match
  the versioned mapping exactly).

Any other variance is a defect of record.

## 5. Determinism Test Obligations (for future implementation)

The future TENSION-IMPLEMENTATION-01 test suite must include, at minimum:

1. **Cross-revision isolation:** identical inputs under different
   revisions yield different identities and may yield different scores;
   each is internally consistent.
2. **Reordering invariance:** contributor order permutation leaves score,
   band and identity unchanged.
3. **Digest pinning:** changing any contributor digest changes identity
   and (where the weight function is digest-sensitive) may change score —
   but never silently: the new assessment is a new identity.
4. **R1 regression fixture:** derive → revise an underlying record with
   Iceberg-preserved revision → recompute against pinned digests →
   identical result.
5. **No-environment-dependence:** same inputs, different hosts/times →
   identical outputs (satisfied structurally by purity, asserted by test).

These are design obligations recorded now so that implementation cannot
ship without them; this commission creates no tests.

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D5-1 | Equivalent inputs must yield equivalent outputs, absolutely | ADR-0160 §8; CAV-1 | Zero variance in score/band/identity; presentational variance only (§4) | Any other variance is a defect of record |
| TR-D5-2 | Policy constants are already versioned-with-determination in the runtime | `AcceptanceFloor`/`ReversalDelta`/`PolicyOfRecord` (internal/synaptic) | `DerivationRevision` carries all thresholds/weights and participates in identity (TID-ID3) | Policy evolution never silently re-interprets history |
| TR-D5-3 | The runtime distinguishes deterministic replay from witnessed replay of non-deterministic surfaces | D04 replay model (Materialised Request + Manifest + Witnessed Response); I05 R1/R2 practice | R1 recompute / R2 witnessed disclosure adopted for tension (§3) | Tension needs only R1 in the common case; R2 covers record evolution |
| TR-D5-4 | C-4 prohibits any lens/MPV/conditioning coupling | C-4 (I05); `cmd/lrv/provider_llm.go:173` disclosure sense subsumed on implementation only | Provider-LLM output is a prohibited input (§2) | Disclosure prose is outside the primitive |
| TR-D5-5 | Recompute must outrank stored evidence | TDI-D4 §5; ADR-0160 §7 "evidence only" | Materialised artefacts are witnesses; recompute wins on divergence | Evidence is self-verifying |
| TR-D5-6 | Determinism must be testable, not just designed | TD-WS-01 A-1/A-2 assumptions marked Verify | §5 test obligations recorded for TENSION-IMPLEMENTATION-01 | Implementation cannot claim determinism without them |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified by construction (§2) — structural purity + prohibited-input list |
| A-2 | Replay requirements are achievable | Verified: R1 requires only store digests + policy constants, both already runtime-standard |
| A-3 | All derivation providers share a common contract | Verified: one Assess function; providers supply signals only |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — replay never requires stored tension |
| A-5 | Existing service boundaries remain valid | Verify at implementation: R1 digest checks are read-only against the store |

## 8. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).

# TDI-D6 — Tension Derivation Matrix

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D6 (Derivation Matrix)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable adjudicates the eight authorised candidate derivation
inputs (TDI-6) as **Valid / Conditional / Rejected**, using the ratified
definition (ADR-0160 §2), the TD5 derivation model, and the operational
evidence of the I05 battery (CE-1..CE-8). The matrix binds the provider
contract: a Rejected input cannot enter any TensionSignal (TDI-D3 §3).

The governing distinction comes from the ratified definition: tension is
**unresolved opposing influence between records of record**. An input is
Valid where it evidences unresolved opposition; Conditional where it does
so only under stated conditions; Rejected where it evidences certainty,
absence, or an adjudicated (i.e. resolved) state.

## 2. Matrix of Record

| # | Derivation input | Verdict | Conditions | Evidence |
|---|---|---|---|---|
| 1 | **Contradiction** (surfaced contradiction entities, opposing assertions in graph) | **Valid** | None — a surfaced contradiction is by definition unresolved opposing influence | I05 CE-2 (competing trusted sources, both retained, conflict exposed); I05 CE-5 (supports vs contradicts between identical entities); contradiction entities are first-class artefacts (promote.go:158; ADR-0118 D-6 lineage) |
| 2 | **Support/Opposition Balance** (multiple supporting vs opposing records in one scope) | **Valid** | Requires ≥ 2 records with opposing sides in the same scope; balance alone (all-support or all-oppose) is certainty, not tension | TD1 sufficient conditions; TD5 §3 derivation matrix; SG findings: relationship influence operates through type/direction/acceptance-state (D04-I6 determination 8) |
| 3 | **Confidence Reversal** (new evidence reverses prior confidence beyond reversal threshold) | **Valid** | Delta must cross the versioned reversal threshold; below-threshold movement is ordinary revision, not opposition | I05 CE-3 (0.92 → 0.12, delta 0.80 escalated to governance review, history preserved); `ReversalDelta` policy constant (synaptic.go:86; graph.go:133) |
| 4 | **Provenance Divergence** (identical relationship, divergent provenance chains) | **Valid** | Chains must be retained in record (no collapse); divergence alone with corroborated content may lower band — condition: chain divergence without content divergence is MODERATE-band ceiling | I05 CE-7 (ALPHA/BETA provenance conflict retained); CE-1 (conflicting evidence sets, disagreement recorded) |
| 5 | **Governance Churn** (repeated review/escalation of the same subject) | **Conditional** | Valid as tension only while review outcomes remain unsettled (subject repeatedly re-entering review without adjudication); once adjudicated, opposition is resolved and the input expires | TD1: governance review status is not itself tension (non-characteristics); TD4: ADR-0160 §3 distinguishes review from tension; TI-1..TI-4 governance interactions |
| 6 | **Understanding Divergence** (competing candidate digests over one formation scope) | **Valid** | Divergence-of-record only (digest comparison over formed understandings); engram candidates are never directly consumed (DESIGN-04 D-6) | I05 influence legs (candidate digests `0a645d04…` vs `d3a46e3d…` under changed declared inputs); `Formulate`/`replay.go` digest discipline (synthesis.go:164) |
| 7 | **Revision Instability** (frequent revision chains on the same subject) | **Conditional** | Revision *frequency* alone is maintenance activity, not opposition; valid only when revisions alternate in a property that would otherwise generate tension (e.g. alternating confidence directions, alternating classification) | Relationships are never silently overwritten — revisions retain provenance (R1→R2→R3, I05 §6); TD5: revision history Conditional |
| 8 | **Temporal Instability** (conflicting temporal characterisations) | **Conditional** | Valid only when temporal windows **overlap**; disjoint windows are distinct temporal facts, not unresolved opposition (they are recordable as temporal distinction without tension) | I05 CE-4 (2023 depends_on vs 2026 independent_of → TemporalDistinct, escalation NOT triggered — disjoint windows are not logical contradiction) |

### Rejected-without-condition inputs (none)

No authorised candidate is rejected outright. However, the following
**non-authorised inputs are affirmatively rejected** and cannot enter a
signal:

| Non-authorised input | Rejection basis |
|---|---|
| Exact duplicate volume | Duplicates are reconciled, not opposed — I05 batch leg reconciled 1,198 duplicates through `ExactDuplicateDelta` (graph.go:129) without contradiction; volume is certainty about sameness |
| Low confidence alone | Uncertainty alone is insufficient to establish tension (ADR-0160 §3: distinction from uncertainty) |
| Incompleteness / missing records | Incompleteness is not tension (ADR-0160 §3) |
| Lens / MPV / conditioning state | C-4 protection; provider-LLM and conditioning surfaces are outside the primitive |
| Adjudicated outcomes (accepted/rejected relationship after governance) | A governance decision resolves opposition; resolved state is not unresolved influence (unless new opposing evidence arrives — then it is input 1 or 2 again) |

## 3. Weight Functions (design sketch)

Each Valid/Conditional input maps to a deterministic weight function over
recorded state, versioned by DerivationRevision. Indicative shapes (final
constants are an implementation-commission concern):

| Input | Indicative weight basis |
|---|---|
| Contradiction | Conflict type severity × evidence-set cardinality (Logical/Temporal/Source/Semantic/Classification as recorded on contradiction entities) |
| Support/Opposition Balance | Opposition share of declared records in scope, tempered by acceptance states |
| Confidence Reversal | Delta magnitude relative to `ReversalDelta` |
| Provenance Divergence | Chain divergence depth × corroboration damping |
| Governance Churn | Review re-entry count × unsettled-outcome indicator |
| Understanding Divergence | Digest divergence over formation scope (divergence-of-record measure) |
| Revision Instability | Alternation count of tension-generating properties across the revision chain |
| Temporal Instability (overlapping windows) | Overlap extent × characterisation distance |

Conditional inputs evaluate to weight `0.0` (contributor refused by the
builder) whenever their stated conditions are unmet — including CE-4-style
disjoint temporal windows and adjudicated governance subjects.

## 4. Axis Mapping

| Input | Axis (TD1 taxonomy) |
|---|---|
| Contradiction, Support/Opposition Balance, Confidence Reversal, Provenance Divergence, Revision Instability, Temporal Instability | Relationship (when sourced from relationship records) / Assertion (when sourced from assertion-stage objects) |
| Governance Churn | Governance |
| Understanding Divergence | Understanding |

An input may legitimately serve two axes (e.g. Confidence Reversal from an
assertion-stage submission is Assertion tension; from an accepted
relationship record it is Relationship tension). The axis is a property of
the contributor's record type, decided by the provider at emission — the
plane does not re-classify.

## 5. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D6-1 | Surfaced contradictions are the strongest and simplest tension evidence | CE-2/CE-5; contradiction entities first-class (promote.go:158) | Input 1 Valid unconditionally | Surfaced contradiction implies ≥ MODERATE relationship tension (formalised in TDI-D9) |
| TR-D6-2 | Reversal beyond a versioned threshold is unresolved opposition | CE-3 (delta 0.80 → review, history preserved); `ReversalDelta` (graph.go:133) | Input 3 Valid above threshold | Below-threshold movement must not emit contributors |
| TR-D6-3 | Disjoint temporal windows are distinction, not opposition | CE-4 (TemporalDistinct — no escalation) | Input 8 Conditional on window overlap | Builder must refuse disjoint-window temporal contributors |
| TR-D6-4 | Provenance divergence without collapse is real opposition | CE-7 (ALPHA/BETA chains retained) | Input 4 Valid; chains retained in record | No provenance collapse in any derivation path |
| TR-D6-5 | Duplicates and low confidence are certainty/uncertainty, not tension | Batch leg 1,198 duplicates reconciled; ADR-0160 §3 uncertainty distinction | Rejected (non-authorised inputs table) | Duplicates and bare low confidence cannot enter signals |
| TR-D6-6 | Engram candidates must not feed derivation | DESIGN-04 D-6 (engram candidates never directly consumed) | Input 6 Conditional on divergence-of-record only | Understanding tension derives from formed understandings |
| TR-D6-7 | Adjudicated state is resolved state | ADR-0160 §3 (review ≠ tension); I05 governance outcomes | Governance Churn expires on adjudication; adjudicated outcomes rejected | Churn cannot outlive its unsettled condition |

## 6. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: all weight bases are functions of recorded state + versioned constants |
| A-2 | Replay requirements are achievable | Verified: every weight input is a record digest or policy constant |
| A-3 | All derivation providers share a common contract | Verified: the matrix is enforced inside the shared builder (TDI-D3 §3) |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) |
| A-5 | Existing service boundaries remain valid | Verify at implementation: matrix enforcement must live in the tension plane, not in provider copies |

## 7. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).

# TDI-D7 — Tension Assessment Taxonomy

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D7 (Assessment Taxonomy)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable determines the assessment band taxonomy for Tension
assessments: the labelled tiers through which the advisory signal is
surfaced to consumers. It must preserve the ratified governance doctrine —
tension is an **advisory signal** that may inform, highlight, prioritise
and surface, and may never approve, reject, classify, escalate or override
without explicit governance logic (ADR-0160 §9; CAV-4).

## 2. Band Model Determination

**Adopted: five ordered bands — NONE, LOW, MODERATE, HIGH, CRITICAL — as
versioned policy constants.** The continuous-only alternative (publishing
only TensionScore with no bands) is evaluated and rejected (§3).

Properties of the model:

1. **Ordered and monotone.** NONE < LOW < MODERATE < HIGH < CRITICAL.
   Higher score under the same revision can never yield a lower band.
2. **Versioned.** The mapping (score → band) is a policy constant set
   carried by `DerivationRevision`. Changing thresholds is a revision act:
   historical assessments remain interpretable under their own revision
   (TID-ID3).
3. **Derived, never authored.** Band is a pure function of score
   (`Band(score, policy)`, TDI-D2 §3). No producer may set a band
   directly. A band disagreeing with its own score is a contract violation
   (T-I2).
4. **Advisory-only.** Bands are labels for surfacing. They carry no
   authority and can gate nothing alone (§4).
5. **Axis-uniform.** The same mapping applies across all four axes
   (Assertion, Relationship, Understanding, Governance). Cross-axis
   comparability is a feature: a governance briefing can rank relationship,
   understanding and governance tensions on one scale without importing
   four vocabularies.

### Mapping of record (initial revision, indicative)

| Band | Score range (indicative) | Advisory meaning |
|---|---|---|
| NONE | 0.0 | No unresolved opposing influence observable in scope |
| LOW | (0.0, 0.25] | Peripheral opposition; visible to discovery, not prioritised |
| MODERATE | (0.25, 0.50] | Material unresolved opposition; worth surfacing in briefings and discovery results |
| HIGH | (0.50, 0.75] | Strong opposition; merits prioritisation in review queues |
| CRITICAL | (0.75, 1.0] | Maximal recorded opposition; full visibility owed to governance and operators |

The final constants are set at implementation under a DerivationRevision
act; the band *structure* (five ordered, versioned, axis-uniform bands) is
the determination of this deliverable.

## 3. Continuous-Only Alternative — Evaluated and Rejected

The alternative — expose only TensionScore, leave labelling to consumers —
was rejected for three reasons:

1. **Scale drift.** Without a shared mapping, each consumer would
   independently decide what a 0.6 score "means", silently re-scaling
   advisory pressure across services — the exact failure T-I2 exists to
   prevent.
2. **Governance legibility.** Governance consumes tension as advisory
   input (ADR-0160 §9). Discrete, named bands give governance a stable,
   auditable vocabulary ("assessed HIGH under revision R2") that raw
   decimals do not, and that survives recompute verbatim.
3. **Priority routing.** Pathfinder-style discovery surfacing and operator
   queues need thresholded tiers to prioritise without bespoke per-service
   thresholds.

Score remains fully exposed alongside band; bands add a shared vocabulary,
not a lossy projection.

## 4. Governance Interaction Constraints (binding)

Per ADR-0160 §9 and CAV-4, for every band including CRITICAL:

| Permitted | Prohibited without explicit governance logic |
|---|---|
| Inform | Approve |
| Highlight | Reject |
| Prioritise | Classify |
| Surface | Escalate |
| | Override |

CRITICAL is a visibility obligation, not an authority escalation. A
CRITICAL assessment does not invoke governance review by itself; it
ensures that when a human or governance process looks, the opposition is
impossible to miss. Explicit governance logic (existing mechanisms such as
review-required routing) may *reference* tension as one input among many;
it may never be *determined* by it.

## 5. Interaction with Derivation Inputs (TDI-D6)

Certain matrix determinations impose band floors independent of score
weight, expressed as policy constants of the revision:

- A surfaced contradiction entity in scope ⇒ relationship tension band
  **≥ MODERATE**, deterministically (formalised in TDI-D9 §4).
- Conditional inputs with unmet conditions contribute weight 0.0 and
  cannot raise the band (e.g. CE-4 disjoint temporal windows cannot push
  a band above what other inputs justify).

Floors are still pure functions of recorded state — they preserve
determinism while encoding ratified doctrine (contradiction generalised
by tension, contradiction always at least materially tense).

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D7-1 | Advisory pressure needs a shared, non-drifting vocabulary | ADR-0160 §9; T-I2 | Five ordered bands as versioned policy constants (§2) | Continuous-only alternative rejected (§3) |
| TR-D7-2 | Band must never be authored by producers | TD5 derivation model (weights are plane-side); T-I2 | Band = pure function of score (§2 property 3) | Contract violation if band ≠ mapping(score) |
| TR-D7-3 | Threshold evolution must not re-interpret history | TID-ID3; policy-constant precedent (`AcceptanceFloor`/`ReversalDelta`, synaptic.go) | Mapping carried by DerivationRevision (§2 property 2) | Historical bands recomputable under their own revision |
| TR-D7-4 | No band may gate governance alone — including CRITICAL | CAV-4; ADR-0160 §9 PX-1..PX-4 | §4 permitted/prohibited table holds for every band | CRITICAL = visibility obligation, not escalation |
| TR-D7-5 | Contradiction doctrine must express itself in the taxonomy | ADR-0160 contradiction relationship determination; TDI-D9 | Contradiction-in-scope ⇒ ≥ MODERATE floor (§5) | Floor is a policy constant, preserving determinism |
| TR-D7-6 | Cross-axis comparability is required for briefings and discovery | TD7 service matrix (Pathfinder consumer, Governance consumer) | Axis-uniform mapping (§2 property 5) | One scale across axes; no per-service vocabularies |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: band is a pure function of score; floors are policy constants |
| A-2 | Replay requirements are achievable | Verified: band recomputable from score + revision constants |
| A-3 | All derivation providers share a common contract | Verified: producers cannot emit bands; mapping is plane-side |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — bands live on transient assessments |
| A-5 | Existing service boundaries remain valid | Verify at implementation: consumers read bands via the shared contract only |

## 8. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).

# TDI-D8 — Tension Service Integration Design

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D8 (Service Integration Design)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable produces the formal integration model for Tension across
the estate: producer matrix, consumer matrix, stewardship matrix and
dependency matrix, each with concrete integration points in the current
runtime. It carries the TD-7 service interaction matrix and the candidate
matrix forward into implementation-grade specificity, under the ratified
ownership model (ADR-0160 §5) and the import discipline (TDI-D2 §4).

## 2. Producer Matrix

| Service | Produces? | Axis | Concrete integration points |
|---|---|---|---|
| Synaptic | Yes | Relationship (and Assertion for assertion-stage submissions) | After `classifyAgainstGraph` (graph.go) during relate; after `persistContradictionEntities` (promote.go:158) during promotion; read-side via `ListContradictions` (trace.go:180), `NegationOf`/`NegationPairs` (vocabulary.go:172). Emits TensionSignals from relationship records, contradiction entities, confidence state, provenance chains |
| Synthesis | Yes | Understanding | From `Formulate` (synthesis.go:164) and `replay.go`: competing understanding digests over one formation scope (divergence-of-record). Engram candidates excluded (DESIGN-04 D-6) |
| Governance estate (`internal/reeval`) | Yes | Governance | From recorded routing/evaluation state (`governanceRouting`, reeval/governance.go:34; engine.go:392): unsettled repeated review/escalation of the same subject (per TDI-D6 input 5 conditions) |
| RegistryHub | No | — | Definition consumer only; no derivation surface under this design |
| Pathfinder | Future-possible | Assertion/Relationship (discovery pressure) | TD7: discovery pressure may surface tension candidates — a future discovery-side derivation surface, gated by its own commission |
| Lattice | No | — | Host of underlying records only |
| Iceberg | No | — | Preservation/replay witness support (R2, TDI-D5) only |

## 3. Consumer Matrix

| Service | Consumes? | Permitted consumption (ADR-0160 §9) | Concrete integration points |
|---|---|---|---|
| Governance estate | Yes | Inform / highlight / prioritise / surface — never determine | Governance review queues and briefing surfaces may present assessments alongside review-required routing; tension never sets `governanceRouting` outcomes (reeval/governance.go:34) |
| Pathfinder | Yes | Surface in discovery results | Discovery results may carry relationship/understanding tension bands as advisory context (per TD7: Pathfinder consumer). Gated by CF-PFR-2 caution: **Discovery Influence = NOT ESTABLISHED** — tension surfaces discovery context; it must not silently resolve or promote CF-PFR-2 (DESIGN-05 disposition §10) |
| Synthesis | Yes | Inform understanding formation context | Formation inputs may include relationship-tension assessments as advisory context; tension never participates as a declared corpus member by itself — it is derived, not knowledge (RegistryHub boundary) |
| Synaptic | Yes | Prioritise review queues, surface contradiction context | Review-required queues may order by tension band; contradiction surfacing already precedes tension (TDI-D9) |
| RegistryHub | Possible | Inform definitional maintenance | Definitional records may carry assessments as evidence of contested usage; no ownership implied |
| Lattice / Iceberg | Indirect | Witness/replay support | R2 witnessed derivations and record revisions (Iceberg-preserved) enable R1 recompute |
| `cmd/lrv`, `cmd/lattice` | Yes (read-only display) | Surface in operator output | Operator-facing display of assessment bands; the `cmd/lrv` provider-disclosure sense ("disclose the tension in EXPLANATION", provider_llm.go:173) remains a conditioning/LLM surface outside the primitive and is untouched by C-4 |

## 4. Stewardship Matrix

No service stewards the primitive. Stewardship entries denote scoped
custody of derivation surfaces for their own emissions only.

| Service | Steward role |
|---|---|
| `internal/tension` (the plane) | Owns the primitive vocabulary, scoring, banding, identity — the only steward of the primitive itself |
| Synaptic | Scoped derivation-surface custody: relationship (and assertion) tension emissions |
| Synthesis | Scoped derivation-surface custody: understanding tension emissions |
| Governance estate | Scoped derivation-surface custody: governance tension emissions |
| Everyone else | None |

## 5. Dependency Matrix

| Edge | Direction | Status |
|---|---|---|
| Synaptic → tension | Consumer + producer | Permitted (first provider) |
| Synthesis → tension | Consumer + producer | Permitted |
| reeval → tension | Consumer + producer | Permitted |
| Pathfinder → tension | Consumer (future) | Permitted, gated by CF-PFR-2 caution |
| tension → contract/gen, store | Read-only seam | Permitted |
| tension → any service | — | **Prohibited** (ADR-0160 §5; TD-WP4) |
| Service A → Service B via tension | — | **Prohibited** (sibling services never import each other — §33/§35 audit) |
| tension → internal/generation | — | **Prohibited** (C-4) |
| Any package → materialised tension evidence as authoritative source | — | **Prohibited** (ADR-0160 §7) |

## 6. Integration Sequences (illustrative, design-level)

### 6.1 Relationship tension on contradiction surfacing

```
Synaptic relate pipeline
  → classifyAgainstGraph detects conflict
  → governance routing (reeval) classifies (existing behaviour — unchanged)
  → persistContradictionEntities writes contradiction entity (existing behaviour — unchanged)
  → [tension surface] Synaptic emits TensionSignal:
      scope = subject relationship scope
      axis  = Relationship
      contributors = the two opposing records + digests + sides
  → tension plane Assess → TensionAssessment (band ≥ MODERATE per TDI-D9 floor)
  → advisory consumers may read the assessment
```

Existing Synaptic and Governance behaviour is untouched; the tension
surface reads what promotion already recorded.

### 6.2 Understanding tension at formation

```
Synthesis Formulate produces/encounters divergent understanding digests
  → [tension surface] Synthesis emits TensionSignal (axis Understanding)
  → tension plane Assess
  → formation context may carry the advisory band
```

### 6.3 Replay of a historical assessment (R1)

```
Consumer cites assessment identity
  → tension replay: recover contributor digests from identity/evidence
  → verify digests against store (read-only)
  → re-Assess under recorded DerivationRevision
  → identical score/band ⇒ replay PASS; divergence ⇒ determinism defect of record
```

## 7. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D8-1 | Every service interaction in TD-7 maps to real integration points | Runtime audit: promote.go:158, trace.go:180, vocabulary.go:172, synthesis.go:164, reeval/governance.go:34 | §2/§3 matrices name exact functions | Implementation consumes specific seams, not abstractions |
| TR-D8-2 | Existing governance behaviour must be untouched by tension | CAV-4; ADR-0160 §9; C-3 (governance boundary binding) | §6.1 sequence: routing/classification unchanged; tension reads afterwards | No governance modification in TENSION-IMPLEMENTATION-01 |
| TR-D8-3 | Discovery consumption must not resolve CF-PFR-2 | DESIGN-05 disposition §10 (Discovery Influence NOT ESTABLISHED, routed to Future LRV2) | §3 Pathfinder caution embedded in consumer matrix | Tension surfacing ≠ discovery influence promotion |
| TR-D8-4 | Engram candidates excluded from all integration | DESIGN-04 D-6 | §2 Synthesis producer note | Understanding tension derives from divergence-of-record only |
| TR-D8-5 | Operator surfaces read but never write tension | C-4; LRV protection; ADR-0160 §7 | §3 cmd/* read-only display | Provider disclosure sense subsumed on implementation only |
| TR-D8-6 | No service-to-service coupling may arise through tension | Sibling-import discipline (§33/§35 audit); TD-WP4 | §5 dependency matrix prohibitions | Tension is a shared plane, not a broker |

## 8. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: all integration points read recorded state; scoring stays plane-side |
| A-2 | Replay requirements are achievable | Verified: §6.3 replay path uses only store digests + revision constants |
| A-3 | All derivation providers share a common contract | Verified: three initial providers bind the same SignalBuilder/Assessor surfaces |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — no integration point writes tension |
| A-5 | Existing service boundaries remain valid | Verify at implementation: §5 prohibited edges must hold in code review and CI import checks |

## 9. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).

# TDI-D9 — Contradiction Integration Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D9 (Contradiction Integration)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable determines the interaction between **Contradiction** and
**Tension**. The ratified doctrine is explicit and protected (CAV-6):
*Contradiction remains the authoritative conflict artefact; the
investigation shall not merge contradiction and tension.* The accepted
distinction (ADR-TENSION-001 §3, ratified): tension generalises what
contradiction specialises — all contradictions may possess tension; not
all tension requires contradiction.

## 2. The Two Constructs

| Property | Contradiction | Tension |
|---|---|---|
| Ontology | Authoritative conflict artefact — a record of record (persisted via `persistContradictionEntities`, promote.go:158; typed relationships lineage per ADR-0118 D-6) | Derived, recreatable analytical signal — not a record of record (ADR-0160 §7) |
| Existence | Explicit conflicting state, declared and persisted | Measured unresolved opposing influence, derivable at any time |
| Creation | Governance-promotion pipeline (relate → classify → promote) | Derivation surfaces reading recorded state |
| Mutability | Created, resolved, escalated by governance — never by tension | Never created, modified or deleted by anything; it is recomputed |
| Consumption | Governance (admissibility decisions); Synthesis (contradiction available to understanding, never hidden — SYNP4-T3) | Advisory signal: inform/highlight/prioritise/surface (ADR-0160 §9) |

## 3. Integration Determinations

### D9-1: Direction of influence

**Contradiction → Tension is the only permitted direction of record
influence.** A surfaced contradiction entity in scope is a **Valid,
unconditional derivation input** (TDI-D6 input 1) and deterministically
implies relationship tension at band **≥ MODERATE** (TDI-D7 §5 floor).

**Tension → Contradiction is prohibited.** Tension never:

- creates a contradiction entity;
- modifies, resolves, escalates or classifies a contradiction entity;
- substitutes for a contradiction entity;
- triggers contradiction persistence.

A CRITICAL tension assessment in a scope with **no** recorded contradiction
means precisely that: strong unresolved opposing influence that has not
(re-)entered the contradiction pipeline. It is an advisory observation
about recorded state — not a conflict artefact, and not an instruction to
manufacture one.

### D9-2: Contradiction does not exhaust tension

Tension exists without contradiction wherever unresolved opposing
influence arises from non-contradiction inputs:

- support/opposition balance across records without a surfaced contradiction
  entity (TDI-D6 input 2);
- confidence reversal beyond `ReversalDelta` that has not (yet) produced a
  contradiction entity (input 3; CE-3 — escalation to review, history
  preserved, but review ≠ contradiction);
- provenance divergence with retained chains (input 4; CE-7);
- understanding divergence (input 6);
- unsettled governance churn (input 5).

Conversely, contradiction subsumes into tension: every surfaced
contradiction contributes to the tension assessment of its scope.

### D9-3: Conflict-type mapping

The five recorded conflict types (Logical, Temporal, Source, Semantic,
Classification — as exercised in the I05 battery) map to tension
contributors as follows:

| Conflict type | Tension treatment |
|---|---|
| Logical | Full contributor; strongest weight basis; CE-2 competing trusted sources |
| Temporal | Contributor **only when temporal windows overlap** (CE-4 TemporalDistinct is distinction, not tension — TDI-D6 input 8) |
| Source | Contributor weighted by provenance-chain divergence (CE-7; chains retained, no collapse) |
| Semantic | Full contributor; supports/contradicts vocabulary opposition (CE-5) |
| Classification | Full contributor; governance-classification opposition feeds governance-tension axis when sourced from governance estate |

The mapping is a policy constant of the DerivationRevision.

### D9-4: Resolution semantics

When governance resolves a contradiction (accept/reject/escalate with
adjudication), the tension assessment of the scope changes **as a
derivation side-effect**: the contradiction remains a record (its
resolution is recorded), but the *unresolved* opposition it represented is
gone, so subsequent re-derivation yields a lower band — computed purely
from the new recorded state. There is no deletion, no expiry job, no
reconciliation process: tension falls because the inputs changed.

This is the derived-only doctrine working as designed (P-2): resolution
resolves tension as a consequence of recorded state, not as a maintenance
action against tension state (which does not exist).

### D9-5: Mass contradiction events

CE-8 (mass import, 1000+ relationships, subset contradicting): conflicts
surface per-record as contradiction entities (non-conflicting records
continue processing — evidenced in the I05 batch leg). Derivation is
unaffected by volume: each contradicting pair contributes its own
contributors in its own scope; no batch-level tension artefact is created.
Determinism holds at any cardinality because scoring is per-scope and pure.

## 4. The ≥ MODERATE Floor (formalisation)

Where a surfaced contradiction entity exists in scope, the relationship
tension assessment of that scope satisfies:

```
band(assessment) ≥ MODERATE        (policy constant, versioned by DerivationRevision)
```

Rationale: a persisted, authoritative conflict artefact is by definition
material unresolved opposition (until adjudicated) — an assessment below
MODERATE in the presence of a live contradiction entity would contradict
the programme's own records. The floor is implemented as a pure policy
function (score floor or post-scoring clamp), deterministically, so replay
(TDI-D5) reproduces it exactly.

## 5. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D9-1 | Contradiction is the authoritative artefact; tension is derived signal | CAV-6; ADR-0160 §3, §7; contradiction entities persisted at promote.go:158 | §2 table; D9-1 direction of influence | One-way influence; no merging |
| TR-D9-2 | "Tension generalises / contradiction specialises" must be operationally true | Ratified distinction (ADR-TENSION-001 §3; I05 disposition) | D9-2: contradiction ⇒ tension contributor; tension exists without contradiction | Both halves of the maxim are enforced by the matrix |
| TR-D9-3 | Conflict types already recorded distinguish real opposition from temporal distinction | I05 CE-2/CE-4/CE-5/CE-7 evidence | D9-3 mapping table | Disjoint temporal windows excluded by condition |
| TR-D9-4 | Resolution must lower tension without any tension-side action | P-2 derived doctrine; I05 governance outcomes | D9-4: side-effect semantics; no deletion/expiry/reconciliation | Nothing to clean up — tension state does not exist |
| TR-D9-5 | Tension must not fabricate or trigger contradiction artefacts | D9-1 prohibition; CAV-4 (no governance triggering) | CRITICAL band with no contradiction = advisory observation only | No manufacturing of conflict records |
| TR-D9-6 | Mass events must not break determinism or processing | CE-8; I05 batch leg (1,198 duplicates reconciled) | D9-5: per-scope derivation; no batch artefacts | Volume independence |

## 6. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: floor and conflict-type mapping are versioned policy constants; scoring is pure |
| A-2 | Replay requirements are achievable | Verified: contradiction entities are persisted records — their presence/absence is digest-visible |
| A-3 | All derivation providers share a common contract | Verified: Synaptic emits contradiction-derived contributors through the standard builder |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7); the authoritative artefact in this pairing is the contradiction entity, which already exists |
| A-5 | Existing service boundaries remain valid | Verify at implementation: tension reads contradiction entities via store seam only — no Synaptic→reeval or reeval→Synaptic import |

## 7. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).

# TDI-D10 — Tension Implementation Recommendation

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D10 (Implementation Recommendation)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable assesses implementation readiness for the Tension
primitive against the full TDI design corpus (TDI-D1..D9), produces the
consolidated deliverable tracking matrix and assumption register required
by the commission addendum, and issues the implementation recommendation
required by AC-TDI-10:

**NO IMPLEMENTATION REQUIRED · IMPLEMENTATION RECOMMENDED · IMPLEMENTATION
REQUIRED.**

## 2. Readiness Assessment

### 2.1 Doctrine readiness — COMPLETE

Every doctrinal question the definition act reserved for this design act
has been answered without re-litigating any protected determination
(CAV-1..CAV-7 preserved throughout):

| Question | Answered by | Status |
|---|---|---|
| How is tension represented? | TDI-D1 contract (five types, identity rules) | Complete |
| Where does it live in the runtime? | TDI-D2 package architecture | Complete |
| How do services contribute derivations? | TDI-D3 provider model | Complete |
| When are assessments generated? | TDI-D4 generation model (on-demand primary) | Complete |
| What are the replay obligations? | TDI-D5 replay tiers (R1/R2) | Complete |
| Which inputs may drive derivation? | TDI-D6 matrix (6 Valid, 2 Conditional, 0 rejected outright; 6 non-authorised inputs affirmatively rejected) | Complete |
| How is the signal surfaced? | TDI-D7 taxonomy (5 versioned bands) | Complete |
| How does each service integrate? | TDI-D8 matrices with concrete seams | Complete |
| How does tension interact with contradiction? | TDI-D9 (one-way influence, ≥ MODERATE floor, side-effect resolution) | Complete |

### 2.2 Runtime readiness — VERIFIED

The design consumes only mechanisms that already exist and operate:

- contradiction entities, conflict types, policy constants, rungs
  (`internal/synaptic` — promote.go:158, graph.go, synaptic.go:84–86);
- digest-divergence discipline (`internal/synthesis` Formulate/replay.go);
- governance routing payloads (`internal/reeval` governance.go:34);
- derived-signal precedent (`internal/understandingevent/signals.go`,
  `internal/repository` IDX);
- two-tier replay practice (I05 battery; D04 replay model).

No new record classes, no new persistence, no governance changes, no LRV
surface changes are required by the design. `internal/tension` does not
exist and must be created by the implementation act.

### 2.3 Risk posture

| Risk | Mitigation in design | Residual risk |
|---|---|---|
| Tension becomes a de-facto authoritative artefact | No write surface (TDI-D4 §4); no serial identity (TID-ID2); no FA-TENSION | Low — structurally enforced |
| Services re-implement scoring/banding | Single pure scoring path; builder refuses signals, providers never score (T-I4) | Low — contract-enforced |
| Determinism failure | Structural purity (TDI-D2 §3); zero-variance rule (TDI-D5 §4); test obligations recorded for implementation (TDI-D5 §5) | Low, contingent on implementation tests |
| Governance bypass via tension | Advisory-only interaction table for every band incl. CRITICAL (TDI-D7 §4); C-3 preserved | Low |
| Scope creep into LRV/conditioning | C-4 prohibited edges (TDI-D2 §4.2); provider-LLM prohibited input (TDI-D5 §2) | Low |
| Discovery consumption promotes CF-PFR-2 silently | Consumer-matrix caution (TDI-D8 §3) | Low — carried explicitly into implementation constraints |

## 3. Recommendation

**IMPLEMENTATION RECOMMENDED.**

Tension is a ratified core semantic primitive (ADR-0160) with a complete,
evidence-traced runtime design and verified runtime seams. The primitive
currently exists only as doctrine; three services already hold recorded
state from which relationship, understanding and governance tension could
be derived today. Deferring implementation leaves ratified doctrine
unoperationalised while the estate continues emitting informal tension
language (e.g. `cmd/lrv/provider_llm.go:173` disclosure sense, `cmd/lattice/synaptic.go:303`
"claims in tension" prose) without a shared primitive beneath it.

**Recommended next act: TENSION-IMPLEMENTATION-01, issued only after this
design's disposition.** Recommended scope:

1. create `internal/tension` per TDI-D2 §3 skeleton (model.go,
   contracts.go, assessment.go, derive.go, replay.go);
2. implement the TDI-D1 contract types, identity rules and the pure
   scoring/banding path with the TDI-D6 matrix and TDI-D7 mapping as
   versioned policy constants (initial DerivationRevision);
3. wire the Synaptic relationship-tension derivation surface first
   (TDI-D3 §4) — the narrowest, best-evidenced surface;
4. add Synthesis understanding-tension and reeval governance-tension
   surfaces as separately evidenced steps;
5. implement the TDI-D5 §5 determinism test suite (mandatory, not
   optional);
6. read-only operator surfacing (assessment display) in `cmd/lattice`
   only if separately authorised; **no `cmd/lrv` changes whatsoever**
   (C-4);
7. evidence-grade materialisation only for acceptance evidence of the
   implementation act itself (TDI-D4 §5 discipline).

**Explicitly out of scope for TENSION-IMPLEMENTATION-01** (each requiring
its own authority): authoritative persistence / FA-TENSION (rejected,
ratified), governance behaviour changes (C-3), LRV/lens/MPV/conditioning
changes (C-4), CLI command creation beyond authorised read-only surfacing,
Pathfinder discovery-tension surfacing (gated by CF-PFR-2 caution), and
any reopening of I05 or DESIGN-05 determinations (CAV-7).

## 4. Acceptance Criteria Mapping (AC-TDI-1..11)

| AC | Requirement | Satisfied by |
|---|---|---|
| AC-TDI-1 | A runtime contract exists | TDI-D1 (five types, required/optional fields, identity rules, replay requirements) |
| AC-TDI-2 | Package placement is justified | TDI-D2 §2 (all TD-WP4 dimensions; rejected placements re-affirmed) |
| AC-TDI-3 | Dependency direction is defined | TDI-D2 §4 permitted/prohibited edges; TDI-D8 §5 dependency matrix |
| AC-TDI-4 | Replay requirements are defined | TDI-D5 (deterministic input enumeration, R1/R2 tiers, zero-variance rule, test obligations) |
| AC-TDI-5 | Derivation providers are defined | TDI-D3 (provider contract, initial set, extension model); TDI-D6 (input matrix enforced in builder) |
| AC-TDI-6 | Assessment generation is defined | TDI-D4 (G-4 hybrid, on-demand primary); TDI-D7 (taxonomy) |
| AC-TDI-7 | Service integrations are defined | TDI-D8 (producer/consumer/stewardship/dependency matrices + integration sequences) |
| AC-TDI-8 | Contradiction interaction is defined | TDI-D9 (one-way influence, floor, side-effect resolution, conflict-type mapping) |
| AC-TDI-9 | Implementation readiness is assessed | §2 (doctrine COMPLETE, runtime VERIFIED, risk posture) |
| AC-TDI-10 | A future implementation path is recommended | §3 (IMPLEMENTATION RECOMMENDED; TENSION-IMPLEMENTATION-01 scoped) |
| AC-TDI-11 | Evidence completeness — every recommendation traces to ≥ 1 accepted artefact + 1 explicit design rationale | Traceability tables in TDI-D1..D10; every TR-* row cites accepted programme artefacts (ADR-0160, TD1–TD10, I05 deliverables/CE evidence, runtime audit) plus design rationale |

## 5. Evidence Traceability Summary (addendum E-1..E-6 consumption)

| Source | Consumed in |
|---|---|
| E-1 TENSION-DEFINITION-01 DISPOSITION-01 | D1 §2; D4 §3; D7 §2; D9 §2 (placement, persistence, governance doctrine as binding) |
| E-2 ADR-0160 | All deliverables (§2 binding-inputs tables; CAV compliance throughout) |
| E-3 IMPLEMENTATION-05 (D1–D10, A1, SYN-TP1) | D3 §4 (contradiction entities, policy constants, rungs); D6 §2 (CE-1..CE-8 evidence); D9 (contradiction doctrine) |
| E-4 DESIGN-04 (Synthesis) | D3 §4, D6 input 6, D8 §6.2 (divergence-of-record; engram exclusion per D-6) |
| E-5 LRV2 / MPV context | D5 §2 (provider-LLM prohibited input); D8 §3 (disclosure sense subsumed, untouched) |
| E-6 TR-8 | D3 §5, D8 §3 (historical tension senses preserved; unqualified "Tension" = the primitive per ratified reconciliation) |

## 6. Deliverable Tracking Matrix (consolidated, required by addendum)

| Deliverable | Not Started | In Progress | Delivered | Accepted |
|---|---|---|---|---|
| TDI-D1 Runtime Contract | — | — | ✓ | — |
| TDI-D2 Package Architecture | — | — | ✓ | — |
| TDI-D3 Derivation Provider Model | — | — | ✓ | — |
| TDI-D4 Assessment Generation Model | — | — | ✓ | — |
| TDI-D5 Replay & Determinism | — | — | ✓ | — |
| TDI-D6 Derivation Matrix | — | — | ✓ | — |
| TDI-D7 Assessment Taxonomy | — | — | ✓ | — |
| TDI-D8 Service Integration Design | — | — | ✓ | — |
| TDI-D9 Contradiction Integration | — | — | ✓ | — |
| TDI-D10 Implementation Recommendation | — | — | ✓ | — |

## 7. Assumption Register (full, required by addendum)

| ID | Assumption | Status | Disposition |
|---|---|---|---|
| A-1 | Tension remains deterministic | Verify → **Verified** | Structural purity + prohibited-input enumeration (D1 §5, D2 §3, D5 §2); implementation must add D5 §5 tests |
| A-2 | Replay requirements are achievable | Verify → **Verified** | R1 recompute needs only store digests + versioned policy constants, both runtime-standard (D5 §3) |
| A-3 | All derivation providers share a common contract | Verify → **Verified** | Single SignalBuilder/Assessor surface (D3 §3, D4 §4) |
| A-4 | No authoritative persistence required | **Ratified** | ADR-0160 §7; FA-TENSION not authorised; no write surface designed (D4 §4) |
| A-5 | Existing service boundaries remain valid | **Verify at implementation** | Design encodes the observed sibling-import discipline as prohibited edges (D2 §4.2, D8 §5); CI import checks recommended at implementation |
| A-6 (added) | Initial DerivationRevision constants (weights, thresholds, band mapping, floors) can be set without operational tuning data | **Verify at implementation** | Acceptance leg of TENSION-IMPLEMENTATION-01 must exercise the I05 CE scenarios against the initial revision; constants are revisable only by new revision |
| A-7 (added) | Read-only operator surfacing requires no new command surface beyond display | Verify at implementation | Any new CLI behaviour needs its own authority; C-4 excludes `cmd/lrv` entirely |

Unsupported assumptions become recommendations nowhere: A-6/A-7 are
explicitly carried into the recommended implementation scope rather than
assumed away.

## 8. Protected Determinations Audit (CAV-1..CAV-7)

| CAV | Preserved? | Where |
|---|---|---|
| CAV-1 TD-2B classification | Yes — primitive is axis-crossing; relationship tension is a specialisation | D1 §3.3 Axis; D6 §4 |
| CAV-2 placement direction | Yes — `internal/tension` refined, never reconsidered | D2 §2 |
| CAV-3 persistence doctrine | Yes — derived only; caching/evidence gates only | D4 §3 |
| CAV-4 governance doctrine | Yes — advisory-only, all bands | D7 §4 |
| CAV-5 no record class | Yes — no serial identities, no write surface | D1 §4; D4 §4 |
| CAV-6 contradiction preservation | Yes — one-way influence; never merged | D9 throughout |
| CAV-7 I05 closure | Yes — I05 outputs consumed; no acceptance determinations reopened | D3 §4; D6 §2; TR-D3-6 |

## 9. Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY DISPOSITION.** The design
corpus TDI-D1..D10 is complete and traceable. No runtime, package,
fixture, governance or LRV surface has been modified. The Authority is
asked to adjudicate AC-TDI-1..11; on acceptance, the recommended next act
is **TENSION-IMPLEMENTATION-01** within WS-G, scoped per §3 above.
