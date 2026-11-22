# ECOS-F:7:3
# D-5 Governance Doctrine Verification Report (S-7, DV-1..DV-5)

## Status

Deliverable of ECOS-F:7:3 (Part II of the Combined ECOS-F:7:2
Acceptance Determination & ECOS-F:7:3 Commissioning Authority Act).
This report records the executable verification of the five governance
doctrines (DV-1..DV-5) on the foundation surface. Every claim below is
backed by an executable test in `internal/evolution/foundation_test.go`
(32 tests, filesystem provider, in-package) and
`internal/evolution/provider_test.go` (2 black-box tests, three
providers including PostgreSQL, run not skipped).

## DV-1 — Assessment Never Grants

The foundation surface is a propose-class surface: it assembles inputs
and persists a lineage record.

- **Zero-grant-path verification**: a foundation execution over a live
  estate increments the FD record class count by exactly one and
  leaves the subject, candidate and evidence records byte-unchanged
  (verified by pre/post retrieval and byte comparison). No other class
  population changes.
- No execution path persists anything but the FD trigger-event record;
  denials persist nothing at all.
- The persisted record carries `re_evaluation_executed: false`,
  `Review Passes Executed: []` and `Produced State: {}` verbatim.

```text
evidence: zero-grant-path test; FD-record-only persistence; empty
          produced state on the persisted artefact
```

## DV-2 — Trust Never Cached

Trust is resolved at use on every execution through the B-6 behaviour
runtime; nothing is cached across executions.

- Zero matched postures → resolves None with consumed=true (lawful
  fail-closed; ADR-0134; INV-2), execution proceeds, digest of the
  integrated assessment unaffected.
- A strong posture reaching positive resolution → resolves Strong
  within that execution only; a subsequent execution with the posture
  absent re-resolves None (posture-not-cached regression).
- Tri-phase no-cache: executor reuse across None→Strong→None
  transitions re-resolves per execution; the foundation surface
  inherits the same posture through the integrated assessment and its
  own consumption (assessment trust_resolved carried in evidence).
- Divergent postures → resolves None with ambiguous=true.

```text
evidence: trust None / Strong / tri-phase / divergence-ambiguous tests
```

## DV-3 — Visibility Evaluated At Access

Visibility is consumed at access through the B-7 behaviour runtime on
every execution, mirroring the certified :7:1/:7:2 posture.

- Assertion subjects (a ratified gated surface) report gated=true
  (surface consulted); visibility denial of the subject denies the
  execution content-free (denialVisibilityDenied) with the subject and
  evidence reported realised and nothing persisted.
- Relationship subjects (no ratified gated surface) report gated=false
  with the evaluation still executed against the realised view.

```text
evidence: visibility-denial denial test; gated/un-gated posture tests
```

## DV-4 — Engines Propose / Governance Decides

The foundation is an engine surface: it proposes nothing, decides
nothing and transcribes nothing as a decision.

- The persisted record records a trigger event with the process
  outcome Governance Review (decides nothing, INV-2) — never an
  epistemic outcome (Accepted / Enriched / Contradictory are excluded,
  E-1).
- Governance linkage is recorded history attached to provenance; it
  changes no control flow and grants nothing (INV-6).
- The runtime never mutates the candidate, subject or evidence (the
  zero-grant-path test proves byte-stability of all three).

```text
evidence: zero-grant-path test; FD record content verification;
          governance linkage tests (1- and 2-record canonical order)
```

## DV-5 — Schema ≠ Governance

Every persisted artefact is a Register Revision 11 document validated
by the layer-1 contract; no artefact is or contains authority.

- The FD trigger-event record is layer-1-valid on every provider
  (round-trip verification inside the executor; layer-1 validity
  re-checked in the restart verify phase).
- Register-derived gates (candidate class, subject classes, evidence
  classes, trigger enum, record-class and outcome-class enums) fail
  closed on any input outside the ratified sets
  (E-ENUM-MEMBERSHIP, E-REF-TYPING).

```text
evidence: FD record verification tests (both subject classes);
          trigger/class enum gate tests; register/behaviour
          generator gates PASS in the fresh battery
```

## Additional Fail-Closed Verification

The request grammar is closed-key-set and node-faithful (duplicate
keys detected structurally): closed-key, duplicate-key, malformed,
missing-trigger and unsafe-component requests all fail with ET-1 on
channel "foundation-request" and persist nothing. Change-type,
status-field and evidence-subject mismatches fail closed with their
specific violation codes. Determinism is verified by byte-identical
outcomes in fresh stores.

## Doctrine Posture Statement

```text
Schema ≠ Governance                    PRESERVED (executable evidence)
Engines Propose / Governance Decides   PRESERVED (executable evidence)
Assessment Never Grants                PRESERVED (executable evidence)
Trust Never Cached                     PRESERVED (executable evidence)
Visibility Evaluated At Access         PRESERVED (executable evidence)
```

No governance authority migration was identified. S-7 is satisfied.
