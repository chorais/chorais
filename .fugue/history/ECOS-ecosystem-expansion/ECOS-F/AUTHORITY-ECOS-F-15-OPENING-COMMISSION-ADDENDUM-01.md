# AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01

**Authority:** ECOS Authority
**Parent Act:** AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01
**Status:** ACTIVE ADDENDUM
**Subject:** Blocking Gap Dependency Gates

---

## Purpose

The Authority determines that several F:15 concerns are not merely backlog items. They represent **Dependency Gates** which influence the behaviour of multiple downstream workstreams.

To prevent accidental implementation divergence, every affected workstream shall begin with explicit closure of its dependency questions.

The purpose of this addendum is to ensure that questions are answered **before implementation codifies assumptions**.

## Gate Model

Each gated concern shall be represented as:

- Question
- Decision
- Authority Record
- Downstream Consumers

Implementation may not hard-code behaviour before the corresponding question has been dispositioned.

---

## DG-01 — Confidence Behaviour Gate

**Authority Questions**

- What may confidence influence? What may confidence not influence?
- Can confidence: Weight · Filter · Prioritise · Select · Suppress · Escalate · Trigger Re-Evaluation · Promote Candidates · Influence Engram Maturity · Influence Retrieval · Influence Discovery?
- Does confidence operate at Assertion level, Perspective level, Engram level, Understanding level — or all four?

**Blocks:** WS-B Confidence Formalisation · WS-C Perspective Execution · WS-C Lens Execution · WS-D Understanding Generation · WS-E Confidence-Aware Retrieval · WS-E Re-Evaluation · WS-E Engram Maturity

## DG-02 — Mutability Law Gate

**Authority Questions**

- Are Perspectives, Lenses, Engrams, Understanding Events immutable? Versioned? Mutable-with-history? Successor-based?
- What parts are evolvable? What parts are fixed?

**Blocks:** WS-C Perspective Execution · WS-C Lens Execution · WS-D Engram Production · WS-E Engram Maturity · WS-E Derived Assertions · WS-E Re-Evaluation

## DG-03 — Understanding Event Gate

**Authority Questions**

- What is the exact structure of the Understanding Event?
- Is it addressable? Discoverable? Replayable? Auditable?
- What is mandatory provenance? What identities must be recorded?

**Blocks:** WS-B Understanding Event Materialisation · WS-D Understanding Generation · WS-D Engram Production · WS-E Re-Evaluation

## DG-04 — Derived Assertion Gate

**Authority Questions**

- When does a derived assertion exist? When does it become promotable?
- Is promotion: automatic · governed · manual · confidence-based?
- What lineage must be preserved?

**Blocks:** WS-D Engram Production · WS-E Derived Assertions · WS-E Re-Evaluation

## DG-05 — Signal Class Gate

**Authority Questions**

- Does Signal become a first-class record or remain assertion-encoded?
- How do Observation Stimuli, Trigger Stimuli, Understanding Signals, Reinforcement and Memory Telemetry relate?

**Blocks:** WS-D Signal Fidelity Contract · WS-D Understanding Generation · WS-E Re-Evaluation

## DG-06 — Perspective Semantics Gate

**Authority Questions**

- What behaviours may a Perspective alter? Can a Perspective directly alter Discovery, Interpretation, Confidence, Ranking, Understanding?
- What behaviours are prohibited?

**Blocks:** WS-C Perspective Execution · WS-E Interpretive Discovery

## DG-07 — Lens Semantics Gate

**Authority Questions**

- What exactly is the Interpretive Eligibility Set? What fields exist within it? What survives between Lens stages?
- How do conflict-resolution modes operate? How do flow types operate?

**Blocks:** WS-C Lens Execution · WS-D Understanding Generation · WS-E Interpretive Discovery

## DG-08 — Identity And Attribution Gate

**Authority Questions**

- What identities must exist for Understanding Event, Engram, Derived Assertion, System Invocation, Provider Execution?
- What attribution is mandatory?

**Blocks:** WS-B Identity · WS-B Attribution · WS-D Understanding Generation · WS-D Engram Production

## DG-09 — Visibility Gate

**Authority Questions**

- What visibility applies to Engrams, Understanding Outputs, Perspectives, Lenses, Derived Assertions?
- What content remains hidden? What content remains discoverable?

**Blocks:** WS-A Content Visibility · WS-E Interpretive Discovery · WS-F Understanding Services · WS-F Programmatic Integration

## DG-10 — F:15 Runtime Gate

**Authority Questions**

- What is the authoritative execution shape of Invocation → Understanding Event → Perspective → Lens Chain → IES → Provider → Understanding Result → Engram Construction?
- What runtime guarantees must always hold?

**Blocks:** WS-D Understanding Generation · WS-D Engram Production · WS-E Re-Evaluation

---

## Authority Instruction

Every F:15 work unit commission shall begin with a section **Dependency Gates** listing: Required Gates · Gate Status · Authority Disposition Reference · Blocking / Non-Blocking.

No workstream may claim completion while consuming assumptions from an unresolved gate.

## Authority Intent

The Authority expects F:15 to fail because **questions are unanswered**, not because questions were never asked. This addendum ensures that the foundational semantic decisions are surfaced intentionally, dispositioned explicitly, and then implemented consistently across the Understanding Layer.

---

## Annex — Recorded Baselines for Gate Execution

*Prepared from AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01 and the governing corpus. Per the parent commission §1, no rediscovery is authorised: each gate shall begin from these baselines and dispose only what they leave open. Absence of a baseline means the question is genuinely open.*

| Gate | Recorded baseline(s) the gate must consume |
|---|---|
| DG-01 | ADR-0117 Determinations 7/10 (confidence boundary classes); ADR-0118 Determination 4 (five confidence classes: Canonical / Relationship / Perspective / Understanding / Governance — with owners); ADR-0118 boundary: Relationship Confidence never alters Fact Status directly; thresholds *select, never modify*; confidence does not pre-assign Fact Status; confidence ≠ trust (ADR-0134/0157), ≠ visibility (ADR-0133), ≠ acceptance (ADR-0124). **Open:** Confidence Behaviour / Conflict Behaviour strategy-field semantics (F6-OQ2); level-of-operation question; the eleven influence verbs. |
| DG-02 | UPS-9 typed refusals on update (G-6); F14-D4-D11/D12 evolution columns (evolution beyond assertions undeclared in law); Preservation Mode declares Mutable-with-history with no executable maturity/decay machinery (F14-RC-D6 row 7). **Open:** evolution model for Perspectives, Lenses, Engrams, Understanding Events. |
| DG-03 | FA-UNDERSTANDING-EVENT declared (`lattice/contracts/families/fa-knowledge.yaml:1065-1069`, `field-level-implemented`); Engram requires exactly-one Understanding Event reference (`fa-knowledge.yaml:914-920`); 19 fields / 5 invariants derived from ADR-0123 D-2/D-6/D-7/D-8 (ECOS-F-3-2 derivation manifest); first-class identity (OC-3); process-not-artefact (DD-1; ADR-0116 Determination 6 as annotated by ACA-09 D-1). **Open:** mandatory provenance set (Strategy, Provider, determinism profile, driving Perspective + contributors recommended), replayability posture. |
| DG-04 | Structural fields only (`lattice/internal/understanding/admission.go:314-316`); no record ever materialised; encapsulation posture recommended (derived assertions exist within the engram whose inputs make them derivable); ADR-0116 Determination 3 `Derived From` field; promotion pipeline reserved to CAND-0119/CAND-0130 per ADR-0116 Determination 7 ("promotion is not defined here"). **Open:** promotion trigger class, register revision (WS-A-D4). |
| DG-05 | Four-family stratification (ImplementationGaps-01 §16): IA-06 observation stimuli (23 ACs, zero implementation) · ST-9-1..7 trigger stimuli (implemented, `lattice/internal/lifecycle/stimulus.go`) · Understanding Signals (carriage-only) · ED-31/ED-32 (conceptual); IR-1 `UNRESOLVED` (`lattice lookup -class SIGNAL`); ADR-0150 C-12 fidelity-contract precondition; two-family recommendation (reconciliation §7). **Open:** first-class vs assertion-encoded (WS-A-D3). |
| DG-06 | Reconciliation §2.2: Perspective affects initial working set + confidence amendment + vocabulary + event provenance; prohibited: interpretation/rewrite, mutation, lens-weight authority; Perspective Confidence class owned by RegistryHub-stewarded Perspectives (CAND-0122; ADR-0118 D4 table); ADR-0116 Determination 3 routes Perspective Interpretations out-of-band; WTW-4 scope-set decision rides row 3; no-lens-in-Discovery guardrail (ADR-0126 D10) is adjacent but distinct. **Open:** explicit enumeration of alterable behaviours incl. Discovery participation. |
| DG-07 | F:4.7 (IES candidate model), F:4.10 (Override = later-wins), F:4.11 (four flow types: Serial/Parallel/Federated/Rehydration), F:4.12 (lens data model); lens inputs: Assertions, Relationships, Relationship Assertions, Engrams with Opaque/Partial/Full unpacking; per-lens order-sensitive accumulation, select-never-modify. **Open:** exact IES field schema; Federated/Rehydration contract details. |
| DG-08 | PSU-004 three-layer blueprint (Identity → Access Control → Governance); attribution Who/What/When/Where; Record Identity = {ContractType, RecordId}; "Authentication does not imply authority"; admin-plane AUTH-1..9 exists; record-path identity absent (anonymous `store.Persist([]byte)`); COND-A; identity **issuance** excluded (GA-1, D-3 — parent commission §6 non-goal). **Open:** mandatory identity set per entity (recommendation table at reconciliation §6.3); role bindings require AUTH commission (AUTH-HOLD-01). |
| DG-09 | G-7 / B-7 fail-closed withholding across all CLI surfaces (F14-RC-D6 row 17); visibility ≠ confidence (ADR-0133); WS-A-D6 determines posture. **Open:** visibility classes for Understanding Outputs, Perspectives, Lenses, Derived Assertions. |
| DG-10 | IA-05 contract-grade flow (Knowledge Inputs → Perspective → Initial Working Set → Lens Chain → Reattributed Understanding Working Set → Selection Strategy → Provider Input Package → Provider → structured Understanding Result → Engram Construction); "Understanding generates. Lattice persists." (IA-05 §17); Non-Mutation Principle; the authoritative output chain recorded at ADR-0116 **ACA-09 D-1** (Understanding Event → Results/Candidates/Signals → Engram Construction → Engram Candidate → Governance → Engram); open items IA-05-O1..O4 travel as named work items. **Open:** runtime guarantees list (what must always hold). |
