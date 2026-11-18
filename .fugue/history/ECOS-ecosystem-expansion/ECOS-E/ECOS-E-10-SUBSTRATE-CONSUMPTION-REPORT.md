# ECOS-E:10 — Substrate Consumption Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-6 (Substrate Consumption Model)

## Problem

Every memory backend stands on a substrate: Redis, Qdrant, SQLite, the
process heap, an external vector service. The platform consumes claims
about those substrates through backend declarations. This report defines
what assumptions may be made about substrates, what evidence a substrate
claim needs before it is trusted, and how substrate limitations are
expressed — without changing any contract.

## Substrate assumptions (SUB-1)

The platform may assume about any substrate only what a backend declares
through `capabilities()` (single source of truth, ADR-0114 Det. 2) and
what admission captures (`configuration_requirements`, provenance). It may
NOT assume:

- Durability beyond the declared class. "durable" as a string means
  nothing until verified (Verification Model V-Du). [Evidence: E-S —
  Qdrant `persistence:"durable"` is self-declared with no E-D/E-O
  evidence; E:9 capability matrix marks it unverified]
- Condition-independence. Reachability may be configuration-gated — the
  AI family confirmed this pattern (ECOS-I-CR-004: capability conditions
  at model / configuration / deployment scopes, within the ADR-0101 §5.3
  reservation) and CED-13 records its memory-family instance: Redis spans
  ephemeral → durable by configuration. [Evidence: E-C — CR-004 E:2
  determination; delta ledger L82]
- Behavioural fidelity beyond declared conditions. Approximate retrieval
  produces condition-bearing result sets (index state, scan strategy) —
  CED-15; consumers get determinism only where the protocol and the
  declaration guarantee it. [Evidence: E-S — delta ledger L84; AE-7
  remains ROUTED]

## Trust requirements (SUB-3)

A substrate-backed claim is trusted only through the Verification Model:

1. Declaration pinned (V-D) — a test or admission check would catch drift.
   Partial precedent exists: ecose8a A6 asserts storage kinds and vector
   flags; admission tests assert `capabilities_contract` presence.
   [Evidence: E-T — test_ecose8a L592-603, L245-255]
2. Behaviour demonstrated (V-B) — backend tests exercise the substrate
   path. Precedents: golden read/write incl. namespaces (x1322), Faiss
   deterministic top-k, write-gate policy tests (x113). [Evidence: E-T]
3. Scope proven (V-Du/V-C) — deployment/operational evidence under the
   declared condition scope. **No memory substrate claim currently meets
   this requirement.** [Evidence: E-S — absence of any durability or
   condition-reachability test machinery in `chorais/memory/**`]

Consequently every substrate assumption in production code today is an
unverified assumption. [Evidence: E-S — same absence; consistent with
INV-9-5 through INV-9-12]

## Limitation expression (SUB-4)

Substrate limitations are expressed as declaration content, never as
protocol changes:

- Class C facts: `continuity_class`, `durability_conditions` (ADR-0114
  Determination 6 vocabulary) — the natural home for loss bounds
  (CED-13), tiering behaviour, and deployment-gated reachability.
- Condition objects: the CR-004-resolved pattern (model / configuration /
  deployment scopes) is the cross-family precedent for expressing *under
  what condition* a capability is reachable; adoption into the memory
  family's declarations is an additive vocabulary act at implementation
  time, not authorised here.
- Negative declarations: capability absence remains first-class (E:9
  accepted finding — no provider supports the complete set). A substrate
  limitation is often best expressed as an absent capability plus loud
  failure at consumption, not as a partial-claim. [Evidence: E-S —
  E:9 Delete Capability Assessment; silent-delete no-op prohibition]

Limitation expression is declarative only: providers describe; the
Boundary interprets (PF-MEM-003 — semantics boundary-owned).

## Input to successor concerns

CR-004's closure condition (retirement recommended subject to ECOS-E:6
validation, consumer ECOS-I) is noted as read-only context: this report
consumes the resolved modelling position (capability conditions) and
records no action on the concern itself. [Evidence: E-S — CR-004 record
§77-105]

## Constraint compliance

No substrate contact, no protocol change, no vocabulary authorisation.
This report defines consumption assumptions and trust requirements only.
