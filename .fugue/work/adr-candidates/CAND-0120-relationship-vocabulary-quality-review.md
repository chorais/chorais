# CAND-0120 — ADR Quality Assessment

**Candidate Reviewed:** CAND-0120 — Relationship Vocabulary
**Review Date:** 2026-11-11
**Review Method:** ADR Quality Methodology (AS-T1-D3) — Q-01…Q-10, DR-01, AP-01…AP-10

## Inputs Consumed

- `.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary.md` (candidate under review)
- Architecture Analysis Package role fulfilled by the reviewed ECOS-F extraction package, per established ECOS-F practice:
  - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0120 entry: settled layering; A.3 Open; F8-OQ4 Open; naming authority deferred)
  - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md`
  - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md`
  - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md`
  - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md`
- Ratified baseline: `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md`, `docs/adr/ADR-0116-knowledge-assertion-model.md`, `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md`, `docs/adr/ADR-0118-relationship-model.md`
- Shared Understanding sources by reference: synaptic-model.md (F:3 §9, §10, §16, A.3, F3-D8/D9), distributed-fabric-model.md (F:10.7), knowledge-foundations.md (F:2.8, F:2.11), knowledge-ontology.md (F:1 §10), perspective-model.md (F:4.2/F:4.10/F:4.12/F:4.15), collection-model.md (F8-OQ4)
- Architect direction: ECOS-F ADR Authoring Commission — CAND-0120, and CAND-0120 Authorisation Guidance (2026-11-11)

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement enumerates six precise, bounded deficiencies (no canonical set; epistemic distinctions unratified; layers unratified; A.3 unresolved; no naming convention/authority; vocabulary/interpretation boundary undrawn) and closes with a sharp scoping sentence separating this ADR's concern from CAND-0121's. The problem is demonstrably important: ADR-0118 explicitly routed these concerns here, and the epistemic types ADR-0117/ADR-0118 depend upon remain informal without them.

### Q-02 Context Sufficiency — 5 / 5

The Context section restates the ratified baseline (ADR-0115…0118) with the specific determinations that matter, summarises each source position with its locator, and the stewardship roles used in the decision (RegistryHub, Synaptic, Governance, suppliers) are defined within Determination 4 rather than assumed. A maintainer in five years can understand the decision without the interview corpus; ratified-ADR references (status-evolution event classes, Determination 9 lineage) are normal cross-references to ratified corpus, not assumed oral knowledge.

### Q-03 Alternatives Assessment — 5 / 5

Five genuine options (OC-1…OC-5) span the real design space: flat vocabulary, layered registry (selected), perspective-owned vocabularies, closed fixed set, fully open set. Each is rejected on architectural grounds tied to source material, not preference. Alternatives Rejected (AR-1…AR-5) is distinct from Options Considered and adds a further option shape (synonyms-as-independent-types) not present in the options list.

### Q-04 Decision Justification — 5 / 5

Every determination carries its reasoning chain to source: the layer model to F:3 §9; the epistemic set and definitions to F:10.7; the governance split to ADR-0115 (RegistryHub canonical definitions, Governance acceptance) and F3-D9; the perspective boundary to F3-D8/F:3 §16/F:4.12; the collection boundary to F8-OQ4. The A.3 questions are each answered with a rationale, not an assertion. The naming convention resolves the registered source discrepancy (F:3 §9 lowercase vs F:10.7 title case) explicitly rather than by omission.

### Q-05 Consequence Awareness — 5 / 5

Consequences cover benefits, costs (governance overhead, acceptance latency, curation burden, coordination cost), and explicit trade-offs (curation over freedom; central registry over local vocabularies). Risks are tabulated with likelihood, impact and mitigation, including the honest failure mode of `related_to` accumulation and the pre-registry synonym fragmentation problem.

### Q-06 Architectural Soundness — 4 / 5

The model is coherent and internally consistent: layer = supply path (not privilege); designation protects architectural pins; the pipeline stages (proposal → classification → acceptance → admission → promotion/deprecation) respect all four ADR-0118 constraints by construction; vocabulary never carries acceptance state; epistemic types classify the connection, never the standing. One completeness gap was identified: the classification discipline (Determination 5) explicitly covers discovered relationships but did not, as first drafted, state the interim handling for **asserted** relationships arriving with unadmitted verbs (imports, pre-registry content). An implementer had to infer the interim rule from the fallback position.

*See Finding F-1. Remediated during authoring (Determination 5, position 4) before review close; the residual deduction is recorded for transparency.*

### Q-07 Evidence Quality — 5 / 5

Claims are consistently sourced with locators: F:10.7 definitions adopted "verbatim in substance" and marked as such; the synonym example is traced to A.3; the supplier list is quoted from F:3 §9; the epistemic set is marked candidate-grade and elevated to ratified with the elevation itself recorded as the decision. No speculation is presented as fact; the F:3 §3 provisional framing is correctly absent (handled in ADR-0118).

### Q-08 Future Maintainability — 5 / 5

Successor routing is explicit and per-concern (CAND-0121 storage and alias encoding; CAND-0122 lens vocabulary fields and conflict reconciliation; CAND-0126 per-type policy mechanics; CAND-0128 F8-OQ4; CAND-0130 discovery/classification mechanics; CAND-0137 mesh consumption of the epistemic set). Revisit conditions are embedded in the model itself: Reserved types require formal amendment of the pinning ADR; Extended→Core promotion requires architectural ratification; deprecation is defined. Each successor can author against this ADR without reopening semantics.

### Q-09 Traceability — 5 / 5

Traceability operates in both directions: every ratified position cites its source locator, and every routed concern names its consuming ADR. The provenance block records the full input chain including the CAND-0119 readiness Output 6 successor guidance whose four items (Vocabulary Ownership, Acceptance-State Semantics, Relationship Type Governance, Supersession Vocabulary Alignment) are all demonstrably consumed — D4 (governance), D2 position 4 (acceptance-state boundary), D4 pipeline (governance pattern), and the `supersedes`/`refines` lineage alignment respectively.

### Q-10 Governance Independence — 5 / 5

The ADR stands alone: the argument rests on the ratified corpus and source definitions, not on process. The provenance block is metadata about origin; removing it would not invalidate any reasoning. The one governance-flavoured sentence ("Governance determines acceptance. Synaptic stewards relationships and classification. RegistryHub records canonical vocabulary.") is ratified architectural stewardship from ADR-0115, not Fugue process language.

## Total Score

**49 / 50 — PASS** (Strong ADR; band 40–50)

## Strength Assessment

- The ADR correctly stays on the "what Relationships mean" side of the ADR-0118 boundary and says so explicitly; no ratified relationship semantics are restated as new decisions.
- All seven A.3 open questions are resolved with named stewards and a defined pipeline — the register's largest Open area for this candidate is closed at architectural grade.
- The Core/Extended/Reserved designation taxonomy is a genuine refinement of the commission's per-family status requirement, anchoring Reserved designations to specific ratified ADR determinations rather than to taste.
- The naming discrepancy between source documents (lowercase vs title case) is resolved rather than silently normalised.
- Boundary discipline is strong: collection values, per-type governance policy, storage, discovery mechanics and perspective semantics are all explicitly routed.

## Evidence Assessment

Evidence classification is comprehensive. Source positions are cited with locators throughout; adopted definitions are marked as adopted; the epistemic set's promotion from candidate-grade (F:10.7) to ratified is itself recorded as a decision of this ADR rather than silently inherited. No unsupported claims were found. One prior-gap (asserted-relationship interim handling) was identified and remediated during authoring.

## Risk Assessment

The ADR does not under-weight risk. The risk register covers throughput bottleneck, pre-existing synonym fragmentation, candidate flooding, Reserved-type drift, `related_to` accumulation and policy-expectation mismatch, each with a mitigation. The most consequential residual risk — governance acceptance latency suppressing emergent meaning — is mitigated by the Extended layer and the `related_to` fallback, and the residual exposure is honestly recorded rather than declared solved.

## Missing Alternatives Assessment

No material alternatives are missing. OC-1…OC-5 plus AR-5 span the plausible design space for vocabulary governance. One exotic shape — per-domain federated registries with automated cross-registry mapping — is a variant of OC-3 (perspective/collection-owned vocabularies) and fails for the same fragmentation reasons recorded there; its omission does not weaken the assessment.

## Reproducibility Assessment

**DR-01: PASS.** A competent architect holding the ADR and its cited evidence could reconstruct every determination: the layer model follows from the settled F:3 §9 position; the canonical set follows from the union of the F:3 §9 core examples and the F:10.7 epistemic definitions plus the Reserved-pinning rule; the governance split follows from ADR-0115's stewardship settlement and the CAND-0119 successor guidance; the naming convention follows from the recorded source discrepancy and the resolution authority. No step relies on unrecorded context.

## Anti-Pattern Register

| # | Anti-Pattern | Result |
| --- | --- | --- |
| AP-01 | Solution Looking For Problem | Not found — problem is bounded, enumerated, and mandated by ADR-0118's Non-Goals routing |
| AP-02 | Single Option ADR | Not found — five options plus five rejected alternatives |
| AP-03 | No Trade-Off Analysis | Not found — trade-offs section is explicit |
| AP-04 | Benefits Only | Not found — costs, risks, trade-offs all present |
| AP-05 | Appeal To Authority | Not found — justification is source- and architecture-based throughout |
| AP-06 | Architectural Vagueness | Not found — types, designations, pipeline stages and stewards are defined |
| AP-07 | No Consequence Analysis | Not found |
| AP-08 | Missing Evidence | Not found — claims carry locators; adopted definitions marked as adopted |
| AP-09 | No Revisit Guidance | Not found — promotion, deprecation and Reserved-amendment conditions state when the model may change |
| AP-10 | Governance As Justification | Not found — the stewardship sentence is ratified architecture, and no Fugue process term is used as reasoning |

## Findings Register

| ID | Severity | Location | Finding | Status |
| --- | --- | --- | --- | --- |
| F-1 | Minor | Determination 5 (classification discipline) | As first drafted, the fallback rule covered discovered relationships only; the interim handling of **asserted** relationships arriving with unadmitted verbs (imports, pre-registry content) was left implicit. An implementer would have had to infer that such relationships are recorded under `related_to` with the supplied verb preserved as provenance. | **Remediated during authoring** — Determination 5, position 4 added before review close, per the established ECOS-F authoring pattern |

No Critical findings. No Major findings.

## Observations

| ID | Observation |
| --- | --- |
| O-1 | `contains` is admitted as Core while its collection-specific semantics remain Open (F8-OQ4). This is deliberate and routed to CAND-0128; successor authors should treat the Core admission as structural, with collection semantics layered by CAND-0128 without redefinition. |
| O-2 | Extended→Core promotion requires "architectural ratification" (Determination 6). The mechanism is the external authority act consistent with ECOS-F disposition practice; CAND-0126 may formalise the pipeline mechanics without reopening the semantics. |
| O-3 | The boundary between core `governs` and prospective Extended governance-family types (`authorises`, `ratifies` — F:3 §16 Governance Perspective) is noted in the D3 semantics table but the governance-family Extended set is not enumerated. Correctly deferred; CAND-0126 vocabulary policy may enumerate it. |

## Improvement Recommendations

**Required Actions:** None.

**Recommended Actions:** None outstanding — F-1 remediated during authoring.

**Optional Actions:**

| ID | Location | Action |
| --- | --- | --- |
| R-1 | Determination 6 | CAND-0126 may formalise what "architectural ratification" of a Core promotion entails as part of its governance pipeline mechanics (observation O-2); no action required in this ADR. |
| R-2 | Determination 2 | CAND-0128 should record, when resolving F8-OQ4, whether any Extended collection-family types compete with `contains`/`related_to` semantics, given the alias-reconciliation rule (observation O-1). |

## Readiness Recommendation

**READY — recommend proceeding to readiness determination.**

The ADR scores 49/50 (PASS band) with DR-01 PASS, no Critical or Major findings, one Minor finding remediated during authoring, and clean boundary discipline against the ADR-0118 closed list, the ADR-0117 confidence/challenge semantics, and the CAND-0126/CAND-0128/CAND-0130 reserved scopes. All seven A.3 questions are resolved and the commission's AC-01…AC-09 authoring criteria are satisfied on the evidence reviewed. Readiness categorisation and disposition remain matters for the separate readiness determination and external authority, per process discipline.
