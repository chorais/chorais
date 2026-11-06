# CORE-D2 — ADR-0068 Disposition Record (ADR-0102 §13.3 Consumption Principle)

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:3:capability-trait-architecture` (Stratum 2)
Authority basis: ADR-0102 §13.3 (binding "SHALL"); Stratum 2 authority directive "Resolve ADR-0068 disposition per D1 guardrail"
Date: 2026-11-04

## 1. Purpose

ADR-0102 §13.3 requires that successor implementation work "SHALL additionally disposition ADR-0068 (Provider Capability Catalogue) — by consuming or superseding it — before introducing any new capability register or catalogue."

This record renders that disposition before ADR-0102 implementation introduces the capability architecture. Per standing guardrail, `docs/adr/` is not modified; this disposition is a tranche output in the ECOS-CORE history directory.

## 2. ADR-0068 verification (evidence)

- **Location:** `docs/adr/0068-provider-capability-catalogue.md`
- **Status:** Proposed (never ratified; never promoted to Accepted)
- **Implementation state:** Stratum 0 Estate Inventory Verification (`CORE-D2-ESTATE-INVENTORY-VERIFICATION.md`, surface 6) verified the ADR-0068 Provider Capability Catalogue is **docs-layer only — zero catalogue implementation exists in live code**. Grep for `capability_catalogue` / `catalogue` across `chorais/chorais/**/*.py` returned 0 matches.

## 3. Disposition

**Disposition: SUPERSEDED**

**By: ADR-0102 — Capability & Trait Architecture (ratified 2026-10-27).**

### Rationale

1. **ADR-0068 was never ratified.** It remains Proposed and carries no authority weight. No ratification record for ADR-0068 exists in the governance history.
2. **No implementation exists to consume.** A consume disposition requires an existing mechanism to absorb; none exists (verified in Stratum 0). Consuming a non-existent catalogue would be vacuous and would falsely imply continuity.
3. **The architectural role of a provider capability catalogue has been superseded by the ratified capability model.** ADR-0102 establishes Capability as a first-class, implementation-independent concept with a controlled vocabulary, a manifest declaration surface (§7.3, §8), hydration into Registry Objects (§13.1–13.2), and a matching engine (§11) — the full lifecycle a standalone provider catalogue would have served. The capability architecture subsumes the catalogue's purpose.
4. **ADR-0102 §13.3 itself directs the preferred posture:** "The architecture favours Extending Existing Mechanisms rather than Creating Parallel Mechanisms." A parallel provider-capability catalogue alongside the ratified capability architecture would be exactly the parallel subsystem §13.3 forbids without explicit justification. No such justification exists.

### Scope of supersession

- ADR-0068's catalogue concept (a provider-side capability listing surface) is superseded by ADR-0102's capability declaration + hydration + matching model.
- Nothing else in ADR-0068 is adopted. No catalogue, register, or provider-capability listing surface will be introduced by ECOS-CORE under ADR-0068's authority.
- ADR-0068's document in `docs/adr/` is untouched by this record (approval-gated surface); this record constitutes the executable disposition evidence for the ECOS-CORE programme.

## 4. Consequences for ECOS-CORE

- The §13.3 precondition "disposition ADR-0068 before introducing any new capability register or catalogue" is **satisfied** by this record.
- ADR-0102 implementation proceeds under ADR-0102's authority alone; no catalogue artefact carries ADR-0068 provenance.
- If a future programme wishes to revive a provider catalogue, it must do so as new work under the ratified capability architecture, not by resurrecting ADR-0068.

## 5. Record status

DISPOSITION COMPLETE — ADR-0068 SUPERSEDED BY ADR-0102. Implementation gate cleared.