# SCD-D2 — Registry Read Contract Family

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Scope and authoritative sources

This deliverable specifies wire-grade request/response contracts for the Registry Read Family: `Resolve`, `Query`, `Enumerate`. The authoritative semantic source is RR-D2 (Resolution Contract) and the realised SDK read-plane facade (`lattice/sdk/registry.go`). Wire shapes here are a projection of those accepted semantics onto the Typed Envelope (SCD-D4); no new runtime behaviour is specified or authorised.

All payloads are canonical JSON objects carried inside the envelope `payload` field. Field names below are the canonical payload keys.

## 2. Resolve contract

### Request

```
{ "identifier": "<string>" }
```

### Response payload (all verdicts)

| Key | Presence | Content |
|------|----------|---------|
| `identifier` | always | echoed identifier |
| `verdict` | always | `FOUND` \| `NOT_FOUND` \| `AMBIGUOUS` |
| `register_revision` | always | registry revision at resolution time (SP-4 on every verdict) |
| `ref` | FOUND only | `{ "class": "<string>", "id": "<string>" }` |
| `state` | FOUND only | registry state of the resolved record |
| `current` | FOUND only | current-tip reference |
| `superseded` | where present | superseding reference |
| `retired_by` | where present | retiring reference |
| `tombstone_for` | where present | tombstone reference |
| `candidates` | AMBIGUOUS only | sorted candidate reference list |
| `lineage` | where available | root→tip spine array of references (SpineOf traversal) |
| `derived_from` | where available | derived-from chain |

### Invalid identifiers

An identifier that fails the RR-D2 grammar (not `CLASS/ID` qualified with exactly one `/`, both segments non-empty and class declared; not a bare ID; or an unknown family in qualified form) is not a resolution outcome. It is a typed contract failure: error `F14-1-RESOLVE-IDENTIFIER` carried in the envelope error model (SCD-D4 §5). The wire layer adds nothing and removes nothing: the four RR-D2 behaviours (FOUND, NOT_FOUND, AMBIGUOUS, INVALID-as-refusal) are preserved exactly.

### Boundary preservation

`Resolve` performs identity, state and lineage determination only. The wire contract contains no search, expansion, ranking, recommendation or candidate-generation semantics beyond AMBIGUOUS disclosure of already-existing candidates. This preserves RR-PD-4 (Resolution ≠ Discovery) and RR-PD-5 (Discovery Influence NOT ESTABLISHED) at the wire boundary.

## 3. Query contract

### Request

```
{ "class": "<string>", "id": "<string>" }
```

### Response payload

| Key | Presence | Content |
|------|----------|---------|
| `ref` | always | echoed `{ "class": ..., "id": ... }` |
| `state` | FOUND only | registry state |
| `tip` | FOUND only | current tip reference |
| `retired_by` | where present | retiring reference |
| `tombstone_for` | where present | tombstone reference |
| `document` | FOUND only | current-truth document (Query current-truth rule) |

### Query divergence (documented, accepted)

RR-D2/RR-PD record the deliberate divergence between Resolve and Query semantics. On the wire:

- an absent reference is an explicit typed refusal (error `F14-1-QUERY-ABSENT`, the ET-2 class), never a success-shaped payload and never silent fallback;
- a malformed or invalid query (undeclared class, empty segments) is a contract failure (`F14-1-CLASS`, `F14-1-SCOPE`), not a resolution outcome.

Query and Resolve are therefore distinct capability classes at the wire as they are in the runtime (RR-PD-7/RR-PD-8 posture): Resolve classifies identifier truth; Query retrieves current-truth documents.

## 4. Enumerate contract

### Request

```
{ "class": "<string>" }
```

### Response payload

| Key | Presence | Content |
|------|----------|---------|
| `register_revision` | always | registry revision (SP-4) |
| `registry_mode` | always | registry mode of record |
| `entries` | always | array of `{ "ref": {...}, "retired": <bool>, "retired_by": <ref|null>, "tombstone_for": <ref|null> }` |

Semantics preserved exactly: an undeclared class refuses typed (`F14-1-CLASS`); an empty listing is a legitimate deterministic success, not a failure. Listing order is the realised deterministic order; it is part of the replay identity (SCD-D5).

## 5. Family evaluation matrix (A1 eight categories)

| Category | Verdict | Justification |
|-----------|---------|---------------|
| Replayability | Satisfied | Every response carries `register_revision`; equivalent registry state + equivalent request = byte-identical payload; digest covers actual bytes (SCD-D4). |
| Determinism | Satisfied | Inherited from the realised deterministic read plane (RR-PD-2/RR-PD-3); candidates sorted; listing order deterministic. |
| Wire Stability | Satisfied | Typed Envelope + canonical JSON profile; no floating-point in any field (all values are strings, integers, booleans, references or arrays of these). |
| Cross-Language Compatibility | Satisfied | Payload fields map to plain Go structs and Python dicts; no language-specific types. |
| Trust Dependency | Trust Independent (TR-1 posture) | Read-only, non-authoritative, local-first disclosure. Contracts specify no identity or authorization fields; seams attach at transport, not payload (SCD-D6). |
| Versioning | Satisfied | Additive-only within major version 1; SP-4 revision disclosure is a mandatory field in every applicable payload (SCD-D7). |
| Backward Compatibility | Satisfied | Error taxonomy is fixed at v1 (F14-1-* set above); new outcome states cannot be introduced silently — they require a major bump. |
| Failure Semantics | Satisfied | FOUND/NOT_FOUND/AMBIGUOUS first-class in payload; INVALID and all refusals typed in the envelope error model; no failure is silent or generic. |

## Traceability

**Finding:** The Registry Read Family can be specified at the wire with zero new semantics because its behaviour is already realised, accepted and replay-proven in the runtime read plane.

**Evidence:** RR-D2 contract (accepted); RR-PD-1..PD-6 determinations; `lattice/sdk/registry.go` realised shapes (RecordRef, RegistryListing, RegistrySearchSpec states, RegistryQueryResult); ET-1/ET-2 refusal classes.

**Determination:** Resolve, Query and Enumerate wire contracts are specified as above; the Query divergence and INVALID-as-refusal treatment carry to the wire unchanged; the family is Trust Independent at payload level.

**Implication:** CF-1 is the correct first P5-R family: a future service realisation can wrap the realised read plane without semantic invention, and Discovery Influence cannot enter through these contracts.
