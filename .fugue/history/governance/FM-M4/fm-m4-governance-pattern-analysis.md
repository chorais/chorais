# FM-M4 Governance Pattern Analysis (D3)
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Cross-Trail Pattern Analysis (D3) |
| Subject | Governance patterns observed across the ADR-0101…ADR-0106 evidence population |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | D3 Governance Pattern Analysis |
| Classification | Constitutional |
| Discipline | Observed patterns and population-level evidence only — no standards, no lifecycle model, no review taxonomy, no authority model, no governance ADR recommendations |

---

# 1. Method

- **Population.** n = 6 evidence trails (ADR-0101 through ADR-0106), reconstructed chronologically in the six per-trail evidence reviews. The population is the complete planned ADR series of the Plugin Architecture Programme; it is a single-programme population (see Risk R1 of the Programme Record — evidence bias — carried forward, not resolved here).
- **Synthesis inputs.** The six behaviour catalogues (358 catalogued behaviours: GB-0101-01…31, GB-0102-01…42, GB-0103-01…48, GB-0104-01…71, GB-0105-01…74, GB-0106-01…92), the six trail-irregularity inventories, and the CT-01…CT-26 cross-trail encounter registers. No new evidence was read for this analysis; every citation below is copied from the six review documents.
- **What a "pattern" is here.** A pattern is a **named observation** supported by per-trail catalogue entries or recorded facts, with a stated population frequency. Patterns are *not* evaluated for necessity, essentiality, or standardisation candidacy; they are *not* asserted as a lifecycle, taxonomy, or model. Whether any pattern should become a standard is exclusively later-stage work.
- **Frequency discipline.** Every frequency claim is stated against the catalogue-encounter basis ("catalogued in X of 6 trails"). Where a behaviour was observed in a trail reconstruction but not catalogued as a GB entry, that is stated explicitly rather than counted.
- **Hypothesis ceiling.** EH-01…EH-07 remain "supported in trail" / "not encountered" statuses. This document reports their population distribution and stops there. No hypothesis is declared proven.
- **Non-goals honoured.** No governance standard, governance lifecycle model, review taxonomy, authority model, or governance ADR recommendation is defined in this document.

---

# 2. Population Summary

| Trail | Catalogued behaviours | Amendment count (material + clarification) | Amendment line delta | Phases |
|---|---|---|---|---|
| ADR-0101 | 31 | 15 (split not classed this trail) | not carried in the six reviews | 7 (incl. dedicated Final-Validation phase) |
| ADR-0102 | 42 | 12 | +192 (on 1,114) | 6 (Phase 0 + 5) |
| ADR-0103 | 48 | 13 | +475 (on 1,016) | 6 |
| ADR-0104 | 71 | 15 (5 + 10) | +526 (on 943) | 6 |
| ADR-0105 | 74 | 13 (5 + 8) | +380 (on 777) | 6 |
| ADR-0106 | 92 | 10 (5 + 5) | +262 (on 1,280) | 6 |
| **Total** | **358** | **78** | — | — |

Behaviour-catalogue size grows monotonically across the series (31 → 92). The growth is partly behavioural deepening and partly new behaviour classes appearing per trail (recorded per pattern below); separating those two contributions is later-stage work.

---

# 3. Observed Governance Patterns

Each pattern: name, description, per-trail evidence (GB-IDs and recorded facts, cited as stored in the six reviews), population frequency.

## P-1 Shared-Understanding-First Consensus Formation

A pre-ADR shared-understanding (SU) artefact precedes every ADR. Each SU self-declares its role ("Pre-ADR / Non-ratified / Authority-discussion output"), records rejected positions with dispositions, labels position strength ("current understanding / leaning / direction" rather than decisions), records managed uncertainty (deferred-question and open-question registers), and sequences itself ("Ready for: …") into the next stage.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| SU precedes decision artefact | GB-0101-02 | GB-0102-02 | GB-0103-02 | GB-0104-02 | GB-0105-02 | GB-0106-02 | 6/6 |
| Artefact-role declaration | GB-0101-01 | GB-0102-01 | GB-0103-01 | GB-0104-01 | GB-0105-01 | GB-0106-01 | 6/6 |
| Rejection recording | GB-0101-03 | GB-0102-03 | GB-0103-03 | GB-0104-03 | GB-0105-03 | GB-0106-11 | 6/6 |
| Position-strength labelling | not catalogued | not catalogued | GB-0103-05 | GB-0104-06 | GB-0105-06 | GB-0106-06 | 4/6 catalogued |
| Managed uncertainty (DQ/OQ registers) | GB-0101-04 | not catalogued (PD-1/OQ-1 handling at GB-0102-04) | GB-0103-04 | GB-0104-09 | GB-0105-09 | GB-0106-12 | 5/6 catalogued |
| Discussion sequencing | not catalogued | not catalogued | observed in reconstruction, not catalogued | GB-0104-10 | GB-0105-10 | GB-0106-13 | 3/6 catalogued |

**Population statement:** shared-understanding-first consensus formation is observed in 6 of 6 trails; its labelled-leaning and sequencing sub-behaviours are catalogued progressively from ADR-0103 onward.

## P-2 Evidence-Gated Lifecycle Progression

Progression between lifecycle stages is gated on recorded verification, not on intent. Gates observed: evidence-readiness gate before drafting (0101 form), formal acceptance gate before drafting (0102 onward), commission input verification, draft-provenance verification, preparation-without-mutation at the ratification gate, and effects gated on the authority act.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Acceptance gate before drafting | absent (drafting-commissioning gap, irregularity 2) | GB-0102-05 | GB-0103-07 | GB-0104-12 | GB-0105-13 | GB-0106-16 | 5/6 |
| Commission input verification (enumerated) | analogue: evidence-preparation review (Phase 1) | GB-0102-06 | GB-0103-08 | GB-0104-13 (ten ADRs + drift classes) | GB-0105-14 (eleven ADRs) | GB-0106-20 | 5/6 (+0101 analogue) |
| Draft-provenance verification | not catalogued (gap recorded instead) | GB-0102-14 | GB-0103-17 | GB-0104-26 | GB-0105-28 | GB-0106-30 | 5/6 |
| Preparation-without-mutation | GB-0101-25 | GB-0102-31 | GB-0103-37 | GB-0104-55 | GB-0105-46 | GB-0106-59 | 6/6 |
| Effects gated on the authority act | GB-0101-26 | GB-0102-33 | GB-0103-40 | GB-0104-61 | GB-0105-54 | GB-0106-70 | 6/6 |
| Evidence-readiness gate before drafting | GB-0101-09 | superseded by acceptance gate | — | — | — | — | 1/6 (0101 form) |

**Population statement:** every stage transition in every trail is recorded as gated on a verification artefact. The gate set is not uniform (0101 differs at the drafting boundary), but the *gating principle* is observed in 6/6 trails.

## P-3 Review-as-Challenge

Reviews are adversarial verification acts, not approvals: they surface omissions, silent divergences, and baseline conflicts with classed findings, verify the estate freshly with line-verified citations and negative evidence, and return verdicts on a standardised scale with explicit reasoning.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Review-as-challenge with classed findings | GB-0101-17 (15 findings) | GB-0102-16 | GB-0103-20 | GB-0104-31 | GB-0105-29/32 | GB-0106-37 | 6/6 |
| Fresh estate verification w/ line-verified citations | GB-0101-15 | GB-0102-19 | GB-0103-25 | GB-0104-34 | GB-0105-33 | GB-0106-34 | 6/6 |
| Silent-divergence / authority-drift detection | absent (the 0101 challenge event was amendment non-application) | GB-0102-17 (B-2) | GB-0103-21 (MD-2) | GB-0104-32 (MD-4, latent-inconsistency class) | GB-0105-31 (E-4, MD-1) | GB-0106-35/38/39/40 | 5/6 |
| Standardised verdict/readiness scale with explicit reasoning | GB-0101-14 | GB-0102-23 | GB-0103-29 | GB-0104-41 (incl. counterfactual trigger statement) | GB-0105-56 + GB-0105-53 (verdict non-duplication) | GB-0106-71 + GB-0106-77 | 6/6 |
| Independent second sweep at the ratification gate | not catalogued | GB-0102-32 | GB-0103-38 | GB-0104-57 | GB-0105-51 | GB-0106-66 | 5/6 |
| Review-without-mutation | GB-0101-18 | GB-0102-22 | GB-0103-28 | GB-0104-50 (Annex B constraint-compliance) | not catalogued | GB-0106-46 | 5/6 catalogued |

**Population statement:** review-as-challenge is observed in 6/6 trails. The challenge *targets* widen across the series: draft fidelity (0101) → authority drift (0102–0103) → ratified-baseline latent inconsistency (0104) → estate governance-domain silence (0105–0106).

## P-4 Classed Amendment Packages with Dual Verification

Amendments are lettered, classified (ratification-material vs clarification), individually located, and verified twice: once in the amendment review, once by an independent sweep at the ratification gate.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Lettered/classed amendment packages | GB-0101-21/22 (A-1…A-15) | GB-0102-24 | GB-0103-30/31 | GB-0104-44 (5+10) | GB-0105-35/37 (5+8) | GB-0106-49/50 (5+5) | 6/6 |
| Dual verification (AM review + independent gate sweep) | formative variant: GB-0101-21 caught full non-application; re-application separately authorised (GB-0101-22) | GB-0102-32 | GB-0103-38 | GB-0104-57 | GB-0105-51 | GB-0106-66 | 5/6 + 0101 formative variant |
| Amendment non-application event | occurred (Phase 5b; caught by GB-0101-21) | CT-04: NO | CT-04: NO | CT-04: NO | CT-04: NO | CT-04: NO | 1/6, never recurred |
| Baseline re-validation after mutation | GB-0101-23 | GB-0102-27 | GB-0103-33 | GB-0104-53 (tabulated per-ADR) | GB-0105-44 | GB-0106-56 | 6/6 |

**Population statement:** classed first-class amendment treatment is observed in 6/6 trails. The single non-application event (0101 Phase 5b) is the trail series' most significant quality event; the verification mechanism caught it, and the dual-verification shape present in 0102–0106 is consistent with a response to that event. *Consistency-of-response is an observation; causal attribution is not asserted.*

## P-5 Structural Verification After Mutation

Every mutation of a governed artefact is followed by a recorded structural verification set.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Structural verification after mutation | GB-0101-22 (locator-verified minimal diff) | GB-0102-25/26 (leftover check; core-invariance P-1…P-5) | GB-0103-32 (duplicates, numbering, cross-refs, OQ coherence) | GB-0104-47/48 (two-phase validation; enumerated consistency checks) | GB-0105-39/40/41 (grep-based presence; contradiction sweep; inter-amendment coherence) | GB-0106-51/53 (residual-contradiction grep; byte-level style fidelity) | 6/6 |
| Open-question register invariance under mutation | not catalogued | not catalogued | AM L98 (observed, not catalogued) | AM L134 (observed, not catalogued) | GB-0105-42 | GB-0106-54 | 2/6 catalogued + 2/6 observed |

**Population statement:** post-mutation structural verification is observed in 6/6 trails with a visibly deepening verification set per trail (locator checks → leftover grep → enumerated structural set → staged two-phase validation → contradiction sweeps and register invariance → byte-level fidelity).

## P-6 Baseline Re-Validation and Consume-Not-Re-Litigate

Ratified decisions are consumed, not re-opened. Successor ADRs verify predecessor-pre-anchored boundaries point-for-point, ratification records carry consume-not-re-litigate rules, and per-successor handoff tables record what each successor receives.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Consume-not-re-litigate successor rule | GB-0101-28 | GB-0102-37 | GB-0103-44 | GB-0104-66 | not catalogued | not catalogued | 4/6 catalogued |
| Pre-anchored boundary consumption (point-for-point) | n/a (first ADR) | n/a | GB-0103-10 (1 predecessor) | GB-0104-18 (3 predecessors) | GB-0105-17 (4) | GB-0106-22 (5, shall-not-reduce form) | 4/6 (0103–0106), depth grows 1→3→4→5 |
| Per-successor handoff tables | not catalogued | GB-0102-40 | GB-0103-47 | GB-0104-69 | GB-0105-73 | GB-0106-76/84 | 5/6 (0102–0106) |

**Population statement:** baseline-first consumption behaviour is observed from the second trail onward and deepens monotonically; the consume-not-re-litigate rule is explicitly catalogued in 0101–0104 and not catalogued (not absent) in 0105–0106.

## P-7 Preparation/Enactment Separation

The executor prepares; the authority acts. Drafts are authority-supplied, never executor-drafted; status remains invariant until the act; ratification-checklist preparation occurs without mutation; post-ratification effects execute only under act authorisation.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Drafting-provenance separation (executor does not draft) | inverse observed: drafting-commissioning gap (irregularity 2) | GB-0102-09 | GB-0103-12 | GB-0104-21 | GB-0105-25 | GB-0106-16/29 | 5/6 |
| Status invariance until act | GB-0101-26/30 | GB-0102-30/33 | GB-0103-36 | GB-0104-54 | GB-0105-38 | GB-0106-57 (AM L8, L183) | 6/6 |
| Determination preparation/enactment split (record prepares, act enacts) | not observed (act embedded in record) | not observed | not observed | not observed | GB-0105-67 | GB-0106-72 | 2/6 (0105–0106) |

**Population statement:** preparation/enactment separation is observed in 6/6 trails at the status/effect level; the explicit determination-prepared-in-record/enacted-in-act division appears only with the standalone act (0105–0106).

## P-8 Traceability Chains in Authority Records

Every ratification record enumerates its inputs in tiers (artefacts under review, governing reviews, commission, supporting inputs, predecessor acts), records the consumed baseline with per-ADR consumption loci, and records ownership, explicit non-ownership, and handoffs.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Full traceability chain in the authority record | GB-0101-27 | GB-0102-35 | GB-0103-42 | GB-0104-63 (ten-ADR baseline w/ loci) | GB-0105-68 (evidence tier D1–D7; four acts) | GB-0106-74 (five-act depth; programme record) | 6/6, deepening |
| Per-section upstream-consumption mapping | not catalogued | not catalogued | GB-0103-43 | CT-13: YES (RR §15A) | CT-13: YES (RR §3) | CT-13: YES (RR §3, fourteen positions) | 4/6 (0103–0106) |
| Boundary recording (owns / does not own) | GB-0101-31 | GB-0102-39 | GB-0103-46 | GB-0104-68 (+ "separately preserved positions" subsection) | GB-0105-61/70/71 | GB-0106-76 | 6/6 |

**Population statement:** authority-record traceability is observed in 6/6 trails and accumulates monotonically (baseline list 0101-era → nine ADRs (0103) → ten (0104) → dual-layer estate+programme with evidence tier (0105) → five-act depth plus programme record (0106)).

## P-9 Accumulating Precedent Anchoring

Artefacts cite predecessor-trail artefacts as precedent, and the precedent lists grow each trail. From 0105 the invocation of cross-trail patterns becomes a review method in itself.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Precedent anchoring | not catalogued (first trail) | GB-0102-41 | GB-0103-39 | GB-0104-56 | GB-0105-48 | GB-0106-60 (five predecessor checklists) | 5/6 (0102–0106) |
| Precedent citation inside review findings | — | DR L79 | GB-0103-21 (MD-2 cites ADR-0102 A-2/PD-1) | GB-0104-33 | GB-0105-29 | GB-0106-45 (DR L85, L173, L264) | 4/6 (0103–0106) |

**Population statement:** precedent anchoring appears from the second trail and grows monotonically; by 0105–0106 the review method routinely reaches across the whole ADR series (e.g. "every ADR from 0103 onward required it", DR L264).

## P-10 Open-Question Governance

Open questions are carried as managed registers: formed in the SU, transported into the ADR, verified coherent after mutation, preserved undeclared by ratification, and handed to successors or programme-level review.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| OQ register treatment (formed, carried, deferred explicitly) | GB-0101-04/29 | GB-0102-04/38 | GB-0103-04/45 | GB-0104-09/67 | GB-0105-09/08 | GB-0106-12/39 | 6/6 |
| OQ register invariance under amendment | — | — | AM L98 | AM L134 | GB-0105-42 | GB-0106-54 | 2/6 catalogued + 2/6 observed |
| OQ handoff into programme-level review | — | — | — | — | GB-0105-20 (CR §11) | GB-0106-26/78/88 | 2/6 (0105–0106) |

**Population statement:** open-question governance behaviour is observed in 6/6 trails; the destination of unresolved questions extends from successor ADRs (0101–0104) to programme-level review activities (0105–0106).

## P-11 Drift Detection and Recording

Every drift or irregularity encountered is recorded with a disposition or resolution rule — never silently fixed, never invented around. Drift classes observed across the population are inventoried in §5.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Identifier-gap recording (no ID invented) | GB-0101-13 | GB-0102-11 | GB-0103-14 | GB-0104-11 | GB-0105-11 | AC (sixth consecutive) | 6/6 |
| Drift recorded with explicit resolution rules | — | — | — | GB-0104-14/15/16 | GB-0105-12 | — | 2/6 (0104–0105) |
| Zero-drift cycle recorded as an explicit verification result | — | — | — | — | GB-0105-15 | irregularity 3 (no-drift posture) | 2/6 (0105–0106) |

**Population statement:** drift recording is observed in 6/6 trails; its form matures from gap-recording (0101–0103) to resolution-rule recording (0104–0105) to explicit zero-drift verification results (0105–0106).

## P-12 Programme-Level Governance Emergence

Governance concern extends above the single ADR: programme records pre-date drafting; commissions verify against predecessor *acts* as their authority basis; acts declare programme effects and designate next artefacts; and in the final trail the act performs programme closure.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Programme structuring / programme record before drafting | GB-0101-10 | programme record inherited | inherited | inherited | inherited | GB-0106-18 (final planned ADR) | present throughout; catalogued at 0101/0106 |
| Predecessor-act authority basis for commissions | — (no predecessor acts) | implicit | GB-0103 (two acts) | GB-0104-11 (three acts) | GB-0105-11 (four acts) | GB-0106-17 (five acts + commit verification) | deepening 0103→0106 |
| Programme-effect declaration / next-artefact designation in the act | — | — | — | — | GB-0105-62 | GB-0106-87 (completion), GB-0106-88 (activity routing) | 2/6 (0105–0106) |
| Programme closure performed as an authority act | — | — | — | — | — | GB-0106-89 (act §16) | 1/6 (0106) |
| Programme-level directive preserved outside ADR scope | — | — | — | — | GB-0105-20 | GB-0106-26 | 2/6 (0105–0106) |

**Population statement:** programme-level governance behaviours are observable in every trail (programme record, cross-ADR boundaries) but the act-level programme dispositions appear only in the last two trails and culminate in 0106's closure-by-act.

## P-13 Discipline Records and Evidence Honesty

Artefacts declare their own discipline (what was and was not done), label evidence provenance and evidence class, declare out-of-scope observations untouched, and avoid duplicating verdicts across artefacts.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Discipline record declared in artefacts | not catalogued | GB-0102-42 | GB-0103-48 | GB-0104-71 | GB-0105-57 | GB-0106-28/58 | 5/6 (0102–0106) |
| Evidence-class / evidence-provenance labelling | GB-0101-06/08 | — | — | GB-0104-28/29/30 | GB-0105-47 (encoding caveat) | GB-0106-31 | 4/6 catalogued, non-uniform form |
| Out-of-scope declarations (unrelated state recorded, untouched) | — | irregularity 5 | irregularity 5 | GB-0104-51 | irregularity 5 | GB-0106-31/68 | 5/6 (0102–0106) |
| Verdict non-duplication across lifecycle artefacts | — | — | — | — | GB-0105-53 | GB-0106-77 | 2/6 (0105–0106) |

**Population statement:** discipline-record and evidence-honesty behaviours are observed across the population with trail-local form variation; they are catalogued consistently from 0102 onward.

## P-14 Governance-of-Governance Reflexivity

Late-series trails treat governance itself as a managed architectural concern: SUs reserve future-governance surfaces, the ADR layer consumes prior governance-domain ADRs, and routing points to governance reviews rather than successor ADRs.

| Component | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Frequency |
|---|---|---|---|---|---|---|---|
| Future-governance surface reservation in the SU | — | — | GB-0103-06 | GB-0104-08 | GB-0105-08 | — | 3/6 (0103–0105) |
| Governance-domain ADR consumption (dual-layer baseline) | — | — | — | — | GB-0105-69 (E-4: thirteen ADRs) | GB-0106-74/§19B (six surface groups) | 2/6 (0105–0106) |
| Routing to governance review rather than successor ADR | — | — | — | — | — | GB-0106-78 (RR §9; A-10 blocks-field) | 1/6 (0106) |

**Population statement:** reflexivity behaviours appear only in the second half of the series and are the least-frequent pattern family in the population.

---

# 4. Pattern-Formation Observation

Patterns do not appear fully formed; they appear progressively and deepen. First-appearance table (first trail in which the behaviour is catalogued or recorded):

| Behaviour / control | First appears | Notes on deepening |
|---|---|---|
| Evidence-readiness gate | 0101 (GB-0101-09) | superseded by acceptance gate from 0102 |
| Amendment verification sweep | 0101 (GB-0101-21) | caught the non-application event; dual-sweep form from 0102 |
| Acceptance gate before drafting | 0102 (GB-0102-05) | recurs 0102–0106 unchanged in principle |
| Silent-divergence detection | 0102 (GB-0102-17) | widens: SU leaning (0103) → ratified-baseline latent inconsistency (0104) → estate governance silence (0105–0106) |
| Independent ratification-gate sweep | 0102 (GB-0102-32) | recurs every trail thereafter |
| Precedent anchoring | 0102 (GB-0102-41) | grows to five-predecessor lists by 0106 |
| Per-section consumption mapping | 0103 (GB-0103-43) | recurs 0103–0106 |
| Pre-anchored boundary verification | 0103 (GB-0103-10) | depth grows 1→3→4→5 predecessors |
| Evidence-honesty labelling | 0104 (GB-0104-28/29/30) | recurs as scope notes in 0105–0106 |
| Latent-inconsistency finding class | 0104 (GB-0104-32) | distinct from silent divergence; recurs 0106 (GB-0106-38) |
| Standalone authority act | 0105 (GB-0105-58) | recurs 0106 (GB-0106-80) |
| Determination preparation/enactment split | 0105 (GB-0105-67) | recurs 0106 (GB-0106-72) |
| Verdict non-duplication | 0105 (GB-0105-53) | recurs 0106 (GB-0106-77) |
| Cross-trail pattern invocation as review method | 0105 (GB-0105-29) | recurs 0106 (GB-0106-45) |
| Programme-completion determination / closure by act | 0106 (GB-0106-87/89) | terminal-trail-only in this population |

No catalogued control disappears across the series. CT-18 returns NO in every trail in which it was asked (0104, 0105, 0106); controls change form (preconditions prose → tabled checklist, 0104) or specialise (verdict non-duplication, 0105–0106) rather than vanish.

---

# 5. Drift-Class Inventory

Factual inventory of drift and irregularity classes observed across the population, with first appearance, recurrence, and recorded disposition. Dispositions are as recorded in the evidence; they are not evaluated.

| # | Drift / irregularity class | First appearance | Recurrence | Recorded disposition |
|---|---|---|---|---|
| 1 | Amendment non-application (amendments believed applied but absent) | 0101 Phase 5b | Never recurred (CT-04 NO ×5) | Caught by verification sweep; application re-authorised as a separate act |
| 2 | Commission identifier absence (chat-direction, no AD- ID) | 0101 | 6/6 trails | Recorded each time; no ID invented. Commission-stage-specific — ratification acts do carry disposition IDs |
| 3 | Drafting-phase commissioning gap | 0101 | Corrected from 0102 (CT-01 YES ×5); but 0106 has no commission-record *artefact* (acceptance record substitutes; RR cites "Commission Record" without a filed path) | Recorded; corrected in later trails by commission/acceptance records |
| 4 | Version-control exposure (ADR untracked through cycle) | 0101 | Partially resolved within programme (predecessors git-tracked from 0103 onward); commit authorised within act from 0102 | Recorded by reviews; commit governance varied (0101 pending vs 0102–0106 in-act) |
| 5 | Upstream status irregularity (ADR-0006 "Proposed") | 0101 | 0104 (RC-5, recurring non-blocking); 0105 (as relationship gap MD-9, resolved by A-11) | Triaged as separate programme business; never silently fixed |
| 6 | Ratification act embedded in record (no standalone act file) | 0101 | 0102–0104 same shape; standalone act appears 0105–0106 only | Recorded as structural variation (Evidence Inventory §4.9) |
| 7 | Silent authority divergence (SU position drift) | 0102 (B-2) | 0103 (MD-2), 0104 (MD-4 latent-inconsistency variant), 0105 (MD-1 silent non-recording), 0106 (MD-6 SU-OQ silent omission) | Each resolved by amendment with explicit acknowledgement and recorded rationale/destination |
| 8 | Estate substrate-less posture / estate silence | 0102 (C-1, C-5) | 0103 (zero-match greps), 0104 (FB-3 genuine conflict), 0105 (E-4, thirteen governance-domain ADRs), 0106 (six surface groups) | Recorded with negative evidence; addressed per trail; "architecture-first, estate-later" posture persists throughout |
| 9 | Filename drift (commission names ≠ on-disk filenames) | 0104 (GB-0104-14) | Zero-drift recorded in 0105; no-drift posture in 0106 | Resolution rule: on-disk artefacts govern |
| 10 | Topic-numbering drift (programme ordinal vs evidence-topic numbering) | 0104 (GB-0104-15) | Zero-drift 0105; consistent 0106 | Causal inference recorded (Inferred); consumption rule stated |
| 11 | Named-but-absent inputs | 0104 (GB-0104-16) | Not recurred | Consume-at declarations to exact locations |
| 12 | Authority-basis staleness (commission cites pre-enactment state) | 0105 (GB-0105-12) | Did not recur in 0106 (commit verification instead — the inverse posture) | Precedence resolution: enacted act supersedes; recorded, not a blocker |
| 13 | Unrelated out-of-scope working-tree state | 0102 (`image.png`) | 0103/0104 (`session_logs`), 0105, 0106 (evidence-honesty scope notes) | Recorded as out of scope, untouched, at up to two lifecycle stages per trail |

---

# 6. Lifecycle Variation Inventory

Factual per-trail variation in artefact sets and stage structure. This is an inventory, not a lifecycle model.

| Property | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 |
|---|---|---|---|---|---|---|
| Phase structure | 7 phases (incl. dedicated Final-Validation phase) | Phase 0 + 5 | Phase 0 + 5 | Phase 0 + 5 | Phase 0 + 5 | Phase 0 + 5 |
| Commission/acceptance record at drafting | Absent (gap recorded) | Commission record | Commission record | Commission record | Commission record | Acceptance record only (no commission-record artefact filed) |
| Anticipated pipeline names "Final validation" | (had a dedicated commissioned final-validation review) | Yes | Yes | Yes | Yes | Yes (AC §11) |
| Separately commissioned final-validation review executed | Yes | No | No | No | No | No (fifth consecutive non-execution) |
| Amendment review role | Distinct from validation | "Post-Amendment Validation" | Combined application+validation recorded | Two-phase (Application / Verification) | Combined w/ structural grep | Authority-directed application |
| Authority act form | Embedded in ratification record | Embedded | Embedded | Embedded | Standalone file | Standalone file (extended: programme closure §16) |
| Commit governance | Pending post-act | Authorised within act | Authorised within act | Authorised within act | Authorised within act (single ratification commit) | Authorised within act |
| Programme posture | First ADR; programme record pre-drafting | Successor sequencing table | Per-successor handoffs | Per-successor handoffs; preserved positions | Programme-effect designation in act | Final planned ADR; completion determination; closure by act |

**Population statement:** the executed lifecycle is stable in shape from 0102 onward (Phase 0 + 5 phases, acceptance gate, classed amendments, dual verification, ratification package) with two structural variations: the act form changes at 0105 (standalone file), and the final trail (0106) extends the act into programme-closure disposition. One anticipated stage ("Final validation") is declared in every commission from 0102 onward and never executed as a distinct commissioned act after 0101.

---

# 7. Cross-Trail Irregularity Frequency Synthesis

| Irregularity | Frequency across 6 trails | Basis |
|---|---|---|
| Commission identifier absence | 6/6 | All six irregularity inventories |
| Anticipated "Final validation" not executed as distinct act | 5/6 (0102–0106) | CT-12/CT-15 registers; 0101 executed one |
| Commission-record artefact absent | 1/6 (0106) | 0106 irregularity 1 |
| Drafting-commissioning gap (0101 form) | 1/6 (0101), corrected thereafter | 0101 irregularity 2; CT-01 |
| Amendment non-application event | 1/6 (0101) | 0101 irregularity 6; CT-04 |
| Act embedded in ratification record (no standalone file) | 4/6 (0101–0104) | Evidence Inventory §4.9; CT-19 |
| Commit pending after act | 1/6 (0101) | 0102 irregularity 4 |
| ADR-0006 status labelling recurring | 3/6 (0101, 0104, 0105) | Trail irregularities 4/5 in those trails |
| Estate substrate-less / estate-silence findings | 6/6 (findings each trail; posture named in 0102–0103) | Trail irregularities; CT-10 |
| Unrelated out-of-scope state recorded | 5/6 (0102–0106) | Trail irregularities / GB-0106-31/68 |
| Authority-basis staleness drift | 1/6 (0105) | 0105 irregularity 2 |

---

# 8. Hypothesis Population Assessment

Population distribution of the Evidence Catalogue hypotheses across the six trails, as recorded in the six hypothesis-encounter records. **Ceiling: population evidence only. No hypothesis is asserted as proven, and no standardisation claim is made.**

| Hypothesis | 0101 | 0102 | 0103 | 0104 | 0105 | 0106 | Population |
|---|---|---|---|---|---|---|---|
| EH-01 Evidence Before Authority | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | Supported in 6 of 6 trails |
| EH-02 Independent Challenge Improves Governance | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | Supported in 6 of 6 trails |
| EH-03 Amendment Packages Are First-Class Artefacts | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | Supported in 6 of 6 trails |
| EH-04 Ratification Is Distinct From Draft Approval | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | Supported in 6 of 6 trails |
| EH-05 Open Questions Are Governance Assets | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | Supported in 6 of 6 trails |
| EH-06 Programme Governance Emerges Above ADR Governance | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | SUPPORTED IN TRAIL | Supported in 6 of 6 trails |
| EH-07 State Isolation Is A Governance Concern | NOT ENCOUNTERED | NOT ENCOUNTERED | NOT ENCOUNTERED | NOT ENCOUNTERED | NOT ENCOUNTERED | NOT ENCOUNTERED | Not encountered in 6 of 6 trails (all trails ECOS-internal) |

**Population caveat:** EH-07's absence is expected given the evidence base — all six trails are internal to a single ECOS programme with no cross-programme state isolation to exercise. Non-encounter here is not population-level disconfirmation; it is an out-of-scope signal for the current evidence set. Whether EH-07 requires evidence outside the ECOS programme is a later-stage determination.

---

# 9. Evidence Sufficiency for Pattern Analysis (self-assessment)

- The six trails provide 358 catalogued behaviours with path+locator citations, six irregularity inventories, and CT registers covering 26 cross-trail questions. Pattern claims in this document are each grounded in named GB-IDs or recorded trail facts.
- **Sufficient for:** naming observed patterns with frequencies; identifying first appearances; inventorying drift classes and lifecycle variation; reporting hypothesis population distribution.
- **Not sufficient for (and not attempted here):** necessity or essentiality claims for any pattern; causal attribution (e.g. that dual verification was adopted *because of* the 0101 non-application event — the temporal sequence is recorded, causation is not); generalisation beyond a single programme (Programme Record Risk R1); any standardisation, taxonomy, lifecycle, or authority conclusion.
- The population is one programme's complete ADR series, produced by one authority–executor pair over three working days (2026-10-26 → 2026-10-28 as recorded in the artefacts). Pattern durability across programmes, authorities, and time is untested by this evidence set.

---

# 10. Boundary Compliance

- Observed governance patterns and population-level evidence only. No governance standard defined. No governance lifecycle model defined. No review taxonomy defined. No authority model defined. No governance ADR proposed. No template catalogue produced. No skill assessment made.
- Hypotheses remain at "supported in trail" / "not encountered" status; population distribution is reported without proven claims.
- CT register items (CT-01…CT-26) are cited as recorded; none is evaluated here.
- No evidence artefact was modified; all citations are read-only references copied from the six FM-M4 evidence reviews.
- ECOS records, `docs/adr/` and all ECOS history untouched; FM-M4 state confined to `.fugue/state/fm-m4/` per the standing override.
- Evaluation of necessity, essentiality, and standardisation candidacy belongs to later FM-M4 stages per the Evidence → Analysis → Model → Recommendation discipline.

---

```text
FM-M4
STATE = OPEN

Stage:
D3 Governance Pattern Analysis COMPLETE

Deliverable:
fm-m4-governance-pattern-analysis.md (this document)

Population:
6 of 6 trails synthesised; 358 behaviours; 14 pattern families;
13 drift classes; EH-01…06 supported in 6/6, EH-07 not encountered in 6/6.

Next:
Awaiting authority direction (D4 Governance Primitives Analysis or
user-defined next stage). No lifecycle, taxonomy, authority, or
standards conclusion is drawn until directed (Programme Record §8).
```

---

End of Governance Pattern Analysis