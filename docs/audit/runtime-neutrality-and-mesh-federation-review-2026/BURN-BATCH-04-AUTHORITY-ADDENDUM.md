# Burn Batch 04 Authority Addendum

| Field | Record |
|---|---|
| Review | Burn Batch 04 - Runtime Neutrality and Mesh Federation Reality Review |
| Date | 2026-10-31 |
| Status | Authority-facing review evidence |
| Documentary authority | Commissioning user's Burn Batch 03 & 04 Authority Finalisation and Closure commission, 2026-10-31T16:22:36.238+00:00 |
| Evidence basis | Accepted Burn Batch 04 corpus; [Authority Findings](RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md); [Runtime Neutrality Catalogue](RUNTIME-NEUTRALITY-CATALOGUE.md) |
| Acceptance record | [Burn Batch 04 Closure Record](BURN-BATCH-04-CLOSURE-RECORD.md#authority-acceptance-record) |

This addendum records the two interpretations specified by the finalisation
commission. It is authority-facing evidence, not an authority act. It does not
ratify architecture, approve runtime neutrality, create implementation work or
roadmap obligations, assign ownership, or amend an ADR.

The existing Supported / Inferred / Unsupported boundaries remain intact. Neither
conclusion certifies a stable Python RC, a foreign runtime, complete independent
contracts or demonstrated cross-runtime outcomes.

## BB4-AC-01 — Runtime Neutrality Was A Genuine Architectural Objective

### Finding

Burn Batch 04 establishes that runtime neutrality was not introduced as a
late-stage aspiration or retrospective interpretation. The reviewed architecture
contains substantial pre-existing evidence of design activity directed toward
eventual runtime neutrality:

- semantic contracts;
- canonical representations;
- identity abstractions;
- replay abstractions;
- governance abstractions;
- deterministic selection and freeze mechanisms;
- federation-oriented architectural structures.

Burn Batch 04 therefore rejects both historical interpretations:

1. Runtime neutrality is already established.
2. Runtime neutrality was never designed into Chorais.

### Evidence basis

- [B4-AF-01 and B4-AF-06](RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md#b4-af-01---architectural-contracts-exist-beyond-the-python-implementation)
  preserve substantive pre-existing constraints and the distinction between
  contract-determined obligations and implementation behavior.
- [P1 B4-P1-02/04](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#7-durable-pass-1-findings)
  preserve surviving semantic obligations and value-level invariant material.
- [P3 B4-P3-03/07](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings)
  establish concrete canonical reconstruction and separate provenance evidence.
- [P4 CD-F01](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings)
  preserves ordering, selection/freeze, replay and layered identity obligations.
- [P5 MF-F01/02/03](MESH-FEDERATION-READINESS.md#11-durable-findings)
  preserves federation scope, local governance constraints and a signed data seam.

### Supported interpretation

Runtime neutrality is evidenced as a longstanding architectural direction and
design objective supported by substantial architectural groundwork.

"Longstanding" refers to groundwork already present in the reviewed architecture
before this review, not a newly determined project-origin date or an exhaustive
history of every designer's intent. Architectural direction is not achieved
runtime neutrality.

### Unestablished

Independent runtime conformance, execution equivalence, governance equivalence,
replay equivalence, determinism equivalence, identity equivalence and heterogeneous
runtime execution remain unestablished. The [seven RN criteria](RUNTIME-NEUTRALITY-CATALOGUE.md#4-runtime-neutrality-register)
are not collectively satisfied by the direction finding.

### Historical memory

Future reviews must not reinterpret the absence of demonstrated runtime neutrality
as evidence that the architecture was never intentionally designed toward that
objective. Equally, architectural groundwork must not be promoted into achieved
conformance.

## BB4-AC-02 — Python RC Is The Necessary Reference Execution Substrate For Future Runtime Conformance

### Finding

Burn Batch 04 establishes that most remaining runtime-neutrality uncertainties
are conformance questions rather than architecture-formation questions. The major
unresolved areas concern:

- execution conformance;
- governance conformance;
- replay conformance;
- determinism conformance;
- identity conformance;
- federation interoperability.

These require comparison against a stable execution reference.

### Evidence basis

- [B4-AF-02/03/05](RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md#b4-af-02---the-retained-executable-chain-remains-python-supplied)
  preserve the supplied Python execution path, local interfaces and observable
  reference behavior.
- [B4-AF-08/09/11/12](RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md#b4-af-08---replay-addressing-omits-an-input-capable-of-changing-local-policy-evaluation)
  preserve input-addressing, replay comparison, evaluator lifetime and time/state
  boundaries relevant to matching execution.
- [B4-AF-07/14/16](RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md#b4-af-07---identity-agreement-depends-on-scoped-seed-bytes-not-only-algorithms)
  preserve identity, mesh and implementation-population limits.
- [P6's Open Questions Register](RUNTIME-NEUTRALITY-CATALOGUE.md#10-open-questions-register)
  retains complete ingress/value/byte contracts as well as execution-comparison
  questions. These residual contract boundaries are not erased.

### Supported interpretation

The Python implementation currently represents the only evidenced executable
substrate for Chorais in the reviewed corpus.

Consequently, a stable Python RC is a prerequisite reference implementation for
any future runtime-conformance programme.

This is a reference-comparison dependency recorded by the commission, not a
statement that a stable Python RC already exists or that this review certified
one. The remaining full interchange, value-domain and byte-rule boundaries are
still unestablished. "Most" is the qualitative interpretation specified by the
commission, not a new numerical classification or additional technical review.

### Constitutional reference boundary

"Constitutional reference substrate" describes the comparison role in this
interpretation. It does not grant Python an exclusive architectural identity,
create a new constitutional rule, supersede ratified contracts, approve RC
stability, or require preservation of every implementation detail as normative
law.

The prerequisite is not a roadmap, prioritisation decision, commission, required
RC delivery, or requirement to create alternative runtimes. No programme work,
schedule, ownership or follow-on tranche is established.

### Historical memory

Future reviews must distinguish:

- "architecture exists"; and
- "conformance target exists".

They must not assume alternative runtime work can be meaningfully validated
before reference-substrate behavior has stabilised. This preserves the logical
dependency of conformance evidence, not an implementation plan or obligation.

## Preservation boundary

The accepted reports and their earlier uncertainty records remain unchanged
except for documentary link corrections required by relocation. The acceptance
and administrative lifecycle decisions are recorded separately in the
[closure record](BURN-BATCH-04-CLOSURE-RECORD.md).
