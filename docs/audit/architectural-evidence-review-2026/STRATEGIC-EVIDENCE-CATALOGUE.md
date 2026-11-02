# Chorais Strategic Evidence Catalogue — Pass 4

| Field | Value |
|---|---|
| **Review** | Chorais Strategic Review Programme — Burn Batch 01 |
| **Pass** | Strategic Synthesis |
| **Status** | Complete |
| **Synthesis basis** | Findings recorded in [CONSISTENCY-EVIDENCE.md](CONSISTENCY-EVIDENCE.md), [ADR-DISCOVERY.md](ADR-DISCOVERY.md), and [GOVERNANCE-STRESS-TEST.md](GOVERNANCE-STRESS-TEST.md) only |

**Purpose:** Preserve cross-pass evidence, uncertainty, ownership boundaries, and future-use routing; this is not an authority act or implementation commission.

## 1. Executive synthesis

The three review passes converge on a central conclusion: **Chorais has substantial, increasingly explicit architectural ownership and semantic contracts, while the largest uncertainties occur at their intersections and in the evidence/authority lifecycle around them.**

The evidence does not support a broad claim that the architecture is incoherent or that every open question is a defect. It does support a small number of recurring, high-value decision and evidence themes:

1. **Authority is not the same as hosting or enforcement.** The Host/Boundary/Engine model, the six-authority model, and RegistryHub’s bounded role are complementary, but summaries can collapse distinct layers into one “owner.”
2. **Programme targets are not current architectural proof.** RegistryHub’s definitive-entrypoint status and the Plugin Architecture implementation posture remain explicitly unproven or staged in the reports.
3. **Terms and query surfaces are increasingly defined, but scope is distributed.** Common resolution vocabulary and query/collection ownership reduce local ambiguity. Registry query, discovery, language-level query, “plugin,” “blueprint,” “governance,” and “status” still require scoped interpretation.
4. **Handoffs are strongest when explicitly accepted.** The ADR-0101…0106 sequence demonstrates dependency and ownership handoffs. General conflict resolution, cross-domain escalation, exceptions, and authority succession are less evidenced.
5. **Architecture and implementation must remain separate evidence classes.** Known ECOS-E estate gaps and the fallback-identity mismatch are assigned implementation work. Missing implementation evidence is not automatically an architectural defect.
6. **Recorded deferrals are protective, but their lifecycle matters.** The review found explicit open-question and recorded-not-adopted mechanisms, alongside a mismatch between FM-M4’s “review pending” state and Review 01’s activity record.

The highest-ranked future decision exposure is resolution outcome taxonomy, followed by registry-category adoption, capability-version compatibility, and plugin identity/manifest authority. No new Class A ADR was supported by Pass 2. A Class B resolution-result decision is relevant before a stable public result contract; language syntax remains conditional on a separate authority choice. GOV policy work and existing ECOS-E implementation work must not be duplicated as new ADRs without authority direction.

## 2. Cross-pass recurring themes

| Theme | Pass 1 evidence | Pass 2 evidence | Pass 3 evidence | Synthesis |
|---|---|---|---|---|
| **Bounded ownership vs broad shorthand** | AC-02, AC-09; Host/RegistryHub and runtime-GOV/programme-GOV distinctions | Explicit dependency/handoff chain; separate owners for language, registry, trust and query | GSR-03, GSR-06 | Preserve the owner, layer, and participation role separately. Several apparent conflicts are scope distinctions, not contradictions. |
| **Programme target vs current state** | AC-01, AC-08, AC-10 | Conditional adoption candidates; no broad unowned architecture gap established | GSR-02, GSR-08 | Track targets, ratified rules, implementation, and operational proof as separate lifecycle facts. |
| **Semantic and terminology boundaries** | TM-01…TM-08; AC-04, AC-06, AC-07, AC-12, AC-18 | CAND-01…06; query, syntax, category and version questions remain scoped | GSR-03, GSR-07 | Canonical vocabulary is a strong local control, but it does not provide a universal term or cross-domain adjudication process. |
| **Status and authority traceability** | AC-05, AC-11, AC-19; duplicated ADR-0064 and nonuniform status/indexing | FM-M4/Review 01 activity-state discrepancy; ADR-0006 status mismatch | GSR-01, GSR-04 | Preserve explicit record classes and effective authority; an index or review closure is not itself ratification. |
| **Layering and integration evidence** | AC-03, AC-13, AC-14, AC-17 | Coverage map marks compiler/runtime/query implementation status as partial or bounded | GSR-02, GSR-08 | Documented coupling is not a proven violation; EBA-P generalises beyond its strongest Cognition evidence and requires first multi-family review. |
| **Known work vs new architecture** | AC-06, AC-08, AC-10, AC-15, AC-20 | ECOS-E NQ items, runtime obligations, GOV concerns and conditional ADR candidates explicitly separated | GSR-02, GSR-05, GSR-06 | Keep ECOS, GOV, DX, RC and FM-M4 destinations intact; do not turn ownership into an architectural defect. |
| **Deferred decision lifecycle** | Open questions and staged ECOS-D successor work | 42 OQs inventoried in Review 01; candidate vs implementation vs governance routes separated | GSR-04 and review-state discrepancy | A deferred item is not a decision, but downstream work needs its status, owner, trigger, and disposition recorded. |

## 3. High-centrality concepts

“Centrality” here means that a concept recurs across the three reports and connects multiple future decisions or programme boundaries; it is not a graph-computed score.

| Concept | Why it is central | Connected evidence / questions |
|---|---|---|
| **Authority and ownership** | Distinguishes architectural role, programme responsibility, implementation authority and final disposition. | AC-02, AC-09, AC-20; GSR-01, GSR-04, GSR-06. |
| **RegistryHub and Registry** | Connects identity, discovery, category adoption, resolution, registration and enforcement without making the Hub the sole semantic authority. | AC-01, AC-02, AC-06, AC-08; ADR-CAND-01. |
| **Identity and version** | Underpins plugin identity, registry-object identity, freeze/replay and compatibility composition. | AC-01, AC-18; ADR-CAND-02/03; GSR-02. |
| **Discovery → matching/filtering → candidate set → selection → resolution → admission** | Crosses registry, provider, capability, resource, trust and runtime result semantics. | Pass 1 semantic inventory and ADR consistency matrix; ADR-CAND-01/04/05; selection precedence obligation. |
| **Canonical vocabulary and scope** | Determines whether terms from different layers are synonyms, inputs, expression surfaces or separate authorities. | TM-01…TM-08; AC-04/06/07/12; GSR-03/07. |
| **Status / evidence maturity** | “Accepted,” “Ratified,” “Implemented,” “Demonstrated,” “Operational” and “Not Yet Proven” are not interchangeable. | AC-05, AC-10, AC-11, AC-19; GSR-02/04. |
| **Handoff and exception lifecycle** | Determines what happens when concerns cross an ADR, programme, implementation team or release boundary. | Pass 2 route crosswalk; GSR-01/02/05/06/08. |

## 4. Programme evidence packages

These are **evidence packages suitable for future consumption**, not assignments or endorsements of a particular programme sequence. Each package identifies what is already recorded and what uncertainty it can help reduce.

### 4.1 GOV-E catalogue — Governance and authority evidence

| Package | Evidence to carry forward | Existing references | Future utility / boundary |
|---|---|---|---|
| **GOV-E-01: Same-level decision conflict** | No general ratified ADR-to-ADR conflict path was established in Pass 3; local ADR-over-blueprint resolution and explicit dependency metadata are examples, not universal rules. | GSR-01; AC-05, AC-11, AC-19 | Supports authority-procedure review. Does not itself define precedence or enact a rule. |
| **GOV-E-02: Authority lifecycle and succession** | Recent acts are named and dated; the FM-M4 population observed no succession or post-ratification change; Review 01 says it created no authority act. | GSR-04; Pass 2 status discrepancy | Supports work on distinguishing commission, review, disposition, ratification, amendment, revocation and closure. Population absence remains bounded evidence. |
| **GOV-E-03: Drift, exceptions and conformance closure** | ADR-0057’s accepted drift direction, ADR-0093 conformance requirements, ADR-0094 conformance evidence, and ECOS-E NQ-1 together show both controls and a live assigned mismatch. | GSR-02; AC-10, AC-13 | Supports traceability from binding rule to detecting evidence and disposition. Does not duplicate ECOS-E remediation. |
| **GOV-E-04: Cross-domain decision ownership** | Component/domain owners are clear in many cases, but joint decision arbitration and unaccepted-handoff escalation are not universal in the reports. | GSR-05/06; AC-09/20 | Supports a responsibility/consultation map across ECOS, GOV, runtime/Path B, DX, HITL-4 and RC. |
| **GOV-E-05: Status and authority discoverability** | ADR-0064 identifier/scope overlap; incomplete curated ADR status indexing; status vocabulary differs; ADR-0006 status field differs from programme treatment. | AC-05, AC-11, AC-19; Pass 2 housekeeping record | Supports record integrity and discoverability analysis; no new architecture ADR is implied. |
| **GOV-E-06: Review activity-state reconciliation** | FM-M4 records the Plugin Architecture Open Questions Review as pending; Review 01 records itself as completed/discharged but creates no authority act. | ADR-DISCOVERY §1/§4; GSR-04 | Supports reconciliation of governance state without treating Review 01 as an authority disposition. |

### 4.2 ECOS-E catalogue — Ecosystem and architecture evidence

| Package | Evidence to carry forward | Existing references | Future utility / boundary |
|---|---|---|---|
| **ECOS-E-01: RegistryHub role, target and category adoption** | RegistryHub’s definitive-entrypoint status is Not Yet Proven; first-class Registry Object categories remain a consolidated authority question. | AC-01/02/08; ADR-CAND-01 | Supports RegistryHub/Registry and category decision work; preserve current role boundaries and distinguish target from proven state. |
| **ECOS-E-02: Discovery and query surfaces** | Discovery has multiple surfaces; registry CLI inspection and Chord language query are separate; unified discovery is not evidenced; query asymmetry is assigned implementation work. | AC-06/07/16; ADR-CAND-05/06; NQ-5 | Supports a cross-surface evidence map before any unification claim; does not recommission the query ADR series. |
| **ECOS-E-03: Plugin identity, capability and manifest estate** | Plugin identity/publisher/alias/manifest authority questions coexist with implementation gaps in manifest fields, code-payload registration, vocabulary and identity migration. | AC-04/10; ADR-CAND-02; NQ-3/NQ-4/NQ-11 | Keeps authority decisions separate from ECOS-E migration and implementation. |
| **ECOS-E-04: Resolution outcomes and deterministic progression** | Outcome taxonomy remains open; selection-policy precedence must be frozen before deterministic registry-candidate progression; FB-3 fallback identity synthesis is a recorded implementation mismatch. | ADR-CAND-04; ADR-0104 OQ-7; NQ-1 | Supports two distinct work tracks: authority/taxonomy decision and existing implementation/freeze obligations. Do not reopen resolved fabrication/failure ownership. |
| **ECOS-E-05: Capability-version compatibility** | Capability versioning and ADR-0006 compatibility remain an architectural composition question. | ADR-CAND-03; ADR-0102 OQ-8 | Supports a bounded authority decision before versioned capability surfaces expand; not evidence of a current runtime failure. |
| **ECOS-E-06: Multi-family integration review** | EBA-P is ratified as a general model, with the strongest operational evidence from Cognition; multi-family operation is not guaranteed and first multi-family integration requires governance review. | AC-17; GSR-08 | Supports a review trigger for actual future engine-family expansion, without treating portability as already demonstrated. |
| **ECOS-E-07: Resource, trust and Candidate Set boundaries** | Resource category status, trust policy, Candidate Set materialisation and persistence are separated among authority, GOV and runtime/implementation routes. | AC-08; ADR-CAND-01/07; Pass 2 non-candidates | Prevents category, policy and persistence questions from being merged into one speculative ADR. |

### 4.3 DX-E catalogue — Developer experience evidence

DX is recorded as a recognized future candidate with placement/sequencing unresolved. These are potential DX inputs, not a claim that DX is currently open or owns architectural decisions.

| Package | Evidence to carry forward | Existing references | Future utility / boundary |
|---|---|---|---|
| **DX-E-01: Concept and surface terminology** | “Plugin,” “query,” “discovery,” “blueprint,” “RegistryHub,” and “governance” have scoped meanings or overlaps that can be lost in concise documentation. | TM-03…TM-08; AC-02/04/07/09/12; GSR-03/07 | Supports user/developer-facing vocabulary and clear links to canonical ADRs; not authority to change those definitions. |
| **DX-E-02: Status and entrypoint discoverability** | ADR status formats and the curated ADR landing page do not establish a comprehensive authority index; implementation maturity terms are distinct. | AC-05/10/11/19; GSR-04 | Supports navigation and status presentation if DX is commissioned. Preserve source precedence and record status distinctions. |
| **DX-E-03: Query path distinction** | Registry CLI query/inspection, discovery filters, `cognition/query`, and ADR-0106 language-level semantics are not interchangeable surfaces. | AC-06/07/16; NQ-5; GSR-07 | Supports documentation and operator-path crosswalk; implementation asymmetry remains ECOS-E work. |

### 4.4 RC-E catalogue — Release qualification evidence

RC owns release qualification and surface freezing in the recorded programme ownership boundary. This catalogue supplies evidence inputs, not release readiness conclusions.

| Package | Evidence to carry forward | Existing references | Future utility / boundary |
|---|---|---|---|
| **RC-E-01: Contract status vs operational proof** | Ratified architecture, implemented surface, demonstrated behavior and production-proven operation are explicitly distinct. ECOS-D’s substrate was Implemented + Demonstrated, not Operational/Production-Proven. | AC-10/19; Pass 2 domain coverage | Supports release claims and surface qualification; no conclusion that current release is or is not ready. |
| **RC-E-02: Public result and language contracts** | Resolution outcome taxonomy is a Class B decision exposure; syntax adoption is separately conditional and no Chord syntax is ratified by ADR-0106. | ADR-CAND-04/06; GSR-03 | Supports pre-public-surface decision checks; do not treat illustrative examples as grammar. |
| **RC-E-03: Dependency exception evidence** | Path B has an ADR gate for certain external dependencies; cross-programme exception, fallback, rollback, expiry and qualification evidence are not fully established. | GSR-05; AC-20 | Supports future qualification criteria and cross-domain record handoff if RC is commissioned. |
| **RC-E-04: Conformance trace** | Drift/conformance contracts and the assigned FB-3 mismatch show the value of connecting each requirement to a test/evidence and its disposition. | AC-10/13; GSR-02 | Supports a source-linked release evidence map; implementation remediation remains ECOS-E-owned. |

### 4.5 FMM4-E catalogue — Governance-methodology evidence

FM-M4’s completed D6 analysis is Working State and explicitly does not establish a governance standard or authority framework. The following are handoff signals only.

| Package | Evidence to carry forward | Existing references | Future utility / boundary |
|---|---|---|---|
| **FMM4-E-01: Population-bounded governance evidence** | Pass 3 uses FM-M4 GG-02/GG-04 as “unobserved in this six-trail population,” not universal absence. | GSR-04; AC-15 | Preserves epistemic limits if methodology work consumes the stress test. |
| **FMM4-E-02: Review-state record mismatch** | FM-M4’s pending-review entry conflicts with Review 01’s completed-activity record; Review 01 created no authority act. | ADR-DISCOVERY §4; GSR-04 | Supports Working State reconciliation; does not reopen or duplicate the completed review activity. |
| **FMM4-E-03: Preserve record classes** | Ratified architecture, authority acts, accepted/proposed ADRs, Working State analyses, programme records and implementation evidence have different authority. | AC-15/19; Pass 2 evidence limits; Pass 3 source table | Supports future evidence handling; this synthesis does not elevate Working State analyses. |

## 5. Open Questions Register

The register consolidates questions surfaced by the three reports. “Status” means the best status evidenced in those reports; it is not a new disposition. Where a question is already assigned, the recorded destination takes precedence over this catalogue.

| ID | Open question | Evidence / prior finding | Recorded owner or destination | Why it remains open |
|---|---|---|---|---|
| **OQ-S01** | Is RegistryHub the definitive local registry entrypoint, and what precisely does that designation mean without making it a Registry of Registries? | AC-01/02; Pass 2 Registry coverage | ECOS, subject to authority disposition | Programme target and ratified “Not Yet Proven” state are distinct. |
| **OQ-S02** | Which Plugin, Capability, Trait, Resource and Candidate Set concepts become first-class Registry categories/runtime types, and under what order? | ADR-CAND-01; consolidated D-1 | ECOS + authority/GOV participation | Category adoption is a governance/authority decision; mechanics and identity layers must remain distinct. |
| **OQ-S03** | What authority decisions govern Plugin identity category, publisher identity, aliases and manifest structure? | ADR-CAND-02; ADR-0101 OQ-1…OQ-4 | ECOS / authority | Schema implementation is partly routed separately; no authority decision is inferred. |
| **OQ-S04** | How do Capability versions compose with Plugin deployment versions and ADR-0006 compatibility? | ADR-CAND-03; ADR-0102 OQ-8 | ECOS with compatibility owner / authority | The model interaction remains explicitly unresolved. |
| **OQ-S05** | What canonical outcome taxonomy applies across candidate absence, unsatisfied dependency, prerequisite failure and resolution outcomes? | ADR-CAND-04; ADR-0104 OQ-2 | ECOS / architecture authority | Needs a bounded decision before a stable public result contract; resolved FB-3 semantics are not reopened. |
| **OQ-S06** | How do query, traversal and aggregation semantics compose with distributed/federated operation? | ADR-CAND-05; ADR-0106 OQ-6 | ECOS / authority, with federation/runtime participation | Architectural composition remains open; not shown to block current implementation. |
| **OQ-S07** | Will public Chord syntax be adopted; if yes, what grammar/operator/traversal/aggregation/projection decisions follow? | ADR-CAND-06; ADR-0106 OQ-1…OQ-5 | Language authority / ECOS | Conditional: ADR-0106 deliberately adopts no syntax. |
| **OQ-S08** | Which Chord-to-Chorais dependencies are sanctioned adapters, shared substrate, or prohibited layer edges? | AC-03/14 | ECOS, with governance participation for governance services | The integration is observed; classification was not established. |
| **OQ-S09** | What is the crosswalk among Registry CLI inspection, discovery filters, cognition/query, and language-level query? | AC-06/07/16; NQ-5 | ECOS implementation crosswalk; DX may consume for usability | Existing surfaces differ; do not merge them through terminology alone. |
| **OQ-S10** | What procedure resolves conflicting same-level ratified ADRs and supplies an interim rule? | GSR-01 | Appropriate authority; GOV may be a future owner | No general ratified ADR-to-ADR procedure was evidenced. |
| **OQ-S11** | What are the authority succession, amendment/revocation, retroactivity and review-vs-decision closure rules? | GSR-04; FM-M4 GG-02/GG-04 | Appropriate authority / GOV | Population-bounded evidence is absent; no universal procedure was found in the reports. |
| **OQ-S12** | How are cross-programme dependency exceptions, waivers, expiry, fallback and release acceptance recorded? | GSR-02/05 | ECOS, Path B/runtime, GOV and RC by remit | Existing gates exist, but the joint decision path is not fully evidenced. |
| **OQ-S13** | Who is accountable when an accepted handoff crosses ECOS/GOV/runtime/DX/HITL-4/RC and no receiving owner accepts it? | GSR-06; AC-20 | Programme/authority owners | Local owners are clear more often than joint-decision arbitration. |
| **OQ-S14** | What record is authoritative for the Programme Open Questions Review activity state? | ADR-DISCOVERY §4; GSR-04 | FM-M4/record governance, subject to authority | FM-M4 says pending; Review 01 records discharge but no authority act. |
| **OQ-S15** | What scope crosswalk distinguishes blueprint ecosystem artefacts from ADR-0099’s undefined resolution-domain concept “blueprint”? | AC-12 | ECOS, if still needed after existing scope decisions | The reports identify a possible scope difference, not a proven contradiction. |
| **OQ-S16** | What trigger and evidence are required before the general EBA-P model is treated as demonstrated across multiple engine families? | AC-17; GSR-08 | ECOS / future engine-family owner | The general model is ratified; multi-family operation is explicitly not guaranteed. |

## 6. Architectural Debt Register

This register uses “debt” as a portfolio term for unresolved evidence, implementation or record obligations. It does not convert planned work into a defect. “Impact” describes future decision exposure, not operational severity.

| ID | Debt / obligation | Class and current posture | Likely destination | Impact | Guardrail |
|---|---|---|---|---|---|
| **AD-01** | RegistryHub definitive-entrypoint status | Open architecture question / planned ECOS work; Not Yet Proven | ECOS / authority | High | Do not report the programme target as achieved. |
| **AD-02** | Registry vs RegistryHub registration/category boundary | Authority and terminology question | ECOS / authority | High | Preserve ADR-0097’s non-responsibilities and the distinct Registry object model. |
| **AD-03** | Chord bootstrap and stdlib-loader service coupling | Observed integration; classification unknown, not proven violation | ECOS | High | Establish adapter/boundary evidence before labeling as leakage or defect. |
| **AD-04** | Duplicate ADR-0064 identifier and overlapping subject matter | Governance/record integrity defect identified in Pass 1 | ADR corpus governance; FM/GOV coordination as already noted | High | Do not choose a controlling document by filename or index inclusion alone. |
| **AD-05** | Incomplete corpus-level status/authority discoverability | Status vocabulary and index are nonuniform/curated | FM-M4/GOV boundary | High | Preserve Accepted/Ratified/Implemented/Operational distinctions. |
| **AD-06** | ECOS-E manifest, capability, identity and vocabulary implementation gaps | Assigned implementation work (NQ-1/NQ-3/NQ-4/NQ-11) | ECOS-E | High | Do not reclassify as a new ADR absent an ownership gap. |
| **AD-07** | Runtime fallback identity synthesis vs ratified FB-3 direction | Known implementation conflict, NQ-1 | ECOS-E | High | Preserve the ratified semantics; track detection and closure separately. |
| **AD-08** | Query-surface asymmetry and identity-keyed vs trait-shaped filters | Implementation crosswalk, NQ-5; not a new query ADR on present evidence | ECOS-E; DX may consume | Medium–High | Do not conflate discovery query with Chord language semantics. |
| **AD-09** | Trust vocabulary predating ADR-0099 | Vocabulary alignment work, NQ-6 | ECOS-E; GOV for policy | Medium | Align terms without silently redefining trust policy. |
| **AD-10** | Candidate Set type/API/persistence and rehydration mechanism | Runtime/implementation concern; posture partly recorded | ADR-0104 runtime estate concerns | Medium | Do not create a syntax ADR for runtime materialisation. |
| **AD-11** | Selection-policy precedence freeze | Explicit blocking implementation obligation before deterministic registry-candidate progression | ECOS-E / ADR-0104 execution route | High | Do not misclassify as a new ADR; do not ship deterministic progression before freeze. |
| **AD-12** | Capability version/ADR-0006 compatibility composition | Open architectural question | ECOS / authority | Medium–High | A bounded authority decision may suffice; ADR only if required. |
| **AD-13** | Multi-family EBA-P operational evidence | Ratified architecture with stated evidence limit | Future engine-family integration; ECOS | Medium | First multi-family integration requires governance review. |
| **AD-14** | Cross-ADR conflict, authority change and exception pathways | Governance evidence gap across the reports | Appropriate authority; GOV potential | High | Reports identify absence of evidence, not proof that no separate mechanism exists. |
| **AD-15** | FM-M4 and Review 01 activity-state mismatch | Governance record synchronization issue | FM-M4/record governance | Medium | Review 01 is not an authority act; preserve both records until reconciled. |
| **AD-16** | Public resolution outcome and optional Chord syntax decisions | Conditional authority decisions, not present failures | ECOS / language authority | Medium–High before public contract | Do not infer syntax from examples or outcome semantics from implementation. |

## 7. Architectural Evidence Catalogue

| Evidence ID | Evidence statement | Provenance within the review | Affected artefacts / surfaces | Current status | Likely owner | Evidence value | Future utility |
|---|---|---|---|---|---|---|---|
| **AEC-01** | The six-authority and Host/Boundary/Engine models are complementary; “authority,” “host,” “registry,” and “governance” must not be collapsed into one component owner. | AC-02/09; GSR-06 | ADR-0092/0093/0097; ECOS programme charter | Both models are recorded; universal cross-domain arbitration is not established by the reports. | ECOS; GOV for governance-service ownership; authority for shared decisions | Critical | Governance, runtime, engine integration, ADR review |
| **AEC-02** | RegistryHub has a bounded, ratified role; definitive-entrypoint status remains Not Yet Proven and is a programme target, not established state. | AC-01/02/08 | ADR-0097; ADR-0103; ECOS programme-map; RegistryHub implementation | Ratified role; target status unproven. | ECOS / authority | Critical | Registry design, future authority disposition |
| **AEC-03** | Chord bootstrap and loader compose with Chorais services, but the reports did not establish a general allowed-dependency matrix or prove a layer violation. | AC-03/14; GSR-06 | `chord/bootstrap/run_chord.py`; `chord/stdlib/loader.py`; ADR-0092/0093 | Integration is implemented/demonstrated; permitted-edge classification is incomplete in reviewed architecture evidence. | ECOS; GOV for governance-service ownership | High | Compiler/runtime boundary, integration architecture |
| **AEC-04** | Plugin architecture is staged: ratified concepts, recorded OQs, assigned ECOS-E implementation work, and operational/production proof are distinct evidence states. | AC-04/10; ADR-DISCOVERY §4/§5 | ADR-0101…0106; ECOS-D closure/successor inputs; Plugin Architecture OQ Review | Architecture ratified; remaining questions and implementation work are routed; production proof is not established by these reports. | ECOS; GOV/authority for routed policy questions; RC for qualification | Critical | ECOS, release qualification, future ADR commissions |
| **AEC-05** | Registry discovery queries and ADR-0106 language-level query/collection semantics are distinct; query-surface asymmetry is already routed as implementation work. | AC-06/07/16; ADR-CAND-05/06; GSR-03/07 | ADR-0099/0106; RegistryLoader; `cognition/query`; registry CLI | Semantic ownership is recorded; cross-surface asymmetry remains implementation/crosswalk work; syntax is not adopted. | ECOS; DX may consume for usability | High | Query implementation, DX documentation, language work |
| **AEC-06** | Resolution vocabulary distinguishes Discovery, Resolution, Selection, Ranking, Filtering, Freeze and Replay; lookup-time ranking remains unevidenced. | TM entries; AC-18 | ADR-0095/0099/0104; runtime resolution surfaces | Vocabulary is defined in scoped ADRs; lookup-time capability ranking is not evidenced. | ECOS | High | Runtime, registry, query design, conformance |
| **AEC-07** | A substantial portion of apparent ADR tension is scope/temporal distinction; no confirmed broad architectural defect was asserted in Pass 1. | Pass 1 synthesis and ADR consistency matrix | ADR set covered by Pass 1 consistency matrix | Review conclusion; specific open questions and record defects remain separately listed. | Future reviewers and the owners recorded per finding | Critical | All future reviews; prevents false-positive remediation |
| **AEC-08** | ADR-0064 duplicate identifier/overlapping scope and nonuniform status metadata are record-level governance problems, distinct from substantive architecture conflict. | AC-05/11/19 | Both ADR-0064 records; `docs/adr/README.md`; ADR status fields | Duplicate identifier is a recorded governance defect; corpus-level status index is incomplete/nonuniform. | ADR corpus governance; FM-M4/GOV coordination as recorded | High | ADR corpus governance, authority discoverability |
| **AEC-09** | Drift/conformance mechanisms exist, while a known ECOS-E implementation mismatch remains assigned; detection is not equivalent to closure. | AC-10/13; GSR-02; AD-07 | ADR-0057/0093/0094/0104; ECOS-E NQ-1; runtime fallback identity path | Controls are specified; NQ-1 is a recorded implementation conflict routed to ECOS-E. | GOV for governance closure; ECOS-E for implementation | High | GOV evidence, implementation conformance, RC qualification |
| **AEC-10** | Authority determinism is less explicit than runtime determinism at same-level conflict, succession, cross-domain exception and ownership intersections. | GSR-01/04/05/06 | ADR conflict/authority records; Path B Charter; cross-domain handoffs | Evidence gap in the reviewed population; not proof that no separate mechanism exists. | Appropriate authority; GOV is a potential future owner | Critical | Governance process discovery and authority review |
| **AEC-11** | Deferred governance, trust, admission and syntax concerns are intentionally recorded-not-adopted; their existence is not itself a defect or an implementation authorization. | ADR-DISCOVERY §4; GSR-03/08 | ADR-0105/0106 and their recorded OQs | Deferred/routed concerns; no policy or syntax adoption inferred. | GOV/authority for policy; language authority/ECOS for syntax | High | GOV, ECOS, language authority |
| **AEC-12** | The FM-M4 review-state conflict is an observed state-record mismatch; Review 01’s analysis does not ratify or close underlying OQs. | ADR-DISCOVERY §1/§4; GSR-04; FMM4-E-02 | FM-M4 D6 status record; Plugin Architecture Open Questions Review 01 | Conflicting activity states are recorded; no authority act is claimed. | FM-M4 / record governance | Medium–High | FM-M4 evidence reconciliation |
| **AEC-13** | EBA-P is a general ratified pattern with strongest cited operational evidence from Cognition; multi-family operation still needs governance review. | AC-17; GSR-08; ECOS-E-06 | ADR-0093; supporting evidence report; future engine-family integration | General pattern ratified; multi-family operation not guaranteed or demonstrated by reviewed evidence. | ECOS / future engine-family owner | High | Future engine-family integration |
| **AEC-14** | Status terms have distinct meanings: Accepted is not Ratified; Ratified is not proof of implementation; Implemented/Demonstrated is not Operational/Production-Proven. | AC-10/19; Pass 3 source table | ADR status fields; ADR-0078 disposition; ECOS-D closure report | Distinctions are explicit; corpus-level formats and status discoverability remain uneven. | FM-M4/GOV for status governance; RC for qualification claims | Critical | ADR indexes, programme status, release decisions |

## 8. Future ADR Commission Backlog

This backlog preserves candidate scope, timing and routing. It is not a mandate to open ADRs; authority may choose an existing ADR amendment, a disposition, programme work, or no action.

| Rank | Candidate / workstream | Class | Trigger / prerequisite | Existing evidence | Routing and non-duplication rule |
|---:|---|---|---|---|---|
| 1 | Resolution outcome taxonomy and cross-layer failure semantics | **B** | Before a stable public resolution-result contract is exposed | ADR-CAND-04; OQ-S05 | ECOS/architecture authority; consume existing inputs and preserve resolved FB-3 direction. |
| 2 | Registry Object category and Plugin identity adoption | **C** | Before category/identity choices are relied on across ecosystem growth | ADR-CAND-01; OQ-S01…S03 | ECOS with authority/GOV; consolidate D-1 rather than filing per-OQ ADRs. |
| 3 | Capability versioning and compatibility composition | **C** | Before standardized versioned Capability matching expands | ADR-CAND-03; OQ-S04 | ECOS with ADR-0006 compatibility owner; authority may resolve without a new ADR. |
| 4 | Plugin identity, publisher, aliases and manifest governance | **C** | Before ecosystem expansion makes identity/manifest choices difficult to reverse | ADR-CAND-02; OQ-S03 | ECOS/authority; keep manifest implementation work in ECOS-E. |
| 5 | Query evaluation across distributed registries | **C** | Before a distributed query contract is relied upon | ADR-CAND-05; OQ-S06 | ECOS with federation/runtime owners; first assess whether authority disposition is enough. |
| 6 | Chord query syntax and canonical grammar adoption | **B, conditional** | Only after authority chooses to adopt a language-level syntax path; before public syntax release | ADR-CAND-06; OQ-S07 | Language authority/ECOS; do not treat examples or current CLI discovery as ratified grammar. |
| 7 | Same-level ADR conflict and interim interpretation procedure | **D / governance** | Before another cross-ADR conflict must be resolved operationally | GSR-01; OQ-S10 | Appropriate authority; Pass 3 identifies an evidence gap, not an existing commission. |
| 8 | Authority succession, post-ratification change and exception lifecycle | **D / governance** | Before a future authority transition or material exception requires adjudication | GSR-02/04/05; OQ-S11/12 | Authority/GOV potential; preserve FM-M4 population limits and existing change records. |
| 9 | Cross-domain handoff/escalation protocol | **D / governance** | When a future decision spans owners and no recipient accepts accountability | GSR-06; OQ-S13 | Existing domain owners and authority; do not create an owner merely to relieve friction. |

**No Class A candidate is supported by the three reports.** ADR-0104 OQ-7 remains a blocking implementation freeze obligation before deterministic registry-candidate progression, but is not an ADR commission.

## 9. Evidence handling and non-duplication rules

1. Retain the three review reports as separate passes; this catalogue summarizes them but does not supersede their detailed evidence.
2. Do not elevate candidate titles, potential mitigations, or evidence packages into authority decisions.
3. Preserve the recorded owner and work class for ECOS-E, GOV, DX, RC and FM-M4 matters. A reference in this catalogue does not reassign the item.
4. Treat “not evidenced in this pass” as an evidence limitation, not proof of non-existence.
5. Treat architectural target, ratified contract, implementation, demonstrated behavior and production operation as separate states.
6. Do not reopen resolved handoffs or resolved FB-3/fabrication ownership while considering adjacent outcome taxonomy.
7. Treat Review 01 as a review record, not a ratification; reconcile its activity-state mismatch with FM-M4 through the appropriate record process.
8. Use the source precedence established in the commission when the reports are consumed by future work; where sources of the same class conflict, preserve the conflict and seek authority disposition rather than choosing by convenience.

## 10. Final synthesis

**Observed:** The three passes produced a terminology and responsibility inventory, ADR consistency and alignment evidence, a reduced dependency/candidate map, and an eight-scenario governance stress test.

**Inferred:** Long-term value lies in preserving the distinction between architectural ownership and implementation proof, and in making intersections—authority conflict, cross-domain handoff, status, terminology and exception lifecycle—easy for later programmes to consume.

**Unresolved:** The catalogue cannot resolve any open architectural or governance question. Those remain with the recorded owners and authorities.

**Programme completion:** Pass 4 is complete. The four commissioned pass reports and this synthesis are the evidence package; no implementation, ADR, authority act or programme assignment has been created.
