# ADR-GOV-0101 — Fugue Governance Lifecycle
## Draft Candidate

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | ADR (Adopted Governance) |
| ADR | ADR-GOV-0101 — Fugue Governance Lifecycle |
| Status | ACCEPTED GOVERNANCE (ADR-GOV-0101-AUTHORITY-01 §9) |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |
| Authority Basis | FM-M4-D11-AUTHORITY-01 §6 (approved for drafting) |
| Evidence Basis | ADR-GOV-T1 Evidence Baseline |
| Governance Status | ACCEPTED GOVERNANCE — subject to the limitations and non-adoptions recorded in ADR-GOV-0101-AUTHORITY-01 (§5, §7) |

---

# 1. Status of This Document

This is **adopted governance**. It was accepted by authority determination ADR-GOV-0101-AUTHORITY-01 following draft review, amendment review (AMP-01), amendment verification, and ratification review (READY FOR AUTHORITY). It is subject to the explicit limitations and non-adoptions recorded in that act (§5, §7); those concerns remain unresolved and visible (BC-03, BC-04).

This document previously existed as a draft candidate under BC-01/BC-02; enactment changed its governed status only (GP-16, AD-03). Its evidence-class content is unchanged by enactment.

Evidence-class labelling is used throughout, per AG-02 and IC-01:

```text
[OBSERVED]     directly evidenced in the FM-M4 population (cited)
[INFERRED]     analytically derived from observed behaviour (marked)
[NOT OBSERVED] never exercised in the population (carried as open question)
```

# 2. Context

## 2.1 Why this ADR exists

FM-M4 determined that the ADR-0101 through ADR-0106 programme repeatedly executed a coherent governance cycle, and authority approved this ADR for drafting on that basis [OBSERVED: `.fugue/history/governance/FM-M4/FM-M4-D11-AUTHORITY-01.md` §6; `fm-m4-governance-model-analysis.md` (D5) §7.4].

## 2.2 What the evidence shows

The 44 governance primitives extracted from the six-trail population compose into **one connected composition** — descriptively named the *gated evidence-determination cycle* — dependency-closed, internally consistent and complete against the population [OBSERVED: D5 §3, §4.1, §7.1–§7.4]. No second independent composition was found [OBSERVED: D5 §6].

## 2.3 What the evidence does not show

The composition does not determine authority, fix a stage sequence, classify artefacts, select among primitives, or establish durability [OBSERVED: D5 §8.1–§8.5; D6 §2.5 GG-29]. This draft is bounded accordingly.

# 3. Proposed Decision Content

## 3.1 The Governance Lifecycle [OBSERVED]

The Fugue governance lifecycle is a **gated evidence-determination cycle**. It is presented as the observed order of operation of the composition — not as a required stage sequence (see §5.2).

```mermaid
graph TD
    E["1. Entry<br/>consensus + evidence state<br/>commissioned structure<br/>(GP-01/02/03/06/07/08/44)"] --> V1["2. Evidence Verification<br/>input, provenance, fidelity,<br/>estate, challenge, drift<br/>(GP-12/13/17/18/19/20)"]
    V1 --> G1["3. Acceptance Gate<br/>(GP-11)"]
    G1 --> M["4. Mutation<br/>under status invariance<br/>(GP-45/16)"]
    M --> V2["5. Post-Mutation Verification<br/>structural, amendment loci,<br/>baseline re-validation<br/>(GP-21/22/24)"]
    V2 --> G2["6. Ratification Gate<br/>preparation-without-mutation<br/>independent second sweep<br/>(GP-14/23)"]
    G2 --> D["7. Determination<br/>prepared → enacted<br/>(GP-28/29/30)"]
    D --> X["8. Gated Effects<br/>(GP-15)"]
    X --> T["9. Traceability Output<br/>tiered inputs, consumed baseline,<br/>ownership, handoffs, OQ preservation<br/>(GP-31/32/33/34/35/36/39)"]
    T -->|"next cycle consumes"| E
```

[OBSERVED: cycle positions and primitive bindings — D5 §4.1 (diagram and bindings table); the cycle closes across trails through its traceability output — D5 §4.3, §7.1]

**Position numbering note:** the numbered positions 1–9 in the diagram are presentation devices, not lifecycle ordinals. The cycle's order of operation is observed (D5 §4.1); the numbers carry no codified sequence requirement, and §3.3 binding substitution demonstrates that the cycle completes through alternative orders.

## 3.2 Lifecycle States [OBSERVED mechanisms, ANALYTICAL state-class organisation]

The following four state classes are an organisation authored by this draft of mechanisms that are individually observed in the population: the consensus/evidence state (GP-07/08), status invariance (GP-16), preparation-without-mutation (GP-14) and enactment (GP-28). The named classes themselves are **not recorded artefacts of the evidence population**; the underlying mechanisms remain fully observed. This draft does not assert a normative state machine beyond the observed mechanisms [OBSERVED mechanisms: D5 §4.1–§4.2; D4 GP-14/16/28; class organisation: this draft].

| State class | Evidence | Governing control |
|---|---|---|
| Consensus / evidence state | Shared-understanding registers, labelled leanings, evidence tables (GP-07/08; GB-0101-04, GB-0103-04/05) | Feeds fidelity verification (GP-18/20) |
| Commissioned / draft state | Commission records, acceptance records, drafts (GP-44; GB-0102-05/06 … GB-0106-16/20) | Status field held constant during mutation (GP-16) |
| Prepared determination state | Preparation-without-mutation artefacts; no mutation until the act (GP-14; GB-0101-25 … GB-0106-59) | Gate for enactment |
| Enacted state | Authority act; status changes only at enactment (GP-28; GB-0101-24/26, GB-0105-67; effects GP-15; GB-0101-26 … GB-0106-70) | Effects gate on the act |

**Status invariance principle [OBSERVED]:** the governed artefact's status does not change until the authority act, regardless of review outcomes (GP-16, 6/6: GB-0101-26/30, GB-0103-36, GB-0104-54, GB-0105-38, GB-0106-57). Mutation occurs while status is held constant; invariance concerns the governed status field, not content [OBSERVED: D5 §7.2].

## 3.3 Lifecycle Transitions [OBSERVED as principle, OBSERVED as variation in form]

**Principle [OBSERVED 6/6]:** every stage transition in every trail is recorded as gated on a recorded verification artefact — not on intent (P-2 population statement: D3 §P-2 L81).

**Observed gates and their forms** [OBSERVED: D3 §P-2 table; D4 Cluster G]:

| Transition | Gate | Frequency |
|---|---|---|
| → drafting | acceptance gate before drafting (GP-11) | 5/6; form variant at 0101 (evidence-readiness gate, GB-0101-09; drafting-commissioning gap, irregularity 2) |
| → commissioned work | commission input verification (GP-12) | 5/6 (+ 0101 analogue) |
| → draft review | draft-provenance verification (GP-13) | 5/6 |
| → ratification gate | preparation-without-mutation (GP-14) | 6/6 |
| → effects | effect gating on the act (GP-15) | 6/6 |
| cycle entry | evidence-first preparation (GP-01) | 6/6 |

**Analytical consolidation note:** the transition/gate pairing above is an analytical consolidation of D3 §P-2 and D4 Cluster G prepared by this draft. The 6/6 observed fact is the gating principle itself; the pairing of individual transitions to individual gates is organisational.

**Binding substitution [OBSERVED]:** the composition completes through alternative bindings without recorded failure — the anticipated "final validation" stage was declared in 5/6 commissions but executed as a distinct commissioned act only in 0101, absorbed into the amendment review otherwise in three recorded forms (GG-22; D3 §6; D5 §5 observation 2).

## 3.4 Lifecycle Controls [OBSERVED]

The cycle is controlled by recorded verification artefacts at every progression point and by effect gating at determination [OBSERVED: D3 §P-2; D4 Cluster G, Cluster V]. Two structural properties of the control set are recorded:

- **Verification is discretionary [OBSERVED]:** nothing in the record forces verification to occur; every detected failure depended on a reviewer choosing to run the check [OBSERVED: D10 §6.1 FR-02; D6 §2.2].
- **Detection depends on entry identification [OBSERVED]:** commission-stage identification is the weakest identification layer (GG-13: 6/6 chat-direction commissions, no minted ID); entry misidentification has no upstream defence (F-08/FR-01) [OBSERVED: D10 §6.1].

## 3.5 Lifecycle Variants [OBSERVED] — interpretation question carried, not resolved

The single composition is observed in four instantiation variants that differ in **bindings, not composition structure** [OBSERVED: D5 §5]:

| Variant | Trails | Binding differences |
|---|---|---|
| I1 — Formative | 0101 | no acceptance gate (drafting-commissioning gap); second sweep absent (first sweep caught the non-application event); commit effect pending post-act; act embedded in record |
| I2 — Standard | 0102–0104 | full binding set |
| I3 — Act-Separated | 0105–0106 | standalone act artefact; explicit record-prepares/act-enacts split; verdict non-duplication; zero-drift recording |
| I4 — Terminal | 0106 | I3 bindings plus programme-object determination (programme-effect designation, closure by act, cross-trail invocation, governance-domain baseline layer) |

**Recorded properties of the variant set [OBSERVED: D5 §5 observations 1–3]:**

1. No variant breaks a dependency (all 17 dependencies satisfied per variant).
2. The composition tolerates binding variation (anticipated-vs-executed divergence completes the cycle through substitution).
3. Late-emerging primitives extend bindings rather than alter structure.

**Open question carried (AC-01 — authority context, 2026-11-02):** whether the four variants represent (a) lifecycle stages, (b) lifecycle implementations, (c) governance maturity, or (d) governance noise is **not determined by this draft**. Variants are evidence, not yet governance. See OQ-0101-01.

## 3.6 Object Scales [OBSERVED, recorded only — per AC-02]

The composition is observed operating at two object scales: the ADR object and the programme object. Programme-level behaviours decompose into the same primitives applied to a different object, connected through shared primitives — recorded as the same composition at a second object scale, not a second model [OBSERVED: D5 §6].

Per authority context AC-02: this draft **records** the two scales as observed evidence and makes **no determination** that they constitute a governance abstraction. That determination is deferred — ADR-GOV-0106 (Programme Governance and Closure) may ultimately own it. See OQ-0101-02.

## 3.7 State Domains Observation [OBSERVED, preserved for evaluation — per AC-03]

The FM-M4 evidence population itself demonstrates that state domains operate as governance domains: the FM-M4 standing state override (`.fugue/state/fm-m4`) was authorised, exercised, and formally retired at closure as a governed act [OBSERVED: `FM-M4-D11-AUTHORITY-01`-authorised override per FM-M4 Programme Record §3.1; `fm-m4-state-transition-record.md`; `fm-m4-closure-inventory.md` — both admitted at Evidence Baseline §3.1].

Per authority context AC-03: this draft **preserves that observation for evaluation** and does **not codify** it. See OQ-0101-03.

## 3.8 Traceability of the Lifecycle [OBSERVED]

The cycle is self-feeding across trails: each trail's traceability output — consumed baselines, pre-anchored boundary claims, precedent anchors, open-question handoffs — is exactly the recorded state class that the next trail's entry and verification primitives consume [OBSERVED: D5 §4.3; D4 GP-32 deepening 6/6, GP-36 precedent anchoring 5/6, GP-39 OQ preservation 6/6].

# 4. Explicit Non-Decisions

This draft does not decide — and marks as out of scope — the following, per the evidence and the tranche scope fence (R4):

| Non-decision | Reason | Destination |
|---|---|---|
| Authority structure (who acts, delegation, continuity) | never exercised in population (D6 GG-04; D5 §8.1) | ADR-GOV-0104 (T-3) |
| Artefact taxonomy | composition does not classify artefacts (D5 §8.3) | ADR-GOV-0102 (this tranche) |
| Review and challenge process content | separate candidate | ADR-GOV-0103 (this tranche) |
| Open-question destination governance | separate candidate | ADR-GOV-0105 (T-2) |
| Programme governance and closure | separate candidate | ADR-GOV-0106 (T-4) |
| Binding selection rules | no selection rule in record (D10 §5.3; D6 §4) | future evidence |
| Governance templates and skills | post-ratification (FM-M4-D11-AUTHORITY-01 §8–9) | post-ratification activity |

# 5. Codifiability Assessment (TO-04 / TO-05)

## 5.1 Sufficiently evidenced for codification [OBSERVED basis]

- The cycle positions and their binding structure (D5 §4.1; 44/44 primitives bound to cycle positions, D5 §7.3).
- The gating principle, 6/6 (D3 §P-2 population statement).
- The state classes and status invariance (GP-14/16/28, 6/6).
- The traceability closure mechanism (D5 §4.3; GP-32/36/39).
- The variant set as recorded variation (D5 §5; no variant breaks a dependency).

## 5.2 NOT sufficiently evidenced — carried as open questions, not codified

- **Stage sequence as a requirement.** The 0102–0104 phase structure (Phase 0 + 5) is not codified as a required sequence; the record shows binding substitution completing the same cycle (D5 §8.2; D3 §6; GG-22). This draft codifies the cycle's positions, not a mandatory phase list.
- **Final-validation binding (GG-22)** — anticipated 5/6, executed as a distinct act only in 0101, absorbed in three further recorded forms. Carried as OQ-0101-04.
- **Drafting-boundary gate form (GG-24)** — evidence-readiness gate (0101) vs acceptance gate (0102–0106); no recorded selection rule. Carried as OQ-0101-05.
- **Between-cycle and post-cycle governance (GG-02, GG-03)** — post-ratification change and standing monitoring are absent from the population entirely. Carried as OQ-0101-06; entered as open questions, not unstated assumptions (D10 §5.3).
- **Governance measurement (GG-08)** — no observed cost, latency, conformance or health measurement. Carried as OQ-0101-07 (IC-E).
- **Expedited/lightweight paths and failed-cycle handling (GG-06, GG-07)** — never exercised. Carried as OQ-0101-08.
- **Authority determination within the cycle** — mechanics only are evidenced (GP-28/29/30, 6/6); authority structure is not (D6 GG-04; D5 §8.1). The determination position is described as recorded mechanics only; structure questions belong to ADR-GOV-0104.

# 6. Open Question Register

| ID | Question | Basis | Handling |
|---|---|---|---|
| OQ-0101-01 | Do the four variants represent lifecycle stages, implementations, maturity, or noise? | AC-01; D5 §5; D8 FR-05 | Carried to review; register invariance under mutation (GP-39) |
| OQ-0101-02 | Do the two object scales constitute a governance abstraction, and which ADR owns the determination? | AC-02; D5 §6 | Deferred; ADR-GOV-0106 may own |
| OQ-0101-03 | Should "state domains are governance domains" be codified? | AC-03; FM-M4 state-transition record | Preserved for evaluation; not codified here |
| OQ-0101-04 | Is the final-validation stage a lifecycle requirement, an anticipated-but-optional binding, or an erosion signal? | GG-22; CT-12/CT-15; D8 F-09 | Carried |
| OQ-0101-05 | Which drafting-boundary gate form is normative (evidence-readiness vs acceptance)? | GG-24; D4 GP-11 form variant | Carried |
| OQ-0101-06 | What between-cycle and post-cycle governance should exist (post-ratification change, standing monitoring)? | GG-02, GG-03; D10 §5.3 | Carried; absent from population |
| OQ-0101-07 | How should governance itself be measured (cost, latency, conformance, health)? | GG-08; IC-E | Carried |
| OQ-0101-08 | Should lightweight/expedited and failed-cycle paths be defined? | GG-06, GG-07 | Carried |
| OQ-0101-09 | Is dual verification causally attributable to the 0101 non-application event? | GG-31; D4 §4 | Carried; temporal sequence recorded, causation not asserted |

# 7. Residual Risks Carried

| Risk | Statement | Basis |
|---|---|---|
| F-09 | Binding erosion across future trails — 5/6 trails already show pipeline-declaration erosion | D10 §6.2; this ADR is the mechanism for addressing it if it carries variants honestly (D10 §7.1) |
| FR-05 | Variant plurality — four variants with no selection rule | D10 §7.1; D6 §4 |
| F-06 | Verification lapses may occur and go undetected — no observed mitigation | D10 §6.2 |
| External validity | One programme, one authority–executor pair, three recorded working days (2026-10-26 → 2026-10-28); durability untested | D5 §8.5; D6 GG-11; FM-M4 Programme Record R1 |
| Detection discretion | Verification occurs only if chosen; entry identification is the weakest layer | D10 §6.1 FR-02, FR-01 |

# 8. Evidence Traceability

| Draft element | Primary citations |
|---|---|
| Cycle composition and diagram | D5 §4.1; D5 §3 connectivity |
| State classes, status invariance | D4 GP-14/16/28 (with GB-0101-25/26, GB-0102-31/34, GB-0103-36/37, GB-0104-54/55, GB-0105-38/46/67, GB-0106-57/59); D5 §7.2 |
| Gates and transitions | D3 §P-2 (per-trail table GB-0101-09 … GB-0106-70); D4 Cluster G |
| Binding substitution | D5 §5 observation 2; D3 §6 (Lifecycle Variation Inventory); D6 GG-22/24 |
| Variants | D5 §5 (I1–I4 table); D3 §6 |
| Object scales | D5 §6 (with GB-0101-10, GB-0105-62, GB-0106-87/89) |
| Traceability closure | D5 §4.3; D4 GP-32/36/39 |
| Non-decisions and limits | D5 §8; D6 §2 (GG-01…GG-32); D10 §5.2–5.3, §7.1 |

Trail-level GB-ID locators are cited at the granularity recorded in the FM-M4 analyses; direct trail documents (`archive/fm-m4-evidence-review-adr-0101..0106.md`) remain the underlying record.

# 9. Boundary Compliance

- Evidence: cited exclusively from the T-1 evidence baseline; no FM-M4 historical record modified; no ECOS artefact touched (R1–R3, CB-01…CB-03).
- Observed/inferred/unobserved distinction preserved throughout (AG-02, IC-01); unobserved structures not assumed (IC-02); single-authority limitation visible (IC-03); variant bindings identified (IC-04); gaps carried, not silently resolved (IC-05); codification does not exceed evidence (IC-06, BC-05).
- Weakly-evidenced concerns IC-A…IC-E surface in §5.2, §6, §7 (R5).
- Scope fence honoured: no authority model, artefact taxonomy, review process, OQ governance, programme governance, templates or skills content (R4).
- Status: DRAFT — CANDIDATE. Not governance (BC-02).

---

# ADR-GOV-T1 State

```text
ADR-GOV-T1
STATE = OPEN

Deliverable:
ADR-GOV-0101 — ACCEPTED GOVERNANCE
(ADR-GOV-0101-AUTHORITY-01 §9)

Open Questions:
OQ-0101-01 … OQ-0101-09 REMAIN ACTIVE (act §6)

Next Stage:
ADR-GOV-0102 Drafting (authority direction, act §10)
```

---

End of ADR-GOV-0101 — Fugue Governance Lifecycle