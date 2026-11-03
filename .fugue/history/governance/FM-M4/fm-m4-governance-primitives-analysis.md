# FM-M4 Governance Primitives Analysis (D4)
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Governance Primitives Analysis (D4) |
| Subject | Candidate governance primitives extracted from the D3 pattern analysis and the six behaviour catalogues |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | D4 Governance Primitives Analysis |
| Classification | Constitutional |
| Discipline | Grouping, clustering, primitive extraction, frequency assessment, dependency assessment only — no governance standards, no lifecycle model, no taxonomy, no authority model, no governance ADR recommendation |

---

# 1. Method

- **Input.** The D3 Governance Pattern Analysis (`fm-m4-governance-pattern-analysis.md`) and, through it, the six per-trail behaviour catalogues (358 GB entries). No new evidence was read for this analysis; every citation is carried from the six reviews via D3.
- **Extraction rule.** A **candidate governance primitive** is the smallest mechanism-level behaviour observable in the record that (a) recurs across trails, (b) is expressible in one sentence without reference to a specific trail's artefact names, and (c) is not decomposable, in the record, into smaller recorded mechanisms. D3's pattern families (P-1…P-14) are *composites*; this document decomposes them into candidate primitives (GP-IDs).
- **Clustering rule.** Primitives are grouped into descriptive **clusters** by the mechanism kind they exercise (recording, gating, verification, determination, traceability). Clusters are a presentation device for this document, derived from the D3 pattern families — they are **not** a governance taxonomy, artefact taxonomy, or review taxonomy, and no claim of exclusivity or completeness between clusters is made.
- **Frequency assessment.** Each primitive carries its population frequency on the D3 catalogue-encounter basis ("observed in X of 6 trails"), with form-variation notes where the primitive appears in materially different shapes.
- **Dependency assessment.** Dependencies are recorded as **observed presupposition**: primitive X presupposes primitive Y where the recorded operation of X is unintelligible or uncheckable without Y having been exercised. Dependencies are descriptive of the record; no design claim, layering standard, or ordering requirement is asserted.
- **Non-goals honoured.** No governance standard, lifecycle model, taxonomy, authority model, or governance ADR recommendation is defined here. Primitive candidacy is not standardisation candidacy — whether any primitive should become a standard is exclusively later-stage work.

---

# 2. Candidate Primitive Register

44 candidate primitives, extracted from the 14 D3 pattern families. Frequencies are catalogue-encounter based; "form variant" notes where the primitive's recorded shape differs across trails.

## Cluster R — Recording Primitives

| ID | Candidate primitive | Definition (observational) | Source patterns | Representative citations | Frequency |
|---|---|---|---|---|---|
| GP-01 | Evidence-first preparation | Evidence is gathered, classed and verified before decision artefacts are created | P-1, P-2 | GB-0101-07/08/09; GB-0102-06; GB-0106-20 | 6/6 |
| GP-02 | Artefact-role declaration | Every artefact states what it is and is not (status, ratified/unratified, scope) | P-1 | GB-0101-01 … GB-0106-01 | 6/6 |
| GP-03 | Locator-anchored citation | Claims cite file + line; locators re-verified before reuse | P-3, P-13 | GB-0101-08; GB-0104-29; GB-0106 (§-citations throughout) | 6/6 |
| GP-05 | Evidence-provenance / evidence-class labelling | Evidence is labelled by class or provenance (Present/Implied/Missing; direct read vs secondary; out-of-scope-unexamined) | P-13 | GB-0101-06; GB-0104-28/30; GB-0106-31 | 4/6 catalogued (0101, 0104–0106); form variant |
| GP-06 | Rejection recording | Rejected positions are enumerated with dispositions, not silently dropped | P-1 | GB-0101-03; GB-0102-03; GB-0105-03; GB-0106-11 | 6/6 |
| GP-07 | Managed-uncertainty registers | Unresolved concerns are held in explicit registers (DQ/OQ) with routing, rather than decided or lost | P-1, P-10 | GB-0101-04; GB-0103-04; GB-0104-09; GB-0105-09; GB-0106-12 | 6/6 |
| GP-08 | Position-strength labelling | Intra-consensus positions are labelled by strength (understanding / leaning / direction), distinct from decisions | P-1 | GB-0103-05; GB-0104-06/07; GB-0105-07; GB-0106-07 | 4/6 (0103–0106) |
| GP-09 | Drift recording with disposition | Every encountered drift, gap or irregularity is recorded with a disposition or resolution rule — never silently fixed, never invented around | P-11 | GB-0101-13; GB-0104-14/15/16; GB-0105-12 | 6/6 (form matures: gap-recording → resolution rules) |
| GP-10 | Discipline record and out-of-scope declaration | Artefacts declare what was and was not done; unrelated state is recorded as out of scope and untouched | P-13 | GB-0102-42; GB-0104-51/71; GB-0106-31/68 | 5/6 catalogued (0102–0106) |
| GP-44 | Commissioned review structure and scope bounding | Reviews are commissioned with mandated structure, verdict scale, and explicit authorised/not-authorised scopes | P-3 | GB-0101-12/14; GB-0102-12; GB-0103-15; GB-0106-24 | 6/6 |

## Cluster G — Gating Primitives

| ID | Candidate primitive | Definition | Source patterns | Representative citations | Frequency |
|---|---|---|---|---|---|
| GP-11 | Verification-gated stage progression | Each stage transition is gated on a recorded verification artefact (evidence-readiness gate; formal acceptance gate) | P-2 | GB-0101-09 (form variant); GB-0102-05; GB-0103-07; GB-0104-12; GB-0105-13; GB-0106-16 | 6/6 (gate form varies at the drafting boundary) |
| GP-12 | Commission input verification | Commissioned work begins with enumerated, tabled verification of every named input | P-2 | GB-0102-06; GB-0103-08; GB-0104-13; GB-0105-14; GB-0106-20 | 5/6 (+0101 analogue, Phase 1 evidence preparation) |
| GP-13 | Draft-provenance verification | The provenance of the draft is verified (untracked, appeared outside executor sessions, mtime/git state) | P-2 | GB-0102-14; GB-0103-17; GB-0104-26; GB-0105-28; GB-0106-30 | 5/6 |
| GP-14 | Preparation-without-mutation | Preparation artefacts record pre-action status and perform no mutation until the authorising act | P-2, P-7 | GB-0101-25; GB-0102-31; GB-0103-37; GB-0104-55; GB-0105-46; GB-0106-59 | 6/6 |
| GP-16 | Status invariance until act | Governed-artefact status does not change until the authority act, regardless of review outcomes | P-7 | GB-0101-26/30; GB-0103-36; GB-0104-54; GB-0105-38; GB-0106-57 | 6/6 |
| GP-15 | Effect gating on the authority act | Post-decision effects execute only under enumerated act authorisation | P-2, P-7 | GB-0101-26; GB-0102-33; GB-0103-40; GB-0104-61; GB-0105-54; GB-0106-70 | 6/6 |

## Cluster V — Verification Primitives

| ID | Candidate primitive | Definition | Source patterns | Representative citations | Frequency |
|---|---|---|---|---|---|
| GP-17 | Fresh estate verification | The live estate is re-verified per review session with line-verified citations | P-3 | GB-0101-15; GB-0102-19; GB-0103-25; GB-0104-34; GB-0105-33; GB-0106-34 | 6/6 |
| GP-18 | Fidelity verification against upstream consensus | Drafts are verified against the SU/commission as the primary basis, with coverage checks | P-3 | GB-0101-19; GB-0102-15; GB-0103-19; GB-0104-39 (objective-disposition annex); GB-0106-37 | 6/6 (form varies: tabulated, annexed) |
| GP-19 | Review-as-challenge with classed findings | Reviews surface omissions, ambiguities and conflicts as classed findings with severity | P-3 | GB-0101-17; GB-0102-16; GB-0103-20; GB-0104-31; GB-0105-29; GB-0106-37 | 6/6 |
| GP-20 | Silent-divergence / authority-drift detection | Findings detect positions that diverged silently from recorded upstream or baseline positions | P-3, P-11 | GB-0102-17; GB-0103-21; GB-0104-32; GB-0105-31; GB-0106-35/38/39/40 | 5/6 |
| GP-45 | Minimal-diff mutation discipline | Mutations are applied by lettered insertion/localised extension; no renumbering, rewriting or silent deletion | P-4, P-5 | GB-0101-22; GB-0102-24; GB-0103-30; GB-0105-37 | 4/6 catalogued explicitly; applied in 0104/0106 via per-loci application tables |
| GP-21 | Structural verification after mutation | Post-mutation checks: numbering, duplicates, cross-references, coherence, style fidelity | P-5 | GB-0102-25/26; GB-0103-32; GB-0104-47/48; GB-0105-39/40/41; GB-0106-51/53 | 6/6 (check set deepens per trail) |
| GP-22 | Amendment application verification | Each amendment is individually evidenced as applied, at a recorded locus | P-4 | GB-0101-21; GB-0102-24; GB-0103-31; GB-0104-44; GB-0105-39; GB-0106-49/50 | 6/6 |
| GP-23 | Independent second verification sweep | A second, independent verification of the same object occurs at the ratification gate | P-4 | GB-0102-32; GB-0103-38; GB-0104-57; GB-0105-51; GB-0106-66 | 5/6 (+0101 formative variant: non-application caught by the first sweep) |
| GP-24 | Baseline re-validation after mutation | After any mutation, the whole ratified baseline is re-checked for contradictions | P-4 | GB-0101-23; GB-0102-27; GB-0103-33; GB-0104-53; GB-0105-44; GB-0106-56 | 6/6 |
| GP-25 | Pre-anchored boundary consumption verification | Predecessor-pre-anchored boundary claims are verified point-for-point before drafting | P-6 | GB-0103-10; GB-0104-18; GB-0105-17; GB-0106-22 | 4/6 (0103–0106); depth grows 1→3→4→5 predecessors |
| GP-26 | Standardised verdict scale with explicit reasoning | Reviews return verdicts on a declared scale with reasoning, including conditions that would change the verdict | P-3 | GB-0101-14; GB-0102-23; GB-0103-29; GB-0104-41; GB-0105-56; GB-0106-71 | 6/6 |
| GP-27 | Zero-drift recording as verification result | The absence of drift is itself recorded as an explicit verification result | P-11 | GB-0105-15; GB-0106 (no-drift posture, irregularity 3) | 2/6 (0105–0106) |

## Cluster D — Determination Primitives

| ID | Candidate primitive | Definition | Source patterns | Representative citations | Frequency |
|---|---|---|---|---|---|
| GP-28 | Preparation/enactment separation | Determinations are prepared in one artefact and enacted by another (act); at minimum, preparation and enactment are recorded as distinct events | P-7 | GB-0101-24/25/26; GB-0105-67; GB-0106-72 | 6/6 at status/effect level; explicit record-prepares/act-enacts split 2/6 (0105–0106) |
| GP-29 | Authority determination recording with consideration basis | The acting authority records what it determined and what it considered (including the ratification record itself) | P-8 | GB-0101-27; GB-0102-35; GB-0105-59; GB-0106-81 | 6/6 |
| GP-30 | Act referencing with enactment metadata | Acts are cited by ID and §, with enactment metadata (status, date, authority) | P-8 | GB-0102-34; GB-0103-41; GB-0104-62; GB-0105-64/66; GB-0106-90/92 | 6/6 (act form: embedded 4/6, standalone 2/6) |
| GP-40 | Programme-effect designation in the act | Acts declare programme-level effects and designate the next programme artefact | P-12 | GB-0105-62; GB-0106-87/88 | 2/6 (0105–0106) |
| GP-41 | Programme closure by authority act | Programme conclusion is enacted as an act disposition | P-12 | GB-0106-89 | 1/6 (0106) |

## Cluster T — Traceability Primitives

| ID | Candidate primitive | Definition | Source patterns | Representative citations | Frequency |
|---|---|---|---|---|---|
| GP-31 | Tiered input enumeration | Authority records enumerate inputs in tiers (subject artefact, governing reviews, commission, supporting inputs, predecessor acts) | P-8 | GB-0101-27; GB-0102-35; GB-0104-63; GB-0105-68; GB-0106-74 | 6/6 |
| GP-32 | Consumed-baseline list with consumption loci | The consumed baseline is enumerated with per-item locus of consumption; the list grows each trail | P-8 | GB-0103-42; GB-0104-63; GB-0105-68/69; GB-0106-74 | 6/6 (deepening) |
| GP-37 | Per-section upstream-consumption mapping | Ratification records map upstream sections to consuming ADR sections | P-8 | GB-0103-43; GB-0104 (RR §15A); GB-0105 (RR §3); GB-0106 (RR §3) | 4/6 (0103–0106) |
| GP-33 | Ownership / explicit non-ownership recording | Records state what is owned, what is explicitly not owned, and preserved positions | P-8 | GB-0101-31; GB-0102-39; GB-0104-68; GB-0105-61/71; GB-0106-76 | 6/6 |
| GP-34 | Per-successor handoff recording | Successor relationships are recorded as per-successor handoff tables | P-6, P-8 | GB-0102-40; GB-0103-47; GB-0104-69; GB-0105-73; GB-0106-76/84 | 5/6 (0102–0106) |
| GP-35 | Consume-not-re-litigate rule | Records direct successors to consume decisions rather than re-open them | P-6 | GB-0101-28; GB-0102-37; GB-0103-44; GB-0104-66 | 4/6 catalogued (0101–0104); not catalogued 0105–0106 |
| GP-36 | Precedent anchoring | Artefacts cite predecessor-trail artefacts as precedent; lists accumulate | P-9 | GB-0102-41; GB-0103-39; GB-0104-56; GB-0105-48; GB-0106-60 | 5/6 (0102–0106) |
| GP-42 | Cross-trail pattern invocation as review method | Reviews reach across the whole series, invoking prior-trail precedents as the review basis | P-9 | GB-0105-29; GB-0106-45 (DR L85, L173, L264) | 2/6 (0105–0106) |
| GP-39 | Open-question preservation and handoff | Ratification does not decide open questions; OQs are handed to successors or programme review with register invariance under mutation | P-10 | GB-0101-29; GB-0103-45; GB-0104-67; GB-0105-42; GB-0106-54/39 | 6/6 |
| GP-43 | Governance-domain baseline layering | The consumed baseline extends over prior governance-domain ADRs as a distinct layer | P-14 | GB-0105-69; GB-0106-74/§19B | 2/6 (0105–0106) |
| GP-38 | Verdict non-duplication | Downstream artefacts cite upstream verdicts rather than re-issuing them | P-13 | GB-0105-53; GB-0106-77 | 2/6 (0105–0106) |

---

# 3. Clustering Synthesis

Descriptive grouping of the 34 candidates (presentation device, not a taxonomy):

| Cluster | Primitives | Mechanism kind | Pattern families consumed |
|---|---|---|---|
| R — Recording | GP-01, 02, 03, 05, 06, 07, 08, 09, 10, 44 | Making governance state checkable | P-1, P-11, P-13 |
| G — Gating | GP-11, 12, 13, 14, 15, 16 | Controlling progression and effect execution | P-2, P-7 |
| V — Verification | GP-17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 45 | Producing recorded evidence of correctness | P-3, P-4, P-5, P-6 |
| D — Determination | GP-28, 29, 30, 40, 41 | Converting prepared state into decided state | P-7, P-8, P-12 |
| T — Traceability | GP-31, 32, 33, 34, 35, 36, 37, 38, 39, 42, 43 | Binding decisions to their bases and successors | P-6, P-8, P-9, P-10, P-13, P-14 |

Cluster sizes: R = 10, G = 6, V = 12, D = 5, T = 11 (44 total).

Observations on the clustering (recorded, not evaluated):

1. **Every D3 pattern family decomposes cleanly** into primitives from at most three clusters; no pattern required a mechanism kind outside the five clusters as extracted.
2. **Recording primitives are the most universal cluster.** Nine of ten R-cluster primitives are observed in 4–6 of 6 trails; the V and T clusters contain the most late-emerging members.
3. **The D cluster is the smallest and the most trail-shaped.** Its universal members (GP-28/29/30) are form-invariant across the population; its late members (GP-40/41) appear only when the programme itself becomes the object of the act.

---

# 4. Frequency Assessment

## Tier 1 — Universal primitives (observed 6/6)

GP-01, GP-02, GP-03, GP-06, GP-07, GP-09, GP-11, GP-14, GP-15, GP-16, GP-17, GP-18, GP-19, GP-21, GP-22, GP-24, GP-26, GP-28 (status/effect level), GP-29, GP-30, GP-31, GP-32, GP-33, GP-39, GP-44.

**25 of 44 candidates are universal.** Within this tier, two shapes of universality are distinguishable in the record:

- **Form-invariant universality** — the primitive recurs in essentially the same shape every trail (e.g. GP-02 artefact-role declaration; GP-14 preparation-without-mutation; GP-16 status invariance).
- **Form-maturing universality** — the primitive recurs every trail but its recorded shape deepens (e.g. GP-09 drift recording: gap-recording → resolution rules → zero-drift results; GP-21 structural verification: locator checks → byte-level fidelity; GP-32 consumed baseline: grows each trail).

## Tier 2 — Recurring primitives (observed 4–5/6)

GP-05 (4/6), GP-08 (4/6), GP-10 (5/6), GP-12 (5/6), GP-13 (5/6), GP-20 (5/6), GP-23 (5/6), GP-25 (4/6), GP-34 (5/6), GP-35 (4/6), GP-36 (5/6), GP-37 (4/6), GP-45 (4/6).

Two absence-shapes occur in this tier and are recorded distinctly:

- **First-trail absence** (GP-12, GP-13, GP-23, GP-34, GP-36): the primitive appears from 0102 onward — consistent with the record's own characterisation of 0101 as the formative trail (drafting-commissioning gap; no predecessor artefacts to anchor).
- **Terminal-trail non-cataloguing** (GP-35): catalogued 0101–0104, not catalogued in 0105–0106. The CT/GB registers do not record its disappearance as an event; this is a catalogue gap, not a recorded control removal. (CT-18 separately returns NO for control disappearance in 0104–0106.)

## Tier 3 — Late-emerging primitives (observed ≤3/6)

GP-27 (2/6), GP-38 (2/6), GP-40 (2/6), GP-41 (1/6), GP-42 (2/6), GP-43 (2/6), and the explicit record-prepares/act-enacts form of GP-28 (2/6).

**Population statement:** every Tier 3 primitive first appears at or after the standalone act (0105), except GP-41 (0106 only). The late tier correlates with two recorded structural changes: the standalone act artefact (0105) and the programme-terminal position of 0106. Correlation is recorded; causation is not asserted.

## Formation observation

Primitive formation is strictly progressive: no Tier 3 primitive precedes its enabling Tier 1/2 counterparts in the record, and the first-appearance sequence recorded in D3 §4 is reproduced exactly at primitive granularity.

---

# 5. Dependency Assessment

Observed presupposition relations, recorded descriptively. "X ← Y" reads: X presupposes Y (X's recorded operation is uncheckable unless Y has been exercised).

## 5.1 Core dependency spine

```mermaid
graph TD
    R[Recording primitives<br/>GP-01 02 03 06 07 09 10] --> V[Verification primitives<br/>GP-17 18 19 20 21 22 24 25 26]
    V --> G[Gating primitives<br/>GP-11 12 13 14 16]
    G --> D[Determination primitives<br/>GP-28 29 30]
    D --> T[Traceability primitives<br/>GP-31 32 33 34 35 36 37 39]
    T --> R2[Next-cycle Recording<br/>GP-09 25 36 re-enter Recording]
    R2 -.-> R
```

The record exhibits a cycle: recording enables verification; verification enables gating; gating enables determination; determination produces traceability records; traceability records become the recorded state that the next cycle's recording and verification primitives consume (pre-anchored boundaries, precedent anchors, consumed baselines).

## 5.2 Named dependencies

| Primitive | Presupposes | Basis (observed) |
|---|---|---|
| GP-11 stage gates | GP-02, GP-03, GP-09 | A gate is only checkable if the verification artefact is role-declared, locator-anchored, and its gaps/drifts recorded |
| GP-12 input verification | GP-02, GP-09 | Input tables verify against role-declared artefacts; drifts against named inputs are recorded with resolution rules (GB-0104-13…16) |
| GP-13 draft-provenance verification | GP-14, GP-16 | Provenance is meaningful only because drafting and status change are otherwise excluded from the executor (GB-0102-09; GB-0102-14) |
| GP-18 fidelity verification | GP-07, GP-08 | Fidelity is checkable only because upstream positions and their strength are recorded in registers (MD-2/MD-3 findings depend on recorded leanings) |
| GP-20 silent-divergence detection | GP-18, GP-08 | Divergence is detectable only against recorded upstream positions; the finding classes (silent demotion, latent inconsistency) cite recorded leanings (GB-0103-21; GB-0104-32) |
| GP-21/22/24 post-mutation verification | GP-45 minimal-diff discipline | Structural checks (numbering, duplicates, cross-refs) presuppose lettered-insertion mutation (GB-0103-30→32; GB-0105-37→39) |
| GP-23 second sweep | GP-22 | The second sweep re-verifies the same marker set established by the first (GB-0102-32 vs GB-0102-24) |
| GP-25 pre-anchored boundary verification | GP-33, GP-34 | Point-for-point verification consumes boundary and handoff claims recorded by predecessor acts/records (GB-0103-10; GB-0104-18) |
| GP-27 zero-drift recording | GP-09 | Absence-of-drift is recordable only against the drift-class vocabulary GP-09 established (GB-0105-15 inverse-relates to GB-0104-14/15) |
| GP-28/15 determination and effect gating | GP-14, GP-16 | Effects-gated-on-act presupposes preparation-without-mutation and status invariance (GB-0101-24…26) |
| GP-29/30 determination recording | GP-31, GP-32 | The determination's consideration basis is the tiered input enumeration and consumed baseline (GB-0105-59→68/69) |
| GP-37 per-section consumption mapping | GP-18, GP-03 | Section-level mapping is checkable only against locator-anchored fidelity verification (GB-0103-43) |
| GP-38 verdict non-duplication | GP-26 | Citing-not-reissuing verdicts presupposes a standardised verdict scale to cite (GB-0105-53; RC §9 "The PASS verdict already exists") |
| GP-36 precedent anchoring | GP-30, GP-31 | Precedent lists cite predecessor acts and their traceability chains (GB-0102-41 → GB-0106-60) |
| GP-40/41 programme dispositions | GP-29, GP-30 | Programme-effect and closure dispositions are act-form determinations (GB-0105-62; GB-0106-89) |
| GP-43 governance-domain layering | GP-32 | The dual-layer baseline extends the consumed-baseline primitive over a new domain (GB-0105-69) |
| GP-42 cross-trail invocation | GP-36 | Invoking cross-trail patterns presupposes accumulated precedent anchoring (GB-0105-29 → GB-0106-45) |

## 5.3 Dependency observations (recorded, not evaluated)

1. **No primitive is observed operating without recording primitives upstream of it.** Every V, G, D, and T member's recorded operation cites recorded state (GP-01/02/03/09 family).
2. **The verification cluster is the largest consumer.** Ten of the seventeen named dependencies terminate in V-cluster primitives.
3. **Determination primitives are the most presupposed-upon.** GP-29/30 sit downstream of every gate and verification in the spine and upstream of all traceability output.
4. **Traceability primitives close the loop.** GP-25, GP-36 and GP-43 consume predecessor-cycle traceability output, which is the observed mechanism by which the primitive set propagates across trails without any trail inventing its baseline from scratch.
5. **Two primitives are observed with no recorded dependencies:** GP-06 (rejection recording) and GP-44 (commissioned review structure) operate at trail entry, before other primitives have exercised. They are entry-point primitives in the record.

---

# 6. Primitive-to-Pattern Traceability

Coverage check: every D3 pattern family maps to at least one extracted primitive, and every primitive traces to at least one family.

| D3 family | Primitives extracted |
|---|---|
| P-1 Shared-understanding-first | GP-01, 02, 06, 07, 08 |
| P-2 Evidence-gated progression | GP-01, 11, 12, 13, 14, 15, 16 |
| P-3 Review-as-challenge | GP-03, 17, 18, 19, 20, 26, 44 |
| P-4 Classed amendments w/ dual verification | GP-22, 23, 24, 45 |
| P-5 Structural verification after mutation | GP-21, 45 |
| P-6 Baseline re-validation / consume-not-re-litigate | GP-24, 25, 34, 35 |
| P-7 Preparation/enactment separation | GP-14, 16, 28 |
| P-8 Traceability chains | GP-29, 30, 31, 32, 33, 37 |
| P-9 Accumulating precedent anchoring | GP-36, 42 |
| P-10 Open-question governance | GP-07, 39 |
| P-11 Drift detection and recording | GP-09, 27 |
| P-12 Programme-level emergence | GP-40, 41 |
| P-13 Discipline records and evidence honesty | GP-03, 05, 10, 38 |
| P-14 Governance-of-governance reflexivity | GP-43 |

**Coverage:** 14/14 families covered; 44/44 primitives traced. No orphan primitives, no uncovered families.

---

# 7. Boundary Compliance

- Candidate primitives identified via grouping, clustering, extraction, frequency assessment and dependency assessment only.
- No governance standard defined. No governance lifecycle model defined. No taxonomy defined — the five clusters are a descriptive presentation device for this document, not an artefact taxonomy, review taxonomy, or classification scheme. No authority model defined — determination primitives (GP-28…30, GP-40/41) are recorded as observed mechanisms without defining authority structure, roles, or powers. No governance ADR recommended.
- Primitive candidacy is not standardisation candidacy; necessity, essentiality and selection among primitives are explicitly later-stage work.
- Dependencies are observed presuppositions within the record; no design or layering requirement is asserted.
- No evidence artefact was modified; all citations are read-only references carried from the six FM-M4 evidence reviews via D3.
- ECOS records, `docs/adr/` and all ECOS history untouched; FM-M4 state confined to `.fugue/state/fm-m4/` per the standing override.

---

```text
FM-M4
STATE = OPEN

Stage:
D4 Governance Primitives Analysis COMPLETE

Deliverable:
fm-m4-governance-primitives-analysis.md (this document)

Output:
44 candidate primitives in 5 descriptive clusters;
25 universal (6/6), 13 recurring (4-5/6), 6 late-emerging (<=3/6)
plus 1 form variant (GP-28 explicit split, 2/6);
17 named dependency relations; 14/14 pattern families covered.

Next:
Awaiting authority direction (D5+ per Programme Record §8 — candidate
governance model, gap analysis, skill assessment, ADR recommendation —
or user-defined next stage). No model, taxonomy, authority, or
standards conclusion is drawn until directed.
```

---

End of Governance Primitives Analysis