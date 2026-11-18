# CAND-0121 — ADR Quality Assessment

**Candidate Reviewed:** CAND-0121 — Relationship Storage Representation
**Review Date:** 2026-11-11
**Review Method:** ADR Quality Methodology (AS-T1-D3) — Q-01…Q-10, DR-01, AP-01…AP-10

## Inputs Consumed

- `.fugue/work/adr-candidates/CAND-0121-relationship-storage-representation.md` (candidate under review)
- Architecture Analysis Package role fulfilled by the reviewed ECOS-F extraction package, per established ECOS-F practice:
  - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0121 entry: aggregates operational-not-conceptual; F3-OQ10/F12-OQ2 materialisation Open and "reserved for this ADR"; sources Addendum B, F:3.13, F:3.14, operational §10 F:12.9, ontology §10)
  - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (keep-independent ruling for the relationship ADR family)
  - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0121 optional track; depends on 0119; 0143/0144 beneficial not blocking)
  - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (optional-track sequencing; sequencing note 1 — later-Wave operational concepts consumed at concept grade)
  - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md`
- Ratified baseline: `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md`, `docs/adr/ADR-0116-knowledge-assertion-model.md`, `docs/adr/ADR-0118-relationship-model.md`, `docs/adr/ADR-0119-relationship-vocabulary.md` (plus ADR-0117 as consumed by ADR-0118 Determination 8)
- Shared Understanding sources by reference: synaptic-model.md (F:3 §2/§13, Addendum B Relationship Data Model and Relationship Aggregates, A.6, F3-D5/D7/D8, F3-OQ10), operational-model.md (F:12 §4/§6/§9/§10, F:12.3, F:12.8, F:12.9), knowledge-ontology.md (F:1 §10), distributed-fabric-model.md (F:10), knowledge-foundations.md (F:2.7)
- Successor guidance input: `.fugue/work/adr-candidates/CAND-0120-relationship-vocabulary-readiness-determination.md` (Output 6 — Registry Storage Boundaries, Alias Representation, Vocabulary Reference Model, Canonical Entry Preservation)
- Architect direction: ECOS-F ADR Authoring Commission — CAND-0121 Relationship Storage Representation (2026-11-11)

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement enumerates six precise, bounded deficiencies (no storage form for the ratified 16-field responsibility structure; ADR-0119 registry invariants unenforced at storage level; alias-candidate state unrepresented; F3-OQ10/F12-OQ2 aggregate materialisation unresolved; persistence and history unbounded at storage grade; successor storage invariants unrecorded). The closing scoping sentence cleanly separates this ADR's concern ("how ratified relationship semantics are represented and persisted without storage redefining meaning") from ADR-0118 (stewardship) and ADR-0119 (meaning). Importance is demonstrable: ADR-0118 Determinations 8 and 10 and the ADR-0119 successor guidance explicitly route here, and F3-OQ10/F12-OQ2 were formally deferred to this ADR by the register.

### Q-02 Context Sufficiency — 5 / 5

The Context section restates the ratified baseline with the specific determinations that matter (ADR-0118 D1/D2/D8/D10; ADR-0119 registry invariants and routed storage boundaries) and summarises the Shared Understanding substrate with locators (F:3.13/F:3.14, F:12.3, F:12 §6/§9, A.6, F:1 §10). Terminology is defined where used — the four storage classes in Determination 1, the polymorphic participant reference in Determination 2. Critically, the Addendum B working-model field name "Fact Status" versus the ratified Relationship Acceptance State is explained with its source rather than assumed. A maintainer in five years can understand the decision without oral knowledge.

### Q-03 Alternatives Assessment — 5 / 5

Five genuine options (OC-1…OC-5) span the real design space: storage as semantic authority, representation subordinated to semantics (selected), aggregates as canonical store, no dedicated registry storage, and a full recomputation regime. Each rejection is architectural and source-grounded, not preferential. Alternatives Rejected adds a further option shape not in the options list — AR-5, per-record semantic versioning of type references — with a real cost/benefit rationale (entry identity plus retained deprecated entries already preserve interpretability).

### Q-04 Decision Justification — 5 / 5

Every determination carries its reasoning chain to source: the four-class storage model to F:3.14 and F:12.3; the field-responsibility table to ADR-0118 Determination 8 with the Fact-Status naming correction explicitly attributed to that determination's ratified ruling; the vocabulary reference model to ADR-0119 Determinations 4–7; alias representation to the ADR-0119 alias model and CAND-0119 successor guidance; registry Tier-1 classification derived transparently from F:12.3's consequence-of-loss principle applied to the registry's ADR-0115 role. The centrepiece — Determination 7's rebuildability invariant — genuinely resolves F3-OQ10/F12-OQ2 rather than deferring it: any materialisation combination is permitted precisely because full reconstructibility from canonical records makes the choice operational and semantically inert.

### Q-05 Consequence Awareness — 5 / 5

Consequences are balanced: five benefits, four cost classes (reference indirection, indefinite history retention, aggregate staleness management, dual record/registry structure maintenance) and two explicit trade-offs (correctness over convenience; derived optimism). The risk table carries six risks with likelihood, impact and mitigation, including the honest failure modes — registry unavailability degrading hot-path interpretation, and consumers treating stale aggregates as truth — rather than declaring them solved.

### Q-06 Architectural Soundness — 4 / 5

The model is coherent and complete against the commission's ten required outcomes: storage preserves but never defines; the record table maps all sixteen ratified fields; registry invariants become structural; aggregates are decisively classified with an invariant that makes every operational choice safe. One completeness gap was identified: Determination 6, position 2, as first drafted, left it ambiguous whether confidence-change history is a mandatory preservation class or deployment-optional ("confidence evolution where recorded"). Successor authors — particularly CAND-0126 (governance mechanics against acceptance-state and confidence history) and CAND-0137 (confidence evolution through mesh re-evaluation) — would have had to guess the intended discipline.

*See Finding F-1. Remediated during authoring (Determination 6, position 2) before review close; the residual deduction is recorded for transparency.*

### Q-07 Evidence Quality — 5 / 5

Claims are consistently sourced with locators. Authored extensions are transparent about being authored: the registry's Tier-1 classification is explicitly derived (F:12.3's consequence-of-loss principle + ADR-0115 RegistryHub canonical-definition ownership) rather than silently inherited from a source list that does not literally enumerate the registry. Adopted working-model structures are marked as such ("per the working model") where the ratified source differs, and the Behaviour field values carry the distinction from ADR-0117 Assertion behaviour profiles. No speculation is presented as fact.

### Q-08 Future Maintainability — 5 / 5

Successor routing is explicit and per-consumer (CAND-0122, CAND-0126, CAND-0128, CAND-0130, CAND-0137, CAND-0143/0144), each with the named storage surfaces it consumes and the behaviours it authors. Revisit conditions are embedded: no successor may redefine record structure, registry invariants or the aggregate classification without amendment to this ADR (Determination 8, position 7); operational persistence mechanics are bounded by the rebuildability invariant and explicitly deferred. The Fact-Status field-naming drift risk is carried into implementation practice via the risk register.

### Q-09 Traceability — 4 / 5

Traceability operates in both directions: the provenance block records the full input chain including the CAND-0119 readiness Output 6 successor guidance, whose four items (Registry Storage Boundaries, Alias Representation, Vocabulary Reference Model, Canonical Entry Preservation) are all demonstrably consumed in Determinations 3–5; every ratified position cites its source locator. One citation defect was found: Determination 6, position 2, cited "(Determination 9)" unqualified — under the ADR's own convention (unqualified determinations are self-references), this pointed at this ADR's Determination 9 (Storage Boundaries) rather than the intended ADR-0118 Determination 9 (lineage semantics), the qualified form used elsewhere in the same determination.

*See Finding F-2. Remediated during authoring before review close; the residual deduction is recorded for transparency.*

### Q-10 Governance Independence — 5 / 5

The ADR stands alone: every determination rests on the ratified corpus and the Shared Understanding source findings, not on process. Stewardship references (RegistryHub stewards canonical definitions, Governance determines acceptance, Synaptic stewards usage) are ratified ADR-0115/ADR-0119 architecture, not Fugue process language. The provenance block is origin metadata; removing it would not invalidate any reasoning. The invariants — addressability, reference integrity, rebuildability, semantic inertness of storage evolution — are architectural and survive outside any process context.

## Total Score

**48 / 50 — PASS** (Strong ADR; band 40–50)

## Strength Assessment

- The ADR stays strictly on the representation side of the ADR-0118/ADR-0119 boundary and enforces it bidirectionally (Determination 9): storage cannot redefine meaning, and storage evolution can never constitute a semantic act.
- The rebuildability invariant (Determination 7) is a genuine, elegant resolution of the register's formally-deferred F3-OQ10/F12-OQ2: instead of choosing one materialisation strategy, it makes every strategy safe and routes the choice to operations — exactly the right grade for an architecture ADR.
- The vocabulary reference model cleanly consumes ADR-0119 without leakage: records reference entry identities, cached names are non-authoritative, unadmitted verbs fall back to `related_to` with provenance preservation, and per-record type versioning is rejected with a reasoned alternative (AR-5).
- The registry receives a proper storage model with storage-enforced Reserved protection ("reject, never silently permit") and indefinite deprecated-entry retention.
- Recovery, snapshot and aggregate postures are consistent with F:12's hierarchical model, with aggregates restore-last and canonical writes decoupled from aggregate update failure.

## Evidence Assessment

Evidence classification is comprehensive. Source positions are cited with locators throughout; the registry Tier-1 extension is transparently reasoned rather than asserted as inherited; adopted working-model content is marked as working-model where ratified semantics differ (the Relationship Acceptance State correction being the load-bearing case). No unsupported claims were found. Two gaps (confidence-history class ambiguity; one ambiguous internal citation) were identified and remediated during authoring.

## Risk Assessment

The ADR does not under-weight risk. The register covers registry availability, aggregate divergence treated as truth, history retention growth, semantically-active migrations, mesh-partition reference integrity and field-naming drift — each with a concrete mitigation anchored to a determination. The residual exposures (hot-path resolution latency; indefinite retention growth) are honestly recorded as accepted costs with operational treatment routed to CAND-0143/0144, not declared solved.

## Missing Alternatives Assessment

No material alternatives are missing. OC-1…OC-5 plus AR-5 span the plausible design space for storage representation. One exotic shape — per-deployment federated relationship stores with eventual semantic convergence — is a variant of OC-1/OC-4 and fails for the same semantic-fragmentation reasons recorded there; its omission does not weaken the assessment.

## Reproducibility Assessment

**DR-01: PASS.** A competent architect holding the ADR and its cited evidence could reconstruct every determination: the four-class model follows from F:3.14's independence ruling plus F:12.3's consequence-of-loss tiers; the record representation follows from ADR-0118 Determination 8's field table plus the working-model-to-ratified naming rule; the vocabulary reference model follows from ADR-0119's registry invariants and the CAND-0119 successor guidance; the aggregate classification follows from F:3.13/F:12.9 plus the rebuildability invariant; the Tier-1 registry classification follows from the consequence-of-loss principle applied to the registry's canonical-definition role. No step relies on unrecorded context.

## Anti-Pattern Register

| # | Anti-Pattern | Result |
| --- | --- | --- |
| AP-01 | Solution Looking For Problem | Not found — problem is bounded, enumerated, and mandated by ADR-0118's Non-Goals routing and the register's deferral of F3-OQ10/F12-OQ2 |
| AP-02 | Single Option ADR | Not found — five options plus five rejected alternatives |
| AP-03 | No Trade-Off Analysis | Not found — trade-offs section is explicit |
| AP-04 | Benefits Only | Not found — costs, risks and trade-offs all present |
| AP-05 | Appeal To Authority | Not found — justification is source- and architecture-based throughout |
| AP-06 | Architectural Vagueness | Not found — storage classes, field responsibilities, reference disciplines, invariants and steward surfaces are defined |
| AP-07 | No Consequence Analysis | Not found |
| AP-08 | Missing Evidence | Not found — claims carry locators; authored extensions marked as authored |
| AP-09 | No Revisit Guidance | Not found — successor amendment condition (Determination 8, position 7), operational deferral bounds and the rebuildability invariant state when and how the model may change |
| AP-10 | Governance As Justification | Not found — stewardship references are ratified architecture, not process authority |

## Findings Register

| ID | Severity | Location | Finding | Status |
| --- | --- | --- | --- | --- |
| F-1 | Minor | Determination 6, position 2 (Relationship history is preserved) | As first drafted, "confidence evolution where recorded" left ambiguous whether confidence-change history is a mandatory preservation class or deployment-optional. CAND-0126 and CAND-0137 successor authors would have had to infer the discipline. | **Remediated during authoring** — position 2 amended before review close to state retention follows lifecycle history and that mandatory-event discipline is a relationship-semantics ruling under ADR-0118, not a storage ruling |
| F-2 | Minor | Determination 6, position 2 | Unqualified citation "(Determination 9)" — under the ADR's own convention this referenced this ADR's Determination 9 (Storage Boundaries) while the intended referent, used in qualified form elsewhere in the same determination, is ADR-0118 Determination 9 (lineage semantics). | **Remediated during authoring** — citation qualified to "ADR-0118 Determination 9" before review close |

No Critical findings. No Major findings.

## Observations

| ID | Observation |
| --- | --- |
| O-1 | The registry's Tier-1 classification (Determination 5, position 2) is an authored extension: F:12.3's Tier-1 list does not literally enumerate the vocabulary registry. The classification is transparently derived via the consequence-of-loss principle applied to the registry's ADR-0115 canonical-definition role — correct reasoning, recorded here so the disposition authority can see it was authored, not inherited. CAND-0143/0144 consume it as ratified input. |
| O-2 | Pre-registry asserted verbs are deliberately preserved in two locations: the registry's alias-candidate area (meaning discovery) and each record's provenance (historical form). These are not redundant — Determination 4, position 4 makes their different purposes explicit, and candidate rejection never loses the historical form. |
| O-3 | CAND-0123 (Engram Model) is absent from the Determination 8 consumption map, faithfully matching the commission's Outcome 10 list, even though Engram participants fall within the record model's polymorphic participant scope. CAND-0123 will author engram-side relationship participation against Determinations 2 and 8 invariants; successor authors should note the map is commission-scoped, not exhaustive. |
| O-4 | Determination 6, position 6's post-restoration validation rule ("validated after restoration completes, not during") is a precise architectural bound; validation mechanics remain CAND-0143/0144's — an appropriate concept-grade deferral consistent with ECOS-F-04 sequencing note 1. |

## Improvement Recommendations

**Required Actions:** None.

**Recommended Actions:** None outstanding — F-1 and F-2 remediated during authoring.

**Optional Actions:**

| ID | Location | Action |
| --- | --- | --- |
| R-1 | Determination 6, position 2 | CAND-0126 may pin, as part of governance stewardship mechanics, whether confidence changes are mandatory lifecycle events — consuming the boundary this ADR's clarification establishes (observation O-1 context; no action required in this ADR). |
| R-2 | Determination 5, position 2 | CAND-0143/0144 should carry the authored registry Tier-1 classification (observation O-1) into backup and durability mechanics as ratified input, noting its derivation from the consequence-of-loss principle. |

## Readiness Recommendation

**READY — recommend proceeding to readiness determination.**

The ADR scores 48/50 (PASS band) with DR-01 PASS, no Critical or Major findings, two Minor findings remediated during authoring, and clean boundary discipline against the ADR-0118 closed list (relationship semantics, lifecycle, acceptance state), the ADR-0119 closed list (vocabulary semantics, registry governance, alias model, registry-owns-meaning/lenses-own-preference), and the CAND-0122/CAND-0126/CAND-0128/CAND-0130/CAND-0137 reserved scopes. F3-OQ10/F12-OQ2 are resolved at architectural grade and the commission's AC-01…AC-10 authoring criteria are satisfied on the evidence reviewed. Readiness categorisation and disposition remain matters for the separate readiness determination and external authority, per process discipline.
