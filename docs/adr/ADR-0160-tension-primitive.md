# ADR-0160: Tension Primitive — Ratified Core Semantic Primitive Doctrine

**Status:** Accepted — AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01 (2026-12-11; AC-T1..AC-T10 all PASS; Tension classified TD-2B Semantic Primitive ACCEPTED; relationship-tension determination — Relationship Tension is a specialisation of Tension, not the root concept — ACCEPTED; definition ratified; placement `internal/tension` ACCEPTED as preferred future runtime placement with NO package creation authorised; persistence P-2 Derived ACCEPTED with FA-TENSION explicitly NOT authorised and no authoritative tension record class established; governance interaction Advisory Signal ACCEPTED; historical reconciliation ACCEPTED with `concept:tension`/TR-8 preserved unchanged; ADR-TENSION-001 RATIFIED into the canonical corpus; TENSION-IMPLEMENTATION-01 shall not be issued directly — next authorised activity AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01)
**Date:** 2026-12-11
**Category:** Core Semantic Primitive — Understanding Formation & Knowledge Semantics
**Depends On:** ECOS-F-12-0-d4 terminology reconciliation §2.2 (three historical senses; usage rule) · ECOS-F-12-0-d5 tension register TR-8 (DORMANT-BY-RECORD; preserved unchanged; future-capability observation realised by this ADR under a separately commissioned definition act; Level-3 gate NOT reopened) · ADR-0124 D-3 (propose/decide split, binding) · ADR-0118 D-6 (contradictions as typed relationships — separation preserved) · SYN-TP1 Tension Placement Report (relationship-plane derivation surface, preserved and scoped) · WSG-I05 Synaptic realisation (contradiction-entity doctrine; "tension generalises what contradiction specialises") · DESIGN-04 D-6 (engram candidates never directly consumed) · CF-PFR-2 (discovery influence NOT ESTABLISHED — not promoted by this ADR)
**Blocks:** None directly; governs any future TENSION-IMPLEMENTATION-DESIGN-01 / TENSION-IMPLEMENTATION-01 activity (replayability, derivation semantics, non-authoritative status, separation from contradiction entities, and service ownership boundaries are preserved-obligations on all future work)
**Supersedes:** None (no adopted doctrine reopened — the F:12 senses, the D-4 §2.2 usage rule and TR-8 are consumed unchanged; the informal runtime disclosure sense at `cmd/lrv/provider_llm.go:173` is subsumed on implementation only, no retroactive re-reading of accepted evidence)
**Origin:** ECOS-F:17 WS-G — Tension Definition Investigation — AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01 (+ TD-WS-01 workspace + ADR-TENSION-01 formalisation commission) (Authority: ECOS Authority)
**Ratification:** AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01 (ECOS Authority, 2026-12-11): disposition ACCEPTED; promoted from candidate ADR-TENSION-001 (historical submission record at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust/ADR-TENSION-001-TENSION-PRIMITIVE.md`). Enduring programme determination: **Tension is a foundational semantic primitive of the ECOS runtime, derived and recreatable in nature, with individual services acting as derivation surfaces rather than owners of the concept.** Primary classification TD-2B ACCEPTED (Semantic Primitive); the alternative relationship-primitive determination REJECTED — Relationship Tension is a specialisation of Tension, not the root concept. Ratified definition: "Tension is a derived, recreatable analytical signal representing unresolved opposing influence between records of record." Distinctions ACCEPTED (contradiction, conflict, ambiguity, uncertainty, incompleteness, governance review, cognitive dissonance — contributors, not equivalences; "tension generalises / contradiction specialises"; all contradictions may possess tension, not all tension requires contradiction). Placement: `internal/tension` reference placement candidate — no package creation authorised; `internal/synaptic`, `internal/governance`, `internal/synthesis` REJECTED as ownership locations (consume/derive, never own). Ownership: no service owns the primitive; services own derivation surfaces (Synaptic → Relationship, Synthesis → Understanding, Governance → Governance tension). Persistence P-2 ACCEPTED; FA-TENSION NOT authorised. Governance: Advisory Signal — informs/highlights/prioritises/surfaces permitted; approve/reject/classify/escalate/override prohibited without explicit governance logic. Historical references unchanged; `concept:tension` within TR-8 preserved in original context.

**Provenance:**
- Origin: ECOS-F:17 WS-G — AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01 (Authority: ECOS Authority)
- Evidence: TD1–TD10 deliverables + aggregate `WSG-TD01-ALL_DELIVERABLES.md` (Tranche-17 history root); SYN-TP1; ECOS-F-12-0-d4 §2.2; ECOS-F-12-0-d5 tension register (TR-8); WSG-I05 battery evidence; lattice runtime audit

---

## 1. Problem Statement

Multiple programme activities identified the recurring appearance of unresolved opposing influence between records, understandings, governance positions and relationship structures.

These observations repeatedly appeared under differing names and contexts yet lacked a single formal doctrine.

Without a unified definition:

- implementation decisions become inconsistent
- governance behaviour becomes ambiguous
- architectural placement becomes unclear
- replay and reconstruction become harder to reason about

This ADR establishes the authoritative definition of Tension.

## 2. Definition

**Tension**

Tension is:

> A derived, recreatable analytical signal representing unresolved opposing influence between records of record.

Tension is not itself a record of record.

Tension is derived from records.

## 3. What Tension Is Not

Tension is not:

**Contradiction** — Contradiction represents an explicit conflicting state.

**Conflict** — Conflict may generate tension but is not tension.

**Ambiguity** — Ambiguity arises from multiple interpretations. Ambiguity may contribute to tension.

**Uncertainty** — Uncertainty reflects lack of confidence. Uncertainty alone is insufficient to establish tension.

**Incompleteness** — Missing information is not tension.

**Governance Review** — Review status is not itself tension.

**Cognitive Dissonance** — Cognitive dissonance is a potential manifestation of tension in reasoning systems. It is not equivalent to the primitive.

## 4. Taxonomy

The primitive may appear through multiple forms.

**Assertion Tension** — Opposing influence within assertion structures.

**Relationship Tension** — Opposing influence within relationship structures.

**Understanding Tension** — Opposing influence among competing understandings.

**Governance Tension** — Opposing influence arising from governance activity.

## 5. Ownership Model

No service owns the Tension primitive.

Service responsibilities are limited to derivation.

| Service | Responsibility |
|---|---|
| Synaptic | Relationship tension derivation |
| Synthesis | Understanding tension derivation |
| Governance | Governance tension derivation |
| Pathfinder | Potential consumer |
| RegistryHub | Definition consumer |
| Lattice | Host only |
| Iceberg | Preservation support |

## 6. Architectural Placement

Preferred future runtime placement: `internal/tension`.

Rationale:

- independent of service ownership
- reusable across services
- avoids dependency inversion
- supports replay and derivation consistency

No package creation is authorised by this ADR.

## 7. Persistence Doctrine

Tension is **Derived**, not **Authoritative**.

No authoritative tension record class exists. (FA-TENSION is not authorised.)

Any future materialisation is evidence only.

## 8. Replay Doctrine

Tension assessments must be:

- Deterministic
- Replayable
- Reconstructable

Equivalent underlying state must produce equivalent tension assessment outputs.

## 9. Governance Interaction

Tension is an **advisory signal**.

Permitted:

- Inform
- Highlight
- Prioritise
- Surface

Prohibited:

- Approve
- Reject
- Classify
- Escalate
- Override

…without explicit governance logic.

Governance decisions remain authoritative.

## 10. Future Extension Guidance

Future implementation activity shall:

- preserve replayability
- preserve derivation semantics
- preserve non-authoritative status
- preserve separation from contradiction entities
- maintain service ownership boundaries

Recommended future sequence:

```
TENSION-IMPLEMENTATION-DESIGN-01
        ↓
Authority Review
        ↓
TENSION-IMPLEMENTATION-01
```

## Ratified Determination

The ECOS programme recognises **Tension** as a foundational semantic primitive.

The primitive is:

- Derived
- Recreatable
- Cross-Domain
- Non-Authoritative

and may be expressed through multiple service-specific derivation surfaces while remaining a single shared concept throughout the runtime ecosystem.

## Usage Rule of Record

Unqualified **Tension** in runtime and WS-G records refers to the semantic primitive established by this ADR. The historical senses (protected `concept:tension`, architectural tension T-6, programme tension) retain their F:12 meanings and usage rules (ECOS-F-12-0-d4 §2.2) unchanged; historical references shall not be retroactively modified.
