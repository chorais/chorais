**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded. Families 1–25 are realised-but-unratified in the runtime; families 26–50 are proposed only. No vocabulary extension is implemented — extension occurs mechanically only upon Authority ratification of this registry, per RISK-01 Resolution Determination C and CONFIDENCE-FAMILY-REGISTRY-01.**

# LRV-CONFIDENCE-FAMILY-REGISTRY-01 — Confidence Family Registry Review

Commission: `AUTHORITY-ECOS-F-15-LRV-CONFIDENCE-FAMILY-REGISTRY-01` (filed verbatim at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`). Reviews families **1–25 (realised)** and **26–50 (proposed)** as a single bounded taxonomy under governance rule **CFR-R1**: every family shall provide Definition, Counterexample, Neighbour Families, Primary Discriminator and Example Assertion before acceptance. Supersedes the presentation pack `LRV-REGISTER-ACT-02-confidence-family-registry.md` (Parts A/B), which is preserved; the Authority's CFR-D3 seed is filed verbatim with the act and adopted unchanged.

Single organising axis of the whole registry: **the evidential posture of the source** — how the evidence was obtained or how the claim stands, never the domain of the subject matter.

---

## CFR-D1 — Registry Inventory

| Segment | Families | Provenance |
|---|---|---|
| Core (realised) | 1–25 | Realised in `lattice/internal/confidence` (`FamilyVocabulary`, bound-tested at exactly 25); every Authority-named seed family present; **ratification changes no code and no digest** |
| Extension (proposed) | 26–50 | Proposed in superseded pack Part B under Determination C (≤25 → ≤50); now under review as a single taxonomy |
| Execution-evidenced | 8 | Observed · Measured · Modelled · Inferred · Historical-Belief · Historical-Interpretation · Scientific-Model · Disputed (EX-SUN-R1 `f9ccae27…`; EX-P5 `f75d66f9…`; EX-P5 live leg adds Scientific-Consensus; EX-K1-R1 `a8c1ad81…`) |
| Ceiling | **50** | Fixed by Determination C; any further addition requires a new Authority act |

## CFR-D2 — Family Definitions with Example Assertions

Families 1–25 definitions are the realised definitions of record, adopted unchanged. Families 26–50 definitions are the Part B proposals under review. Example Assertion added per family (CFR-R1 fifth element). Estate-sourced examples marked with their assertion ids.

**Direct-Evidence (1–8):**

| # | Family | Definition | Example Assertion |
|---|---|---|---|
| 1 | Observed | Direct observation of what happens; records phenomena, never cause or mechanism | "The Sun rises in the east, arcs across the sky and sets in the west." (asrt-lrv-o1 posture) |
| 2 | Measured | Measurement records what is measured; not itself an explanation | "The solar spectrum shows dark absorption lines from which the surface composition is measured." (asrt-lrv-o2 posture) |
| 3 | Modelled | Output of an explicit model of the phenomenon | "The standard solar model yields the core density profile." |
| 4 | Inferred | Concluded from models or indirect evidence rather than directly observed | "The conditions of the Sun's core are inferred from the model rather than directly observed." (asrt-lrv-i1 posture) |
| 5 | Experimental | Controlled intervention designed to isolate a cause | "The controlled trial isolated the effect of the intervention." |
| 6 | Statistical | Aggregate distribution and correlation evidence | "The aggregate dataset shows a distribution shift across cohorts." |
| 7 | Simulated | Evidence from a simulation run of a system | "The simulation run of the orbital model reproduces the resonance." |
| 8 | Testimonial | First-hand witness account | "The witness reported the collision first-hand." |

**Historical (9–13):**

| # | Family | Definition | Example Assertion |
|---|---|---|---|
| 9 | Historical-Belief | Held as belief and acted upon by its holders; a truth model of its holders, not an observation | "The Sun is Ra, the solar deity and king of the gods." (asrt-lrv-b1) |
| 10 | Historical-Interpretation | Predictive or explanatory interpretation held historically, working from model or correlation rather than settled mechanism | "The Sun circles the Earth." (asrt-lrv-m1) |
| 11 | Historical-Record | Curated retrospective record or chronicle of events | "The chronicle records the comet's appearance." |
| 12 | Archaeological | Material remains and stratigraphy | "Stratigraphy places the settlement at layer four." |
| 13 | Textual | Canonical, literary or scriptural texts | "The canon prescribes the ritual ordering." |

**Tradition (14–18):**

| # | Family | Definition | Example Assertion |
|---|---|---|---|
| 14 | Theological | Systematic reasoning within a doctrine | "Doctrine holds that creation proceeds from the spoken word." |
| 15 | Mythological | Sacred or foundational narrative | "Ra crosses the sky in his barque by day and through the underworld by night." |
| 16 | Philosophical | Reasoned argument without empirical commitment | "Reasoned argument: change requires a persisting substratum." |
| 17 | Traditional | Transmitted practice or custom | "The custom prescribes the order of the harvest rite." |
| 18 | Prescriptive | Declared rule or instruction | "The instruction declares the observed rite." |

**Scientific (19–22):**

| # | Family | Definition | Example Assertion |
|---|---|---|---|
| 19 | Scientific-Model | A contemporary mechanistic scientific model | "The Standard Model describes three neutrino generations." |
| 20 | Scientific-Consensus | Settled, mechanism-bearing scientific knowledge | "The Sun is a star powered by hydrogen fusion." (asrt-lrv-k1 posture) |
| 21 | Theoretical | Theory-derived expectation not yet empirically settled | "General relativity predicts gravitational waves." (pre-detection posture) |
| 22 | Hypothesis | A provisional claim under test | "The hypothesis under test: the compound reduces mortality." |

**Posture (23–25):**

| # | Family | Definition | Example Assertion |
|---|---|---|---|
| 23 | Disputed | A recorded contradiction held visible without reconciliation | "The geocentric model asserts the Sun circles the Earth; modern astronomy asserts the Earth orbits the Sun." (asrt-lrv-c1) |
| 24 | Contested | Actively challenged within a dispute | "The classification is actively challenged in the ongoing dispute." |
| 25 | Governed | Established by governance decision of record | "Governance intake of record established the assertion's standing." |

**Extension (26–50, proposed):**

| # | Family | Definition | Example Assertion |
|---|---|---|---|
| 26 | Forensic | Case-specific physical-trace examination of remains, residues or scenes | "Trace examination of the scene identified the residue." |
| 27 | Epidemiological | Population-level distribution and correlation of conditions | "The outbreak cohort shows condition distribution by exposure." |
| 28 | Clinical | Systematic observation of patients under care or in trial | "Systematic observation during care recorded the treatment response." |
| 29 | Replication | Independent repetition of a previously reported result | "The independent repetition reproduced the reported effect." |
| 30 | Meta-Analytic | Formal synthesis across multiple independent studies | "Formal synthesis across the studies yields a pooled estimate." |
| 31 | Telemetry | Continuous remote instrumental stream evidence | "The continuous instrument stream recorded the oscillation." |
| 32 | Mathematical | Formal derivation from axioms or definitions | "The derivation from the axioms establishes the bound." |
| 33 | Analytic | Consequence-derivation within an accepted theory, without simulating the system | "Within the accepted theory, the consequence follows without simulation." |
| 34 | Genomic | Biomolecular sequence and molecular-characterisation evidence | "Sequencing characterises the molecular record of the sample." |
| 35 | Linguistic | Comparative language, cognate and etymological evidence | "Cognate comparison traces the etymology." |
| 36 | Iconographic | Pictorial, sculptural and depictive evidence | "The stele's depiction shows the rite." |
| 37 | Documentary | Contemporary transactional, administrative or epistolary documents | "The contemporaneous ledger records the transaction." |
| 38 | Legal | Statute, precedent and adjudicated findings | "Precedent establishes the adjudicated finding." |
| 39 | Oral-Tradition | Orally transmitted, generation-spanning testimony | "The generation-spanning oral transmission carries the account." |
| 40 | Hearsay | A second-hand report of another's account | "The report repeats another's account at a single remove." |
| 41 | Anecdotal | Informal single-case report outside systematic collection | "An informal single-case report outside systematic collection." |
| 42 | Uncorroborated | Single-source evidence of any form lacking independent confirmation | "The single formal source lacks independent confirmation." |
| 43 | Expert-Judgement | Structured expert elicitation absent direct data | "Structured elicitation of expert judgement absent direct data." |
| 44 | Professional-Consensus | Agreement of practising professionals | "Practising professionals agree on the standard of care." |
| 45 | Revealed | Claimed direct divine revelation | "The claim of direct divine revelation." |
| 46 | Divinatory | Omen, augury or horoscopic reading | "The augury reading was taken as the sign." |
| 47 | Esoteric | Claimed initiation-gated hidden knowledge | "The initiation-gated teaching holds the interpretation." |
| 48 | Introspective | First-person inner-experience report | "The first-person report describes the inner experience." |
| 49 | Provenance-Unclear | Evidence whose origin cannot be established | "The artefact's origin cannot be established." |
| 50 | Evidence-Absent | The declared absence of supporting evidence for a claim | "No supporting evidence exists for the claim; the absence is declared." |

## CFR-D3 / CFR-D4 — Neighbour and Discriminator Matrix

The Authority's CFR-D3 seed (filed verbatim with the act) is **adopted unchanged** for the core families it covers. Completion below: the seed omitted **Philosophical** (16); the extension families 26–50 receive the same columns; every family additionally carries its nearest-neighbour set (CFR-D3) and primary discriminator with counterexample (CFR-D4).

| # | Family | Primary Discriminator | Nearest Neighbours | Counterexample (statement that is *not* this family) |
|---|---|---|---|---|
| 1 | Observed | Direct perception | Measured | Scientific instrument output is Measured, not Observed |
| 2 | Measured | Instrument-derived quantity | Observed | A human witness account is not Measured |
| 3 | Modelled | Generated from an explicit model | Theoretical · Simulated | A formal proof is Mathematical, not Modelled |
| 4 | Inferred | Indirect conclusion | Observed · Modelled | Direct observation is not Inferred |
| 5 | Experimental | Controlled intervention | Clinical | Passive patient observation is Clinical |
| 6 | Statistical | Aggregate distribution | Epidemiological · Meta-Analytic | A population-health condition distribution is Epidemiological |
| 7 | Simulated | Produced by simulation | Modelled · Analytic | Analytic derivation within theory is not Simulated |
| 8 | Testimonial | First-hand witness | Hearsay · Oral-Tradition · Introspective | A second-hand account is not Testimonial |
| 9 | Historical-Belief | Historically held belief | Historical-Interpretation | An explanation *of* the belief is Historical-Interpretation, not the belief |
| 10 | Historical-Interpretation | Historical explanatory model | Historical-Belief · Scientific-Model | The belief itself is not the Interpretation |
| 11 | Historical-Record | Retrospective record | Documentary · Archaeological | Contemporary transactional records are Documentary |
| 12 | Archaeological | Material remains | Forensic · Historical-Record | Written records are not Archaeological |
| 13 | Textual | Canonical text | Documentary · Linguistic | Administrative records are Documentary |
| 14 | Theological | Doctrine reasoning | Revealed · Doctrinal (interpretation class) | A revelation claim is not Theological reasoning |
| 15 | Mythological | Sacred narrative | Revealed · Esoteric · Allegorical (interpretation class) | An allegorical *reading* of the narrative is an interpretation, not the Mythological family |
| 16 | Philosophical | Reasoned argument without empirical commitment | Theoretical · Analytic | An empirically settled claim is not Philosophical |
| 17 | Traditional | Transmitted custom | Oral-Tradition · Prescriptive | A single oral source is Oral-Tradition, not generational custom |
| 18 | Prescriptive | Declared rule or instruction | Governed · Legal | A governance decision of this system is Governed |
| 19 | Scientific-Model | Current explanatory model | Scientific-Consensus · Theoretical | Consensus is broader than any single model |
| 20 | Scientific-Consensus | Settled science | Scientific-Model · Professional-Consensus | A new theory remains Scientific-Model, not Consensus |
| 21 | Theoretical | Expected by theory | Hypothesis · Mathematical | A proof is Mathematical |
| 22 | Hypothesis | Under active test | Theoretical | An established model is not Hypothesis |
| 23 | Disputed | Contradiction preserved | Contested | An active challenge process is Contested |
| 24 | Contested | Active challenge | Disputed | Rival claims merely preserved are Disputed |
| 25 | Governed | Authority-determined | Prescriptive · Legal · Professional-Consensus | A declared rule governance did not create is Prescriptive |
| 26 | Forensic | Case-specific trace examination | Archaeological | General remains and stratigraphy are Archaeological |
| 27 | Epidemiological | Population-health posture | Statistical · Clinical | A general aggregate dataset is Statistical |
| 28 | Clinical | Patient as site of observation | Experimental · Epidemiological | A controlled non-patient intervention is Experimental |
| 29 | Replication | Repeat of an existing result | Experimental · Meta-Analytic | A first-instance controlled study is Experimental |
| 30 | Meta-Analytic | Synthesis over a body of studies | Statistical · Replication | Analysis of a single dataset is Statistical |
| 31 | Telemetry | Continuous passive stream | Measured | A discrete measurement act is Measured |
| 32 | Mathematical | Proof from axioms | Theoretical · Analytic | An unsettled expectation is Theoretical |
| 33 | Analytic | Derivation *within* an accepted theory | Modelled · Simulated · Mathematical | Simulating the system is Simulated; proving from axioms is Mathematical |
| 34 | Genomic | Molecular record as source | Measured · Experimental | An instrument quantity without molecular-record source is Measured |
| 35 | Linguistic | Language itself as source | Textual · Historical-Record | A canonical text's content is Textual; comparison *across* languages is Linguistic |
| 36 | Iconographic | Depiction as source | Archaeological · Textual | The object itself is Archaeological; its depiction is Iconographic |
| 37 | Documentary | Contemporaneous transaction | Historical-Record · Textual · Legal | A retrospective chronicle is Historical-Record |
| 38 | Legal | Adjudicated record | Governed · Prescriptive | This system's governance decision is Governed, not Legal |
| 39 | Oral-Tradition | Generation-spanning transmission | Testimonial · Hearsay · Traditional | A first-hand witness is Testimonial; a single second-hand report is Hearsay |
| 40 | Hearsay | Single-remove report | Testimonial · Oral-Tradition | A first-hand account is Testimonial; generational transmission is Oral-Tradition |
| 41 | Anecdotal | Informality of a single-case report | Uncorroborated · Testimonial | A formal single-source study is Uncorroborated |
| 42 | Uncorroborated | Form-independent singularity | Anecdotal · Provenance-Unclear | An informal report is Anecdotal; a formal but unconfirmed study is Uncorroborated |
| 43 | Expert-Judgement | Elicited judgement, no direct data | Testimonial · Professional-Consensus | A witnessed event is Testimonial; elicited judgement is not |
| 44 | Professional-Consensus | Practice consensus | Scientific-Consensus · Governed · Expert-Judgement | Settled mechanism is Scientific-Consensus; an authority decision is Governed |
| 45 | Revealed | Direct revelation claim | Theological · Divinatory · Esoteric | Systematic reasoning is Theological; technique reading is Divinatory |
| 46 | Divinatory | Technique reading (omen/augury/horoscope) | Revealed · Esoteric · Mythological | A direct revelation claim is Revealed; gated knowledge is Esoteric |
| 47 | Esoteric | Access-gated hidden knowledge | Theological · Mythological · Revealed | Doctrine is Theological; narrative is Mythological |
| 48 | Introspective | Inner experience as observed object | Testimonial | A witness to an external event is Testimonial |
| 49 | Provenance-Unclear | Unestablishable origin | Uncorroborated · Evidence-Absent | A known single source is Uncorroborated; an unknown origin is Provenance-Unclear |
| 50 | Evidence-Absent | Declared absence of support | Provenance-Unclear · Disputed | Unclear origin is Provenance-Unclear; present contradiction is Disputed |

## Special Scrutiny Areas (act §7) — highest-risk overlap pairs

**1. Testimonial (8) / Oral-Tradition (39) / Hearsay (40).** Organising axis: **removal from the source event**. Testimonial = zero removes (the witness). Hearsay = exactly one remove (a report of another's account). Oral-Tradition = generational transmission (many removes, carried by tradition rather than a single reporter). The three are mutually exclusive at any single removal-distance; adjacency is real but the discriminator is ordinal, not vague. **Distinct — retained.**

**2. Theological (14) / Mythological (15) / Revealed (45) / Divinatory (46) / Esoteric (47).** Organising axis: **mode of tradition-grounding**. Theological = systematic reasoning *within* a doctrine. Mythological = the sacred narrative itself. Revealed = claimed *direct* divine revelation (no technique, no reasoning). Divinatory = a *technique* reads the world (omen, augury, horoscope). Esoteric = knowledge gated by *initiated access*. Four distinct grounding modes plus the narrative substrate. **Distinct — retained.**

**3. Anecdotal (41) / Uncorroborated (42).** Anecdotal's discriminator is **informality** (outside systematic collection); Uncorroborated's is **singularity without confirmation**, form-independent. A formally-collected single-source study is Uncorroborated and *not* Anecdotal; an informal single case is both (record Anecdotal as primary — the more specific posture). Overlap exists but is asymmetric and rule-resolvable. **Distinct — retained.**

**4. Forensic (26) / Archaeological (12).** Archaeological covers material remains generally; Forensic is the *case-specific* examination of traces toward a particular question. **Distinct — retained.**

**5. Clinical (28) / Experimental (5).** Experimental's discriminator is the **controlled intervention design**; Clinical's is the **patient as the site of observation** (care or trial, whether or not interventional). A randomised patient trial is both — record Clinical (site) with the design noted; the discriminators address different facets. **Distinct — retained.**

**6. Scientific-Consensus (20) / Professional-Consensus (44).** Scientific-Consensus = settled, mechanism-bearing knowledge (the epistemic state of the science). Professional-Consensus = agreement of practising professionals (an occupational posture that can precede, and need not rest on, settled mechanism). **Distinct — retained.**

**Borderline flags for Authority ruling (review does not self-authorise removal):**

- **Epidemiological (27) vs Statistical (6)** — the closest pair in the registry. Defence of retention: the evidence *unit* differs (a population's condition distribution over time/place — cohorts, outbreaks — versus a general aggregate dataset). Flagged: if the Authority judges the population-health specialisation domain-flavoured, strike 27 and fold into Statistical; the registry stands at 49 with no structural impact.
- **Genomic (34) vs Measured (2)/Experimental (5)** — defence: Genomic is a **source-class** family (the molecular record is the source), structurally parallel to Textual (texts) and Archaeological (remains), which the Authority's seed already accepts as posture families. Flagged for the same ruling: retain as source-class, or strike and fold the molecular record into Measured.

## CFR-D5 — Typed Runtime Mapping

The typed contract is **already realised** for the core and recommended for ratification unchanged:

- `confidence.Profile` — closed-surface perspective confidence profile: exactly **Confidence Value · Confidence Family · Evidence Basis · Knowledge Status**; unknown key refused, never coerced (orthogonality rule: family ⊥ value ⊥ basis ⊥ status; CFV-1..CFV-3).
- `confidence.FamilyVocabulary` / `FamilyVocabularyMember` — the bounded taxonomy of record; **unknown families refused at every admission point** (CONFIDENCE FAILURE; RAT-PCX-F3): descriptor binding (`cmd/lrv`, uniform for every descriptor-driven run per Determination A), profile validation (`confidence.validateProfile`), provider-proposal validation (`generation.ValidateUnderstandingResult`), verbatim carriage through candidates.
- `generation.ConfidenceFamilyVocabulary` — re-export preserving the recorded API surface (no import inversion).
- Journal visibility — families stamped onto **J-4 input artefacts** (Determination A realisation; evidenced across `journal-exp5-pcr-a*`).
- Governance ownership — the Authority owns the registry and its bounds; the runtime enforces membership fail-closed and never invents, defaults or coerces a family. Additions occur only by Authority act.

**Extension procedure upon ratification (mechanical, additive, single change):** add 25 vocabulary entries 26–50 + change the bound test 25→50 (`TestFamilyVocabularyBound`). No digest impact on any executed estate — ratification of the registry of record changes no recorded artefact, exactly as ratification of families 1–25 changes no code.

**Replay safety:** families are closed-vocabulary strings carried verbatim through understanding → proposal → candidate → journal; replay reconstructs byte-identically. Demonstrated across EX-SUN-R1 and EX-P5 replay pairs (AC-PCX-5: family survives replay unchanged).

## CFR-D6 — Registry Recommendation

1. **Recommend ratification of families 1–25** as the registry of record — realised, execution-evidenced (8 of 25), gate-proven, journal-visible; ratification changes no code and no digest.
2. **Recommend ratification of families 26–50** subject to the Authority's ruling on the two flagged families (**Epidemiological 27, Genomic 34**) — all 25 carry definition, counterexample, neighbours, discriminator and example assertion per CFR-R1; all scrutiny pairs verified distinct; none is domain-specific (each is defined by evidential posture or source class).
3. With Part B ratified the registry stands at exactly **50** (or 49 if either flag is struck), the ceiling fixed by Determination C.
4. Upon ratification, the runtime vocabulary extension 25→50 is one mechanical additive change (vocabulary list + bound test), with no digest impact.

## Acceptance Criteria Assessment

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-CFR-1 — all 50 families reviewed | **SATISFIED** | CFR-D2/D3/D4: 50/50 with all five CFR-R1 elements |
| AC-CFR-2 — every family has a discriminator | **SATISFIED** | 50/50 primary discriminators (seed adopted for core; completed for Philosophical and 26–50) |
| AC-CFR-3 — no duplicate families remain | **SATISFIED** | All 50 primary discriminators unique; six highest-risk overlap pairs analysed distinct at §7 scrutiny |
| AC-CFR-4 — no domain-specific family remains | **SATISFIED (2 flagged)** | All families defined by evidential posture or source class; Epidemiological and Genomic flagged as nearest to domain-flavour with defence stated — Authority ruling requested |
| AC-CFR-5 — all families replay-safe | **SATISFIED** | Closed-vocabulary strings, verbatim carriage, replay-reconstructable; mechanism demonstrated in EX-SUN-R1/EX-P5 |
| AC-CFR-6 — ≤50 ceiling maintained | **SATISFIED** | Registry at exactly 50 proposed; bound test enforces mechanically |

## Executor Notes

- The Authority's CFR-D3 seed is adopted **unchanged**; the omitted Philosophical row is completed, not altered.
- Families 1–25 in the runtime are unchanged and remain bound-tested at exactly 25 until ratification.
- No vocabulary extension has been implemented; extension follows ratification as one mechanical change.
- Superseded pack `LRV-REGISTER-ACT-02-confidence-family-registry.md` remains preserved; its Parts A/B are the direct input to this review.

**Awaiting Authority determination**, including the requested ruling on families 27 (Epidemiological) and 34 (Genomic).
