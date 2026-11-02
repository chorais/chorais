# ADR Discovery — Pass 2

**Review:** Chorais Strategic Review Programme — Burn Batch 01
**Pass:** Future ADR Discovery
**Status:** Complete; awaiting authority/user direction before Pass 3
**Scope:** ADR dependency relationships, implicit decisions, architectural coverage, and candidate decision work
**Evidence basis:** Repository records available during this review, including the Pass 1 `CONSISTENCY-EVIDENCE.md` and the Plugin Architecture Open Questions Review 01

## 1. Executive synthesis

**Observed:** The repository contains a substantial, staged ADR estate: foundational registry, provenance, versioning, security, precedence, governance, federation, lifecycle and test contracts (ADR-0001–0059); ecosystem, tooling and documentation decisions (ADR-0060–0073); runtime, compiler and observability records (ADR-0074–0089); and semantic resolution, identity and Plugin Architecture decisions (ADR-0090–0106). The numbered sequence is not itself proof that every item is ratified or that every adjacent item depends on the previous one. Status formats and relationship metadata vary; each item must be read on its own authority record.

**Observed:** The most recent Plugin Architecture sequence has explicit dependencies and accepted cross-ADR handoffs. ADR-0101 through ADR-0106 cover plugin identity, capability/trait, resource, resolution/selection/admission, provenance/trust/integrity, and query/collection semantics. ADR-0106 names the Plugin Architecture Open Questions Review as its next programme activity.

**Observed:** The repository already contains `PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW-01.md`. It inventories 42 ADR-body open questions, identifies 34 as surviving open questions, separates governance matters from runtime/implementation obligations, and records the review activity as discharged. Its discipline record also says that the review created or modified no ADR and enacted no authority act. It is therefore useful as a consolidated evidence inventory, but not a ratification or a substitute for an authority disposition. The FM-M4 gap analysis still describes that review as not yet executed; the two records are inconsistent about activity state and should not be silently reconciled.

**Inferred:** No evidence reviewed establishes a currently unowned, broad architectural domain that requires a new ADR before implementation can begin. The most useful future decision candidates are narrower composition/adoption decisions already recorded as open questions. Some may be resolved through authority disposition or governance work rather than a new ADR.

**Important boundary:** The Plugin Architecture Open Questions Review classifies ADR-0104 OQ-7 (selection-policy precedence) as an implementation obligation that must be frozen before deterministic registry-candidate progression; it is not evidence that a new ADR is required. Likewise, the review records the FB-3 fallback identity conflict as ECOS-E implementation work, not as a new architectural decision. No candidate below is a commission or authority determination.

## 2. Evidence method and limits

1. Ratified ADRs, ratification/authority records, and ratified governance artefacts take precedence over implementation and informal interpretation.
2. The Pass 1 consistency report was used as the prior evidence base, not re-performed. This pass extends it toward decision dependencies, implicit decisions, and future ADR needs.
3. The Plugin Architecture Open Questions Review is treated as a secondary inventory and analysis. Its explicit “no authority acts created” statement limits its authority.
4. An open question is not automatically an ADR candidate. It may already be routed to a programme, be an implementation obligation, or require only an authority decision.
5. Candidate urgency is relative to the conditions stated in the records, not an assertion that work is blocked. Class A is reserved for explicit or strongly evidenced need before major implementation; Class B for a public-release decision; Class C for ecosystem-scale growth; Class D for future governance concerns.
6. This is a targeted architectural discovery pass, not sentence-by-sentence revalidation of all 110 Markdown files under `docs/adr/`. Status irregularities, contradictory authority claims, and undocumented dependency edges are reported as evidence limits.

## 3. ADR dependency graph

### 3.1 Explicit, reduced dependency graph

The following is a reduced view of the explicit `Depends On` / `Blocks` metadata and accepted programme handoff. The final sequence has extensive prerequisite lists; transitive edges are collapsed for readability. An arrow in the first chain means “the successor explicitly depends on the predecessor,” not that all conceptual ownership is transferred.

```text
ADR-0006 and ADR-0095…0100
              │
              ▼
          ADR-0101 ─────► ADR-0102 ─────► ADR-0103
              │               │               │
              ├───────────────┼───────────────┼────► ADR-0104
              │               │               │          │
              ├───────────────┼───────────────┼──────────┼────► ADR-0105
              │               │               │          │          │
              └───────────────┴───────────────┴──────────┴──────────┴────► ADR-0106
                                                                          │
                                                                          ▼
                                                 Plugin Architecture Open Questions Review
```

The direct metadata is more specific than the reduced drawing:

- ADR-0101 depends on ADR-0095–0100 and blocks ADR-0102–0106.
- ADR-0102 depends on ADR-0006 and ADR-0095–0101; it blocks ADR-0103–0106.
- ADR-0103 depends on ADR-0006 and ADR-0095–0102; it blocks ADR-0104–0106.
- ADR-0104 depends on ADR-0006 and ADR-0095–0103; it blocks ADR-0105–0106.
- ADR-0105 depends on ADR-0006 and ADR-0095–0104; it blocks ADR-0106.
- ADR-0106 depends on ADR-0006 and ADR-0095–0105. Its `Blocks` field names the programme review activity, not a successor ADR.

Sources: [ADR-0101](../../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md), [ADR-0102](../../../docs/adr/ADR-0102-capability-trait-architecture.md), [ADR-0103](../../../docs/adr/ADR-0103-resource-architecture.md), [ADR-0104](../../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md), [ADR-0105](../../../docs/adr/ADR-0105-provenance-trust-integrity.md), [ADR-0106](../../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md).

### 3.2 Earlier ADR families and relationship confidence

The earlier record set clusters into related decision families. These are **thematic groupings**, not asserted dependency edges:

| ADR range | Recorded concern family | Discovery interpretation |
|---|---|---|
| 0001–0009, 0014–0017, 0023–0027 | Registry architecture, version/compatibility, precedence and lifecycle | Foundational model and policy families; overlapping and repeated subject matter makes status and supersession checks important. |
| 0010–0013, 0019–0022, 0028–0032 | Provenance, trust/security and governance metadata | Separate model, invariants, serialization and governance concerns; later ADR-0105 adds plugin-era provenance/trust composition rather than replacing these records by implication. |
| 0033–0040 | Shim boundary and migration | Lifecycle/transition family with a defined removal orientation. |
| 0041–0045, 0055–0056, 0071 | Contract tests, test taxonomy, golden tests and runtime contract tests | Test obligations are represented, but a status/coverage inventory is needed before inferring that every current runtime contract has a matching test. |
| 0046–0052, 0008 | Federation readiness, metadata, trust, precedence, arbitration and invariants | Federation is a long-standing architectural domain, later intersecting resource and distributed-query questions. |
| 0053–0059 | Canonical architecture/governance, drift, Scena lifecycle and retention | Governance and lifecycle are separately represented; no broad new lifecycle ADR is identified here. |
| 0060–0073 | Knowledge reintegration, IDEs, blueprints, provider capability catalogue, publishing and CLI diagnostics | Ecosystem and developer surfaces; ADR-0068 has an explicit consume-or-supersede obligation before a new capability catalogue. |
| 0074–0089 | Runtime loop, errors, Scena/IR, debugger, CLI boundary, trace/profiling/visualisation and timeout grammar | Runtime/compiler/observability decisions exist, but status language is mixed and not a reliable basis for a blanket “ratified” claim. |
| 0090–0094 | Persona grammar, EBNF coupling, ownership boundaries, engine boundary and stage/action semantics | Cross-cutting semantic and ownership layer. ADR-0093 has both an amendment-review record and an engine-boundary ADR; the shared number must not be treated as one document. |
| 0095–0100 | Resolution domains, determinism/identity freeze, RegistryHub role, participation, vocabulary and identity | Common foundation explicitly consumed by ADR-0101–0106. |

**Evidence limitation:** Earlier ADRs frequently use related-document references rather than a uniform dependency schema. A complete machine-verifiable DAG cannot safely be inferred from numbering, file names, or thematic sequence alone.

### 3.3 Coverage map: covered, partial, and unaddressed

“Covered” means that a ratified or otherwise clearly recorded architectural contract owns the concern; it does not mean all implementation work is complete.

| Domain | Coverage | Evidence and remaining distinction |
|---|---|---|
| Runtime | Covered / implementation obligations remain | ADR-0074–0075 define runtime-loop and error/recovery concerns; ADR-0096 and ADR-0104–0106 add determinism and plugin-era pipeline semantics. Runtime estate gaps, including candidate-set materialisation, remain separately routed. |
| Compiler | Covered in part; status-dependent | ADR-0077 and ADR-0078 address IR and EffectiveIR; ADR-0089 records a timeout/duration grammar concern. This pass did not establish that all compiler contracts are ratified or expose a distinct, unowned compiler decision. |
| Query evaluation | Partially covered | ADR-0106 owns language expression, collections and traversal, but explicitly leaves query evaluation over distributed operation open (OQ-6). `cognition/query` and registry CLI inspection are separate implementation surfaces; the Open Questions Review classifies their asymmetry as NQ-5 implementation work, not a new query ADR. |
| Registry | Covered ownership; adoption decisions remain | ADR-0001 and ADR-0097 define RegistryHub concerns and boundaries. Whether Plugin, Capability, Trait, Resource and Candidate Set are first-class registry categories remains an authority/governance question (consolidated D-1 in the Open Questions Review). |
| Provider integration | Partially covered / routed | ADR-0068 is an existing capability-catalogue decision with a consume-or-supersede obligation. Provider/manifest/capability implementation conflicts are recorded for ECOS-E; they are not new ADR candidates on this evidence. |
| Lifecycle | Covered at model level | ADR-0016–0017 and ADR-0058–0059 address compatibility/deprecation and Scena lifecycle/retention; ADR-0096 supplies frozen identity/replay constraints. No distinct unowned lifecycle decision was confirmed. |
| Security and trust | Covered foundation; policy remains open | ADR-0007 and ADR-0018–0022 cover earlier registry/security concerns; ADR-0105 sets plugin-era trust, integrity and provenance boundaries. Trust models, exposure rules and policy frameworks are expressly recorded as deferred/GOV concerns, not defects in the foundation. |
| Observability | Surface coverage present; completeness not established | ADR-0079–0087 name debugger, trace, profiler, visualisation and lineage surfaces. This pass found no evidence-supported new architectural ADR candidate; it does not claim implementation completeness. |
| Testing | Contract families present; completeness not established | ADR-0041–0045, ADR-0055 and ADR-0071 define testing concerns. ECOS-E records test-only enforcement surfaces as estate implementation work. |
| Deployment | Partially covered | ADR-0101 defines deployment identity/version posture and ADR-0104 atomic admission; manifest schema and admission policy remain split between authority and implementation concerns. No independent deployment ADR is yet justified. |
| Ecosystem | Covered with routed successor work | ADR-0060–0073 and ADR-0101–0106 establish substantial ecosystem surfaces. ECOS owns registry, discovery, provider/ecosystem integration and plugin architecture; ECOS-D successor inputs and ECOS-E items are existing destinations. |
| Governance | Covered mechanisms; future policy concerns remain | ADR-0057 covers architecture drift; ADR-0105 §21A and ADR-0106 §22/§22A record future concerns without adopting policy. GOV is the recognized owner for governance maturity, posture, compliance/enforcement and drift. |
| Versioning | Foundation present; one cross-model question open | ADR-0006 and ADR-0014–0017 cover compatibility/versioning families; ADR-0101 assigns deployment version to Plugin; ADR-0102 OQ-8 leaves Capability versioning versus ADR-0006 compatibility unresolved. A metadata/status discrepancy in ADR-0006 is programme housekeeping, not evidence for a new versioning ADR. |

## 4. Existing open-question destinations — do not duplicate

The Plugin Architecture Open Questions Review 01 consolidates prior question chains. Its reported dispositions are useful for routing candidate work:

| Existing question/work | Recorded destination or treatment | Discovery treatment |
|---|---|---|
| Registry category family D-1: Plugin/Capability/Trait/Resource/Candidate Set status | Governance/authority decision; consolidated from ADR-0101–0104 and Topic 6 inputs | Retain as one coherent candidate family; do not create one duplicate ADR per OQ. |
| ADR-0101 OQ-1…OQ-4: plugin identity category, publisher identity, aliases, manifest schema | Future authority review; manifest implementation is split out | Candidate decisions only; do not state that the current manifest estate is an ADR defect. |
| ADR-0102 OQ-8: Capability versioning and ADR-0006 compatibility | Governance/architecture composition question | Candidate for authority disposition or a narrowly scoped ADR/amendment if authority requires one. |
| ADR-0104 OQ-2: outcome taxonomy | Governance/architectural taxonomy with received inputs from ADR-0101 and ADR-0102 | Candidate for a bounded decision; fabrication/failure ownership in ADR-0101 OQ-5 is already resolved/routed and must not be reopened. |
| ADR-0104 OQ-7: precedence between selection-policy layers | Implementation obligation; must be resolved and frozen before deterministic registry-candidate progression | Track as a blocking implementation obligation, not an ADR candidate. |
| ADR-0106 OQ-1…OQ-5: grammar, operators, traversal representation, aggregation and projection | Future language authority decisions under ADR-0106’s runtime-first rule | One conditional language-adoption package, only if authority elects syntax/grammar adoption. |
| ADR-0106 OQ-6: query evaluation with distributed operation | Architectural/implementation composition question; candidate for a future authority disposition | A genuine candidate, but not an established implementation blocker. |
| ADR-0105 OQ-1…OQ-7 and §21A policy/exception/approval concerns | GOV/authority concerns explicitly recorded-not-adopted | Existing GOV-owned concern set; no new trust-policy ADR is proposed here. |
| Topic 6 Shared Understanding OQ-1/2/3: Candidate Set type, API and persistence | ADR-0104 runtime estate concerns | Runtime design, not new language or architecture ADR work. |
| NQ-1, NQ-3…NQ-6, NQ-11…NQ-14 | ECOS-E implementation/migration or runtime obligations, as individually recorded | Do not relabel as architectural gaps. |
| ADR-0103 OQ-5/OQ-6 and ADR-0104 OQ-5 | Later ADR handoffs resolve or route the relevant concern | Do not reopen as dangling questions. |

**Status discrepancy:** FM-M4’s governance gap analysis records the Programme Open Questions Review as designated but not executed. The repository’s Review 01 subsequently records itself as that activity and marks NQ-15 discharged. Review 01 states that no authority act was created, so the activity-state conflict does not itself settle any underlying governance OQ. It should be treated as a record-synchronisation question, not as a reason to recommission the review.

## 5. Implicit decisions and implementation signals

These are evidence signals about behaviour or inferred decisions, not declarations that implementation is architecturally authoritative.

| Signal | Evidence and interpretation | Status / owner | ADR discovery consequence |
|---|---|---|---|
| Runtime fallback identity synthesis | The Plugin Architecture Open Questions Review records `chorais/execution/hub.py` using `source="runtime_hub_fallback"` against ADR-0104’s ratified FB-3 direction. The review labels it NQ-1 and implementation work. | Live implementation conflict recorded for ECOS-E; not an unowned ADR question. | No new ADR; preserve the ratified semantics and route the mismatch to its recorded implementation destination. |
| Capability declaration and vocabulary surfaces | The review records manifest declaration fields absent, code-payload registration, vocabulary fragmentation, shape fragmentation and hardcoded literals under NQ-3/NQ-11. | ECOS-E implementation work; ADR-0068 also has a consume-or-supersede obligation. | No new ADR unless ECOS/authority discovers that the existing ownership model cannot express the required contract. |
| Query surface asymmetry | ADR-0106 defines language-level expression; the review records trait-shaped versus identity-keyed query-surface asymmetry (NQ-5) and classifies it as implementation work. `cognition/query` and registry CLI query/inspection therefore should not be collapsed into one semantic surface without evidence. | ECOS-E implementation/crosswalk work. | No duplicate query ADR. A future ADR would require evidence that existing ownership cannot resolve the cross-surface contract. |
| Trust vocabulary predates common resolution vocabulary | Review NQ-6 records `trust_rank`, `TrustScale`, `SecurityLevel` and `RegistrySignature` as preceding ADR-0099 terminology. | ECOS-E vocabulary alignment; GOV owns policy questions. | No new trust ADR on this evidence. |
| Candidate Set persistence and rehydration | ADR-0104 §7.4 fixes the posture that changed trust/governance on rehydration is a new execution; the mechanism remains deferred/runtime-design work. | ADR-0104 runtime estate concern; implementation. | No ADR candidate for persistence mechanics absent a demonstrated architectural ownership gap. |
| Chord syntax is not adopted | ADR-0106 §6A prioritises runtime-only, then existing Chord extension, then new Chord syntax; it ratifies no grammar extension. | Explicit authority boundary. | Do not infer language syntax from examples or implementation. Any syntax package is conditional on a separate authority disposition. |
| ADR-0006 status metadata | Review NQ-8 records that a `Proposed` status field conflicts with programme treatment of ADR-0006 as baseline. | Housekeeping / authority-record consistency. | Not a new compatibility ADR; resolve through record governance, preserving source precedence. |

## 6. Future ADR and authority-decision candidates

The following are proposed **candidate scopes**, not recommendations to enact them. “Urgency” is a discovery ranking from 1 (low/conditional) to 5 (high); it is distinct from the Class A–D timing category.

| ID / Class | Candidate title and problem statement | Existing evidence and relationships | Consequence if omitted | Suggested ownership | Urgency |
|---|---|---|---|---|---:|
| **ADR-CAND-01 — Class C** | **Registry Object Category and Plugin Identity Adoption.** Decide whether and under what authority Plugin, Capability, Trait, Resource and Candidate Set concepts become first-class registry categories/runtime types, while preserving ADR-0097’s RegistryHub role and the ADR-0100 identity model. | Consolidated D-1; ADR-0101 OQ-1; ADR-0102 OQ-1/OQ-2; ADR-0103 OQ-1; ADR-0104 OQ-1. Related: ADR-0097, ADR-0100–0104, and ADR-0068 consume-or-supersede. | Implementations may diverge on which concepts are registerable, addressable or governed as Registry Objects. The records do not establish that this decision blocks ECOS-E start. | ECOS with authority/GOV participation. Prefer one coordinated authority sequence; split into ADRs only if the decisions prove independently owned. | 3 |
| **ADR-CAND-02 — Class C** | **Plugin Identity, Publisher, Alias and Manifest Authority.** Determine the unresolved identity and manifest governance decisions without confusing deployment identity with Registry Object identity or treating a schema implementation choice as ratified policy. | ADR-0101 OQ-1…OQ-4; ADR-0100 identity model; ADR-0101’s manifest and version boundaries; Review 01 NQ-3/NQ-4 distinguish implementation migration from authority decisions. | Publisher identity, aliasing and manifest governance may be interpreted inconsistently as plugin integration expands. | ECOS; authority disposition required for policy/identity-category decisions; implementation schema work remains separately routed. | 2 |
| **ADR-CAND-03 — Class C** | **Capability Versioning and Compatibility Composition.** Decide how Capability versions relate to Plugin deployment versions and to the compatibility model owned by ADR-0006. | ADR-0102 OQ-8; ADR-0006; ADR-0101 deployment-version ownership. Review 01 identifies this as one of four surviving architectural questions. | Version matching could be interpreted differently across capability requirements and plugin deployment; model composition remains unspecified. | ECOS with the ADR-0006 compatibility owner and authority. | 3 |
| **ADR-CAND-04 — Class B** | **Resolution Outcome Taxonomy and Cross-Layer Failure Semantics.** Decide the externally meaningful taxonomy for candidate absence, unsatisfied dependency, prerequisite failure and resolution outcomes, consuming the already-ratified fabrication/failure boundaries rather than reopening them. | ADR-0104 OQ-2; received inputs from ADR-0101 §13.3 and ADR-0102 §12; ADR-0096 deterministic selection; ADR-0101 OQ-5 is recorded as resolved by ADR-0104. | Runtime, provider and caller surfaces may expose incompatible meanings for unsuccessful or incomplete resolution. Public contract exposure would make later changes costly. | ECOS/architecture authority; include runtime and governance stakeholders where outcomes affect admission. | 4 |
| **ADR-CAND-05 — Class C** | **Query Evaluation Across Distributed Registries.** Decide which parts of ADR-0106 query, traversal and aggregation semantics compose across federated/distributed operation, and what remains a runtime or deployment concern. | ADR-0106 OQ-6; ADR-0103 federation; ADR-0104 candidate-set topology; ADR-0096 determinism. The Open Questions Review identifies this as an architectural question, not merely distribution mechanics. | A single local query model may not define deterministic or meaningful behaviour across multiple registries; alternatively, an unnecessary ADR could freeze runtime details prematurely. | ECOS, with federation/runtime owners and authority. First decide whether a bounded authority disposition suffices. | 2 |
| **ADR-CAND-06 — Class B, conditional** | **Chord Query Syntax and Canonical Grammar Adoption.** Only if authority chooses a language-level syntax path, decide canonical grammar, operator set, traversal representation, aggregation and projection in a coherent package. | ADR-0106 OQ-1…OQ-5 and §6A. ADR-0106 explicitly adopts no syntax and requires a separate authority disposition. | If public Chord syntax is introduced without a separate decision, examples or implementation may be mistaken for canonical grammar. If runtime-only/existing-extension surfaces suffice, a new ADR may not be needed. | Chord/language authority with ECOS participation. The first decision is whether to adopt syntax, not what syntax to implement. | 1 currently; rises before public syntax release |
| **ADR-CAND-07 — Class D, routed concern (not newly proposed)** | **Trust, Admission and Governance Policy Framework.** Existing future concern set includes canonical trust/governance taxonomies, scoring, reputation, admission policy, cross-domain/federated governance, exception and approval models. | ADR-0105 OQ-1…OQ-7 and §21A; ADR-0104 OQ-3/OQ-4; consolidated clusters G-1…G-6; GOV is the recognized owner. | Policy may remain organisation-specific or unadopted; that is an explicit current boundary, not a defect. | GOV and authority. Any future ADR must be commissioned from the existing GOV/authority route, not created to duplicate the register. | 1 until a GOV authority commission |

### 6.1 Class summary

- **Class A — Required before major implementation:** No new ADR candidate is established by this evidence. ADR-0104 OQ-7 is a specific implementation freeze obligation, not a new ADR.
- **Class B — Required before public release:** ADR-CAND-04 is relevant before exposing a stable resolution-result contract. ADR-CAND-06 is conditional on authority choosing public Chord syntax; the current ADR deliberately does not choose it.
- **Class C — Required before ecosystem growth:** Category/identity adoption, plugin identity governance, capability-version composition and distributed-query composition are the strongest future decision candidates.
- **Class D — Future governance concern:** Trust/admission policy is already routed to GOV and is retained here only as an ownership reminder, not as a new proposal.

The class assignments are discovery judgements, not commitments or sequencing authority. No record examined states that ADR-CAND-01, -02, -03 or -05 blocks current ECOS-E implementation.

## 7. Ranked decision exposure

Ranking combines architectural reach, likelihood of downstream interpretation, and explicitness of existing evidence. It does not rank implementation severity.

1. **Resolution outcome taxonomy (ADR-CAND-04).** Highest contract exposure among new ADR candidates: multiple upstream concepts feed ADR-0104, while the result taxonomy remains open. The resolved FB-3 direction must remain intact.
2. **Registry category adoption (ADR-CAND-01).** Affects identity, addressability, governance, trust and provenance across the Plugin Architecture family; already consolidated as D-1.
3. **Capability version/compatibility composition (ADR-CAND-03).** Explicitly cross-cuts ADR-0102 and ADR-0006 and is identified as an architectural composition question.
4. **Plugin identity/publisher/manifest authority (ADR-CAND-02).** Important for ecosystem growth, but distinct implementation schema work is already routed.
5. **Distributed query composition (ADR-CAND-05).** Architecturally open, but the record does not establish a current release blocker.
6. **Chord syntax adoption (ADR-CAND-06).** Lowest current urgency because ADR-0106 intentionally ratifies semantics without syntax; urgency increases only after an affirmative authority choice.

## 8. Open questions and non-candidates

The complete 42-question inventory and its source-level dispositions are in [Plugin Architecture Open Questions Review 01](../../../.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW/PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW-01.md). This report does not reproduce that register. It treats the following as **not new ADR candidates** on present evidence:

- Matching algorithm choice (ADR-0102 OQ-5), tie-break representation and precedence freeze (ADR-0104 OQ-6/OQ-7): implementation obligations already recorded.
- Candidate Set runtime type/API/persistence and ordering defaults: runtime, deployment or configuration concerns.
- Provider capability catalogue and manifest/capability estate migration: ADR-0068 obligation and ECOS-E work.
- Trust, governance, integrity, admission and exception policy: deferred/recorded-not-adopted under ADR-0105 and routed to GOV/authority.
- Existing lifecycle, test, debugger, profiler and observability contracts: no new unowned decision was established in this pass.
- ADR-0006 status metadata and the FM-M4/Open Questions Review activity-state mismatch: record-governance questions, not architectural ADRs.

## 9. Evidence value and future utility

| Evidence package | Value | Future utility |
|---|---|---|
| Reduced explicit dependency graph and thematic family map | High | ADR commission scoping; dependency preflight; prevents treating numeric adjacency as authority. |
| Open-question route crosswalk | Critical | ECOS/GOV planning and future ADR commissioning; avoids re-opening resolved handoffs or converting implementation work into ADRs. |
| Candidate scope register with conditions and class | High | Future authority direction; supports a bounded commission rather than a generic “architecture gaps” exercise. |
| Domain coverage matrix | Medium | Future programme preparation; highlights where status/implementation completeness must not be inferred from document presence. |
| FM-M4 versus Review 01 activity-state discrepancy | Medium | Governance record synchronization; prevents stale programme state from becoming a false blocker or false closure. |
| Implicit implementation signals | High | ECOS-E and implementation tranches; preserves the distinction between ratified rule, observed behaviour and assigned work. |

## 10. Pass 2 conclusion

**Observed:** The ADR estate contains a connected, increasingly explicit architectural sequence, especially for semantic resolution and Plugin Architecture. The latest sequence has a consolidated open-question review and substantial existing routing.

**Inferred:** The useful Pass 2 output is not a broad list of speculative ADRs. It is a small, conditional candidate set plus a map of existing work that must not be duplicated. No Class A ADR is supported; one Class B outcome contract and one conditional language-adoption package merit preparation before their respective public interfaces are frozen; the remaining candidates are ecosystem-growth or future-governance decisions.

**Unresolved:** The status of the FM-M4 “review not yet executed” note relative to the completed Review 01 activity is not reconciled. The authority status of individual remaining OQs remains as recorded in their ADRs; this evidence-generation pass does not resolve them.

**Pass boundary:** Pass 2 is complete. This report does not begin Governance and Authority Stress Test (Pass 3). Awaiting confirmation before proceeding.
