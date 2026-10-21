# ECOS-C:6:C — Unified Semantic Resolution Architecture & Foundation Alignment

```text
Work unit:      ECOS-C:6:C (continuance of ECOS-C:6:B, FM-M2 / trial status per C-R8)
Friendly name:  Unified Semantic Resolution Architecture & Foundation Alignment
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           Architecture Consolidation, Foundation Alignment, ADR Integration
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE (consolidation record authored; alignment targets recorded — any future architecture is an authority act)
Predecessors:   ECOS-C:1 (Registry-Family Census) · ECOS-C:1:A (Resolution Authority & Termination Analysis) ·
                ECOS-C:1:B (Resolution Convergence & RegistryHub Participation Assessment) ·
                ECOS-C:2 (Semantic Resolution Model Assessment) ·
                ECOS-C:3 (Trait Resolution & Identity Freeze Assessment) ·
                ECOS-C:4 (RegistryHub Role & O3 Responsibility Determination) ·
                ECOS-C:5 (O3 Posture Assessment & Future-Scope Classification — ACCEPTED per AD-ECOS-C-5) ·
                ECOS-C:6 (Semantic Resolution Foundation Architecture & ADR Formation — ADR-0095–0099 Proposed) ·
                ECOS-C:6:A (Identity Model Evidence Collection & Architectural Framing) ·
                ECOS-C:6:B (Architectural Identity Model ADR — ADR-0100 RATIFIED per AD-ECOS-C-6-B) ·
                ADR-0095–0099 (consumed as commissioned inputs, Proposed) · ADR-0100 (Ratified, amendments A1–A5 incorporated) ·
                AD-ECOS-C-5 · AD-ECOS-C-6-B
```

**Constraints honored:** directive purpose verbatim — the unit exists **"to consolidate all ratified and proposed ECOS-C architectural foundations into a coherent architectural model suitable for downstream consumption"**; the directive NOT-list observed in full — it does **not** discover new concepts, does **not** create new domains, and does **not** design implementations ("NO NEW CENSUS WORK / NO IMPLEMENTATION DISCOVERY / NO REOPENING OF COMPLETED FINDINGS / NO NEW DOMAIN CREATION") — every claim below is consolidated from the consumed ADR baseline, the six ECOS-C:6 design notes, and the predecessor records; zero estate greps and zero code probes were performed (§2). **Cognition Protection Rule (VT-7):** the HITL3-M cognition estate remains evidence source / pattern source / example source; it is not architectural owner, registry owner, identity owner, or semantic-resolution owner; nothing here reassigns ownership to cognition, migrates architecture into cognition, or proposes cognition refactoring. **RegistryHub Protection Rule (VT-5, verbatim):** "ADR-0097 remains authoritative. RegistryHub participation shall be interpreted through the ratified role model. This work unit shall not: Redesign RegistryHub, Promote RegistryHub, Expand RegistryHub scope. The purpose is architectural placement. Not role expansion." — hub participation below is placement through ADR-0097's role model, nothing more. **Rulings C-R1…C-R9** observed (C-R1 wording discipline audited §6; C-R3 Single Resolution used only as an interpretive lens; C-R7 C-2 remainder untouched in its DECOR status; C-R8 FM-M2 trial posture, no version-header alignment; C-R9 P-S4–P-S8 unengaged). **AD-ECOS-C-5 honored:** the ratified posture matrix is referenced, never re-assessed; the blueprint domain is untouched (Undefined Domain Concept, U-C5-1); no criterion (a)–(g) determination is made; no remediation commissioned. **AD-ECOS-C-6-B honored:** ADR-0100 is consumed in its **Ratified** status with amendments A1–A5 carried as constraints (extensible-not-exhaustive categories; correlation-surface non-decision; Identity Authority ≠ Identity Access; freeze-as-pattern; no ratified Trait→Identity mechanism) — no ADR is re-interpreted, re-scoped, or amended here; ADR-0095–0099 remain Proposed pending separate authority ratification acts; the NATOs boundary is carried (identity forms may eventually participate in envelope architectures; no envelope model ratified; no alignment decision made). **Deliverable placement:** D1–D7 are authored as §-sections of this record — the directive commissions no protected-area writes (no ADR authored or amended, no design note edited, no README change), and protected-area writes remain evidence-driven and approval-gated per the recorded Q9 guidance. Read-only with respect to code and tests — suite untouched (nothing executed; `tests/results/ECOS/ECOS-C/` state unchanged).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3 (O3/O8 verbatim), §4, §10 (R-1…R-7), §11 (criteria (a)–(g)); APPROVED WITH AMENDMENTS rulings C-R1…C-R9 (`DECOR.md` §Governance Rulings). Predecessor state: ECOS-C:1…:5 COMPLETE (ECOS-C:5 ACCEPTED, AD-ECOS-C-5); ECOS-C:6 COMPLETE (ADR-0095–0099 Proposed; five design notes + register); ECOS-C:6:A COMPLETE; ECOS-C:6:B COMPLETE (ADR-0100 **Ratified** per AD-ECOS-C-6-B). Commissioning authority act: "ECOS-C:6:C — Unified Semantic Resolution Architecture & Foundation Alignment" (2026-10-21, session-log §6) with core/secondary questions, eight architectural-focus questions, Cognition and RegistryHub Protection Rules, deliverables D1–D7, verification tests VT-1…VT-10, success condition, guiding principle. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; Routed DECOR Items rows 1–3 unchanged (C-2 successor-input status — untouched; `inheritance_sanity.py` standing input — untouched; P-5/P-8 DX routing — untouched); Exit Expectations remain the authority-determination frame — no criterion determination is made here. |
| **Work unit** | This record. Commissioned by authority directive 2026-10-21 (session-log §6). FM-M2 canonical ID `ECOS-C:6:C`, continuance of ECOS-C:6:B — the third unit of the ECOS-C:6 architecture series. |
| **Evidence** | The eleven predecessor records + AD-ECOS-C-5 + AD-ECOS-C-6-B + ADR-0095–0100 (ADR-0100 Ratified; ADR-0095–0099 Proposed) + the six ECOS-C:6 design notes (§2 below maps every deliverable to its consumed evidence). Zero new census claims — every locator is inherited from a predecessor record, a ratified/proposed ADR, or a design note and cited there. |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

Predecessor chain: ECOS-C:1–ECOS-C:5 established the registry estate, its authority and convergence model, its semantic resolution model, the trait-resolution and identity-freeze models, the RegistryHub role classification, and the O3 posture (AD-ratified). ECOS-C:6 formalised the architectural foundations (ADR-0095–0099, Proposed, plus five mutable design notes and the future-alignment register). ECOS-C:6:A collected and framed the identity evidence; ECOS-C:6:B formalised Identity into ADR-0100, now **Ratified** per AD-ECOS-C-6-B. The ECOS-C architectural foundation set is complete: ADR-0095 (Semantic Resolution Domains) · ADR-0096 (Deterministic Selection & Identity Freeze) · ADR-0097 (RegistryHub Architectural Role) · ADR-0098 (Semantic Resolution Participation Model) · ADR-0099 (Common Resolution Vocabulary) · ADR-0100 (Architectural Identity Model).

**ECOS-C:6:C consolidates that foundation set into one coherent architectural model suitable for downstream consumption.** It creates the architectural map connecting Semantic Resolution Domains, RegistryHub Participation, Identity Architecture, Deterministic Selection, Identity Freeze, Governance Participation, and Resolution Vocabulary into a single architectural description, and records which foundations downstream tranches treat as stable alignment targets. No new concept is discovered, no new domain is created, no implementation is designed, and no ADR is authored or amended — the outcome is architectural alignment, not implementation design.

**Core question (verbatim):** "How do the domains, responsibilities, authorities, participation models, freeze model, vocabulary model and RegistryHub role fit together into a coherent architectural system?"

**Secondary question (verbatim):** "What architectural foundations should downstream tranches treat as stable alignment targets?"

**Guiding principle (verbatim):** "ECOS-C:6:A established Identity. ECOS-C:6:B formalised Identity. ECOS-C:6:C explains how all ECOS-C architectural foundations work together as a single architectural system. The outcome is architectural alignment. Not implementation design."

## 2. Method — Consumption Performed (architecture consolidation, zero code probes)

1. **Complete consumption (directive mandatory inputs):** the eleven predecessor records `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md`, `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md`, `ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md`, `ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md`, `ECOS-C-3-TRAIT-RESOLUTION-IDENTITY-FREEZE-ASSESSMENT.md`, `ECOS-C-4-REGISTRYHUB-ROLE-O3-RESPONSIBILITY-DETERMINATION.md`, `ECOS-C-5-O3-POSTURE-ASSESSMENT-FUTURE-SCOPE-CLASSIFICATION.md`, `ECOS-C-6-SEMANTIC-RESOLUTION-FOUNDATION-ARCHITECTURE-ADR-FORMATION.md`, `ECOS-C-6-A-IDENTITY-MODEL-EVIDENCE-COLLECTION-ARCHITECTURAL-FRAMING.md`, `ECOS-C-6-B-ARCHITECTURAL-IDENTITY-MODEL-ADR.md`; plus AD-ECOS-C-5 and AD-ECOS-C-6-B.
2. **ADR baseline (six ADRs, read in full this session):** `docs/adr/ADR-0095-semantic-resolution-domains.md` … `docs/adr/ADR-0100-architectural-identity-model.md`. **Grounding hierarchy (VT-8):** ADR-0100 carries **Ratified** weight (AD-ECOS-C-6-B) including amendments A1–A5; ADR-0095–0099 are consumed as commissioned inputs in **Proposed** status — cited as inputs, never presented as ratified baselines; ratified disposition anchors come from AD-ECOS-C-5, AD-ECOS-C-6-B, and `docs/adr/0058-scena-lifecycle-contract.md` / `docs/adr/0059-scena-retention-policy-specification.md` (Accepted). Their evidence sections bottom out in ECOS-C evidence.
3. **Design-note consumption (six notes, read in full this session):** `docs/design/resolution/registry-semantic-resolution-model.md` (DESIGN-01), `trait-capability-domain-model.md` (DESIGN-02), `identity-freeze-lifecycle.md` (DESIGN-03), `ecos-resolution-alignment-guide.md` (DESIGN-05), `future-alignment-register.md` (ECOS-C:6 D7), and `docs/design/registry/registryhub-participation-model.md` (DESIGN-04). DESIGN-05 and the register are the direct D5/D7 predecessors; all six are cross-referenced as the mutable baselines the ADR layer governs. No design note was edited.
4. **No new census work:** zero estate greps; zero code probes; no test execution; no reopening of completed findings — the sixteen ECOS-C unknowns are carried unchanged (§8).
5. **Deliverable placement decision:** D1–D7 authored as §-sections of this record (§4), matching the ECOS-C:1–5 and ECOS-C:6:A record pattern; the directive commissions no protected-area writes and no new ADR (mode is consolidation and alignment, not ADR production).
6. **Wording audits (VT-2/VT-3 support):** case-insensitive greps over this record and the session-log entry for `\bshould\b|\bmust\b` and `recommend|consolidat|designat|promot`; every hit reviewed and accepted only in verbatim-quote, negation, commissioned-mode, or decision-record context (results §6).

## 3. Recorded Baseline Expectations (verbatim basis)

> "The purpose is to consolidate all ratified and proposed ECOS-C architectural foundations into a coherent architectural model suitable for downstream consumption." … "The purpose is not to discover new concepts. The purpose is not to create new domains. The purpose is not to design implementations." … "NO NEW CENSUS WORK / NO IMPLEMENTATION DISCOVERY / NO REOPENING OF COMPLETED FINDINGS / NO NEW DOMAIN CREATION." — commissioning directive, purpose and NOT-list (session-log §6, 2026-10-21).

> Core question (verbatim): "How do the domains, responsibilities, authorities, participation models, freeze model, vocabulary model and RegistryHub role fit together into a coherent architectural system?" — Secondary question (verbatim): "What architectural foundations should downstream tranches treat as stable alignment targets?"

> The eight architectural-focus questions (verbatim): "1. How do: Capability Trait Constraint Identity participate in a common resolution lifecycle? 2. Where does: Discovery Resolution Selection Freeze Audit Replay Recovery sit in relation to those domains? 3. Where do authorities reside? 4. Where do ownership boundaries reside? 5. Where does RegistryHub participate? 6. Where does Governance participate? 7. Where does Cognition participate? 8. Where do future plugin, provider, memory and flow systems connect?"

> Cognition Protection Rule (verbatim): "The HITL3-M cognition estate remains: Evidence source, Pattern source, Example source. The cognition estate is not: Architectural owner, Registry owner, Identity owner, Semantic resolution owner. Nothing in this tranche shall: Reassign ownership to cognition, Migrate architecture into cognition, Propose cognition refactoring."

> RegistryHub Protection Rule (verbatim): "ADR-0097 remains authoritative. RegistryHub participation shall be interpreted through the ratified role model. This work unit shall not: Redesign RegistryHub, Promote RegistryHub, Expand RegistryHub scope. The purpose is architectural placement. Not role expansion."

> Verification tests (verbatim): "VT-1 No new domains introduced. VT-2 No implementation proposals. VT-3 No runtime modifications proposed. VT-4 ADR-0095 domain separation remains intact. VT-5 ADR-0097 RegistryHub boundaries remain intact. VT-6 ADR-0100 Identity Domain boundaries remain intact. VT-7 Cognition protection remains intact. VT-8 All claims trace to: ECOS-C evidence or Ratified / proposed ADRs. VT-9 No Trait→Identity resolver architecture defined. VT-10 No NATOS architecture defined."

> Success condition (verbatim): "ECOS-C:6:C is successful when a future engineer can answer: What are the architectural domains? How do they interact? What participates in semantic resolution? What owns authority? What owns identity? What owns freeze? What role does RegistryHub play? What role does Governance play? What role does Cognition play? How should future tranches align? — without needing to read ECOS-C:1 through ECOS-C:6:B."

## 4. Findings — D1 … D7 (the eight architectural-focus questions answered)

Labels per the recorded evidence discipline: **KNOWN** (directly evidenced, locator cited), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). Every locator is inherited from the consumed ADR baseline, design notes, or predecessor records (§2). This §4 is a consolidation: it introduces no new classification beyond restating and connecting what the consumed baselines already record.

### 4.1 D1 — Unified Semantic Resolution Architecture

**The single narrative (KNOWN, consolidated from ADR-0095 §Decision 3, ADR-0097 §Decision 2/§Decision 5, ADR-0098 §Decision 1, ADR-0100 §Decision 2, ECOS-C:1:B RC-1–RC-7, ECOS-C:2 SR-1):** the estate operates **one authoritative semantic-resolution model** through which four distinct semantic domains participate:

| Domain | Question answered (ADR-0095) | Evidenced participation in the unified model |
|---|---|---|
| **Capability** | What can this thing do? | Declared at registration (protocol verb, 35 `capabilities()` sites); consumed as appropriateness evidence by persona resolution, provider selection, admissibility, and compatibility evaluation; hub carries capability metadata but holds no ranking verb (U-C2-1) |
| **Trait** | What properties does this thing possess? | Thirteen families T1–T13 declared at registration; consumed by trust, security, precedence, federation, and lifecycle evaluation; operator-surfaced via `registry query` filters |
| **Constraint** | What requirements are imposed? | Envelope allowed-sets, X.9 schema checks, governance/security evaluation, admissibility gates; constraints validate *selections* — a distinct role from capability declaration in the same decision |
| **Identity** | What thing was selected? | Addressing substrate (name@version; identity-then-validate) and freeze product (frozen bundles, `CapabilityLineage`, uuid5 `execution_id`); **Ratified as a peer domain** (AD-ECOS-C-6-B row 7) |

**How the model fits together** — the consolidation of the consumed baselines, in order:

```
Twelve entry surfaces (E1–E12; RC-1)
   → converge via four mechanisms (RC-2/RC-3: C1 hub pipeline · C2 governed coercion · C3 CLI extraction · C4 chord handoff)
   → shared contracts (X.6/X.7 canonical contract; RegistryCategory; shared BaseCategoryRegistry substrate — H3, census F2)
   → identity-keyed access + validation (hub accessors, H2)
   → fixed-order evaluator pipeline (governance → security → precedence → federation → compatibility → replay_sealing — H4, SR-4)
   → X.9 last rejection-capable gate (H5)
   → typed termination (H13) OR domain selection (persona / provider chain / admissibility)
   → deterministic freeze into canonical identity (ADR-0096 five stages; ADR-0100 AF-5)
   → audit · replay equivalence · recovery (ADR-0096; AF-6)
```

**Binding:** authoritative resolution becomes binding through **layered combination, not a single point** (RC-6; ADR-0098 binding point): registration guards → evaluator pipeline → X.9 → typed termination, with freeze converting semantic selections into canonical identity under the deterministic envelope.

**Single Resolution lens (C-R3, interpretive only):** many entry surfaces, one enforcement scaffold, one deterministic freeze discipline. No competing authoritative resolution model is evidenced (RA-7; ADR-0097). The many-structures-one-model shape is the estate's evidenced answer to the Single Resolution authority context — recorded as an interpretive lens, not a normative claim. Identity participates as a peer domain per AD-ECOS-C-6-B (row 7), not as a by-product.

**Scope note (KNOWN):** this narrative is a consolidation of ADR-0095–0100 and ECOS-C:1:B/ECOS-C:2 findings; it adds no mechanism, no surface, and no domain beyond what those baselines record. Working detail lives in the mutable design notes (DESIGN-01–04); decision records live in the ADR layer.

### 4.2 D2 — Resolution Lifecycle Architecture

**Frame mapping (KNOWN):** the Authority Context seventeen-stage lifecycle (ECOS-C:2 §4.6 SR-6; ADR-0098 §Decision 1) is the superset; the directive's seven-moment frame **Discovery → Resolution → Selection → Freeze → Audit → Replay → Recovery** is the consolidation frame. Mapping, with ownership and authority boundaries per C-R6 (owner ≠ host ≠ authority unless evidence proves coincidence):

```
Discovery → Resolution → Selection → Freeze → Audit → Replay → Recovery
(registry/CLI)  (hub pipeline)  (domain engines) (freeze domains) (audit record) (harness) (persisted artefacts)
```

| Moment | Evidenced participation | Owner | Host | Authority | Bounds / evidence |
|---|---|---|---|---|---|
| **Discovery** | Registry-side discovery + ingestion (six-layer precedence vocabulary, `discovery.py` L3092–3098); CLI-side extraction (RegistryLoader primary path, C3) | Category registries + ingestion machinery (registry-side); CLI surfaces (transport) | — (the hub is not a discovery surface — ADR-0097 non-responsibility) | Registration/contract layer; load order stdlib→plugins→workspace | O8-R1 Partially Satisfied (unified discovery incomplete — AD-ECOS-C-5); U-C1-2, U-C4-2 |
| **Resolution** | Identity-keyed lookup → canonicalize → get_registry → get_entry → validation → X.8.2 evaluators → X.9 → typed termination | Hub accessors carry; evaluators interpret + enforce; contracts define | Hub (H2/H4/H5) | Contract layer + evaluators + registration guards — **not the hub** (RH-7) | Layered-combination binding point (RC-6; ADR-0098) |
| **Selection** | Persona capability resolution (`deterministic.lexical`); provider named-phase chain; admissibility first-allowed fallback | Domain selection engines | Persona / orchestration / admissibility surfaces | Selection-policy authority in the domain engines; hub holds none (ADR-0097 F1–F7) | Lookup-time capability ranking not located (U-C2-1) |
| **Freeze** | Twelve-field frozen bundle + deterministic envelope (`orchestration_surface.py` L8967–8999); `CapabilityLineage` sha256; frozen audit record uuid5 | Orchestration / persona / admissibility freeze domains | Domain surfaces | Deterministic-envelope contract (ADR-0096 §Decision 3) | Hub is not freeze owner (F8); freeze is an architectural pattern, not a fixed implementation (A4) |
| **Audit** | Frozen `RuntimeAuditRecord`; uuid5 `execution_id = uuid5(scena_id \| effective_ir_hash)`; eight governance consumption surfaces | Admissibility engine (record); governance consumes | Runtime audit surfaces | Runtime engine; governance authority distributed (ADR-0100 governance rows) | — |
| **Replay** | Re-derivation with all `selected_*` fields UNSET → compare → equivalence 0.85; drift → `reject_or_escalate` | Replay harness | `runtime/replay_harness.py` L518–562 | Replay-equivalence contract (AF-6 — identity equality is the replay primitive) | Threshold and drift handling recorded; not re-interpreted here |
| **Recovery** | Consumption of persisted frozen artefacts; restart-audit surfaces | Persistence/recovery consumers | `scena/registry.py` L376–380 (single durable site) | Registry-level persistence authority | U-C1B-1 (depth); U-C4-1 (ECOS-E/P-6 boundary) |

**Stages outside the seven-moment frame (carried honestly):** Registration (registry-side, guards-enforced; precedes Discovery); Instantiation, **Activation, Caching, Eviction** (participation bounded — U-C2-2); Persistence (single durable site — U-C4-1); Version Selection, Namespace Enforcement, Trust Enforcement, Ownership Separation, Provenance Recording (participate inside Resolution per ADR-0098 §Decision 1). **Retirement is NOT evidenced** as a lifecycle stage (ADR-0100 participation model; ECOS-C:6:A §4.4) — recorded absence, dispositioned in D6.

### 4.3 D3 — Architectural Participation Matrix

**Domains × Participants (KNOWN, consolidated from ADR-0098 §Decision 1 classes, ECOS-C:2 SR-4 role classes, ADR-0097 H1–H13/F1–F9, ADR-0100 participation model):** classes — **P** producer (originates information), **C** carrier (transports/hosts metadata), **I** interpreter (interprets semantics), **A** arbitrator (selects among candidates), **E** enforcer (enforces outcomes), **F** freeze participant, **—** no evidenced participation. Classification is per-role-per-use, never per-artefact (ADR-0095 boundary rule).

| Domain | RegistryHub | Governance (evaluators + guards + gates) | Cognition (persona domain — evidence source) | Registries (category registries + registration guards) | Selection Engines (persona / provider-chain / admissibility) | Replay Surfaces (replay harness) | Execution Surfaces (pipe routing, scena executor) |
|---|---|---|---|---|---|---|---|
| **Capability** | C (metadata carriage; no ranking verb — F1; U-C2-1) | I/E (compatibility evaluator consumes; admissibility capability checks) | I/F (capability resolution + `CapabilityLineage` freeze — reference pattern) | P/E (protocol-verb declarations; guards; mandatory-domain checks `base_registry.py` L104–114) | I/A (selection profile; named-phase chain; nine admissibility checks) | C/E (re-derivation consumes frozen selection; equivalence gate) | E (pipe routing `_pipe_caps` checks; scena executor consumes resolved entries) |
| **Trait** | C (metadata carriage; no trait selection — F1) | I/E (trust/security/precedence/federation evaluators consume trait families T1–T13) | — (no evidenced trait-selection role in the persona frame) | P (T1–T13 declarations; guards at ingestion) | I/A (trait-informed narrowing precedes selection) | C (trait-based decisions replayed through re-derivation) | E (routing guards consume trait metadata) |
| **Constraint** | E-host (X.9 schema checks hosted — enforcement originates in evaluators/contracts, not the hub) | E (governance evaluator; security gate; envelope allowed-sets) | — | P/E (envelope declared at registration; guards enforce) | I/E (admissibility gates validate selections against the envelope) | E (replay validates against the frozen envelope) | E (X.9 choke; routing guards) |
| **Identity** | C (identity access host; identity-keyed lookup; in-memory provenance host — not authority, A3) | E (eight consumption surfaces — ECOS-C:6:A §4.8) | I/F (`CapabilityIdentity` + `lineage_digest` — evidence source) | P (name@version keys; uuid5 `execution_id` derivation) | I/F (selection outcome → frozen canonical identity) | E (identity equality as the replay primitive — AF-6) | E (execution against frozen identity) |

**Footnotes (binding):** (1) The Cognition column is an evidence/pattern/example classification only — Cognition Protection Rule; capability-binding and lineage-freeze are reference implementations, not ownership (FS-1/FS-3; AD-ECOS-C-6-B row 8: "Cognition is evidence; Cognition is precedent; Cognition is not ownership"). (2) The RegistryHub column restates ADR-0097 H1–H13/F1–F9 without extension — RegistryHub Protection Rule (architectural placement, not role expansion). (3) Participant families follow the directive list exactly: RegistryHub, Governance, Cognition, Registries, Selection Engines, Replay Surfaces, Execution Surfaces.

**Focus-question coverage:** how the four domains participate in one lifecycle — the matrix rows read against §4.2 moments (focus question 1); where Discovery→…→Recovery sits relative to the domains — §4.2 (focus question 2); where RegistryHub participates — hub column (focus question 5); where Governance participates — governance column (focus question 6); where Cognition participates — cognition column under footnote 1 (focus question 7).

### 4.4 D4 — Architectural Ownership Model

**Six-way classification held separately per C-R6 (KNOWN, consolidated from ADR-0097 §Decision 2, ECOS-C:4 RH-7, ADR-0096 §Decision 2, ADR-0100 participation model, AD-ECOS-C-6-B A3):**

| Surface | Authority | Ownership | Hosting | Participation | Consumption | Enforcement |
|---|---|---|---|---|---|---|
| Contract layer (X.6/X.7; `RegistryCategory`; `canonical_hash`) | Resolution, trust, precedence, and identity authority located in contracts + evaluators + guards + freeze domains (RH-7) | Canonical contracts and vocabulary | Definitional (n/a) | Defines resolution vocabulary and identity keys | Consumed by registries, hub, evaluators | Via guards/evaluators (delegated) |
| Registration guards (`base_registry.py` L134–158) | Contract-backed | Registry-side | Category registries | Registration-time gatekeeping | Registration payloads | Mandatory semantic domains enforced at ingestion (L104–114) |
| Evaluator pipeline (X.8.2, fixed order) | Evaluator policies under contracts | Evaluator modules | Hub (H4) | Interpretation + enforcement in fixed order | Entry metadata | Rejection-capable gates |
| X.9 hooks | Schema/contract | Hub surface | Hub (H5) | Last rejection-capable gate | Validated entries | Final choke point |
| Domain selection engines (persona / provider chain / admissibility) | Deterministic selection policies (`deterministic.lexical`; named phases; first-allowed) | Domain engines | Domain surfaces | Interpretation + arbitration (+ enforcement for admissibility) | Capabilities, traits | Admissibility gates |
| Freeze domains (orchestration / persona / admissibility) | Deterministic-envelope contract | Orchestration / persona / admissibility | Domain surfaces | Selection → Freeze → Audit stages | Selection outcomes | Freeze invariants (tie-break, uuid5, envelope) |
| Replay harness | Equivalence contract (0.85) | Replay harness | Runtime | Audit → Replay consumption | Frozen records | Equivalence gate; `reject_or_escalate` |
| Durable persistence site (`scena/registry.py` L376–380) | Registry-level persistence | Scena registry | Single durable site | Persistence → Recovery | Frozen artefacts | Persistence contract | 
| **RegistryHub** | **None** over resolution, trust, precedence, or identity (RH-7; AD-ECOS-C-6-B A3: Identity Authority ≠ Identity Access) | Hub composition (one registry per category; immutable after construction) | Evaluator pipeline + X.9 choke + in-memory provenance/snapshot hosting (H4/H5/H8/H9) | Carrier + enforcement host + convergence target + typed termination (H2/H12/H13) | Entries via accessors | Hosts enforcement; does not originate it |
| Governance consumption surfaces (eight — ECOS-C:6:A §4.8) | Distributed across evaluators/guards/gates | Governance modules | Pipeline + guards + X.9 | Eight identity-consumption surfaces | Identity, provenance, trait metadata | Security/trust/federation/precedence gates |
| CLI / chord / legacy surfaces | None independent (coerced or governed) | Respective surfaces | CLI loaders; chord stdlib loader | Carriage/transport via C2/C3/C4 convergence | Registry material | Governed coercion (RuntimeError unless DOMINANT shim, `hub.py` L406–411) |

**Focus-question coverage:** where authorities reside — authority column, read top-down: authority is distributed across the contract layer, evaluators, registration guards, and freeze domains; the hub is authority-negative (focus question 3). Where ownership boundaries reside — ownership/hosting columns per C-R6 (focus question 4). **Identity Authority vs Identity Access** (AD-ECOS-C-6-B A3) is explicit in the RegistryHub row: Access consumes identity (hub access host + carrier + provenance host); Authority determines identity (registry contracts, runtime systems, persona systems, scena systems, audit systems — ADR-0100 AF-2).

### 4.5 D5 — Foundation Alignment Guide

**Per-ADR alignment targets (KNOWN — each target restates the ADR's own binding rules; nothing is re-interpreted):**

| Foundation (status) | Stable alignment target for downstream tranches |
|---|---|
| **ADR-0095 Semantic Resolution Domains** (Proposed) | The four-domain model and its boundary rules: domain terms used per ADR-0099 definitions; classification per-role-per-use; no collapse — any merge/rename/re-scope requires a dedicated ratifying ADR (§Decision 4) |
| **ADR-0096 Deterministic Selection & Identity Freeze** (Proposed) | The Selection → Freeze → Audit → Replay → Recovery pattern as the regression bar: deterministic winner + recorded tie-break; canonical identity; re-derivable selection (`selected_*` UNSET; equivalence 0.85); auditable frozen record; deterministic envelope. Stage ownership binding (§Decision 2); the hub owns no stage; durable persistence at the single site (U-C4-1) is the ECOS-E boundary |
| **ADR-0097 RegistryHub Architectural Role** (Proposed) | The responsibility (H1–H13) and non-responsibility (F1–F9) baseline as the binding frame for future design: proposals moving selection, ranking, arbitration, freeze, or registration into the hub are authority acts; hub definitiveness (O3-R4) remains Partially Satisfied with criterion (c) reserved to authority |
| **ADR-0098 Semantic Resolution Participation Model** (Proposed) | The stage-participation matrix and role classes (P/C/I/A/E/F) as the conformance target for any future resolution-surface work; bounded stages (activation/eviction, U-C2-2) stay bounded |
| **ADR-0099 Common Resolution Vocabulary** (Proposed) | Canonical terms with "Not:" boundaries; vocabulary precedence over loose usage; the term set is closed — extension via dedicated ADRs (binding rule 3); evidence-status annotations travel with terms (Ranking UNEVIDENCED, U-C2-1); "blueprint" is not defined by the vocabulary (binding rule 2; AD-ECOS-C-5) |
| **ADR-0100 Architectural Identity Model** (Ratified — AD-ECOS-C-6-B) | Ten identity categories as architectural categories — extensible, not exhaustive (A1); no-collapse rule (relationships, not mergers — `CapabilityIdentity` prohibition); Identity Authority ≠ Identity Access (A3); identity freeze is an architectural pattern, current implementations are the evidence base but do not exclusively define it (A4); trait-informed deterministic selection ending in identity outcomes is recognised — no generic Trait→Identity mechanism is ratified (A5); no unified correlation surface is implied (A2) |

**Per-tranche consumption map (classification only — consolidating DESIGN-05 §3 with ADR-0100; no work migration, no scope allocation, no sequencing):**

| Tranche | Primary foundations consumed | Recorded connection points |
|---|---|---|
| **ECOS-D — Plugin Formalisation & Architecture** | ADR-0095 (domain separation is the material dependency semantics reference — TR-9 identity/trait/hybrid forms); ADR-0097 §Decision 2 (registration is not a hub responsibility); ADR-0100 (Dependency Identity category) | Plugin-injected categories via `extra_registries` (H1); `get_entry` fallback population question (U-C4-2); dependency grammar unsurveyed (U-C3-2) |
| **ECOS-E — Provider Expansion: Cognition & Memory** | ADR-0096 (freeze/audit/replay/recovery owners as the persistence surface's contract); ADR-0100 (Execution/Invocation/Provenance identity persistence) | Single durable site `scena/registry.py` L376–380 (U-C4-1); P-6 versioning stubs; in-memory hub stores (H8/H9); retirement lifecycle absence (D6 row 3) |
| **ECOS-F — Provider Expansion: Knowledge & Content** | ADR-0095 (a new domain enters through the evidenced four-domain separation, not a new semantic model); ADR-0097 §Decision 1 (composition layer accepts new category registries) | Knowledge-source registry surface not located (U-C3-1); `RegistryProvider` protocol / `extra_registries` as structural intake |
| **ECOS-G — Provider Expansion: Data & Flow** | ADR-0098 (execution-routing row — identity-keyed routing with capability checks); ADR-0100 (AF-1 consequence row: new capability-bearing estates enter through the participation model) | Pipe execution-routing family (H7); `_pipe_caps` streaming checks; ingress/governor registries |
| **ECOS-H — Provider Expansion: Identity & Trust** (tranche-map-evidenced) | ADR-0100 (identity access-host boundary — A3); ADR-0098 (trust-enforcement and namespace rows) | Trust/federation enforcement surfaces; identity authority not at the hub (RH-7) |

**Consumption rules (restated from DESIGN-05 §4 without amendment):** align against the artefacts, not the history; evidence discipline carries forward; changes to any foundation are authority acts expressed in dedicated ADRs; routed-away estates stay routed (plugin → ECOS-D; persistence/memory → ECOS-E; knowledge → ECOS-F; data/flow → ECOS-G; identity/trust → ECOS-H; P-5/P-8 → DX Programme); cognition protection is absolute in every tranche's consumption; the blueprint domain is closed pending authority (U-C5-1). **The six design notes** (DESIGN-01–04, DESIGN-05, the future-alignment register) are the mutable working baselines this ADR layer governs — D5 adds no guidance beyond connecting the ADR binding rules to the tranche map, and edits no design note.

**Focus-question coverage:** where future plugin, provider, memory, and flow systems connect — the per-tranche map (focus question 8); how future tranches align — per-ADR targets + consumption rules (secondary question).

### 4.6 D6 — Architectural Tension Register

Five rows, exactly the directive's list. Classification only; no solutions; nothing here designs, resolves, or commits (KNOWN as recorded tensions — each anchor is a completed finding).

| # | Tension | Recorded state | Anchors |
|---|---|---|---|
| 1 | **Trait Request → Identity Outcome** | The chain is evidenced end-to-end (trait-informed deterministic selection ending in identity outcomes) but no generic resolver has been formalised. ADR-0100 A5: recognised as a relationship; no Trait→Identity resolution mechanism is defined or ratified by that decision. Resolution of this tension is future authority direction. | ECOS-C:6:A §4.7; ADR-0100 §Future Concerns row 4 (A5); ECOS-C:3 TR-10 |
| 2 | **Identity Correlation Surfaces** | Per-domain identity derivations are evidenced; no unified cross-domain correlation surface is evidenced. ADR-0100 A2: the ADR neither requires nor implies such a surface; future consideration requires separate evidence, authority direction, and architectural review. | ADR-0100 §Future Concerns row 1 (A2); ECOS-C:6:A §4.2/§4.11 |
| 3 | **Identity Retirement** | Retirement is NOT evidenced as an identity-lifecycle stage. ADR-0059 (Accepted) provides retention-window adjacency (HOT/WARM/COLD) "without redefining lifecycle semantics"; activation/eviction depth is bounded (U-C2-2). | ADR-0100 §Future Concerns row 2; ECOS-C:6:A §4.4; `docs/adr/0059-scena-retention-policy-specification.md`; U-C2-2 |
| 4 | **Blueprint Domain Ambiguity** | Blueprint Status = **Undefined Domain Concept** pending future authority interpretation; the executor definition obligation was rejected; no follow-on activity is authorised from the finding; the vocabulary does not define the term. | AD-ECOS-C-5 row 2 (U-C5-1); ADR-0099 binding rule 2 |
| 5 | **NATOS Alignment** | Identity forms may eventually participate in envelope architectures; no envelope model is ratified by ADR-0100 and no NATOS architecture is defined here (VT-10). Alignment classification is reserved to authority. | AD-ECOS-C-6-B row 9; ECOS-C:6 directive special-investigation theme 8; future-alignment-register row 6 |

### 4.7 D7 — Future Architectural Themes Register

**Register discipline (KNOWN):** the existing registers remain the classification of record — ECOS-C:5 §4.12 FS-5 (twenty entries, AD-accepted), the ECOS-C:6 future-alignment register (six rows), ECOS-C:6:A D7 (three rows, Future ECOS Candidate), ADR-0100 §Future Concerns (four items). D7 **references rather than duplicates**: no row of any existing register is amended, re-routed, or copied; Current-ECOS items (the C-2 K.5-Q3 envelope-exit provenance remainder, DECOR row 1; the posture-bounding unknowns) are not re-routed. Only consolidation-level themes are classified here — themes that emerged from connecting the foundations, each with exactly one class and zero commissioning predicates:

| # | Consolidation-level theme | Class | Basis |
|---|---|---|---|
| 1 | Plugin dependency expression (identity/trait/hybrid requirement semantics — TR-9 forms) | **Future ECOS** | ECOS-D material; dependency grammar unsurveyed (U-C3-2); classification only |
| 2 | Persistence/replay identity depth (durable provenance beyond the single site) | **Future ECOS** | ECOS-E / P-6 boundary (U-C4-1); ADR-0100 Execution/Provenance persistence participation |
| 3 | Knowledge/content resolution (no knowledge-source registry surface located) | **Future ECOS** | ECOS-F (U-C3-1); intake via the ADR-0097 composition layer |
| 4 | Data/flow resolution registration | **Future ECOS** | ECOS-G; H7 pipe family + ADR-0098 execution-routing row |
| 5 | Unified discovery completion (O8-R1 — one model across domains; blueprint referent absent; extension instances unknown) | **Future ECOS** | Future-alignment-register row 3 restated — programme-level residual, recorded not commissioned |
| 6 | Cross-domain identity correlation surface | **Future ECOS** | ADR-0100 §Future Concerns row 1 + ECOS-C:6:A D7 row 1 restated — under A2 non-decision constraints |
| 7 | Identity retirement lifecycle | **Future ECOS** | ADR-0100 §Future Concerns row 2 + ECOS-C:6:A D7 row 2 restated — ECOS-E adjacency |
| 8 | Governance policy semantics (constraint-expression evolution beyond the evidenced envelope/evaluator forms) | **Future GOV** | No recorded programme classification exists for governance-language evolution; none created here — classification of ownership fit only |
| 9 | Operator-surface usage measurement (`registry query` production usage share) | **Future RC** | Future-alignment-register row 2 restated (U-C3-3) — no measurement instrument exists or is proposed |
| 10 | Blueprint-domain referent | **Unassigned** | Future-alignment-register row 4 restated — pending future authority interpretation (U-C5-1) |
| 11 | NATOS envelope alignment | **Unassigned** | Future-alignment-register row 6 restated — no recorded programme classification for envelope work; reserved to authority |

No row above is commissioned, approved, scheduled, or recommended for execution; disposition authority for every row belongs elsewhere (DECOR routing, charter evaluation, or a future authority act).

## 5. Deliverables Index

| Deliverable | Location |
|---|---|
| D1 Unified Semantic Resolution Architecture | §4.1 |
| D2 Resolution Lifecycle Architecture | §4.2 |
| D3 Architectural Participation Matrix | §4.3 |
| D4 Architectural Ownership Model | §4.4 |
| D5 Foundation Alignment Guide | §4.5 |
| D6 Architectural Tension Register | §4.6 |
| D7 Future Architectural Themes Register | §4.7 |

All deliverables are record-internal; no protected-area artefact was created or amended (constraints, header).

## 6. Verification Tests (VT-1…VT-10)

| VT | Requirement | Method | Result |
|---|---|---|---|
| **VT-1** | No new domains introduced | The four-domain set is unchanged (ADR-0095 §Decision 3; AD-ECOS-C-5 FS-3; AD-ECOS-C-6-B row 7) and the ten identity categories are unchanged (ADR-0100 A1): §4.1/§4.3 consolidate, never extend; no fifth domain, no eleventh category, no merge appears anywhere in the record. | **PASS** |
| **VT-2** | No implementation proposals | Wording audit over this record and the session-log entry: `\bshould\b|\bmust\b` — hits only inside verbatim directive quotes (§3, §7 directive question) ; `recommend|consolidat|designat|promot` — hits only in verbatim directive quotes, negations ("no recommendation", "no designation", "no promotion"), commissioned-mode context ("consolidation/consolidated" describing this unit's own directive MODE), or decision-record context. No implementation, commissioning, or migration language outside those contexts. | **PASS** |
| **VT-3** | No runtime modifications proposed | Scope check: no runtime/code/schema/envelope language; no behavioural-change language; the only code references are evidence locators inherited from predecessor records and design notes. | **PASS** |
| **VT-4** | ADR-0095 domain separation remains intact | §4.1 domain table and §4.3 matrix classify per-role-per-use; capability/trait/constraint/identity remain distinct in every section; the ADR-0100 `CapabilityIdentity` no-collapse prohibition carried; no section merges domains. | **PASS** |
| **VT-5** | ADR-0097 RegistryHub boundaries remain intact | Hub cells in §4.3/§4.4 restate H1–H13/F1–F9 and RH-7 without extension; RegistryHub Protection Rule quoted verbatim in §3 and observed (no redesign, no promotion, no scope expansion — architectural placement only); no definitiveness or designation language. | **PASS** |
| **VT-6** | ADR-0100 Identity Domain boundaries remain intact | Amendments A1–A5 carried as constraints (constraints block; §4.5 row 6; §4.6 rows 1–3); no-collapse rule and A3 authority boundary explicit in §4.4; no ADR text re-interpreted or amended. | **PASS** |
| **VT-7** | Cognition protection remains intact | Cognition Protection Rule quoted verbatim in §3; §4.3 footnote 1 and §4.4 keep cognition as evidence/pattern/example source only; no ownership reassignment, migration, or refactoring language anywhere. | **PASS** |
| **VT-8** | All claims trace to ECOS-C evidence or Ratified / proposed ADRs | Grounding hierarchy recorded in §2 item 2: **ADR-0100 Ratified** anchors carry ratified weight (incl. A1–A5); **ADR-0095–0099 cited as Proposed consumed commissioned inputs**, never as ratified baselines; ratified disposition anchors from AD-ECOS-C-5 and AD-ECOS-C-6-B; ECOS-C evidence bottoms out in the eleven predecessor records; every §4 claim carries a locator. | **PASS** |
| **VT-9** | No Trait→Identity resolver architecture defined | §4.6 row 1 records the tension as a relationship with the A5 boundary; no resolver, engine, query language, or dependency grammar appears anywhere in the record. | **PASS** |
| **VT-10** | No NATOS architecture defined | §4.6 row 5 records the envelope boundary only (no envelope model ratified, no alignment decision — AD-ECOS-C-6-B row 9); no envelope, schema, or alignment architecture appears. | **PASS** |

## 7. Success-Condition Check (directive)

| Directive question | Recorded answer |
|---|---|
| What are the architectural domains? | Four: Capability, Trait, Constraint, Identity (§4.1; ADR-0095 §Decision 3; Identity Ratified as peer domain per AD-ECOS-C-6-B row 7) |
| How do they interact? | One hybrid resolution model: identity-addressed candidate sets narrowed by traits and constraints, appropriateness checked against capabilities, deterministic selection, freeze into canonical identity — per-role-per-use participation (§4.1 narrative; §4.3 matrix) |
| What participates in semantic resolution? | Twelve entry surfaces converging via C1–C4; category registries + guards; hub accessors; evaluator pipeline + X.9; domain selection engines; freeze domains; replay harness; durable persistence site; CLI/chord/legacy transport surfaces (§4.2, §4.3) |
| What owns authority? | Distributed — contract layer, evaluators, registration guards, freeze domains, domain selection policies; the hub is authority-negative (§4.4; RH-7) |
| What owns identity? | Distributed across registry contracts, runtime systems, persona systems, scena systems, audit systems (ADR-0100 AF-2); the hub is identity access host + carrier + provenance host, not Identity Authority (A3 — §4.4) |
| What owns freeze? | Orchestration (`_freeze_mapping`), persona (`CapabilityLineage`), admissibility (frozen audit record) — the hub owns no stage (§4.2; ADR-0096 §Decision 2); freeze is an architectural pattern (A4) |
| What role does RegistryHub play? | Composition layer, identity access host, metadata/contract carrier, enforcement host, convergence target (C1–C4), typed termination surface, in-memory provenance/snapshot host — not selection, ranking, arbitration, freeze, registration, discovery, or authority (§4.3/§4.4; ADR-0097) |
| What role does Governance play? | Interpreter + enforcer across the pipeline: governance/security/precedence/federation/compatibility/replay_sealing evaluation, registration guards, X.9 choke, eight identity-consumption surfaces; constraints as enforcement instruments distinct from capability declaration (§4.3/§4.4) |
| What role does Cognition play? | Evidence source, pattern source, example source — capability-binding and lineage-freeze as reference implementations; not an architectural, registry, identity, or semantic-resolution owner (§4.3 footnote 1; Cognition Protection Rule) |
| "How should future tranches align?" *(directive question, verbatim)* | Against the six-ADR foundation set per §4.5: per-ADR binding rules as alignment targets, per-tranche consumption map, six consumption rules — without re-interpretation; changes are authority acts (§4.5) |
| "…without needing to read ECOS-C:1 through ECOS-C:6:B" | Confirmed — the consolidation above is self-contained; deeper locators remain available for audit but are not required to answer the ten questions |

## 8. Unknowns

No new unknowns were created — this unit performed no census probes (zero estate greps, zero code probes, §2 item 4). All sixteen ECOS-C unknowns are carried unchanged: U-C1-1, U-C1-2, U-C1-3, U-C1A-2, U-C1B-1, U-C2-1, U-C2-2, U-C2-3, U-C2-4, U-C3-1, U-C3-2, U-C3-3, U-C3-4, U-C4-1, U-C4-2, U-C5-1. Bounds that constrain the consolidation are restated where they bound findings: U-C2-1 (lookup-time capability ranking — bounds §4.1/§4.3), U-C2-2 (activation/eviction depth — bounds §4.2), U-C4-1 (durable persistence beyond the single site — bounds §4.2/§4.4/§4.5), U-C1B-1 (recovery depth — bounds §4.2), U-C1-1 (legacy-vs-hub usage share), U-C1A-2 (hub→stdlib actor-fallback enforcement site), U-C4-2 (plugin-injected registries on the `get_entry` fallback path), U-C3-4 (capacity-form traits absent), U-C5-1 (blueprint — bounds §4.6 row 4/§4.7 row 10; authority-interpretation matter, domain untouched). ADR status honesty: ADR-0100 Ratified; ADR-0095–0099 Proposed awaiting separate authority ratification acts — no ratification act is self-authorised here.

## 9. Consistency Verification

| # | Claim | Primary basis | Cross-check | Result |
|---|---|---|---|---|
| 1 | D1 narrative matches the consumed convergence and binding baselines | ADR-0097 §Decision 5 combination model; ADR-0098 binding point; ECOS-C:1:B RC-1–RC-7 | §4.1 flow reproduces the C1–C4 convergence and layered-combination binding without addition or alteration; RA-7 no-competing-model carried | PASS |
| 2 | D2 lifecycle consistent with the consumed stage tables | ADR-0096 §Decision 2; ADR-0098 §Decision 1; ADR-0100 participation model | Seven-moment frame maps onto the seventeen-stage lifecycle with owners/hosts/authorities unchanged; Activation/Eviction bounded (U-C2-2); Retirement absence restated identically | PASS |
| 3 | D3 matrix consistent with ADR-0097 and ADR-0098 | Hub column vs H1–H13/F1–F9; class vocabulary vs ADR-0098 §Decision 1 + SR-4 | Hub cells restate without extension; no participant family beyond the directive's seven; per-role-per-use maintained | PASS |
| 4 | D4 consistent with the authority-distribution and identity-boundary baselines | ECOS-C:4 RH-7; AD-ECOS-C-6-B A3; ADR-0100 AF-2 | Hub authority-negative row and Identity Authority ≠ Identity Access distinction restated verbatim-in-substance; owner ≠ host ≠ authority held separately in every row | PASS |
| 5 | D5 restates, never re-interprets | ADR-0095–0100 binding rules; DESIGN-05 §3–§4 | Every alignment target quotes-or-restates an existing ADR binding rule; per-tranche map consolidates DESIGN-05 §3 with ADR-0100 categories; no new boundary, no design-note edit | PASS |
| 6 | D6 contains exactly the directive's five tensions | Directive D6 list | Five rows, one per directive item; no additional tension invented; each row anchored to a completed finding | PASS |
| 7 | D7 references without duplication | ECOS-C:5 FS-5 (20 entries); ECOS-C:6 register (6 rows); ECOS-C:6:A D7 (3 rows); ADR-0100 Future Concerns | Existing rows restated by reference only; no amendment, no re-route; eleven consolidation-level rows each carry exactly one class; zero commissioning predicates; no Current-ECOS row re-routed | PASS |
| 8 | Wording discipline (C-R1) across the record and session-log entry | §6 VT-2 audit greps | `should/must` hits confined to verbatim directive quotes; `recommend/consolidat/designat/promot` hits confined to quotes, negations, commissioned-mode, or decision-record context | PASS |
| 9 | No protected-area writes; artefact state unchanged | Constraints; §2 item 5 | Only this record + the session-log §6 entry written; no `docs/adr/` or `docs/design/` change; ADR-0095–0100 and the six design notes untouched as authored/filed 2026-10-20/21; suite untouched (`tests/results/ECOS/ECOS-C/` state unchanged) | PASS |
| 10 | ADR status honesty | §2 item 2; VT-8 | ADR-0100 cited as Ratified (AD-ECOS-C-6-B, amendments A1–A5); ADR-0095–0099 cited as Proposed consumed commissioned inputs; ratified anchors drawn from AD-ECOS-C-5, AD-ECOS-C-6-B, ADR-0058/0059 (Accepted) | PASS |
| 11 | Commissioning boundary respected | AD-ECOS-C-5 ("no additional ECOS-C work unit authorised" beyond commissioned units); C-R7 | Only the commissioned continuance executed; C-2 remainder untouched (DECOR row 1); no criterion determination; no remediation; no reconciliation claim; no new work unit self-authorised | PASS |

---

**Status: COMPLETE — awaiting authority review.** D1–D7 are record-internal consolidation; the record discovers nothing new, creates no domain, and designs no implementation. Downstream alignment against the foundation set now follows §4.5; any further formalisation (a new ADR, a design-note amendment, an alignment-surface build, a NATOS treatment, a blueprint interpretation) is an authority act and has not been performed. Reconciliation: **PENDING** (disposition occurs at tranche reconciliation).