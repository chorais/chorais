# ECOS-F:3:1 — Dependency Map (D-3)

**Work unit:** ECOS-F:3:1 — Register Audit & Derivation Baseline
**Date:** 2026-11-19
**Evidence discipline:** every dependency recorded below cites register or generated-artefact text. No dependency is implied without evidence (ECOS-F:3:1-AC15). Weak/coupling-grade dependencies are labelled as such.

---

## 1. Dependency Categories

| Category | Definition used here |
|---|---|
| Derivation-order | Class B's field derivation consumes or references class A's derived surface |
| Shared owning record | Two classes draw from the same owning ADR/determination — derivation coherence coupling |
| Cross-family handling | One class's derivation source explicitly references another family's owning determination |
| Operational coupling | Deferral notes record that a class is exercised through a surface owned by another family (coupling-grade; affects sequencing preference, not correctness) |
| Architecture-record | Derivation source cites architecture records (IA-*) rather than a ratified ADR responsibility table (the F-F clarification blocker) |

---

## 2. Dependency Register

| # | From | To | Category | Evidence (register source) |
|---|------|----|----------|----------------------------|
| D1 | FA-RELATIONSHIP-AGGREGATE (S2) | FA-RELATIONSHIP (S1) | Derivation-order | Aggregate carries Outgoing/Incoming Relationships (ADR-0139 D-3 six responsibilities); deferral note "Aggregates are derived rebuild artefacts" — `fa-knowledge.yaml:180-200` |
| D2 | FA-UNDERSTANDING-EVENT (S7) | FA-ENGRAM (S6) | Derivation-order | owning_adr "ADR-0123, with ADR-0122"; remediation F-3 co-citation note — `fa-knowledge.yaml:270-284` |
| D3 | FA-PERSPECTIVE (S4) | FA-UNDERSTANDING-EVENT (S7) | Derivation-order | deferral_note "Perspectives are exercised through Understanding Events" — `fa-knowledge.yaml:218-234` |
| D4 | FA-LENS (S5) | FA-PERSPECTIVE (S4), FA-UNDERSTANDING-EVENT (S7) | Shared owning record + Derivation-order | Same owning ADR-0121 (D-7); deferral_note "Understanding surface standing pause" — `fa-knowledge.yaml:236-250` |
| D5 | FB-GOVERNANCE-RECORDS (S8) | FC-LIFECYCLE-STATE-RECORDS (S15) | Cross-family handling | derivation_source "ADR-0124 responsibility table; ADR-0136 D-4 handling notes" — `fb-governance-trust-bridge.yaml:17-29`; ADR-0136 D-4 owns FC-LIFECYCLE-STATE-RECORDS (`fc-lifecycle-preservation.yaml:15-27`) |
| D6 | FB-TRUST-POSTURE-RECORD (S9), FB-ALIGNMENT-RECORD (S10), FB-TRUST-EVENT-RECORDS (S11) | FABRIC classes (S40–S42) | Operational coupling | deferral_note "Trust posture is exercised with mesh/federation operation (standing pause)" — `fb-governance-trust-bridge.yaml:31-71`; FABRIC family owns federation/mesh record classes (`post-ratification-fabric.yaml:9-13`) |
| D7 | FB-BRIDGE-* (S12–S14) | FABRIC classes (S40–S42) | Operational coupling | deferral_note "Bridges are mesh-operation artefacts; standing pause" — `fb-governance-trust-bridge.yaml:73-113` |
| D8 | FD-DISCOVERY-CONTEXT-RECORDS (S25) ↔ FA-ASSERTION Visibility Classification | — | Shared owning record (derived-class precedent) | FA-ASSERTION Visibility Classification owned by ADR-0127 (`fa-knowledge.yaml:141-151`); FD-DISCOVERY-CONTEXT-RECORDS owned by ADR-0127 (`fd-discovery-exchange.yaml:29-41`) |
| D9 | FF-EVOLUTION-STATE/EVIDENCE/CANDIDATE (S33–S35) | IA-07; IA-09 §2.4/§13 | Architecture-record | derivation_source fields — `ff-evolution-maturity-dissonance.yaml:18-60` |
| D10 | FF-MATURITY-EVIDENCE/CANDIDATE (S36–S37) | IA-08 (Engram Lifecycle and Maturity) per ACA-07 D-2 | Architecture-record | derivation_source fields — `ff-evolution-maturity-dissonance.yaml:62-88` |
| D11 | FF-DISSONANCE-EVIDENCE/CANDIDATE (S38–S39) | IA-08 | Architecture-record | derivation_source fields — `ff-evolution-maturity-dissonance.yaml:90-116` |
| D12 | All staged classes | Register framework (type vocabulary, envelope, provenance model, IR-1 identity discipline) | Derivation-order (framework) | register.yaml `type_vocabulary`, `document_envelope`, `provenance_model`; FA-ASSERTION fields carry the framework precedent (`register.yaml:34-82`; `fa-knowledge.yaml:46-52`) |

---

## 3. Identity, Constraint and Lifecycle Dependency Positions

**Identity (AC10).** No staged class carries a recorded intra-register identity dependency. FA-ASSERTION's reference fields are typed `typed_targets: [FA-ASSERTION]` only — no staged class is a typed reference target of any currently derived field. Evidence: `fa-knowledge.yaml:79-133`. Identity discipline for staged classes will be established at derivation through the register framework (D12), not through existing recorded edges.

**Relationship (AC11).** Recorded edges: D1–D4 (intra-family F-A), D5 (F-B → F-C), D8 (F-D ↔ F-A precedent). No staged class currently declares typed reference targets into another staged class; relationship dependencies between staged classes will crystallise at derivation and must be recorded in each family work unit.

**Constraint (AC13).** The register's enumeration-authority model (Registry Owns Meaning; closed sets value-carrying or reference-carrying per owning determination) binds every future field derivation to its owning determination — `register.yaml:84-92`. This is a framework-level constraint dependency: derivation quality is bounded by what each owning record has actually ratified (the D2-1/D2-2 rules, `register.yaml:9-13`).

**Lifecycle (AC12).** ADR-0136 (lifecycle states, record handling, dark-tier deletion) owns FC-LIFECYCLE-STATE-RECORDS and FC-DARK-TIER-DELETION-RECORDS and supplies the handling notes consumed by FB-GOVERNANCE-RECORDS (D5). This is the only recorded cross-family lifecycle dependency. ADR-0137's recovery cohort (S17–S23) is internally cohesive but records no outbound lifecycle edge in the register.

---

## 4. Consistency and Completeness

- **Internal consistency (AC14):** D1–D12 form no cycles. The only ordering cycles to avoid at derivation time are the shared-owning-record pairs (S4/S5/S7 via ADR-0121/0123 cohort; S9/S10/S11 via ADR-0134; S12/S13/S14 via ADR-0135), which should be derived within a single work unit or in one fixed order.
- **No implied dependencies (AC15):** edges D6/D7 are explicitly labelled operational coupling (evidence is deferral-note text, not contract structure) and are treated as sequencing preferences, not correctness constraints.
- **Isolated classes:** FE-HEALTH-RECORDS (S32), FE-ANALYTICS/AGGREGATE (S30/S31), FD exchange/ranking/distributed/re-evaluation (S26–S29), FABRIC-FF-A (S40) record no inbound or outbound register edges beyond the framework dependency (D12).
