# FM-M4 Governance Model Analysis (D5)
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Governance Model Analysis (D5) |
| Subject | Whether the 44 candidate primitives (D4) compose into one or more coherent candidate governance models |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | D5 Governance Model Analysis |
| Classification | Constitutional |
| Discipline | Composition analysis only — no governance standards, no taxonomy, no authority framework, no governance ADR recommendation |

---

# 1. Method

- **Input.** D3 (`fm-m4-governance-pattern-analysis.md`) and D4 (`fm-m4-governance-primitives-analysis.md`): 44 candidate primitives, 5 descriptive clusters, 17 named dependency relations, the cluster-level dependency spine, and the frequency tiers. No new evidence was read.
- **Composition test.** A **candidate governance model** here means: a composition of primitives that (a) is connected (no disjoint sub-compositions), (b) closes its own dependencies (every named presupposition is satisfied by a primitive inside the composition, possibly from a prior cycle of the same composition), (c) is internally consistent (no two primitives conflict in their recorded operation), and (d) accounts for every primitive (no orphan) and every observed trail (no trail unexplained).
- **One-model-or-many test.** After the composition is described, the population is tested for a *second, independent* composition: a set of primitives that cohere with each other but not with the first (no bridging dependencies, distinct cycle, distinct object). Late-emerging and programme-level behaviours are the natural candidates for a second composition and are tested explicitly (§6).
- **Model description discipline.** The model is described **compositionally** — which primitives bind to which, in what observed order of operation, over what object. It is not described as a stage sequence to be followed, a role framework, or a classification scheme. Where the record shows the composition tolerating variation, the tolerance is recorded as an observation.
- **Authority boundary.** Determination primitives (GP-28…30, GP-40/41) are composed as recorded mechanisms (prepared determination → enacted determination → gated effects). The analysis does **not** define who or what the authority is, what powers it holds, or how authority should be structured — that would be an authority framework.
- **Non-goals honoured.** No governance standard, taxonomy, authority framework, or governance ADR recommendation. Model candidacy is not standardisation candidacy.

---

# 2. Composition Inputs (from D4)

- 44 primitives: 25 universal (6/6), 13 recurring (4–5/6), 6 late-emerging (≤3/6) + 1 form variant (GP-28 explicit preparation/enactment split).
- 5 clusters: Recording (10), Gating (6), Verification (12), Determination (5), Traceability (11).
- 17 dependency relations, all terminating inside the primitive set.
- Dependency spine (D4 §5.1): Recording → Verification → Gating → Determination → Traceability → next-cycle Recording (a cycle, not a chain).
- Two entry-point primitives with no recorded dependencies: GP-06 (rejection recording), GP-44 (commissioned review structure).

---

# 3. Connectivity Analysis

**Test: does the primitive set partition into disjoint compositions?**

Result: **No.** The set is fully connected through shared primitives:

- **GP-03 (locator-anchored citation)** is consumed by Recording, Verification and Traceability primitives alike — every cluster's recorded operation cites recorded, locator-anchored state.
- **GP-09 (drift recording)** bridges the Recording cluster and the Verification cluster (GP-27 zero-drift recording presupposes GP-09's drift-class vocabulary; GP-20 drift detection produces GP-09 records).
- **GP-26 (verdict scale)** bridges Verification and Traceability (GP-38 verdict non-duplication presupposes it).
- **GP-29/30 (determination recording, act referencing)** are terminal consumers of Gating and Verification output and the source of all Traceability output — no Traceability primitive is observed operating without a determination upstream.

No subset of primitives was found that coheres internally while having no dependency edges into the remainder. The 17 dependencies form one connected graph with a single strongly-connected core (the Recording↔Verification↔Gating↔Determination↔Traceability cycle).

**Population statement:** the 44 primitives form one connected composition, not several.

---

# 4. Candidate Model M1 — Composition Description

## 4.1 The composition

The primitives compose, in the record, into a single recurring cycle operating over a governed artefact (observed object: an ADR). Descriptive name used for analysis only: **the gated evidence-determination cycle**.

```mermaid
graph TD
    E[Entry: GP-06 rejection recording<br/>GP-44 commissioned structure<br/>GP-01/02/03/05/06/07/08<br/>consensus and evidence state] --> V1[Evidence verification:<br/>GP-12 input verification<br/>GP-13 provenance<br/>GP-18 fidelity<br/>GP-17 estate<br/>GP-19/20 challenge and drift detection]
    V1 --> G1[Gate: GP-11 acceptance<br/>recorded verification artefact]
    G1 --> M[Mutation under status invariance:<br/>GP-45 minimal diff<br/>GP-16 status held]
    M --> V2[Post-mutation verification:<br/>GP-21 structural<br/>GP-22 amendment loci<br/>GP-24 baseline re-validation]
    V2 --> G2[Gate: GP-14 preparation-without-mutation<br/>GP-23 independent second sweep]
    G2 --> D[Determination:<br/>GP-28 preparation/enactment<br/>GP-29 determination w/ basis<br/>GP-30 act referencing]
    D --> X[Effects under gating:<br/>GP-15 effects on act]
    X --> T[Traceability output:<br/>GP-31 tiered inputs<br/>GP-32 consumed baseline<br/>GP-33/34 ownership and handoffs<br/>GP-35 consume rule<br/>GP-36 precedent<br/>GP-39 OQ preservation]
    T -->|next cycle consumes| E
```

## 4.2 Composition bindings (observed)

| Binding | Primitives involved | Observed form |
|---|---|---|
| Consensus state feeds fidelity verification | GP-07/08 → GP-18/20 | SU registers and labelled leanings are the object against which drafts are verified and drift is detected |
| Verification artefacts feed gates | GP-18/19/26 → GP-11 | The acceptance gate cites the verification results (commission record ACCEPTED block) |
| Minimal-diff discipline enables structural verification | GP-45 → GP-21/22 | Lettered insertion makes numbering/duplicate/cross-reference checks well-defined |
| First sweep feeds independent second sweep | GP-22 → GP-23 | The gate sweep re-verifies the same marker set |
| Preparation feeds enactment | GP-14/16 → GP-28 → GP-29/30 | Prepared determination enacted by act; status changes only at enactment |
| Act output feeds traceability | GP-29/30 → GP-31/32/33/34/35/36/39 | The act/record produce the tiered inputs, consumed baseline, ownership and handoff records |
| Traceability output feeds the next cycle | GP-32/33/34/36 → GP-12/18/25 (next trail) | Consumed baselines, pre-anchored boundaries and precedent lists are the next cycle's verification inputs |

## 4.3 Cycle closure

The cycle closes across trails: each trail's Traceability output (consumed baseline, pre-anchored boundary claims, precedent anchors, OQ handoffs) is exactly the class of recorded state that the next trail's Entry and Evidence-verification primitives consume (GP-12 input tables verify against it; GP-18 fidelity checks against it; GP-25 verifies its boundary claims point-for-point). The composition is self-feeding across the six-trail population with no external input beyond the initial consensus/evidence state and the live estate.

---

# 5. Instantiation Analysis

The single composition is observed in four instantiation variants across the population. Variants differ in **bindings**, not in composition structure.

| Variant | Trails | Binding differences from the standard shape |
|---|---|---|
| I1 — Formative | 0101 | No GP-11 acceptance gate (drafting-commissioning gap instead); GP-23 second sweep absent (the first sweep caught the non-application event); GP-15 present but commit effect left pending post-act; GP-30 act embedded in record |
| I2 — Standard | 0102–0104 | Full binding set: acceptance gate, dual sweeps, act embedded in record, commit authorised in act |
| I3 — Act-separated | 0105–0106 | GP-30 act as standalone artefact; GP-28 explicit record-prepares/act-enacts split; GP-38 verdict non-duplication; GP-27 zero-drift recording |
| I4 — Terminal | 0106 | I3 bindings plus programme-object determination: GP-40 programme-effect/next-artefact, GP-41 closure by act, GP-42 cross-trail invocation, GP-43 governance-domain baseline layer |

**Observations (recorded, not evaluated):**

1. **No variant breaks a dependency.** In every instantiation, all 17 named dependencies are satisfied (checked per variant against the trail catalogues; e.g. I1 lacks GP-23 but GP-22 is satisfied by the formative first-sweep catch).
2. **The composition tolerates binding variation.** The anticipated-vs-executed divergence ("Final validation" anticipated 5/6, executed as a distinct act only in 0101) shows the cycle completing through alternative bindings (validation embedded in the amendment review) without a recorded failure. The composition does not, in the record, require every anticipated gate to be instantiated.
3. **Late-emerging primitives extend bindings rather than alter structure.** Every Tier 3 primitive attaches to an existing cycle position (GP-27 at verification; GP-38 at the verification→gate edge; GP-40/41 at determination; GP-42/43 at traceability). None introduces a new cycle position.

---

# 6. Second-Model Test

**Candidate for a second composition: programme-level governance** (D3 P-12, P-14). Test: do the programme-level behaviours form a cycle that is independent of the ADR-level cycle?

**Result: no independent second composition is observed.** The programme-level behaviours decompose into the same primitives applied to a different object:

| Programme-level behaviour | Primitive it instantiates | Object shift |
|---|---|---|
| Programme record with mapping/ordering/boundaries pre-drafting (GB-0101-10) | GP-02/31 (role declaration, tiered inputs) | Object: the programme, not an ADR |
| Commission authority basis = predecessor acts (GB-0103→0106) | GP-29/30/36 | Determination basis cites acts, not just artefacts |
| Programme-effect designation / next-artefact (GB-0105-62) | GP-30 + GP-34 | Handoff recorded at programme scale |
| Programme-level OQ review preserved outside ADR scope (GB-0105-20, GB-0106-26) | GP-07/39 | Managed-uncertainty register at programme object |
| Programme-completion determination and closure by act (GB-0106-87/89) | GP-28/29/30/41 | Determination cycle run once over the programme object |
| Governance-domain baseline layer (GB-0105-69, GB-0106 §19B) | GP-32/43 | Consumed-baseline primitive extended over a second domain layer |

The programme-level cycle reuses the same dependency structure (recorded directives are verified, gated, determined, traced) and is connected to the ADR-level cycle through shared primitives (GP-07/29/30/32/34/36/39). It is recorded as **the same composition at a second object scale**, not a second model.

**Secondary candidates tested and rejected:**

- **Formative variant as a second model (I1):** rejected — I1 differs in bindings only; its dependency closure and cycle position are identical to I2.
- **The review-commissioning sub-composition (GP-44 + GP-26 + GP-19) as an independent model:** rejected — it has no cycle of its own; it is the Verification cluster's entry binding.
- **The evidence-preparation sub-composition (GP-01/05/06/07/08) as an independent model:** rejected — it produces exactly the recorded state that GP-18/20 consume; it is the cycle's entry, not a separate loop.

**Population statement:** one coherent composition is observed; no second independent composition is found in the six-trail population.

---

# 7. Coherence Assessment

## 7.1 Dependency closure

All 17 D4 dependencies terminate inside the primitive set (D4 §5.2); none requires a mechanism outside the composition. The only extra-compositional inputs recorded are the **live estate** (consumed by GP-17) and the **initial consensus/evidence state** (produced by GP-01 at cycle entry) — both are inputs to the model, not unresolved dependencies within it.

## 7.2 Internal consistency

Potential tensions checked; none found:

| Candidate tension | Resolution in the record |
|---|---|
| GP-38 verdict non-duplication vs GP-26 verdict scale | Complementary: GP-38 presupposes GP-26 (D4 §5.2); non-duplication cites the existing verdict rather than re-issuing it |
| GP-16 status invariance vs GP-21/45 mutation | No conflict: mutation occurs while status is held constant ("Draft"); invariance concerns the governed status field, not content |
| GP-09 drift recording vs GP-27 zero-drift recording | Complementary: GP-27 records the absence of GP-09-class events as a positive verification result |
| GP-11 gate strictness vs the 5/6 final-validation non-execution | The composition tolerates binding substitution (validation embedded in amendment review); no primitive was observed violated — the anticipated pipeline is a commission declaration, not a gate primitive |
| GP-35 consume-not-re-litigate vs GP-19 challenge | No conflict: challenge is exercised *within* a cycle against drafts; consumption applies *across* cycles against ratified decisions. The record shows both operating simultaneously (0104 MD-4 challenged a draft against the consumed baseline) |

## 7.3 Completeness

- Every primitive is bound to at least one cycle position (44/44; D4 §6 coverage carried forward).
- Every trail is accounted for as one of the four instantiation variants (§5).
- Every D3 pattern family is represented in the composition (14/14 via D4 §6).

## 7.4 Coherence conclusion

The 44 primitives compose into **one coherent candidate governance model**: a gated evidence-determination cycle, self-feeding across cycles through its traceability output, observed in four binding variants and at two object scales (ADR-local and programme-level). The composition is connected, dependency-closed, internally consistent, and complete against the population.

---

# 8. What the Model Does Not Determine

Recorded limits of the composition, as observed. These are absent determinations, not gaps to be filled by this tranche:

1. **It does not determine authority.** The composition records that determinations are prepared and enacted by distinct events and that effects gate on the enacted act; it does not define who or what holds determination power, how authority is delegated, or what an authority may and may not do (that would be an authority framework).
2. **It does not fix a stage sequence.** The cycle positions are observed orders of operation, not required stages; the record shows binding substitution (final-validation embedding) and formative variation (I1) completing the same cycle.
3. **It does not classify artefacts.** The composition references artefact kinds as recorded (SU, commission, reviews, checklist, record, act) but asserts no taxonomy of artefact classes.
4. **It does not select among primitives.** Universality in the population is not a necessity claim; whether all, some, or none of the primitives should be required of future governance is untested by this evidence set.
5. **It does not establish durability.** The composition is observed within one programme, one authority–executor pair, three recorded working days (2026-10-26 → 2026-10-28). Cross-programme durability is untested (Programme Record Risk R1 carries forward).

---

# 9. Boundary Compliance

- Composition analysis only: connectivity, composition description, instantiation analysis, second-model test, coherence assessment.
- No governance standard defined. No taxonomy defined (cycle positions and clusters are descriptive analysis devices). No authority framework defined (§8.1 records the limit explicitly). No governance ADR recommended.
- Model candidacy is not standardisation candidacy; institutionalisation questions are explicitly later-stage work.
- No evidence artefact was modified; all citations are read-only references carried from D3/D4 and the six FM-M4 evidence reviews.
- ECOS records, `docs/adr/` and all ECOS history untouched; FM-M4 state confined to `.fugue/state/fm-m4/` per the standing override.

---

```text
FM-M4
STATE = OPEN

Stage:
D5 Governance Model Analysis COMPLETE

Deliverable:
fm-m4-governance-model-analysis.md (this document)

Conclusion (analysis-level):
The 44 primitives compose into ONE coherent candidate model —
a gated evidence-determination cycle, self-feeding across cycles
via traceability output — observed in 4 binding variants (formative,
standard, act-separated, terminal) and at 2 object scales
(ADR-local, programme-level). No second independent composition
found. Composition is connected, dependency-closed, internally
consistent, and complete against the population.

Next:
Awaiting authority direction (D6+ per Programme Record §8 —
governance gap analysis, skill assessment, ADR recommendation,
or user-defined next stage).
```

---

End of Governance Model Analysis