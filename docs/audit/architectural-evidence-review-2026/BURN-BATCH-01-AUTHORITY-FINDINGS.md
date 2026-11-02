# Burn Batch 01 — Authority Findings Briefing

| Field | Value |
|---|---|
| **Commission** | Chorais Authority Findings Summary |
| **Basis** | Four completed Burn Batch 01 review reports only |
| **Purpose** | Durable authority-facing evidence briefing; not an implementation, recommendation, or defect report |

## 1. Executive Authority Assessment

### What Burn Batch 01 proved

Within the evidence reviewed, Chorais has a substantial and mostly coherent architectural foundation. Ratified ownership and semantic contracts distinguish Chord definition, Chorais workflow execution, engine execution, host authority, boundary translation, RegistryHub participation, and governance. The six-authority model and Host/Boundary/Engine model describe different dimensions; the reports found no basis for treating them as contradictory.

The review also established that the newest ADR sequence (ADR-0101 through ADR-0106) contains explicit dependencies and accepted handoffs, and that key concerns already have programme or authority destinations. The records distinguish architectural decisions from implementation status, programme targets, deferred questions, and operational proof. These distinctions are essential to interpreting the repository accurately.

### What Burn Batch 01 disproved

The reviewed evidence disproves several tempting but unsupported interpretations:

- RegistryHub is **not** established as a “Registry of Registries,” registration host, discovery surface, selector, or owner of selection/freeze. Its definitive local-entrypoint status remains **Not Yet Proven**.
- The Host/Boundary/Engine model is not shown to conflict with the six-authority model.
- ADR-0106 does not ratify a concrete Chord query grammar or syntax.
- An open question, absent implementation evidence, or assigned future work is not, by itself, an architectural defect or authority decision.

These are bounded conclusions about the records examined, not claims that every ADR or implementation surface was exhaustively verified.

### What Burn Batch 01 failed to determine

The review did not determine a universal procedure for resolving conflicts between ratified ADRs, authority succession or post-ratification change, cross-programme exceptions, or unaccepted cross-domain handoffs. It did not establish the definitive RegistryHub entrypoint outcome, the adoption of first-class Registry categories, a public resolution-outcome taxonomy, distributed query composition, or whether Chord syntax will be adopted. Nor did it establish that documented integration patterns have been demonstrated across multiple engine families.

The work was a bounded evidence review, not a sentence-by-sentence comparison of the ADR corpus or a complete revalidation of every source. “Not evidenced” must therefore remain distinct from “does not exist.”

## 2. Authority Findings

Confidence describes confidence in the bounded finding as stated, not confidence that an unobserved mechanism is absent.

### AF-01 — Ownership models are complementary, not competing

- **Finding Statement:** The six-authority model and the Host/Boundary/Engine model express distinct ownership dimensions and are not shown to conflict.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§2, 6; GOVERNANCE-STRESS-TEST §§2–3, GSR-06; STRATEGIC-EVIDENCE-CATALOGUE §§2–3, AEC-01.
- **Confidence:** High
- **Programme Relevance:** Multiple
- **Why It Matters:** Future work can preserve both models without collapsing architectural authority, integration responsibility, execution, or programme ownership into a single component label.

### AF-02 — RegistryHub has a bounded role; its definitive-entrypoint status is unproven

- **Finding Statement:** Ratified ADR evidence bounds RegistryHub’s responsibilities and non-responsibilities. The programme target of a definitive local Registry entrypoint is not established as achieved.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§2, 6, AC-01/02/08; ADR-DISCOVERY §§3–4; STRATEGIC-EVIDENCE-CATALOGUE §§3–4, AEC-02.
- **Confidence:** High
- **Programme Relevance:** ECOS, GOV
- **Why It Matters:** RegistryHub must not be used as shorthand for registry authority, registration, discovery, selection, or identity freeze. Future decisions involving registry categories depend on this distinction.

### AF-03 — Core resolution semantics are separated across contracts

- **Finding Statement:** The reviewed ADRs distinguish discovery, filtering, selection, resolution, admission, identity freeze, replay, trust, and query-expression concerns rather than assigning them all to one semantic owner.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§3, 5–7; ADR-DISCOVERY §§3–4; STRATEGIC-EVIDENCE-CATALOGUE §§2–3, AEC-05/06.
- **Confidence:** High
- **Programme Relevance:** ECOS, GOV, DX, RC
- **Why It Matters:** These separations are architectural constraints for future composition. Similar terminology across surfaces does not prove that the surfaces share semantics or authority.

### AF-04 — ADR-0101…0106 demonstrate explicit dependency and handoff practice

- **Finding Statement:** The latest Plugin Architecture ADR sequence records dependencies and downstream handoffs explicitly; the repository therefore contains a concrete model for bounded, traceable decision sequencing.
- **Evidence Basis:** ADR-DISCOVERY §§1, 3–4; GOVERNANCE-STRESS-TEST §§1, 3, GSR-01/06.
- **Confidence:** High
- **Programme Relevance:** ECOS, GOV, FM-M4
- **Why It Matters:** This is positive evidence of governance capability, while not establishing that the same level of explicitness exists across the entire ADR corpus or that handoffs have a universal conflict procedure.

### AF-05 — Programme ownership is visible, but ownership is not authority or proof

- **Finding Statement:** ECOS, GOV, DX, RC, and FM-M4 have distinguishable recorded remits; the review did not treat those assignments as new mandates or as evidence that an architectural question is resolved.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§2, 9; ADR-DISCOVERY §§3–5, 9; STRATEGIC-EVIDENCE-CATALOGUE §4.
- **Confidence:** High
- **Programme Relevance:** Multiple
- **Why It Matters:** Clear routing reduces duplication, but a programme’s ownership of work does not itself settle cross-domain authority or prove an outcome has been implemented.

### AF-06 — Status and evidence maturity are separate dimensions

- **Finding Statement:** Accepted, ratified, implemented, demonstrated, operational, production-proven, and Not Yet Proven are not interchangeable states.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§2, 6, AC-10/11/19; ADR-DISCOVERY §§2, 3.3; GOVERNANCE-STRESS-TEST §2; STRATEGIC-EVIDENCE-CATALOGUE AEC-04/14.
- **Confidence:** High
- **Programme Relevance:** Multiple
- **Why It Matters:** An authority decision cannot be inferred from implementation, and a ratified contract cannot be cited as evidence of operational maturity. This distinction governs both future programme claims and release evidence.

### AF-07 — The reviewed ADR clusters show no established broad architectural contradiction

- **Finding Statement:** The consistency pass found substantial alignment in the reviewed clusters and no confirmed broad architectural defect; several apparent tensions are scope, ownership, or time-state distinctions.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§2, 6–8, 11; ADR-DISCOVERY §§1–3; STRATEGIC-EVIDENCE-CATALOGUE §§1–2, AEC-07.
- **Confidence:** Medium
- **Programme Relevance:** Multiple
- **Why It Matters:** This prevents open questions and planned work from being converted into blanket defect claims. Confidence is bounded because Pass 1 did not compare every ADR sentence against every other ADR.

### AF-08 — Architectural law and implementation evidence must remain distinct

- **Finding Statement:** The reports separate ratified architecture from observed implementation, assigned implementation gaps, and operational evidence; missing proof was not automatically classified as architectural deficiency.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§1–2, AC-10/13/16/17; ADR-DISCOVERY §§2, 3.3, 5; GOVERNANCE-STRESS-TEST §§1–2, GSR-02/08.
- **Confidence:** High
- **Programme Relevance:** ECOS, GOV, RC
- **Why It Matters:** This distinction allows future programmes to address implementation under existing ownership without reopening architecture, while preserving the authority of ratified contracts where observed behaviour differs.

### AF-09 — Constitutional determinism is less evidenced than local/runtime determinism

- **Finding Statement:** Local semantic rules, runtime governance, and specific handoffs are documented; a universal procedure for same-level ADR conflict, authority change, cross-domain exception, and unaccepted ownership handoff was not established.
- **Evidence Basis:** GOVERNANCE-STRESS-TEST §§1–6, GSR-01/02/04/05/06; ADR-DISCOVERY §§1–2; STRATEGIC-EVIDENCE-CATALOGUE §§2–3, AEC-10.
- **Confidence:** High
- **Programme Relevance:** GOV, FM-M4, Multiple
- **Why It Matters:** Deterministic runtime evaluation does not by itself determine which constitutional source governs, who adjudicates an overlap, or how a changed authority is recorded.

### AF-10 — Canonical vocabulary reduces local ambiguity but is not universal

- **Finding Statement:** ADR-0099 and adjacent decisions provide meaningful scoped terminology and exclusions; cross-domain terms such as “plugin,” “query,” “blueprint,” and “governance” retain scope boundaries or overlaps.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§3–4, TM-01…TM-08; GOVERNANCE-STRESS-TEST GSR-03/07; STRATEGIC-EVIDENCE-CATALOGUE §§2–3, AEC-05/11.
- **Confidence:** High
- **Programme Relevance:** ECOS, DX, GOV
- **Why It Matters:** A term’s presence in one glossary does not grant universal ownership or authorize reuse with a different lifecycle or meaning.

### AF-11 — Known open work is routed; it is not automatically new ADR work

- **Finding Statement:** Many plugin, query, trust, runtime, and registry concerns are already classified as ECOS-E implementation work, GOV/authority concerns, runtime obligations, or conditional ADR candidates.
- **Evidence Basis:** ADR-DISCOVERY §§4–8; CONSISTENCY-EVIDENCE §§8–10; STRATEGIC-EVIDENCE-CATALOGUE §§4, 6, 8.
- **Confidence:** High
- **Programme Relevance:** ECOS, GOV, DX, RC
- **Why It Matters:** Recasting existing work as new architecture creates duplicate analysis and can obscure the original owner, status, or authority boundary.

### AF-12 — EBA-P is a general ratified pattern, with bounded operational evidence

- **Finding Statement:** The Host/Boundary/Engine pattern is generalized architecturally, while the reviewed operational evidence is deepest for Cognition; multi-family operation is not guaranteed by the cited evidence.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§6–7, AC-17; GOVERNANCE-STRESS-TEST GSR-08; STRATEGIC-EVIDENCE-CATALOGUE ECOS-E-06/AEC-13.
- **Confidence:** High
- **Programme Relevance:** ECOS, GOV, RC
- **Why It Matters:** Future integrations can rely on the ratified pattern without claiming broader operational validation than the evidence supports.

### AF-13 — The ADR record has identifiable governance and discoverability limitations

- **Finding Statement:** The review identified two overlapping ADR-0064 records without a clear amendment/supersession relationship, nonuniform status metadata, and a curated rather than comprehensive ADR status index.
- **Evidence Basis:** CONSISTENCY-EVIDENCE §§6–7, AC-05/11/19; ADR-DISCOVERY §§2, 8; STRATEGIC-EVIDENCE-CATALOGUE AEC-08.
- **Confidence:** High
- **Programme Relevance:** FM-M4, GOV
- **Why It Matters:** These record conditions complicate reliable authority discovery, even where substantive architecture is coherent. They are distinct from a demonstrated substantive ADR conflict.

### AF-14 — Review 01 and FM-M4 disagree on review activity state

- **Finding Statement:** The Plugin Architecture Open Questions Review records its review as completed/discharged and says it created no authority act; FM-M4 still records the activity as not yet executed.
- **Evidence Basis:** ADR-DISCOVERY §§1, 4, 8; GOVERNANCE-STRESS-TEST §§1, 2.1, GSR-04; STRATEGIC-EVIDENCE-CATALOGUE GOV-E-06/FMM4-E-02.
- **Confidence:** High
- **Programme Relevance:** FM-M4, GOV
- **Why It Matters:** The discrepancy is a record-state conflict, not evidence that the review ratified or closed underlying questions. Future interpretation must preserve both the completed analysis and its lack of authority effect.

## 3. Matters Confirmed

The review strengthened confidence in the following current directions:

- **Ownership architecture:** Chord definition, Chorais workflow execution, engine execution, Host authority, Boundary translation, and governance are separately described. The six-authority model and three-layer integration model can coexist.
- **RegistryHub restraint:** RegistryHub is a composite substrate with explicit limits; the architecture does not make it the universal semantic authority.
- **Semantic decomposition:** Resolution stages, identity, trust, query expression, and collection semantics have identifiable ADR ownership and boundaries.
- **Staged ADR practice:** ADR-0101…0106 provide a clear example of dependencies, predecessor concepts, and accepted handoffs.
- **Programme boundaries:** ECOS, GOV, DX, RC, and FM-M4 have distinguishable scopes in the reviewed records. DX’s programme placement/sequencing remains unresolved.
- **Explicit deferral:** Recorded-not-adopted questions preserve uncertainty rather than silently turning a potential future concern into current policy.
- **Conformance and drift concepts:** The repository contains drift, conformance, and evidence mechanisms, even though universal exception closure and every implementation link are not established.
- **Multi-family caution:** ADR-0093’s general pattern does not claim that operation across multiple engine families is guaranteed.

## 4. Strategic Uncertainties

Only cross-programme or future-authority questions are included here. Implementation obligations are excluded.

### SU-01 — RegistryHub and first-class registry categories

- **Question:** Is RegistryHub to become the definitive local Registry entrypoint, and which architectural concepts, if any, are to be adopted as first-class Registry categories?
- **Existing Evidence:** ADR-0097 records definitive-entrypoint status as Not Yet Proven and bounds RegistryHub’s role; ADR-0103 and the Plugin Architecture sequence leave category adoption as a governance/authority question. Pass 1 AC-01/02/08; Pass 2 ADR-CAND-01.
- **Current Known Owner:** ECOS; authority/GOV participation for category disposition.
- **Why The Question Matters:** Identity, registration, discovery, and governance semantics depend on preserving the distinction between Registry and RegistryHub.

### SU-02 — Resolution outcome taxonomy

- **Question:** What canonical outcomes should be externally meaningful across candidate absence, unsatisfied dependencies, prerequisite failure, and resolution?
- **Existing Evidence:** ADR-0104 OQ-2 is identified as the highest-ranked future decision exposure; existing FB-3 fabrication/failure direction is resolved and must remain distinct. Pass 2 ADR-CAND-04.
- **Current Known Owner:** ECOS / architecture authority.
- **Why The Question Matters:** A stable result contract crosses runtime, provider, caller, and release surfaces.

### SU-03 — Capability version and compatibility composition

- **Question:** How should Capability versions compose with Plugin deployment versions and ADR-0006 compatibility?
- **Existing Evidence:** ADR-0102 OQ-8; Pass 2 ADR-CAND-03.
- **Current Known Owner:** ECOS with the ADR-0006 compatibility owner and authority.
- **Why The Question Matters:** Version interpretation can otherwise diverge across capability matching and deployment.

### SU-04 — Query evaluation across distributed registries

- **Question:** Which ADR-0106 query, traversal, and aggregation semantics apply across distributed or federated operation?
- **Existing Evidence:** ADR-0106 OQ-6; federation and Candidate Set concerns are separately owned. Pass 2 ADR-CAND-05; Pass 1 AC-06/07/16.
- **Current Known Owner:** ECOS with federation/runtime owners and authority.
- **Why The Question Matters:** A local query contract does not automatically specify composition across registries or nodes.

### SU-05 — Chord syntax adoption

- **Question:** Will authority adopt a public language-level Chord syntax, or remain with runtime-only/existing extension surfaces?
- **Existing Evidence:** ADR-0106 deliberately adopts no concrete grammar; any syntax package is conditional on a separate authority choice. Pass 2 ADR-CAND-06.
- **Current Known Owner:** Chord/language authority with ECOS participation.
- **Why The Question Matters:** Examples and implementation must not become de facto public grammar absent an authority act.

### SU-06 — Chord-to-Chorais integration boundary

- **Question:** Which Chord bootstrap and standard-library loader dependencies are sanctioned adapters/shared substrate, and which boundaries are normative?
- **Existing Evidence:** Integration is visible, but the reviewed architecture does not classify every edge. Pass 1 AC-03/14; Pass 4 AEC-03.
- **Current Known Owner:** ECOS; GOV for governance-service ownership where applicable.
- **Why The Question Matters:** Compiler/runtime layering and governance authority cross a significant architectural seam.

### SU-07 — Same-level ADR conflict and authority change

- **Question:** What governs conflicts between applicable ratified ADRs, and how are authority succession, amendment, revocation, and effective dates established?
- **Existing Evidence:** Local precedence and posture supersession examples exist, but no universal ADR/authority procedure was established in the review. Pass 3 GSR-01/04.
- **Current Known Owner:** Appropriate authority; GOV is a potential future programme owner, not an assigned resolution.
- **Why The Question Matters:** Historical authority and current implementation posture become contestable without an explicit decision trail.

### SU-08 — Cross-domain exceptions and shared decisions

- **Question:** How are external-dependency exceptions and decisions spanning ECOS, GOV, runtime/Path B, and RC adjudicated and recorded when no single owner is sufficient?
- **Existing Evidence:** Path B has a dependency ADR gate; cross-programme exception lifecycle and unaccepted-handoff escalation are not fully evidenced. Pass 3 GSR-05/06.
- **Current Known Owner:** Domain owners by remit; final joint arbiter not established in the reviewed evidence.
- **Why The Question Matters:** Local approvals may compose into a change with cross-domain determinism, governance, and release consequences.

### SU-09 — Multi-family operational evidence

- **Question:** What evidence and governance trigger establish that the general Host/Boundary/Engine pattern works across engine families beyond the strongest cited Cognition evidence?
- **Existing Evidence:** ADR-0093 generalizes the pattern but says multi-family operation is not guaranteed and the first multi-family integration requires governance review. Pass 1 AC-17; Pass 3 GSR-08.
- **Current Known Owner:** ECOS / future engine-family owner; governance review is required for the first multi-family integration.
- **Why The Question Matters:** Architectural generality and demonstrated operational portability are different claims.

## 5. Evidence Preservation Register

These packages preserve evidence already produced; they do not assign new work.

### GOV

| Evidence Package | Why It Matters | Future Use |
|---|---|---|
| **Conflict, authority lifecycle, and exception evidence** (GOV-E-01…04) | Captures where local governance controls exist and where universal conflict, succession, exception, and shared-decision processes were not established. | Governance maturity work; future authority procedure review; cross-domain decision records. |
| **Status and review-state evidence** (GOV-E-05…06) | Preserves ADR-0064 overlap, status discoverability limitations, ADR-0006 status mismatch, and the FM-M4/Review 01 activity discrepancy. | Prevents future reviews from treating indexes or review closure as ratification. |
| **Drift and conformance boundary** | Shows that conformance concepts coexist with assigned implementation discrepancies; detection and closure are separate evidence. | GOV governance evidence and RC qualification without duplicating ECOS-E implementation. |

### ECOS

| Evidence Package | Why It Matters | Future Use |
|---|---|---|
| **RegistryHub, Registry categories, identity, and version composition** (ECOS-E-01/03/05) | Keeps current Hub boundaries, target status, category adoption, identity, and version questions distinct. | Registry and Plugin Architecture decisions; prevents repeating the ownership and category audit. |
| **Resolution outcomes and query boundaries** (ECOS-E-02/04) | Separates outcome taxonomy and distributed query questions from already-routed implementation obligations and language syntax. | Future ADR scope, runtime/query design, and implementation-tranche preparation. |
| **Integration and multi-family evidence** (ECOS-E-06; AEC-03/13) | Preserves the observed Chord composition and the bounded operational evidence for EBA-P. | Future compiler/runtime boundary review and first multi-family governance review. |
| **Recorded ECOS-E implementation crosswalk** | The reports identify fallback identity synthesis, query-surface asymmetry, trust vocabulary, and selection precedence as already routed matters. | Avoids relabeling implementation work as new architecture findings. |

### DX

| Evidence Package | Why It Matters | Future Use |
|---|---|---|
| **Scoped terminology and query-surface crosswalk** (DX-E-01/03) | Similar names refer to different lifecycles, query surfaces, and owners. | Developer/operator documentation, onboarding, and navigation to canonical ADRs. |
| **Status and entrypoint discoverability** (DX-E-02) | The curated ADR landing page is not a comprehensive authority/status index, and maturity labels differ. | Future DX work can improve discoverability without changing authority or status. |

### RC

| Evidence Package | Why It Matters | Future Use |
|---|---|---|
| **Contract status versus operational proof** (RC-E-01) | Ratification, implementation, demonstration, and production operation are separate claims. | Release qualification and evidence-backed maturity statements. |
| **Public result/syntax and dependency boundaries** (RC-E-02/03) | Outcome taxonomy and syntax adoption remain conditional decision areas; cross-programme dependency exceptions are not fully evidenced. | Public-surface qualification and release evidence planning, not a current readiness judgement. |
| **Conformance trace** (RC-E-04) | A binding rule, its detection evidence, assigned owner, and disposition must remain connected. | Source-linked qualification records without duplicating remediation ownership. |

### FM-M4

| Evidence Package | Why It Matters | Future Use |
|---|---|---|
| **Working State versus authority record classes** (FMM4-E-03) | FM-M4’s D6 analysis is Working State, not a governance standard or ratification. | Preserve source authority and prevent analysis artefacts being mistaken for decisions. |
| **Population-bounded continuity findings** (FMM4-E-01) | “Not observed” applies to the reviewed six-trail population, not all Chorais history. | Keep future governance analyses epistemically bounded. |
| **Review activity-state discrepancy** (FMM4-E-02) | FM-M4 and Review 01 record different activity states; Review 01 created no authority act. | Record reconciliation without recommissioning the completed analysis or closing its underlying OQs by implication. |

## 6. Burn Batch 01 Authority Judgement

### Produced Significant Consolidation

Burn Batch 01’s primary value is significant consolidation of distributed evidence, not discovery of a new foundational architectural defect or creation of new authority. Across four passes, it connected ownership, semantics, ADR dependencies, evidence maturity, programme routing, and constitutional stress points into a reusable authority-facing map.

The review strengthened confidence in the current architectural direction while identifying a smaller set of consequential uncertainties at boundaries: RegistryHub’s future status, outcome/query composition, authority conflict and succession, cross-domain exceptions, and evidence for multi-family operation. It also preserved explicit non-duplication boundaries for ECOS-E implementation work and GOV/authority questions. No Class A ADR candidate was supported by the evidence.

## 7. Authority Memorandum

### Things Future Reviews Should Remember

1. **The six-authority model and Host/Boundary/Engine model are complementary axes.** Do not collapse authority, hosting, translation, execution, and programme ownership.
2. **RegistryHub is not the universal Registry authority.** Its responsibilities and non-responsibilities are explicit; definitive local-entrypoint status remains Not Yet Proven.
3. **Resolution is a sequence of distinct semantics.** Discovery, filtering, selection, resolution, admission, identity freeze, replay, trust, and query expression are not synonyms.
4. **A programme target is not an achieved state.** Ratified architecture, implementation, demonstration, operational use, and production proof require separate evidence.
5. **No broad architectural defect was established by this review.** Apparent tensions often resolve as scope or status distinctions; Pass 1 was not exhaustive pairwise ADR verification.
6. **Open questions do not equal defects or new ADRs.** Preserve their recorded owner, status, trigger, and disposition; ECOS-E implementation work remains implementation work.
7. **ADR-0101…0106 provide a strong model for explicit dependency and handoff records,** but do not prove that a universal conflict or cross-domain escalation process exists.
8. **Runtime determinism does not establish constitutional determinism.** ADR conflict, authority succession, exceptions, and joint ownership require their own evidence.
9. **Scoped vocabulary is binding only within its recorded scope.** A shared word does not establish shared lifecycle, semantics, or authority.
10. **Review analysis is not ratification.** Preserve record classes and the FM-M4/Review 01 activity discrepancy; neither an index nor a completed review silently creates an authority act.
