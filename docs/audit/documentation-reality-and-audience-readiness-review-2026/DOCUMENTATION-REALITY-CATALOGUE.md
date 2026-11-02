# Burn Batch 03 — Documentation Reality Catalogue

| Field | Value |
|---|---|
| **Review** | Chorais Strategic Review Programme |
| **Pass** | 5 — Documentation Reality Synthesis |
| **Status** | Complete; awaiting confirmation before Pass 6 |
| **Basis** | [Strategic Audience Readiness](STRATEGIC-AUDIENCE-READINESS.md); [Delivery Audience Readiness](DELIVERY-AUDIENCE-READINESS.md); [Practitioner Audience Readiness](PRACTITIONER-AUDIENCE-READINESS.md); [Audience Narrative Simulation](AUDIENCE-NARRATIVE-SIMULATION.md) |
| **Purpose** | Preserve cross-audience evidence about what explanations can be generated today, where translation fails, and which evidence classes recur. This is synthesis, not a writing plan or ownership decision. |

## 1. Synthesis boundary

This catalogue uses only Burn Batch 03 Passes 1–4. It does not conduct another repository audit, validate implementation or operations, or introduce external evidence. Scores, readiness labels, gaps, and likely programme consumers are carried forward from those passes; this catalogue does not upgrade inferred or unsupported content into fact.

The readiness grade measures audience communication readiness, not architecture quality. “Translation gap” means an audience-relevant explanation cannot be generated from the existing evidence without additional interpretation or support. It is not a defect or a commission. Future programme names identify potential evidence consumers only and do not establish, change, or transfer ownership.

## 2. Cross-audience synthesis

Across the thirteen audiences, three are graded Good, seven Partial, and three Weak. No audience is graded Excellent or Absent.

| ID | Recurring theme and evidence basis | Current status | Likely evidence consumers | Evidence value | Future utility |
|---|---|---|---|---|---|
| **B3-SYN-01** | **Technical mechanisms are more explainable than business, enterprise, or product outcomes.** Pass 1 finds strong CTO architecture evidence but weak CEO opportunity and Product Executive product-family coverage; Passes 2–3 find delivery and practitioner mechanisms stronger than validated deployment, staffing, or operational outcomes; Pass 4 shows these breaks recur across outlines. | Repeated communication boundary; no external outcomes established | DX; ECOS; RC | Critical | Preserve the distinction between documented internal mechanisms and claims about customers, enterprise fit, or business value. |
| **B3-SYN-02** | **The runtime, language pipeline, and QA/replay surfaces support the strongest practitioner narratives.** Pass 2 rates Technical Lead Good; Pass 3 rates Runtime Engineer and QA Engineer Good; Pass 4 shows concrete outlines can be generated from interface, invariant, replay, and validation material. | Supported by repository documentation; not independently runtime-validated | RC; DX | High | Retain a reusable baseline of what technical roles can already be told from current sources. |
| **B3-SYN-03** | **Audience narratives repeatedly assemble identity, component scope, maturity, and authority from separate source families.** Passes 1–3 record cross-reading and scope boundaries; Pass 4 finds these same qualifications recur in strategic, delivery, and practitioner outlines. | Repeated translation burden; not an ownership or architecture defect | DX; ECOS; GOV; FM-M4; RC | Critical | Avoid rebuilding the same context in future audience evidence; preserve source and status distinctions. |
| **B3-SYN-04** | **Normative detail does not always yield a practical role workflow.** Plugin ADRs define a substantial model, and provider/runtime/governance references define behavior, while Passes 2–3 find practical end-to-end paths incomplete or distributed for Plugin Author, Provider Author, and Governance Engineer. | Partial: conceptual evidence exists; workflow completeness varies | ECOS; DX; GOV; RC | High | Distinguish an architectural model from an author, validation, or operating procedure. |
| **B3-SYN-05** | **Operations, team planning, deployment, and enterprise fit have weaker evidence than local technical use.** Passes 2–3 record examples and observability workflows alongside unsupported SLO, staffing, deployment topology, and recovery claims; Pass 4 shows those sections cannot be completed without inference. | Unsupported for the specific claims; absence is not evidence that capabilities do not exist | RC; GOV; Unknown | Critical | Keep operational and workforce claims explicitly bounded when future audiences consume technical docs. |
| **B3-SYN-06** | **Evidence status and record class affect every audience translation.** The readiness passes repeatedly distinguish documentation, normative ADRs, implementation references, tests, accepted audit evidence, and unsupported external outcomes. | Confirmed as a cross-audience evidence discipline | GOV; FM-M4; RC | High | Preserve provenance and prevent an outline from flattening evidence classes into one persuasive but unsupported narrative. |
| **B3-SYN-07** | **No audience outline establishes adoption, contributor behavior, market fit, or production readiness.** The source passes carry forward Burn Batch 02 limits, and the simulation marks these claims unsupported where they arise. | Unknown / unsupported by this review | Unknown; likely consumers vary | Critical | Prevent future reuse of generated outlines as customer, market, operational, or workforce validation. |

## 3. Strategic Readiness Register

| ID | Audience | Documentation Reality | Score / Grade | What can be explained | Principal boundary |
|---|---|---|---|---|---|
| **B3-STR-01** | CEO | Weak | 9/25 — Weak | Project-stated technical identity, rationale, and salient architecture/traceability claims | Customer, buyer, market, business opportunity, commercial value, and external differentiation are unsupported. |
| **B3-STR-02** | CTO | Partial | 17/25 — Partial | Chord-to-runtime model, determinism/replay claims, governance, boundaries, and ecosystem architecture | Enterprise operating implications, deployment limits, scale, and external comparative value are not established. |
| **B3-STR-03** | Product Executive | Weak | 12/25 — Weak | Technical capability inventory and component references | Definitive product family, priority audience, user value, roadmap, and project-wide maturity crosswalk are not established. |

**Evidence basis:** Pass 1 scorecards and findings; Pass 4 sections 2.1–2.3. The scores measure narrative readiness, not strategic importance or architecture quality.

## 4. Delivery Readiness Register

| ID | Audience | Documentation Reality | Score / Grade | What can be explained | Principal boundary |
|---|---|---|---|---|---|
| **B3-DEL-01** | Technical Lead | Good | 18/25 — Good | Chord authoring, runtime interfaces, providers/MCP, diagnostics, replay, and selected constraints | One unified extension/maturity map and workload-specific operational limits are not established. |
| **B3-DEL-02** | Solutions Architect | Partial | 13/25 — Partial | Internal components, provider/MCP interfaces, and governance/runtime contracts | Validated enterprise topology, interoperability, compliance, SLO, and deployment guarantees are not established. |
| **B3-DEL-03** | Engineering Manager | Partial | 13/25 — Partial | Technical learning topics, contributor entrypoints, and selected workflows | Validated competencies, onboarding duration, staffing, and operational responsibilities are not established. |

**Evidence basis:** Pass 2 scorecards and findings; Pass 4 sections 3.1–3.3.

## 5. Practitioner Readiness Register

| ID | Audience | Documentation Reality | Score / Grade | What can be explained | Principal boundary |
|---|---|---|---|---|---|
| **B3-PRA-01** | Runtime Engineer | Good | 18/25 — Good | Runtime entrypoints, invariants, API freeze, provider/MCP lanes, errors, replay, and diagnostics | A unified extension/maturity map and deployment-specific runtime limits are not established. |
| **B3-PRA-02** | QA Engineer | Good | 19/25 — Good | Invariants, run/test/diagnostic distinctions, replay-oracle procedures, selected test roles, and failure semantics | Current suite status, full coverage, and complete invariant-to-test traceability were not established. |
| **B3-PRA-03** | AI Engineer | Partial | 14/25 — Partial | Cognition pipeline, runtime inputs, provider modes, governance context, and trace outputs | Model quality, AI evaluation outcomes, production suitability, and full system integration narrative are unsupported. |
| **B3-PRA-04** | Plugin Author | Weak | 12/25 — Weak | Ratified plugin/distribution/manifest and related architectural concepts | A complete authoring, validation, packaging, testing, publishing, and lifecycle workflow is not established. |
| **B3-PRA-05** | Provider Author | Partial | 15/25 — Partial | Capability namespaces, binding, MCP lane, examples, and catalogue contribution rules | One provider implementation-to-operation workflow and third-party readiness evidence are not established. |
| **B3-PRA-06** | Governance Engineer | Partial | 14/25 — Partial | Merge/admissibility gates, runtime constraints, failure semantics, and audit surfaces | End-to-end practitioner workflow, complete traceability, and a consolidated navigation/glossary are not established. |
| **B3-PRA-07** | Operator / SRE | Partial | 15/25 — Partial | Trace/debug/profile/determinism/lineage/replay workflows and Presence startup parameters | Production deployment, hardening, SLOs, alerting, incident response, retention, recovery, and on-call model are unsupported. |

**Evidence basis:** Pass 3 scorecards and findings; Pass 4 sections 4.1–4.7. Ratings do not validate implementation, test execution, provider operation, or production service behavior.

## 6. Evidence Coverage Catalogue

| ID | Evidence package | Source evidence represented | Coverage boundary | Likely consumers |
|---|---|---|---|---|
| **B3-EV-01** | Chord-to-runtime technical model | Language overview, runtime references, architecture entrypoints, examples, and selected contracts | Documents intended/claimed mechanisms; this review did not revalidate runtime behavior. | RC; DX |
| **B3-EV-02** | Runtime and replay quality surfaces | Runtime invariants, API freeze, envelopes, replay metadata, canonical-oracle and test guidance | Does not establish current CI results, complete coverage, or total invariant-to-test mapping. | RC; GOV |
| **B3-EV-03** | Provider, MCP, and capability model | Capability namespaces, deterministic binding, MCP envelopes, provider examples, catalogue contribution rules | Runtime consumer path is clearer than provider author lifecycle; catalogue labels itself scaffold. | ECOS; RC |
| **B3-EV-04** | Governance semantics and authority context | Governance model, execution gates, provider constraints, failure semantics, ADR and accepted review boundaries | Semantic detail does not provide complete role workflow or external practitioner interpretation. | GOV; FM-M4; DX |
| **B3-EV-05** | Cognition/AI interaction surfaces | Cognition architecture/runtime, modes, outputs, trace and observability tooling | Does not evidence model quality, safety effectiveness, external provider reliability, or production fitness. | ECOS; RC; GOV |
| **B3-EV-06** | Observability and operator interaction | Envelope-oriented trace, debug, profile, determinism, lineage, replay, and Presence CLI references | Local inspection workflows do not establish a production SRE model. | RC; GOV; DX |
| **B3-EV-07** | Historical and authority lineage | Accepted Burn Batch 01/02 corpora and the provenance/record-class distinctions they preserve | Historical preservation and accepted evidence do not imply complete discoverability or current operational status. | FM-M4; GOV; DX |
| **B3-EV-08** | Audience evidence limits | Pass 1–4 boundaries concerning market, adoption, deployment, staffing, and observed user behavior | These claims remain unsupported unless independently evidenced elsewhere. | All future consumers |

## 7. Translation Gap Register

“Gap” denotes a section an audience narrative cannot currently complete from the evidence used in this review.

| ID | Translation gap | Affected audiences | Evidence class | Why the narrative stops | Likely evidence consumers |
|---|---|---|---|---|---|
| **B3-TG-01** | Technical identity to product-family definition | CEO; Product Executive; Technical Lead; AI Engineer | Inferred / partial | Multiple component and product framings are documented, but a definitive family crosswalk is not established. | DX; ECOS |
| **B3-TG-02** | Project-stated purpose to customer/business opportunity | CEO; Product Executive | Unsupported | No customer, buyer, market, commercial, or business outcome evidence was used. | Unknown |
| **B3-TG-03** | Internal mechanisms to enterprise architecture fit | CTO; Solutions Architect; Product Executive | Unsupported / inferred | Architecture and integration surfaces do not establish deployment topology, interoperability, compliance, or scale. | ECOS; RC; GOV |
| **B3-TG-04** | Component versions and stages to a maturity crosswalk | CTO; Product Executive; Technical Lead; Runtime Engineer; Provider Author | Partial | README, package, API, and catalogue stage signals have different scopes and no established consolidated interpretation. | RC; DX; FM-M4 |
| **B3-TG-05** | Normative extension model to practical author procedure | Plugin Author; Provider Author | Partial / unsupported | ADRs and runtime/catalogue references establish concepts and selected behavior, not a complete create-to-publish workflow. | ECOS; DX; RC |
| **B3-TG-06** | Governance semantics to practitioner operating process | Governance Engineer; QA Engineer; Solutions Architect | Partial | Rules and gates are documented, but policy-to-test-to-operation workflow and full traceability are not established. | GOV; RC; DX |
| **B3-TG-07** | Observability tools to production SRE practice | Operator / SRE; Solutions Architect | Unsupported | Inspection commands and UI parameters do not establish deployment, SLO, alerting, incident, retention, or recovery procedures. | RC; GOV |
| **B3-TG-08** | Technical learning topics to team skills and onboarding | Engineering Manager; Technical Lead | Unsupported / inferred | Guides expose topics and entrypoints, not validated competencies, ramp-up times, staffing, or task success. | DX; RC; ECOS |
| **B3-TG-09** | Test definitions to verified quality state | QA Engineer; Runtime Engineer; Governance Engineer | Partial | Documents identify suites and procedures; this review did not run them or establish complete coverage and current CI state. | RC; GOV |
| **B3-TG-10** | Repository claims to external outcomes | All audiences | Unsupported | No user research, adoption measurement, market comparison, deployment validation, or workforce evidence was added in Passes 1–4. | Unknown; varies by concern |

## 8. Narrative Strength Register

| ID | Narrative strength | Evidence basis in Passes 1–4 | Strength boundary | Likely consumers |
|---|---|---|---|---|
| **B3-NS-01** | Explicit Chord-to-runtime mechanism story | Passes 1–3 record parse/IR/EffectiveIR/runtime and associated diagnostics | Strong technical account; not a full business or enterprise-value narrative. | CTO; Technical Lead; Runtime Engineer; QA Engineer |
| **B3-NS-02** | Runtime contracts and replay/test explanation | Runtime overview, API freeze, invariants, replay guidance, example test references | Documentation evidence; no current test run or complete coverage claim. | Runtime Engineer; QA Engineer |
| **B3-NS-03** | Governance and admissibility semantics | Governance model, execution model, failure semantics, ADR boundary evidence | Conceptual and semantic strength; practitioner navigation and external interpretation remain partial. | CTO; Governance Engineer; QA Engineer |
| **B3-NS-04** | Provider binding and MCP explanation | Capability namespace, deterministic binding rules, MCP lane/envelopes, provider example | Runtime integration story is clearer than third-party provider author lifecycle. | Technical Lead; Provider Author; AI Engineer |
| **B3-NS-05** | Inspectable execution and observability workflows | Observability guide, diagnostics, replay, trace and Presence entrypoints | Local inspection is documented; production SRE readiness is not established. | Operator / SRE; Runtime Engineer; QA Engineer |
| **B3-NS-06** | Ratified plugin architecture vocabulary | ADR-0101 through ADR-0106 and accepted historical/authority context | Normative foundation; not a complete practical author tutorial or proof of ecosystem activity. | Plugin Author; Governance Engineer; ECOS |

## 9. Audience Risk Register

These are risks of mis-explanation or over-interpretation, not observed audience behavior.

| ID | Conditional audience risk | Evidence basis | Status | Likely consumers | Evidence value |
|---|---|---|---|---|---|
| **B3-AR-01** | Executive readers may treat technical differentiation language as evidence of market advantage or customer value. | Pass 1 CEO gaps; Pass 4 business/market sections marked unsupported | Inferred risk; no market evidence | DX; ECOS | Critical |
| **B3-AR-02** | Enterprise readers may interpret internal contracts or “distributed” language as a validated deployment guarantee. | Pass 2 Solutions Architect; accepted Burn Batch 02 uncertainty; Pass 4 deployment boundary | Inferred risk; deployment not validated | ECOS; RC | Critical |
| **B3-AR-03** | Product audiences may combine component versions and scaffold labels into one project-wide maturity judgment. | Passes 1–3; accepted Burn Batch 02 evidence; Pass 4 maturity repetition | Partially evidenced interpretation risk | RC; DX; FM-M4 | High |
| **B3-AR-04** | Practitioners may treat a ratified conceptual model as an available end-to-end author workflow. | Pass 3 Plugin/Provider Author assessments; Pass 4 extension boundaries | Inferred risk; workflow evidence incomplete | ECOS; DX; RC | High |
| **B3-AR-05** | Operators may treat local observability examples or UI startup instructions as production operational guidance. | Pass 3 Operator/SRE; Pass 4 operations boundary | Inferred risk; production model unsupported | RC; GOV | High |
| **B3-AR-06** | Managers may translate a list of technical concepts into staffing, effort, or productivity assumptions without evidence. | Pass 2 Engineering Manager; Pass 4 team-planning boundary | Unsupported outcome | DX; Unknown | High |
| **B3-AR-07** | Governance and QA explanations may imply full implementation/test coverage where only selected contracts and procedures are documented. | Passes 2–3 QA/Governance; Pass 4 quality-status boundary | Partial evidence; coverage not established | GOV; RC | High |
| **B3-AR-08** | Narrative polish may conceal unsupported sections by joining supported facts with unmarked inference. | All role outlines; Pass 4 method and boundary markers | Cross-audience risk | All future consumers | Critical |

## 10. Future Programme Evidence Register

The programme names below identify likely future evidence consumers only. They are not work assignments, confirmed ownership, or mandates.

| ID | Likely consumer | Evidence package | Pass basis | Current status | Future utility |
|---|---|---|---|---|---|
| **B3-FP-01** | **DX** | Audience readiness scores, first-contact and role journeys, translation gaps for identity, navigation, learning paths, and practitioner workflows | Passes 1–4, especially audience scorecards and narrative simulation | Readiness baseline; no documentation work commissioned | Compare future audience-facing evidence without repeating role-by-role repository analysis. |
| **B3-FP-02** | **ECOS** | Product/component interpretation, plugin/provider author narrative, ecosystem and capability translation boundaries | Passes 1–4 | Conceptual and catalogue evidence exists; adoption and author outcomes remain unestablished | Preserve distinctions between normative ecosystem architecture, author workflow, and demonstrated participation. |
| **B3-FP-03** | **GOV** | Governance semantics, authority and record-class boundaries, governance-to-practitioner translation gaps | Passes 1–4 | Semantics documented; consolidated practitioner workflow and user interpretation not established | Reuse the authority and governance evidence boundaries in future communication work. |
| **B3-FP-04** | **RC** | Runtime, API, replay, QA, maturity, deployment, and SRE evidence boundaries | Passes 1–4 | Technical contracts and selected procedures documented; operational outcomes not validated here | Keep runtime capability claims and production evidence claims distinct. |
| **B3-FP-05** | **FM-M4** | Historical authority lineage, accepted Burn Batch 01/02 records, evidence source classes, and status provenance | Passes 1 and 4 consume accepted prior corpora; Passes 2–3 use those boundaries | Preserved evidence; this synthesis does not reconcile or reclassify historical state | Retain provenance when future audience narratives reuse historical or authority claims. |
| **B3-FP-06** | **All future consumers** | Audience-by-audience readiness and unsupported-claim register | All passes | Repository-grounded synthesis; no external validation | Prevent repeated analysis and prevent inference from being presented as observed outcome. |

## 11. Synthesis conclusion

Burn Batch 03's first five passes show that Chorais can explain many of its internal technical mechanisms, particularly the Chord-to-runtime path, runtime contracts, selected governance semantics, replay, and testability. These narratives are strongest for technical and QA practitioners. The same repository is less ready to explain a business opportunity, a definitive product family, enterprise deployment fit, team readiness, production SRE practice, or a plugin author's end-to-end workflow.

The recurrent limitation is translation rather than a general absence of technical material: the audience must connect identity, architecture, governance, implementation, maturity, and historical authority across different sources. Where external outcomes, deployment conditions, skills, or operational service facts are required, the explanation stops. Polished prose cannot resolve those evidence limits.

This catalogue preserves those readiness distinctions and likely future consumers without recommending work, creating ownership, or asserting audience outcomes.
