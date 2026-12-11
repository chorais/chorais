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
