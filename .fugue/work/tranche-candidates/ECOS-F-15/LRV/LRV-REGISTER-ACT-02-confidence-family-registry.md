**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded. The Part B extension (families 26–50) is presented for Authority confirmation PRIOR to the filing of the registry act, per RISK-01 Resolution Record Determination C.**

# LRV-REGISTER-ACT-02 — Confidence Family Registry

Commission: `AUTHORITY-ECOS-F-15-LRV-REGISTER-ACT-02` (filed verbatim at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`).
Parent: RISK-01 Resolution Record **Determination C** — Confidence Family is a first-class architectural concept; the ≤25 bound is raised to **≤50**; the remaining vocabulary shall be created and the full list provided to the Authority for confirmation prior to the filing of the act; generation of the list shall be aware of overlaps, ambiguities and nuances so each family is distinct enough from the others even where similar.

**Runtime state of record:** the executor's PC-02 realisation already carries a **proposed 25-family taxonomy** in `lattice/internal/confidence` (`FamilyVocabulary`, bounded by test at exactly 25, carrying every Authority-named seed family) with the closed-surface `confidence.Profile` model and fail-closed vocabulary gates at descriptor binding, profile validation and provider-proposal validation. This taxonomy was proposed under the commission's ≤25 bound and has **never been ratified by an Authority act** — that ratification is precisely what REGISTER-ACT-02 exists to carry.

---

## CFR-D1 — Observed Family Inventory

Families actually observed in executed estates and declared fixtures of record:

| Source estate | Families observed |
|---|---|
| **EX-SUN-R1** (S5-R1 conditioned Sun estate, descriptor `f9ccae27…`) | Observed · Measured · Modelled · Inferred · Historical-Belief · Historical-Interpretation · Scientific-Model · Disputed (8 declared on descriptor evidence records) |
| **EX-P5** (Disease estate, descriptor `f75d66f9…`) | Observed · Measured · Historical-Belief · Historical-Interpretation · Scientific-Consensus · Scientific-Model · Modelled · Disputed (8 declared; C1/C2 contradiction records carry Disputed) |
| **EX-P5 live leg** (TD-DIS-L4 evidence) | **7 distinct families carried on live proposals**: Historical-Belief · Historical-Interpretation · Scientific-Model · Scientific-Consensus · Observed · Measured · Modelled (Disputed rides the declared contradiction records) |
| **EX-K1 / EX-K1-R1** (First Trusted Evidence) | Observed · Measured · Historical-Belief · Historical-Interpretation · Modelled · Scientific-Model (declared on the conditioned re-execution descriptor `a8c1ad81…`) |
| **Confidence profile fixtures** (`confidence_test.go`) | Historical-Belief (Ra posture) · Scientific-Model (star posture) · Historical-Interpretation (Ptolemaic posture) · Observed |
| **Proposed taxonomy of record** (`internal/confidence.FamilyVocabulary`) | 25 families (listed at CFR-D2) |

Inventory conclusion: **8 families are evidenced by execution**; the proposed taxonomy of record carries 25; no family outside the proposed taxonomy has ever been declared or accepted.

## CFR-D2 — Canonical Family Registry (Part A — registry candidate of record, ≤25)

The 25 families below are the registry candidate of record for Authority ratification. They are the exact list realised in the runtime; ratifying them changes no code and no digest of any executed estate.

**Direct-evidence families (how the evidence was obtained):**

1. **Observed** — direct observation of what happens; records phenomena, never cause or mechanism
2. **Measured** — measurement records what is measured (quantities, spectra, counts); not itself an explanation
3. **Modelled** — output of an explicit model of the phenomenon
4. **Inferred** — concluded from models or indirect evidence rather than directly observed
5. **Experimental** — controlled intervention designed to isolate a cause
6. **Statistical** — aggregate distribution and correlation evidence
7. **Simulated** — evidence from a simulation run of a system
8. **Testimonial** — first-hand witness account

**Historical families:**

9. **Historical-Belief** — held as belief and acted upon by its holders; a truth model of its holders, not an observation
10. **Historical-Interpretation** — a predictive or explanatory interpretation held historically, working from model or correlation rather than settled mechanism
11. **Historical-Record** — a curated retrospective record or chronicle of events
12. **Archaeological** — material remains and stratigraphy
13. **Textual** — canonical, literary or scriptural texts

**Tradition families:**

14. **Theological** — systematic reasoning within a doctrine
15. **Mythological** — sacred or foundational narrative
16. **Philosophical** — reasoned argument without empirical commitment
17. **Traditional** — transmitted practice or custom
18. **Prescriptive** — declared rule or instruction

**Scientific families:**

19. **Scientific-Model** — a contemporary mechanistic scientific model
20. **Scientific-Consensus** — settled, mechanism-bearing scientific knowledge
21. **Theoretical** — theory-derived expectation not yet empirically settled
22. **Hypothesis** — a provisional claim under test

**Posture families (how the claim stands, not where it came from):**

23. **Disputed** — a recorded contradiction held visible without reconciliation
24. **Contested** — actively challenged within a dispute
25. **Governed** — established by governance decision of record

## CFR-D3 — Family Definitions

Provided at CFR-D2 above (one discriminator-bearing definition per family). Every definition states what the family **is** and, where adjacency exists, what it is **not** — the overlap discipline Determination C requires. Definitions are classification-only: no family ever coerces, implies or constrains a Confidence Value, an Evidence Basis or a Knowledge Status (CFV-1..CFV-3 posture).

## CFR-D4 — Family Relationships

- **Sibling clusters** (families that commonly coexist on one estate, never merged): Direct-Evidence {1–8} · Historical {9–13} · Tradition {14–18} · Scientific {19–22} · Posture {23–25}.
- **Orthogonality rule (binding):** Confidence Family (classification) ⊥ Confidence Value (0.0→1.0) ⊥ Evidence Basis ⊥ Knowledge Status — four independent dimensions, never collapsed (ADDENDUM-02 §6; CFV-1..CFV-3). A Historical-Belief 0.95 and a Scientific-Model 0.95 remain distinguishable.
- **Knowledge-status affinities** (typical, never enforced as implication): Historical-Belief↔Believed · Observed/Measured↔Observed · Historical-Interpretation↔Interpreted · Scientific-Model/Scientific-Consensus↔Known. Affinity describes demonstrated posture; it never collapses the dimensions (SC-SUN-7 posture).
- **Contradiction pairing:** Disputed and Contested are the families under which contradiction pairs are recorded and preserved (C1/C2 posture in EX-SUN and EX-P5); neither ever reconciles a pair.
- **Governance boundary:** no family is a governance surface; Governed records a governance provenance and confers no standing by itself.

## CFR-D5 — Typed Runtime Contract Recommendation

The typed contract is **already realised** and is recommended for ratification unchanged:

- `confidence.Profile` — the closed-surface perspective confidence profile (exactly Confidence Value · Confidence Family · Evidence Basis · Knowledge Status; unknown key refused, never coerced).
- `confidence.FamilyVocabulary` / `FamilyVocabularyMember` — the bounded taxonomy of record; unknown families refused at every admission point (CONFIDENCE FAILURE; RAT-PCX-F3): descriptor binding (`cmd/lrv`), profile validation (`confidence.validateProfile`), provider proposal validation (`generation.ValidateUnderstandingResult`), verbatim carriage through candidates.
- `generation.ConfidenceFamilyVocabulary` — re-export keeping the recorded API surface unchanged (no import inversion).
- **Governance ownership:** the Authority owns the registry and its bounds; the runtime enforces membership fail-closed and never invents, defaults or coerces a family. Additions occur only by Authority act.

## Part B — Proposed Extension 26–50 (for Authority confirmation prior to filing the act)

Per Determination C, the following **25 additional families** are proposed to extend the registry to the ≤50 bound. Each carries a discriminator against its nearest neighbours; flagged adjacencies are stated rather than hidden. **This pack does not file the act** — the registry act is filed only after the Authority confirms (amends or strikes) this list.

| # | Family | Definition | Discriminators · flagged adjacencies |
|---|---|---|---|
| 26 | **Forensic** | Case-specific physical-trace examination of remains, residues or scenes | vs Archaeological: a specific case, not general remains |
| 27 | **Epidemiological** | Population-level distribution and correlation of conditions | vs Statistical: population-health posture, not general aggregates |
| 28 | **Clinical** | Systematic observation of patients under care or in trial | vs Experimental: the patient is the site of observation |
| 29 | **Replication** | Independent repetition of a previously reported result | vs Experimental: repeats an existing result |
| 30 | **Meta-Analytic** | Formal synthesis across multiple independent studies | vs Statistical: the object is the body of studies |
| 31 | **Telemetry** | Continuous remote instrumental stream evidence | vs Measured: passive continuous stream, not a discrete measurement act |
| 32 | **Mathematical** | Formal derivation from axioms or definitions | vs Theoretical: proof, not expectation |
| 33 | **Analytic** | Consequence-derivation within an accepted theory, without simulating the system | ⚠ vs Modelled/Simulated/Mathematical — adjacent; discriminator: derivation *within* theory |
| 34 | **Genomic** | Biomolecular sequence and molecular-characterisation evidence | vs Experimental/Measured: the molecular record is the source |
| 35 | **Linguistic** | Comparative language, cognate and etymological evidence | distinct source class (language itself) |
| 36 | **Iconographic** | Pictorial, sculptural and depictive evidence | vs Archaeological/Textual: depiction, not object or text |
| 37 | **Documentary** | Contemporary transactional, administrative or epistolary documents | ⚠ vs Historical-Record (retrospective chronicle) and Textual (canonical/literary) — adjacent; discriminator: contemporaneous transaction |
| 38 | **Legal** | Statute, precedent and adjudicated findings | vs Governed: adjudicated record, not a governance decision of this system |
| 39 | **Oral-Tradition** | Orally transmitted, generation-spanning testimony | vs Testimonial (first-hand) and Hearsay (single second-hand) |
| 40 | **Hearsay** | A second-hand report of another's account | ⚠ adjacent to Testimonial/Oral-Tradition — discriminator: single remove |
| 41 | **Anecdotal** | Informal single-case report outside systematic collection | ⚠ vs Uncorroborated: informality, not merely singularity |
| 42 | **Uncorroborated** | Single-source evidence of any form lacking independent confirmation | ⚠ adjacent to Anecdotal — discriminator: form-independent singularity |
| 43 | **Expert-Judgement** | Structured expert elicitation absent direct data | vs Testimonial: elicited judgement, not witnessed event |
| 44 | **Professional-Consensus** | Agreement of practising professionals | ⚠ vs Scientific-Consensus (settled mechanism) and Governed (authority decision) — discriminator: practice consensus |
| 45 | **Revealed** | Claimed direct divine revelation | ⚠ vs Theological (systematic reasoning) and Divinatory (technique reading) — discriminator: direct revelation claim |
| 46 | **Divinatory** | Omen, augury or horoscopic reading | distinct technique class within tradition families |
| 47 | **Esoteric** | Claimed initiation-gated hidden knowledge | vs Theological/Mythological: access-gated, not doctrine or narrative |
| 48 | **Introspective** | First-person inner-experience report | vs Testimonial: the observed object is inner experience |
| 49 | **Provenance-Unclear** | Evidence whose origin cannot be established | enables honest disclosure of weak provenance (dark-test posture) |
| 50 | **Evidence-Absent** | The declared absence of supporting evidence for a claim | enables declared-sparse disclosure (RAT-K1-D1 posture) rather than silence |

**Overlap discipline statement (Determination C):** every flagged adjacency above carries an explicit discriminator; no proposed family is defined by domain alone (domain-specific families were rejected where an existing posture family covers them — e.g. meteorological, cartographic, genealogical fold into Observed/Measured/Documentary/Archaeological postures). The extension preserves the taxonomy's single organising axis — *the evidential posture of the source* — and adds no governance-bearing semantics.

**Bound statement:** with Part B ratified the registry stands at exactly **50 families**, the ceiling fixed by Determination C; any further addition requires a new Authority act.

**Awaiting Authority confirmation of Part B.** Upon confirmation (or amendment), the registry act `AUTHORITY-ECOS-F-15-LRV-CONFIDENCE-FAMILY-REGISTRY-01` can be filed recording Part A (+ confirmed Part B) as the registry of record; the runtime vocabulary is then extended in one mechanical, additive change (vocabulary list + bound test 25→50), with no digest impact on any executed estate.
