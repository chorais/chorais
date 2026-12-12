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
