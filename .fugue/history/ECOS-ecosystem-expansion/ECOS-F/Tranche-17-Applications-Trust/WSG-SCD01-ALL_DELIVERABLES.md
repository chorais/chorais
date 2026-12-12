# WSG-SCD01 - P5-D Wire Contract, Transport Boundary and Trust Seam Design - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1)
Byte-faithful concatenation of SCD-D1..SCD-D10. Verification hash recorded in session-log, not here.

---

# SCD-D1 — Service Contract Strategy

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What wire-grade service contracts, transport definitions and trust seams should be designed now, under P5-D, so that future Lattice↔Chorais service realisation (P5-R) is architecture-driven rather than retrofit-driven — while producing zero implementation, zero listeners and zero AG-4 erosion?

The Authority's dispositions establish the frame: P5-D (Service Contract Design) may precede P5-R (Service Realisation); P5-R remains AG-4/WS-S gated (OSSD-PD-6, OSSD-PD-7). Doors may be designed; locks remain WS-S responsibility.

## 2. Authority boundaries honoured

This commission is design-only. Nothing in SCD-D1..D10 creates:

- listeners, sockets, endpoints, REST/RPC surfaces (NG-1, NG-3);
- service processes (NG-2);
- authentication, authorization, RBAC, secrets, trust-fabric behaviour (NG-4);
- governance modifications (NG-5);
- discovery-semantics changes (NG-6; CF-PFR-2 remains binding).

Verified structural fact: the Lattice repository is untouched by this commission. No code was written, moved or deleted. The no-listener/no-endpoint/no-service proof (AC-SCD-9) is therefore trivially and permanently preserved: absence of code is the strongest possible evidence of absence of runtime exposure.

## 3. Contract family strategy

Two families are designed now; the remainder are explicitly sequenced or rejected.

### CF-1 — Registry Read Family (designed now)

Operations: `Resolve`, `Query`, `Enumerate`.

Authoritative source: RR-D2 Registry Resolve Contract (accepted, AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01) and the realised SDK read-plane facade (`lattice/sdk/registry.go`). These are the only operations whose behaviour is already deterministically realised, replay-validated and boundary-proven (Resolution ≠ Discovery, RR-PD-4). They are therefore the correct first wire contracts: the wire layer inherits an already-proven semantic core instead of inventing one.

### CF-2 — Diagnostic Disclosure Family (designed now)

Operations: `Explain`, `Trace`.

Inputs: Synaptic diagnostic surfaces (`relationship-explain`, `relationship-trace`) and the realised diagnostic disclosure discipline (Missing disclosed explicitly, never fabricated — A1 AC-11 inheritance). Diagnostics are read-only, non-authoritative disclosure surfaces; they are the natural second family.

### Deferred families (not designed now)

- `Discover` — blocked by CF-PFR-2 closure conditions (FR-1..FR-4); Discovery Influence remains NOT ESTABLISHED and no wire contract may assert influence semantics that do not exist.
- `Formulate` — Synthesis realisation semantics (S-5) are not yet wire-stabilised; premature contract risks constraining later implementation realities.
- Write family (register/define/retire/tombstone) — the governed write plane (SP-3) is authority-sensitive by construction; contracts for it belong with Governance Stewardship in WS-S.
- Exchange-over-network — the Exchange Plane is the sanctioned Chorais↔Lattice channel of record (OSSD-PD-2); network carriage of exchange material is deferred until trust exists to protect it.

### Rejected families (never, absent explicit Authority act)

- `AssessTension` — rejected absolutely. ADR-0160 makes Tension advisory-only; a wire contract that invites external tension assessment consumption would create a decision-input pathway. S-6 stands.
- Administrative contracts (lifecycle, governance routing) — WS-S scope.
- Store-layer contracts — internal store semantics are deliberately not exposed by the SDK and shall not be exposed at the wire (RR-8 inheritance).

## 4. Governing principles applied

Contract principles (A1):

- SCP-1 Contract First — every contract exists as a language-neutral specification independent of implementation.
- SCP-2 Wire Stable — canonical serialisation survives language, runtime and version boundaries (SCD-D4).
- SCP-3 Replay Friendly — Equivalent Inputs → Equivalent Outputs across the wire (SCD-D5).
- SCP-4 Failure Explicitness — FOUND / NOT_FOUND / AMBIGUOUS / INVALID and typed refusals survive transport unambiguous (SCD-D4, SCD-D7).

Trust seam principles (A1):

- TSP-1 Fail Closed — a seam denies, rejects, or does not exist.
- TSP-2 No permissive defaults. TSP-3 No pass-through defaults.
- TSP-4/TSP-5 — identity providers and authorization logic remain WS-S responsibility (SCD-D6).

## 5. Evaluation methodology

Every contract family is assessed against the A1 eight-category matrix: Replayability, Determinism, Wire Stability, Cross-Language Compatibility, Trust Dependency, Versioning, Backward Compatibility, Failure Semantics. Results are recorded per family in SCD-D2 and SCD-D3. Each category is marked Satisfied / Conditional / Not Applicable with justification; no category may be marked Satisfied without a named evidence or design mechanism.

## 6. Relationship to existing doctrine

- OSSD-PD-1: CLI + SDK remain the operational runtime surfaces of record. Contracts do not displace them; they define the future wire boundary above them.
- OSSD-PD-3: cross-runtime contracts are designed at a wire boundary, not as Go SDK embedding.
- RR-PD-4/RR-PD-5: Resolution ≠ Discovery; Discovery Influence NOT ESTABLISHED is preserved unmodified. No contract in CF-1 or CF-2 performs candidate identification, expansion, recommendation or inference.
- SP-2/SP-5: read-plane statelessness and fail-closed behaviour carry into wire semantics.
- SP-4: revision disclosure is preserved in every payload where applicable.

## Traceability

**Finding:** A design-first contract strategy is viable because both designed families inherit already-realised, replay-validated runtime semantics (Registry read plane, Synaptic diagnostics) rather than specifying new behaviour.

**Evidence:** RR-D2 accepted contract; `lattice/sdk/registry.go` realised shapes; Synaptic Explain/Trace realised semantics; A1 acceptance criteria; zero-repository-touch verification.

**Determination:** CF-1 and CF-2 are designed now; Discover, Formulate, write family and Exchange-over-network are deferred; AssessTension, administrative and store-layer contracts are rejected.

**Implication:** Future P5-R work can begin from implementation-ready wire specifications with no retrofit of already-accepted doctrine, and no contract exists that could assert Discovery Influence or Tension decision-input behaviour.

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

# SCD-D4 — Wire Serialisation Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What canonical serialisation makes every SCD contract byte-identical across Go and Python, digest-verifiable, and replay-preserving — while carrying failure states without ambiguity?

## 2. Candidates evaluated (A1 requirement)

| Candidate | Verdict | Rationale |
|-----------|---------|-----------|
| YAML | Rejected for wire | Not byte-stable across implementations (quoting, anchoring, scalar-type inference differ between emitters). Retained only for Exchange Plane file carriage, where it is already the sanctioned format and manifests, not byte-replay, are the discipline. |
| Binary | Rejected for v1 | Highest fidelity but largest cross-language tooling burden for marginal gain; defers cross-runtime verification. Re-evaluation permitted at P5-R under a future Authority act. |
| Raw JSON | Rejected alone | Un-pinned JSON (map iteration, whitespace, escaping, number formatting) is not byte-stable across languages. |
| Typed Envelope + canonical JSON | **Selected** | Envelope supplies identity and integrity; a pinned canonical JSON profile supplies byte-stability; both languages have trivially deterministic paths to it. |

## 3. Typed Envelope (normative)

Every wire request and every wire response is a Typed Envelope with exactly four fields, in fixed order:

```
{
  "scd-version": 1,
  "contract": "<family>.<operation>",
  "payload": { ... canonical JSON ... },
  "digest": "<sha256 hex of the canonical payload bytes>"
}
```

- `scd-version` — integer envelope-format version, fixed at `1` for this design. Unknown envelope fields are rejected (fail-closed envelope strictness, SCD-D7).
- `contract` — family/operation identity, e.g. `registry.resolve`, `registry.query`, `registry.enumerate`, `diagnostics.explain`, `diagnostics.trace`.
- `payload` — the operation's canonical JSON object (SCD-D2, SCD-D3 shapes).
- `digest` — lowercase hex SHA-256 over the exact canonical serialisation bytes of `payload`. This mirrors the Exchange Plane manifest discipline already accepted by the programme.

The digest is computed over payload bytes only, not over the envelope: envelope evolution (e.g. a future transport framing field) cannot invalidate captured-artefact replay.

## 4. Canonical JSON profile (normative)

1. UTF-8 encoding, no BOM.
2. Object keys sorted lexicographically by Unicode code point.
3. No insignificant whitespace: `{"a":1,"b":[2,3]}` form; separators `,` and `:`.
4. Minimal escaping (JCS-derived): escape only what JSON requires; non-ASCII characters are emitted directly, not `\uXXXX`-folded.
5. **Hard rule — no floating-point numbers in any wire payload.** All numeric values are integers or absent. All identifiers, revisions, references, states and kinds are strings. This eliminates the entire JCS number-formatting pitfall (exponent forms, trailing zeros, negative zero) and is the decisive reason Go and Python can be byte-identical.

### Why the profile is cross-language byte-identical

- **Go:** marshal structs in declared field order, then re-serialise through a sorted-key pass (or declare fields in already-sorted order); with no floats and minimal escaping, output is the canonical form.
- **Python:** `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)` over a dict containing only str/int/bool/list/dict/None produces exactly the canonical form.
- Both languages therefore emit identical bytes for identical logical payloads without any shared library dependency.

## 5. Error model (normative)

Failures are never expressed as payload-shaped success with ambiguous content. Two explicit failure carriers exist:

1. **Outcome states in payload** — `verdict: FOUND | NOT_FOUND | AMBIGUOUS` (Resolve). These are successful resolutions whose outcome is a disclosed state.
2. **Typed refusals in the envelope** — an envelope carrying an `error` object instead of (or in place of) a payload:

```
{
  "scd-version": 1,
  "contract": "<family>.<operation>",
  "error": {
    "code": "F14-1-RESOLVE-IDENTIFIER",
    "message": "<deterministic message>"
  }
}
```

The error code namespace is the realised `F14-1-*` taxonomy (ET-1 refusals: `F14-1-RESOLVE-IDENTIFIER`, `F14-1-CLASS`, `F14-1-SCOPE`, `F14-1-FAMILY`; ET-2 class: `F14-1-QUERY-ABSENT`; family-local: `F14-1-EXPLAIN-ABSENT`, `F14-1-EXPLAIN-IDENTIFIER`). The namespace is closed at v1; new codes require a major bump. SCP-4 is satisfied structurally: FOUND/NOT_FOUND/AMBIGUOUS/INVALID and every refusal remain distinguishable after any transport.

## 6. Golden fixtures

For each contract, at P5-R time, a golden fixture set shall exist: canonical request envelope, canonical response envelope per outcome state, and one typed-refusal envelope per error code. Each fixture records its payload digest. Fixtures are byte-frozen regression assets: any serialisation change that alters a byte of any fixture fails the battery (SCD-D5, SCT-4/SCT-5).

## Traceability

**Finding:** Typed Envelope + a pinned canonical JSON profile with an absolute no-floating-point rule is the only evaluated option that is byte-stable across Go and Python without shared tooling, digest-verifiable, and structurally incapable of losing failure-state information.

**Evidence:** Candidate evaluation (§2); Exchange Plane manifest discipline as precedent; RR-D2 error taxonomy; Python `sort_keys`/`separators` determinism; Go struct-order determinism.

**Determination:** The Typed Envelope (§3), canonical JSON profile (§4) and typed-refusal error model (§5) are the wire serialisation specification of record for all SCD contracts.

**Implication:** Cross-language replay reduces to digest verification in either language (SCD-D5), and future serialisation changes are mechanically detectable via byte-frozen golden fixtures.

# SCD-D5 — Cross-Language Replay Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

How is Equivalent Inputs → Equivalent Outputs preserved and verified across the Go↔Python boundary, with acceptable variance?

**Acceptable variance: NONE.** This is a wire replay doctrine, not a statistical one.

## 2. Replay identity chain

Replay identity is established at three levels:

1. **Logical identity** — same request semantics (identifier, class, store, subject) under equivalent registry/store state.
2. **Payload identity** — the response payload serialises to identical canonical JSON bytes (SCD-D4 profile).
3. **Digest identity** — the SHA-256 over those payload bytes is identical, verifiable independently in Go or Python.

The digest is the verification pivot: a Python consumer does not need to reimplement Lattice semantics to verify a Go-produced artefact. It recomputes the digest over the payload bytes it received and compares. Agreement proves byte-level identity of the captured material; disagreement proves corruption or non-canonical serialisation. This is the same manifest discipline already accepted on the Exchange Plane.

## 3. Verification channels (no sockets)

Cross-language verification during WS-G uses files and pipes only — consistent with AG-4 (no listeners, no sockets, no endpoints anywhere in WS-G):

- **Artefact files:** a Go execution writes request/response envelopes to files; Python reads them, recomputes digests, re-canonicalises payloads, and asserts byte equality.
- **Pipes:** the same material streamed through a pipe, verified byte-for-byte at the receiving end.

Both channels exercise exactly the serialisation surface (SCD-D4) without exercising any transport — which is correct at this stage, because transport instantiation is P5-R/WS-S work.

## 4. The SCT battery

The commission formalises the following battery as the replay/validation model for wire-grade contracts. It is specified now (design) and executed at P5-R; it is also the regression asset the Authority will require at realisation acceptance.

| ID | Test | Validates |
|------|------|-----------|
| SCT-1 | Deny-all exhaustiveness | Every contract op fails closed under `DenyAllAuthorizer`; no op succeeds through any code path. |
| SCT-2 | Reject-all exhaustiveness | Every contract op fails closed under `RejectAllAuthenticator`. |
| SCT-3 | Anonymous unusability | Unauthenticated/no-principal requests are unusable end-to-end; no implicit anonymous grant exists. |
| SCT-4 | Wire round-trip golden fixtures | Every op × every outcome state × every error code round-trips byte-identically through the canonical profile. |
| SCT-5 | Python-verifies-Go-artefact | Go-produced envelopes verified digest-exact in Python, over files and pipes (never sockets). |
| SCT-6 | Failure-state transparency | FOUND/NOT_FOUND/AMBIGUOUS/INVALID and typed refusals remain distinguishable after serialisation round-trips (SCP-4/AC-SCD-3). |
| SCT-7 | Zero-listener repo assertion | Static assertion: no `net.Listen`/socket/endpoint construction exists in contract or seam code. |
| SCT-8 | Boundary replay | Equivalent registry state + equivalent identifier → byte-identical envelope, across repeated executions (RR-PD-3 inheritance at the wire). |
| SCT-9 | No-persistence / no-governance-coupling | Contract execution leaves no registry mutation and touches no governance surface (SP-2/SP-3, RR-PD inheritance). |
| SCT-10 | Denial-path auditability | Every denial is observable (SCT-10 also defines the seam audit posture: WS-G denials are local and diagnostic; wire audit emission begins only at P5-R/WS-S). |

## 5. Role of the fail-closed seams in replay

The trust seams (SCD-D6) participate in the battery as fail-closed defaults: under `RejectAllAuthenticator` and `DenyAllAuthorizer`, every contract operation is denied, and the denial is itself deterministic (same input → same refusal). WS-S later converts the expectations from "denies all" to "denies per policy" — the battery structure survives unchanged; only the expected outcomes of SCT-1/SCT-2/SCT-3 change under explicit Authority direction. This makes the trust fabric's arrival a substitution of policy inside an existing, proven harness rather than a retrofit of the harness.

## 6. Determinism posture at realisation

At P5-R, transport instantiation (NR-2 multi-process runtime) requires determinism re-certification: equivalent discovery-independent registry state across processes must produce equivalent envelopes. The battery (SCT-4, SCT-5, SCT-8) is the evidence vehicle. No cross-process variance is acceptable under this doctrine.

## Traceability

**Finding:** Cross-language replay with zero variance is achievable and verifiable without shared runtime, because digest verification pivots on canonical payload bytes rather than reimplemented semantics, and because the fail-closed seams make denial paths themselves deterministic.

**Evidence:** SCD-D4 canonical profile; Exchange Plane manifest discipline precedent; realised RR-PD-3 replay determinism; AG-4 constraints (files/pipes only); A1 SCP-3.

**Determination:** The three-level identity chain (§2), the no-socket verification channels (§3) and the SCT-1..10 battery (§4) are the cross-language replay model of record.

**Implication:** At P5-R, acceptance evidence for wire replay is pre-specified and mechanical; WS-S trust arrival is a policy substitution inside a fixed harness, not a harness rebuild.

# SCD-D6 — Trust Seam Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Status of this deliverable

This is specification text only. The interface listings below are contract designs, not committed code: no Go files were created or modified for this commission (design-only authority; AC-SCD-9). Physical placement of the seam packages is deferred (OSSD-RA-D5-C) to the P5-R realisation commission under WS-S oversight of enforcement.

## 2. Seam inventory (of record)

| Seam | Contract | Fail-closed default |
|------|----------|---------------------|
| TS-1 Principal | `PrincipalContext`, `PrincipalResolver` | No principal → unusable (no implicit anonymous identity) |
| TS-2 Authentication | `Authenticator` | `RejectAllAuthenticator` |
| TS-3 Authorisation | `Authorizer` | `DenyAllAuthorizer` |
| TS-4 Audit | `AuditSink` | Nothing emits in WS-G (local diagnostic record only) |

## 3. TS-1 — Principal seam

```
// SPEC TEXT — not committed code
type PrincipalContext struct {
    PrincipalID string   // empty = unauthenticated; never synthesised
    Attributes  map[string]string
}

type PrincipalResolver interface {
    // Resolve returns a PrincipalContext or an error.
    // It MUST NOT synthesise an anonymous principal.
    Resolve(credentials Material) (PrincipalContext, error)
}
```

Rules: a request without a resolvable principal is unusable end-to-end (SCT-3); no code path may construct a default or anonymous principal; `PrincipalID` empty is a fail state, not a sentinel meaning "allowed".

## 4. TS-2 — Authentication seam

```
// SPEC TEXT — not committed code
type Authenticator interface {
    // Authenticate returns the PrincipalContext for the presented
    // material, or a rejection error. It MUST NOT return a
    // permissive or pass-through result.
    Authenticate(credentials Material) (PrincipalContext, error)
}

// Reference default — rejects every presentation.
type RejectAllAuthenticator struct{}
```

`RejectAllAuthenticator` rejects every input unconditionally and deterministically. It is the mandated default until WS-S installs real providers (TSP-4). Permissive and pass-through stubs are prohibited without exception (TSP-2/TSP-3): a trust seam that cannot fail closed shall not exist — now programme guidance by Authority determination.

## 5. TS-3 — Authorisation seam

```
// SPEC TEXT — not committed code
type Authorizer interface {
    // Authorize returns a decision for principal × operation × resource.
    // Default posture: deny.
    Authorize(p PrincipalContext, op Operation, res Resource) (Decision, error)
}

// Reference default — denies every combination.
type DenyAllAuthorizer struct{}
```

`DenyAllAuthorizer` denies every principal/operation/resource combination, deterministically. Unknown operations and unknown resources deny (fail closed on the unknown, not allow). Authorization logic itself is WS-S responsibility (TSP-5); this seam defines only the boundary and the default posture.

## 6. TS-4 — Audit seam

```
// SPEC TEXT — not committed code
type AuditSink interface {
    // Record receives audit material. During WS-G, nothing
    // in the contract layer emits: the default sink is the
    // empty sink.
    Record(event AuditEvent)
}
```

WS-G posture: the empty sink — no audit emission exists in the contract design, so there is nothing to leak before governance realises what audit means. The seam reserves the integration point for governance (per the original commission: "Reserve governance integration. No implementation authority."). Emission semantics, event taxonomy and governance coupling are WS-S scope.

## 7. Deliberately excluded (WS-S-owned)

Federation interfaces, identity-provider contracts, RBAC models, secrets/keys material and trust-fabric posture are deliberately absent from this specification. Designing them now would either pre-empt WS-S decisions or create interfaces WS-S would have to retrofit. The four seams above are the complete trust-seam inventory of record (OSSD disposition).

## 8. Interaction with the contracts

Seams attach at the transport/service boundary, not inside payloads: no SCD payload carries principal, credential, authorization or audit fields (SCD-D2/D3 trust-dependency rows). A future service realisation composes: transport → Authenticator → PrincipalResolver → Authorizer → contract operation → AuditSink. Under the fail-closed defaults, every composition denies; the denial is deterministic and diagnosable (SCT-10).

## Traceability

**Finding:** The four approved trust seams can be fully specified before trust implementation exists, in fail-closed-only form, with permissive and pass-through postures structurally excluded.

**Evidence:** Authority OSSD disposition (TS-1..TS-4 inventory; RejectAllAuthenticator/DenyAllAuthorizer admissible; permissive/pass-through rejected; "a trust seam that cannot fail closed shall not exist" as programme guidance); TSP-1..TSP-5; OSSD-RA-D5-C placement deferral.

**Determination:** The TS-1..TS-4 specifications above are the trust seam specification of record; the fail-closed defaults are the mandated WS-G posture; identity providers and authorization logic remain WS-S.

**Implication:** P5-R realisation inherits a complete, pre-specified seam boundary: WS-S delivers the locks, and the doors were designed so that nothing passes through until the locks exist.

# SCD-D7 — Versioning and Compatibility Rules

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

How do SCD wire contracts evolve across versions without breaking replay, without silently changing failure semantics, and without eroding fail-closed posture?

## 2. Two version axes

1. **Envelope version (`scd-version`)** — the framing format itself (envelope fields, digest algorithm, error-carrier structure). Currently `1`, and expected to be the only version for the foreseeable future: the envelope is deliberately minimal.
2. **Contract version** — the payload semantics of a family/operation (`registry.resolve`, `diagnostics.trace`, …). Evolution happens here, not at the envelope.

The envelope and contract versions are independent: a contract can reach v2 while `scd-version` remains 1.

## 3. Envelope strictness (fail-closed framing)

The envelope is strictly validated:

- Unknown envelope fields: **reject** (typed refusal). The envelope is not an extensible bag; anything not in §3 of SCD-D4 is a contract failure.
- Wrong `scd-version`: reject.
- Missing or non-lowercase-hex `digest`, digest not matching payload bytes: reject (integrity failure).
- Unknown `contract` identifier: reject.

Rationale: permissive envelope parsing is the wire equivalent of a permissive trust stub. A reader that tolerates unknown framing invites drift; drift at framing is invisible until it is a security event.

## 4. Contract payload evolution rules

Within a major contract version:

- **Additive only.** New payload fields may be added if they are optional from the consumer's perspective (a v1 consumer tolerates their presence) and if they preserve the canonical profile (no floating-point, no new top-level outcome states).
- **No removal, no renaming, no retyping.** Any of these is a **major version bump**.
- **No new outcome states.** Introducing a new `verdict` or a new step `kind` changes the closed enumerations of SCD-D2/D3 and therefore requires a major bump. This prevents informal semantic drift at the wire.
- **Closed enumerations stay closed** within a major version.
- **Digest integrity is automatic:** because the digest covers the actual payload bytes, a payload with added fields produces a different digest than its predecessor — captured artefacts replay exactly as captured (SCT-8), and compatibility is verified against bytes, not schema guesses.

## 5. Error taxonomy versioning

The `F14-1-*` namespace is closed at v1. New error codes require a major bump. Codes are never reused with different meanings; a retired code is retired permanently. Consumers are required to treat unknown error codes as refusals (fail closed), never as success.

## 6. SP-4 revision disclosure preservation

Where a payload discloses revision material (`register_revision`, lineage, superseded/retired/tombstone references), that disclosure is **mandatory and non-removable** within the major version. A future version may add richer disclosure; it may not strip revision disclosure. This binds SP-4 (Revision-Disclosed Dissemination) into versioning law rather than convention.

## 7. Compatibility statements

For every contract, a v1 consumer is guaranteed:

- any v1 producer's envelopes parse and digest-verify;
- every v1 response is in the closed v1 outcome/error space;
- optional new fields in a later minor evolution do not alter any v1 field's meaning.

The deprecation mechanism is: a field or operation is first marked deprecated by Authority determination (recorded, not silent), remains fully functional for one major cycle, then is removed only at the next major bump. No silent deprecation exists — this mirrors SP-5 fail-closed discipline applied to evolution.

## 8. Cross-version replay

Captured artefacts replay byte-exactly forever under these rules: the digest covers actual bytes, and no rule permits retroactive reinterpretation of a captured payload. New producers may emit new minor fields; old artefacts remain what they were.

## Traceability

**Finding:** Envelope-strict, additive-only, closed-enumeration versioning preserves replay identity, failure explicitness and SP-4 disclosure across contract evolution, and structurally prohibits the silent drift that would otherwise accumulate at a wire boundary.

**Evidence:** SCD-D4 envelope and digest model; SCD-D2/D3 closed enumerations; SP-4/SP-5 doctrine; Exchange Plane manifest precedent (captured bytes are authoritative).

**Determination:** The rules in §3–§7 are the versioning and compatibility specification of record for all SCD contracts.

**Implication:** Future contract evolution is governed by mechanical tests (unknown field, removed field, new enum value, digest match) rather than judgement calls, and old evidence remains replayable indefinitely.

# SCD-D8 — Chorais Integration Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

Do the SCD contracts actually serve Chorais (Python) as a first-class cross-runtime consumer — and is the design free of Go-SDK-ergonomic bias?

The Authority has already determined the frame: Chorais↔Lattice is a first-order architectural boundary; Go SDK embedding is not a valid cross-runtime strategy (OSSD disposition); the Exchange Plane is the sanctioned channel of record (OSSD-PD-2); cross-runtime contracts are designed at a wire boundary (OSSD-PD-3).

## 2. What Chorais gets from the SCD design

- **Byte-verifiable material.** Chorais can verify any Lattice-produced envelope by recomputing the SHA-256 payload digest in Python (`hashlib.sha256` over payload bytes) — no Lattice code, no Go toolchain, no FFI.
- **Language-neutral shapes.** Every payload is dicts/lists/str/int/bool/None. The canonical profile (sorted keys, `,`/`:` separators, `ensure_ascii=False`, no floats) is producible in Python with one stdlib call: `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`.
- **Explicit failure space.** FOUND/NOT_FOUND/AMBIGUOUS plus typed `F14-1-*` refusals survive the wire (SCD-D4 §5); Chorais can branch on failure states without guessing.
- **Mandatory disclosure completeness.** Trace's structurally mandatory `missing` array gives Chorais a machine-checkable completeness signal for provenance material.

## 3. What deliberately does not exist for Chorais in WS-G

- **No Python bindings, no client library, no transport client.** Contract design authority does not extend to realisation (P5-D vs P5-R). A Python client library is P5-R work, gated like all realisation work.
- **No network consumption path.** Until P5-R/WS-S, Chorais integrates with Lattice through the Exchange Plane (files, manifests) — which remains the sanctioned channel and needs no service.
- **No trust surface.** Chorais sees no principal/authorization semantics because payloads carry none (seams attach at transport, SCD-D6 §8). When WS-S realises trust, Chorais inherits it at the same seam boundary as every other consumer — no Chorais-specific trust path exists or is permitted.

## 4. Evaluation against language neutrality (AC-SCD-1)

| Check | Result |
|-------|--------|
| Payload types representable natively in both Go and Python | Yes (dict/list/str/int/bool/None) |
| Serialisation byte-identity achievable without shared library | Yes (SCD-D4 §4 profile; stdlib on both sides) |
| Digest verification possible in either language independently | Yes (SHA-256 stdlib both) |
| Failure states distinguishable in Python without Go semantics | Yes (closed outcome/error space) |
| Any Go-only idiom in contract shapes (channels, interfaces, errors-as-values in payload) | None |
| Any floating-point or locale-dependent formatting in payloads | None (hard rule, SCD-D4 §4.5) |

## 5. Chorais' future consumption path (projected, not authorised)

The projected P5-R/WS-S posture, for orientation only:

1. WS-G/P5-D (now): Chorais verifies and produces canonical exchange/contract material at the file boundary.
2. P5-R (post-WS-S): Chorais consumes Registry Read and Diagnostic contracts over the realised transport, behind realised trust seams, with the same fail-closed posture as any consumer.
3. Deferred families (`Discover`, `Formulate`, write family) become available to Chorais only under their own gating (CF-PFR-2 conditions, S-5, governance realisation respectively).

Nothing in this design creates a Chorais pathway that bypasses those gates.

## 6. Risk review

- **Risk: Go-ergonomic bias.** Mitigated by design: no Go types leak into payloads; the canonical profile is symmetric across languages; the digest pivot makes Go's runtime irrelevant to verification.
- **Risk: Chorais-driven scope creep into realisation.** Mitigated: this commission grants no realisation authority; D10 keeps every realisation gate intact.
- **Risk: two integration channels diverge (Exchange Plane vs wire).** Managed deliberately: they serve different purposes (Exchange Plane = file-based programme material with manifests; wire = future service consumption) and share the same manifest/digest discipline, so verification habits are identical in both.

## Traceability

**Finding:** The SCD design serves Chorais as a first-class consumer through stdlib-only verification and language-neutral canonical material, with zero Go-SDK bias and zero Chorais-specific trust or transport pathway.

**Evidence:** OSSD dispositions (OSSD-PD-2/3; Go SDK embedding rejected; cross-runtime as primary concern); SCD-D4 canonical profile; SCD-D5 digest pivot; A1 AC-SCD-6.

**Determination:** Chorais↔Lattice integration is directly and adequately addressed by the contract design as specified; no additional contract or binding is required or authorised at P5-D.

**Implication:** When trust fabric arrives, Chorais inherits it through the same seams as all consumers, and the Exchange Plane↔wire transition is a carriage change, not a verification-model change.

# SCD-D9 — Implementation Readiness Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

Are the SCD contracts implementation-ready for a future P5-R realisation — and did this commission honour its zero-implementation authority?

## 2. Zero-implementation verification (AC-SCD-9)

Structural fact of record: **the Lattice repository was not touched by this commission.** No files created, modified or deleted; no code written anywhere. The Authority is invited to verify by repository inspection.

Consequences:

- **No listener:** no code exists that could listen. Static absence, not a test result.
- **No endpoint:** same — nothing to expose.
- **No service:** same — nothing to run.
- **No AG-4 surface:** AG-4 prohibits runtime exposure; absence of code is permanent compliance, stronger than any passing test.
- **No discovery/tension/governance drift:** nothing changed, so nothing could drift. CF-PFR-2, ADR-0160 and governance doctrine are preserved by construction.

## 3. Readiness assessment per deliverable component

| Component | Implementation-ready? | Gaps (all P5-R/WS-S by design) |
|-----------|----------------------|-------------------------------|
| Typed Envelope + canonical profile (D4) | Yes — fully specified normatively; both languages have deterministic paths | Transport framing (headers, connection semantics) is P5-R |
| Registry Read contracts (D2) | Yes — semantics inherited verbatim from realised RR-D2/SDK read plane | Realisation wraps the existing plane; no semantic gap |
| Diagnostic contracts (D3) | Yes — semantics inherited from realised Synaptic surfaces | Realisation wraps existing surfaces; no semantic gap |
| Replay model + SCT battery (D5) | Yes — battery fully specified as executable tests | Execution deferred to P5-R acceptance |
| Trust seams (D6) | Yes — boundaries and fail-closed defaults fully specified | Identity providers, authorization logic, audit emission: WS-S |
| Versioning rules (D7) | Yes — mechanical, testable rules | None; rules apply from first realisation commit |
| Chorais integration (D8) | Yes — verification path fully specified | Python client library: P5-R work |

No component of the design has an unspecified element that belongs to P5-D. Every gap identified is a deliberate, gated gap (transport realisation or trust implementation), not a design deficiency.

## 4. Preliminary self-check against acceptance criteria

| AC | Self-check |
|----|-----------|
| AC-SCD-1 Language neutrality | Satisfied — no language-specific runtime assumptions in any payload (D8 §4) |
| AC-SCD-2 Canonical serialisation | Satisfied — D4 normative profile |
| AC-SCD-3 Replay preservation | Satisfied — D5 identity chain, variance NONE |
| AC-SCD-4 Failure preservation | Satisfied — D4 §5 typed refusals; closed outcome/error space |
| AC-SCD-5 Four seams specified | Satisfied — D6 TS-1..TS-4 |
| AC-SCD-6 Fail-closed defaults | Satisfied — RejectAllAuthenticator/DenyAllAuthorizer/no-synthesis/no-emission; permissive and pass-through excluded |
| AC-SCD-7 Chorais↔Lattice support | Satisfied — D8 (digest-verified canonical material, stdlib both sides) |
| AC-SCD-8 AG-4 preservation | Satisfied — nothing requires trust fabric, authn or authz; zero implementation |
| AC-SCD-9 No runtime exposure | Satisfied — repository untouched (§2) |
| AC-SCD-10 P5-R readiness | Satisfied — §3; contracts wrap realised semantics |
| AC-SCD-11 Family sequencing | Satisfied — D10 §2 |
| AC-SCD-12 Authority recommendation | Satisfied — D10 §3: P5-R READY (contract-side complete) |

## 5. What P5-R will additionally require (forward gate inventory)

Beyond contract implementation itself, realisation requires (all post-WS-S):

1. Trust fabric posture discharging AG-4 (WS-S).
2. Identity providers replacing `RejectAllAuthenticator`; enforcement replacing `DenyAllAuthorizer` (WS-S).
3. Audit wiring replacing the empty `AuditSink` (WS-S/governance).
4. Transport instantiation (first listeners, sockets, endpoints — first code the programme has ever had in this class).
5. NR-2 determinism re-certification across processes (SCT-4/5/8 as evidence vehicle).
6. Wire replay battery green, golden fixtures byte-frozen (SCT battery execution).

Items 1–3 are WS-S deliverables; items 4–6 are P5-R deliverables consuming them.

## Traceability

**Finding:** All SCD contract design is implementation-ready with zero design-deficiency gaps; every remaining element is a deliberate gate (transport realisation or trust implementation), and the zero-implementation authority was honoured by complete repository abstention.

**Evidence:** §2 structural verification; §3 component table; §4 AC self-check against A1 criteria; §5 forward gate inventory derived from the commission's Future Realisation Gates requirement.

**Determination:** The contract design is complete for P5-D purposes and ready for a future P5-R realisation commission; no listener, endpoint or service exists or could exist from this work.

**Implication:** The Authority may accept or adjust D1..D10 on design merits alone — no realisation consequence is embedded in the deliverables, and acceptance cannot create runtime exposure.

# SCD-D10 — Service Realisation Recommendation

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What does this commission recommend regarding future P5-R service realisation — sequencing, readiness, and gating?

## 2. Family sequencing determination (AC-SCD-11)

### First service family — Registry Read (Resolve, Query, Enumerate)

Justification (S-1/S-2): the family wraps the realised, deterministic, replay-proven read plane (RR-PD-1..PD-6); it is Trust Independent at payload level; it is the highest-value cross-runtime surface for Chorais (resolution and current-truth retrieval are exactly what a content runtime needs from a knowledge runtime); and it structurally cannot carry Discovery Influence (RR-PD-4 preserved).

### Second service family — Diagnostic Disclosure (Explain, Trace)

Justification: read-only, non-authoritative disclosure (TR-1); mandatory-`missing` completeness gives wire consumers machine-checkable provenance; low trust surface; wraps realised Synaptic surfaces.

### Deferred families (with their gates)

| Family | Gate |
|--------|------|
| `Discover` | CF-PFR-2 reopening conditions FR-1..FR-4 only; Discovery Influence NOT ESTABLISHED remains binding |
| `Formulate` | Synthesis wire semantics stabilisation (S-5 posture); premature contract would constrain later implementation |
| Write family (register/define/retire/tombstone) | Governance Stewardship realisation (WS-S); SP-3 governed write plane is authority-sensitive |
| Exchange-over-network | Trust fabric existence (WS-S); until then Exchange Plane remains file-based by doctrine |

### Rejected families (not deferred — rejected)

| Family | Ground |
|--------|--------|
| `AssessTension` | ADR-0160 absolute: Tension is advisory-only; a wire assessment contract creates a decision-input pathway. Rejected without exception. |
| Administrative contracts (lifecycle, governance routing) | WS-S scope; designing them now would pre-empt governance realisation. |
| Store-layer contracts | Internal store semantics are deliberately unexposed at SDK (RR-8 inheritance) and shall not surface at the wire. |

## 3. Recommendation (AC-SCD-12)

**P5-R READY (contract-side complete).**

The contract design is implementation-ready (SCD-D9 §3/§4). However, this recommendation is explicitly conditional: **P5-R realisation must not commence until WS-S delivers the trust fabric posture that discharges AG-4.** The recommended posture is not "begin realisation now"; it is "the contract side presents no obstacle to realisation, and realisation remains gated exactly where the Authority has placed it."

Gates that must be satisfied before any realisation commission executes (forward gate evidence, per the commission's Future Realisation Gates requirement):

1. WS-S trust fabric posture recorded, discharging AG-4.
2. Identity providers realised, replacing `RejectAllAuthenticator`.
3. Authorization enforcement realised, replacing `DenyAllAuthorizer`.
4. Audit wiring realised, replacing the empty `AuditSink`.
5. Transport instantiation authorised (first listeners/endpoints in programme history).
6. NR-2 determinism re-certification evidence (SCT-4/SCT-5/SCT-8).
7. Wire replay battery green with byte-frozen golden fixtures.

## 4. What should happen next in WS-G (recommended, non-authoritative)

The remaining Tranche-17 backlog (per the Tranche Boundary Disposition) is unaffected by this commission: P3 Operator Surface Completion, P4 Iceberg Preservation Package, Understanding Tension Derivation Surface, DP-1..DP-6 documentation obligations. This commission recommends no change to their priority; the SCD deliverables simply remove the contract-design unknown from P5-R's future critical path.

## 5. Doctrine preservation statement

Nothing in this recommendation alters:

- Discovery Influence: NOT ESTABLISHED (RR-PD-5, CF-PFR-2) — preserved.
- Tension advisory-only doctrine (ADR-0160) — preserved; `AssessTension` rejected.
- Governance Stewardship routing to WS-S — preserved; write/administrative contracts deferred there.
- AG-4 and all OSSD-PD determinations — preserved.

## Traceability

**Finding:** A clear realisation path exists: Registry Read first, Diagnostics second, four families gated for named reasons, three rejected absolutely — with the contract side ready and every realisation gate intact.

**Evidence:** SCD-D2/D3 family matrices (Trust Independent verdicts); RR-PD determinations; CF-PFR-2 closure conditions; ADR-0160; Tranche Boundary Disposition backlog; SCD-D9 readiness table.

**Determination:** Recommendation of record: **P5-R READY (contract-side complete)**, conditional on WS-S trust delivery and the seven forward gates in §3.

**Implication:** When WS-S completes, a realisation commission can be drafted directly against these deliverables with pre-specified acceptance evidence — no further design work is required, and no retrofit risk remains on the contract side.
