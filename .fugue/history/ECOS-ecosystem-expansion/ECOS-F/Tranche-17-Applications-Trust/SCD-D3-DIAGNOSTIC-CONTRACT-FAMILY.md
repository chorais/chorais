# SCD-D3 — Diagnostic Contract Family

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Scope and authoritative sources

This deliverable specifies wire-grade contracts for the Diagnostic Disclosure Family: `Explain` and `Trace`. Inputs are the realised Synaptic diagnostic surfaces (`relationship-explain`, `relationship-trace`) and the diagnostic disclosure doctrine they already satisfy: full provenance and lineage disclosure, with missing information disclosed explicitly and never fabricated (A1 AC-11 inheritance). No new runtime behaviour is specified or authorised.

## 2. Explain contract

Discloses the full provenance and lineage of one relationship, exactly as the realised `Explain(st, id) → gen.Relationship` surface does.

### Request

```
{ "store": "<string>", "id": "<string>" }
```

### Response payload

| Key | Presence | Content |
|------|----------|---------|
| `subject` | always | relationship subject identifier |
| `relationship` | FOUND only | the disclosed relationship object (provenance, lineage, supporting/opposing evidence references) |

The `relationship` object is the serialised form of the realised relationship disclosure. Its internal fields are revision-disclosed provenance material (references, states, lineage chains); they contain no floating-point values, satisfying the SCD-D4 hard rule. Where the requested relationship does not exist or the identifier is malformed, the failure is a typed refusal in the envelope error model (`F14-1-EXPLAIN-ABSENT`, `F14-1-EXPLAIN-IDENTIFIER`), never a success-shaped payload with fabricated content.

## 3. Trace contract

Discloses the reference-chain trace of a subject, exactly as the realised `TraceResult` surface does.

### Request

```
{ "store": "<string>", "subject": "<string>" }
```

### Response payload

| Key | Presence | Content |
|------|----------|---------|
| `subject` | always | echoed subject |
| `steps` | always | array of `{ "kind": <string>, "ref": "<CLASS/id>", "detail": <string> }` |
| `missing` | always | array of absent reference strings (may be empty; may not be omitted) |

### Step kinds (fixed enumeration at v1)

`relationship` · `decision` · `assertion` · `candidate` · `evidence` · `source`

Each step's `ref` is the chain-role reference (`CLASS/id`). The `missing` array is structurally mandatory: an empty array is a legitimate success value, but the key itself may never be omitted. This forces the wire consumer to confront disclosure completeness explicitly and makes "silently dropped provenance" unrepresentable in a valid payload.

### Trace semantics preserved

- Missing references are disclosed explicitly, never fabricated (inherited doctrine).
- Trace is read-only, non-authoritative disclosure. It performs no governance evaluation, no decision and no state change.
- The kind enumeration is closed at v1; a new kind requires a major contract bump (SCD-D7), preventing informal semantic drift at the wire.

## 4. Family evaluation matrix (A1 eight categories)

| Category | Verdict | Justification |
|-----------|---------|---------------|
| Replayability | Satisfied | Both responses are deterministic functions of store state; `missing` is a structural field; equivalent state + equivalent request = byte-identical payload. |
| Determinism | Satisfied | Inherited from the realised Synaptic diagnostic surfaces, which are deterministic and non-authoritative. |
| Wire Stability | Satisfied | All fields are strings, arrays of strings, and small typed objects; no floating-point anywhere in the family. |
| Cross-Language Compatibility | Satisfied | `steps`/`missing` arrays map directly to Go slices and Python lists; the kind enumeration is closed. |
| Trust Dependency | Trust Independent (TR-1 posture) | Pure read-only disclosure of already-realised diagnostics; no identity, authorization or audit fields in the payload. |
| Versioning | Satisfied | Additive-only within v1 (new optional provenance detail fields permitted); closed kind enumeration; `missing` structurally mandatory. |
| Backward Compatibility | Satisfied | Existing fields never renamed or retyped; a consumer built against v1 tolerates additive evolution. |
| Failure Semantics | Satisfied | Absence is typed refusal (`F14-1-EXPLAIN-ABSENT` etc.), not empty success; no silent failure path exists in the payload model. |

## 5. Boundary notes

- Neither contract carries candidate-generation, expansion or recommendation semantics: no Discovery Influence pathway exists in this family.
- Neither contract exposes governance evaluation: Explain/Trace disclose, they do not judge. Governance Stewardship realisation (WS-S) is untouched.
- Neither contract exposes tension assessment: Tension is absent from both payloads by construction (ADR-0160 preserved; the rejected `AssessTension` family stays rejected).

## Traceability

**Finding:** The Diagnostic Disclosure Family is wire-specifiable with zero new semantics; the realised Explain/Trace surfaces already satisfy the disclosure doctrine the contracts need (explicit `missing`, no fabrication, closed enumerations).

**Evidence:** Realised Synaptic `Explain(st,id) → gen.Relationship`; realised `TraceResult{Subject, Steps[]{Kind, Ref, Detail}, Missing[]}`; A1 AC-11; A1 evaluation-matrix requirement.

**Determination:** Explain and Trace wire contracts are specified as above; `missing` is structurally mandatory; the step-kind enumeration is closed at v1; the family is Trust Independent.

**Implication:** CF-2 is the correct second P5-R family, and the mandatory-`missing` design makes provenance loss detectable at the wire rather than only in the runtime.
