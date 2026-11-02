# Chorais Strategic Review Programme

## Burn Batch 01 — Pass 1: Architectural Consistency Evidence

**Review date:** 2026-10-30  
**Pass status:** Complete — awaiting authority confirmation before Pass 2  
**Review posture:** Evidence production, not remediation or implementation  
**Output:** `CONSISTENCY-EVIDENCE.md`

## 1. Purpose and review method

This pass asks whether Chorais is architecturally self-consistent across its
recorded decisions, governance material, technical documentation, and selected
implementation anchors. It is not a code, security, performance, or release
review.

The commission's source precedence is applied: ratified ADRs; ratified
governance artefacts; authority records; Shared Understanding Documents;
technical documentation; implementation; informal notes. An `Accepted` or
`Proposed` ADR is not silently treated as a ratified architectural rule.
Programme objectives are distinguished from demonstrated state, and
implementation absence is not, by itself, classified as a defect.

The review inventoried the 109 ADR Markdown records in `docs/adr/` and
examined their catalogue, status markers, cross-references, and decision
clusters. It also read the current architecture and specification landing
pages, the primary cross-cutting architecture decisions, current ECOS
programme/tranche records, the FM-M4 governance analysis, and selected
compiler, runtime, registry, plugin, and query implementation anchors. The
corpus is too large and heterogeneous for every ADR sentence to be asserted
as pairwise verified here; specific claims below are scoped to their cited
evidence. Unlocated facts remain Unknown rather than being inferred.

### Findings vocabulary

- **Architectural defect:** direct conflict with an authoritative architecture
  rule.
- **Governance defect:** an authority, status, or record relationship cannot
  be reliably determined.
- **Implementation gap:** a ratified or planned architecture is not fully
  demonstrated by implementation evidence.
- **Terminology ambiguity:** a term or boundary supports more than one
  reasonable interpretation.
- **Future programme concern:** a deliberately deferred or assigned matter,
  not a current failure.
- **Open architectural question:** the records explicitly leave the matter
  unsettled.

These are classifications of evidence, not recommendations. “Evidence value”
measures potential usefulness to future work, not severity.

## 2. Executive synthesis

1. **The main architectural direction is consistent.** The ratified
   ownership decisions separate Chord definition, Chorais workflow
   execution, Cognition execution, memory, tools, and governance. ADR-0093
   then gives a three-layer Host / Boundary / Engine model for integrations.
   The layer model and authority model describe different axes; the sources
   do not establish that they conflict.
2. **RegistryHub is the most consequential boundary ambiguity.** The ECOS
   charter frames a definitive local registry entrypoint as an outcome;
   ratified ADR-0097 explicitly records that definitive-entrypoint status as
   not yet proven, and says RegistryHub is not a registry-of-registries,
   discovery surface, selector, or registration host. This is a distinction
   between programme target and evidenced state, but the terms need to remain
   distinct in future use.
3. **The architecture distinguishes semantic resolution stages, but the
   vocabulary is spread across decisions.** ADR-0095 and ADR-0099 define
   Capability, Trait, Constraint, Identity, Discovery, Resolution,
   Selection, Filtering, Freeze, and Replay. ADR-0104–0106 add Candidate,
   Resource, Trust, Query Surface, Collection, Traversal, and related
   concepts. The distinctions are substantive; not every term has one
   repository-wide landing page or status mechanism.
4. **Observed cross-layer imports merit classification, not a defect
   verdict.** The public Chord bootstrap composes Chord ingestion with
   Chorais runtime services; the Chord standard-library loader also imports
   Chorais registry and governance services. The composition is visible in
   code, but the reviewed architecture does not explicitly classify these
   paths as permitted integration adapters or prohibited layer leakage.
5. **Current programme ownership is visible.** ECOS is open and owns the
   ecosystem, registries, discovery, providers, and plugin architecture
   territory. ECOS-D (Plugin Formalisation & Architecture — First Pass) is
   closed; its successor inputs route remaining plugin-architecture
   questions to a designated ADR stream. GOV owns governance maturity and
   enforcement/compliance concerns; DX is a recognized future candidate;
   RC owns release qualification and surface freezing. FM-M4 has an existing
   governance gap analysis of the ADR-0101…0106 population. These existing
   assignments are recorded rather than re-proposed.
6. **No finding below asserts a confirmed architectural defect.** The
   strongest items are unresolved authority/terminology boundaries, a
   duplicated ADR identifier, documentation/status discoverability, and
   implementation evidence limits. Deliberately planned or delegated work is
   not upgraded to failure.

## 3. Part A — Terminology inventory

| Concept | Canonical or evidenced meaning | Evidence source | Scope / status note |
|---|---|---|---|
| **Chord** | Definition authority: language, parsing, validation, lowering, and EffectiveIR creation. | [ADR-0092](../../../docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md), “Authoritative Ownership Model” | Compiler/definition responsibility is stated; bootstrap also composes runtime execution. |
| **Chorais** | Workflow execution authority: orchestration, scheduling, runtime governance, execution state, persistence, lifecycle, and audit. | [ADR-0092](../../../docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md), “Authoritative Ownership Model” | Runtime/product name also appears more broadly in README and programme material. |
| **Host** | Owns authority, including identity, governance, orchestration, persistence, replay storage, audit, policy, and registry. | [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md), “Engine Boundary Model” and “Host Responsibilities” | Integration-layer role, not a synonym for the GOV programme. |
| **Boundary** | Owns translation, contracts, validation, materialisation/dematerialisation, transport, versioning, and compatibility. | [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md), “Boundary Responsibilities” | Not an execution, orchestration, or governance layer. |
| **Engine** | Owns capability execution and engine-specific behaviour, not authority. | [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md), “Engine Boundary Model” | “Engine” covers multiple potential families; generalisation beyond Cognition is a normative extension of the evidenced pattern. |
| **Bridge / crossing** | Single ingress per engine family; boundary-envelope crossing with identity echo and validation. | [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md), “The single-crossing rule” | Normative integration pattern; not a general inter-module call rule. |
| **Registry** | Identity-addressed storage and access family, with category registries and registration/lookup surfaces. | [ADR-0001](../../../docs/adr/0001-runtime-registry-hub-architecture.md); [ADR-0097](../../../docs/adr/ADR-0097-registryhub-architectural-role.md); [ADR-0101](../../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md) | Used at multiple scopes: canonical, runtime, provider, capability, and plugin-originated Registry objects. |
| **RegistryHub / RuntimeRegistryHub** | Composite runtime registry substrate: category-registry composition, identity access, evaluator hosting, enforcement choke point, routing, and convergence. | [ADR-0097](../../../docs/adr/ADR-0097-registryhub-architectural-role.md); implementation [hub.py](../../../chorais/execution/hub.py) | Not a registry-of-registries, discovery surface, selector, registration host, or selection-freeze owner per ADR-0097. |
| **Capability** | Declared-support model: what a participant can do; not a Trait or Constraint. | [ADR-0095](../../../docs/adr/ADR-0095-semantic-resolution-domains.md); [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md) | Domain-level meaning; plugin advertisement and runtime capability invocation are distinct surfaces. |
| **Trait** | Describable property of a participant; it does not itself select, rank, or gate. | [ADR-0095](../../../docs/adr/ADR-0095-semantic-resolution-domains.md); [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md) | Trait families participate in trust, precedence, federation, and lifecycle evaluation. |
| **Constraint** | Governance or policy instrument that narrows candidate space or gates outcomes. | [ADR-0095](../../../docs/adr/ADR-0095-semantic-resolution-domains.md); [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md) | Distinct from declared capability or selected identity. |
| **Identity** | Addressing and freeze substrate: identifies the entry and records the selected identity. | [ADR-0095](../../../docs/adr/ADR-0095-semantic-resolution-domains.md); [ADR-0100](../../../docs/adr/ADR-0100-architectural-identity-model.md) | Distributed family of identity forms, not one universal identifier. |
| **Discovery** | Ways entries/capabilities become findable before identity commitment. | [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md), “Decision” | Multiple surfaces exist; the ADR says a unified discovery model is not evidenced. |
| **Resolution** | Identity-keyed request becoming an enforcement-cleared entry or typed failure. | [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md), “Decision” | Not Discovery or Selection; binding occurs through layered enforcement. |
| **Selection** | Domain engine’s deterministic choice among candidates, producing candidate identity. | [ADR-0096](../../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md); [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md) | Domain engines own selection; RegistryHub does not. |
| **Ranking** | Scored preference ordering. | [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md), “Decision” | Defined as a term, but lookup-time capability ranking is explicitly unevidenced. |
| **Filtering** | Narrowing by property tests without preference scoring. | [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md), “Decision” | Distinguish query filtering from enforcement and Resource filtering. |
| **Freeze** | Deterministic recording of a selection under canonical identity and replay envelope. | [ADR-0096](../../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md); [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md) | Not selection or persistence. |
| **Replay / recovery** | Replay re-derives and compares against recorded outcomes; recovery consumes persisted frozen artefacts. | [ADR-0096](../../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md) | Distinct stages, though some historical documentation uses the terms broadly. |
| **Plugin** | ADR-0101’s distribution, manifest, identity, registration, and Registry-origin model; other code uses the term for local runtime or UI extension mechanisms. | [ADR-0101](../../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md); [PluginRegistry](../../../chorais/runtime/user_runtime/plugins/registry.py); [UI schema](../../../chorais/web/plugins/schema.py) | Same word, materially different lifecycle and authority scopes. |
| **Resource** | First-class architectural dimension, with observation, filtering, and federation concerns. | [ADR-0103](../../../docs/adr/ADR-0103-resource-architecture.md) | Ratified architectural model; implementation/RegistryHub category alignment is not established by this pass. |
| **Provenance / Trust / Integrity** | Provenance describes origin/chain; Trust and Integrity are separate evaluation concepts with governance consequences. | [ADR-0105](../../../docs/adr/ADR-0105-provenance-trust-integrity.md) | Not interchangeable; governance consequences are a separate ownership concern. |
| **Query Surface / Collection / Traversal / Aggregation / Projection** | Language-level expression and collection semantics owned by ADR-0106. | [ADR-0106](../../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md) | Concrete syntax is illustrative; no concrete grammar is ratified by that ADR. |
| **Blueprint** | A governed ecosystem template/framework in earlier ADRs; explicitly an “Undefined Domain Concept” in the ECOS-C resolution vocabulary. | [ADR-0064](../../../docs/adr/0064-blueprints.md); [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md) | Plausibly distinct scopes (ecosystem artifact vs resolution-domain concept), but no explicit crosswalk is present. |
| **Stage / Action / Scena / IR / EffectiveIR** | Language and execution-model concepts with stage/action unification addressed by ADR-0094 and ECOS-A; IR composition described in architecture docs. | [ADR-0094](../../../docs/adr/ADR-0094-unified-stage-action-semantic-contract.md); [IR dependency graph](../../../docs/design/architecture/ir-dependency-graph.md) | Older runtime documents retain model/version-specific names; avoid assuming one schema from shared labels. |

### Terminology conflict and overlap matrix

| ID | Terms / records | Classification | Evidence and interpretation |
|---|---|---|---|
| TM-01 | **RegistryHub**, “Registry of Registries,” and “definitive local Registry entrypoint” | Terminology ambiguity / open question | The ECOS programme-map target frame uses “Registry of Registries” and a definitive entrypoint goal; ratified [ADR-0097](../../../docs/adr/ADR-0097-registryhub-architectural-role.md) says RegistryHub is not a registry-of-registries and that definitive-entrypoint status is Not Yet Proven. Programme target and demonstrated present state can coexist, but the same phrase must not be used as if both were already true. |
| TM-02 | **Registry**, **RegistryHub**, registration, and resolution | Responsibility/terminology ambiguity | [ADR-0101](../../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md) sends plugin-originated registrations to the Registry; [ADR-0097](../../../docs/adr/ADR-0097-registryhub-architectural-role.md) says RegistryHub is not a registration host. This is not a contradiction if Registry and RegistryHub are distinct surfaces, but their relationship is not consistently foregrounded. |
| TM-03 | **Plugin** | Duplicate terminology across scopes | ADR-0101 concerns distribution and registration architecture; the implementation also has a `user_runtime` plugin registry and UI-component/plugin metadata. Their names overlap without evidence that they share ADR-0101’s lifecycle or security model. |
| TM-04 | **Query**, **query surface**, registry query, and discovery | Terminology ambiguity, partially bounded | ADR-0099 includes query/inspection mechanisms within Discovery; ADR-0106 owns Chord language-level query surfaces. Existing CLI registry inspection/filtering is not by itself evidence that ADR-0106’s language-level collection semantics are implemented. |
| TM-05 | **Blueprint** | Explicitly unresolved domain meaning | ADR-0064 proposes a blueprint ecosystem, while ADR-0099 intentionally leaves “blueprint” undefined as an ECOS-C resolution-domain concept. This may be a deliberate scope boundary, not a direct contradiction. |
| TM-06 | **Accepted**, **Ratified**, **Proposed**, and “Implemented” | Governance terminology / status ambiguity | The ADR corpus uses nonuniform status syntax and several maturity dimensions. “Accepted” is not equivalent to “Ratified”; “Ratified” does not prove implementation; “Implemented” does not by itself prove production operation. |
| TM-07 | **Selection**, **Resolution**, **Admission**, **Filtering**, and **Ranking** | Distinction is defined; broad usage remains a drift risk | ADR-0099 explicitly differentiates these terms and marks lookup-time ranking unevidenced. Treating them as synonyms would erase the ADR-0095/0096/0104 boundaries. |
| TM-08 | **Host authority** and **Governance authority / GOV** | Scope distinction needed | ADR-0092/0093 use authority as an architectural role and runtime capability; the programme charter assigns governance maturity to GOV. The same word describes a system responsibility and a programme owner, not one entity. |

## 4. Part B — Responsibility allocation matrix

| Responsibility area | Recorded owner / role | Participation and boundary | Current status and evidence |
|---|---|---|---|
| **Language definition and compilation** | Chord (Definition Authority) | Parsing, validation, lowering, and EffectiveIR creation. Runtime execution belongs to Chorais. | Implemented pipeline is described in the README and source tree; exact limits of compiler-to-runtime composition are not stated in one ratified end-to-end boundary contract. |
| **Workflow runtime** | Chorais (Workflow Execution Authority; Host in EBA-P) | Orchestration, state, scheduling, retries, governance gates, persistence, replay, and audit. | Ratified in [ADR-0092](../../../docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md) and generalized in [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md). |
| **Cognitive execution** | Cognition (Cognitive Execution Authority; Engine in EBA-P) | Actor resolution, materialisation, prompt construction, cognitive execution, consensus/adjudication; not workflow execution. | Ratified ownership; implementation evidence is explicitly scoped to the M.4 boundary evidence. |
| **Boundary translation** | Boundary layer | Contracts, envelope validation, transport, compatibility, and representation conversion; does not execute capability or own governance. | Normative in ADR-0093; integration evidence is strong for the Cognition instance. |
| **Registry family / RegistryHub** | Host owns registry authority; RegistryHub hosts/composes registry and evaluation surfaces | Hub provides category access, evaluator hosting, and final rejection-capable gates; domain selection, registration, and freeze are not Hub responsibilities per ADR-0097. | Hub implementation exists. Its “definitive local entrypoint” status remains explicitly unsettled in ADR-0097. |
| **Selection / semantic resolution** | Domain selection engines, contract/guard/evaluator layers, and X.9 hooks | Shared resolution machinery does not collapse capability, trait, constraint, or identity domains. Multiple entry surfaces converge through layered enforcement. | Ratified in ADR-0095–0099; some ranking and unified discovery claims are explicitly unevidenced. |
| **Providers** | Chorais runtime executes provider bindings; ECOS owns ecosystem provider integration | Provider selection, invocation, capability advertisements, and provider packaging are different activities. Host authority remains distinct from an engine-specific capability. | Runtime/provider surfaces exist; full provider expansion is programme work, not an absence finding. |
| **Plugin distribution and registration** | ECOS plugin architecture stream | ADR-0101–0106 establish distribution, identity, capability, resource, candidate, trust, and query concepts. RegistryHub itself is not a registration host. | ECOS-D first pass is closed; successor inputs route outstanding architecture questions to the Plugin Architecture ADR stream. |
| **Query and collection semantics** | Chord language-level query surface per ADR-0106 | Query expression/collection semantics must not redefine the concepts being queried or Registry resolution. Registry discovery queries are a distinct existing surface. | ADR-0106 ratified; syntax examples are illustrative, not a ratified concrete grammar. |
| **Memory** | Memory Authority for substrate semantics; Chorais for coordination | Chorais coordinates when memories are read/written; Cognition does not acquire memory authority by consuming memory. | Explicit in ADR-0092; future provider/store expansion belongs to ECOS, while cognition reasoning integration is outside ECOS scope. |
| **Tools / external execution** | Tools (Tool Execution Authority), under Chorais host governance | Tool invocation is external capability execution; governance/admissibility is not delegated to the tool. | Ownership ratified in ADR-0092; target/live status must be read from its follow-on evidence, not inferred from the authority assignment. |
| **Runtime governance** | Governance Authority; host enforces runtime decisions | Governance model, profiles, evaluator enforcement, and programme-level governance maturity are separate layers. | Runtime evaluator/admissibility surfaces exist; GOV owns governance maturity, posture, compliance, and drift concerns under ECOS programme records. |
| **Developer experience** | DX-developer-experience (recognized future candidate) | Developer tools and adoption do not own ecosystem substrate or runtime governance. | Positioning is recorded; exact sequencing/charter status is not established here. |
| **Release qualification** | RC-release-candidate | Qualification, release surface freezing, and artifact-wide pinning are not ECOS-owned. | Explicitly allocated in the ECOS programme charter. |
| **Fugue methodology** | FM governance stream | Methodology evolution is distinct from runtime governance and product implementation. | FM-M4 has a completed working-state gap analysis of the ADR-0101…0106 governance population; this review does not duplicate its underlying analysis. |

### Responsibility conclusions

- The **role model is more precise than a simple component-to-function chart**:
  the Host owns authority, the Boundary translates, the Engine provides
  capability; the six-authority model in ADR-0092 divides authority further.
  Treat these as intersecting models, not competing layer counts.
- RegistryHub’s **hosting/enforcement participation must not be restated as
  sole decision authority**. ADR-0097 explicitly distributes authority
  across contracts, evaluators, guards, domain engines, and freeze surfaces.
- “Governance” has three evidenced meanings: a runtime authority, an
  enforcement/evaluator surface, and GOV’s programme-level maturity remit.
  The current records do not collapse them, but concise summaries can.
- No evidence in this pass establishes one repository-wide owner for all
  plugin-shaped mechanisms. The ECOS plugin architecture and the
  `user_runtime`/UI mechanisms should therefore remain separately named
  until an authoritative crosswalk exists.

## 5. Part C — Architectural layer analysis

### Recorded layers and flow

The repository describes a Chord language pipeline from grammar/parser to
AST/IR/EffectiveIR and then runtime execution. The architecture decisions
assign language definition to Chord and workflow execution to Chorais
(ADR-0092); the implementation path exposed by
[run_chord.py](../../../chord/bootstrap/run_chord.py) describes
`source -> canonical scena -> runtime context -> executable plan -> runtime
loop`. EBA-P adds a distinct integration boundary where a Host issues
authority and identity, a Boundary validates/translates a crossing, and an
Engine performs its capability.

These are three useful views:

```text
Language definition: Chord → AST / IR / EffectiveIR
Runtime composition:  Chord bootstrap → Chorais context / plan / runtime loop
Engine integration:   Host → Boundary → Engine → Boundary → Host
```

### Observed boundary and coupling evidence

1. **Deliberate orchestration composition:** `chord/bootstrap/run_chord.py`
   imports Chorais runtime execution, governance, memory, provider, and
   evaluator services. Its module documentation calls it the official
   source-to-runtime API. This demonstrates an integration façade; it is not
   by itself a violation of the Chord/Chorais authority boundary.
2. **Loader-to-runtime coupling:** `chord/stdlib/loader.py` imports
   Chorais registry-boundary, precedence/evaluator, governance-metadata,
   shim, federation, and registry modules. The reviewed ADRs establish
   ownership boundaries but do not explicitly label this loader as a
   sanctioned adapter or define which services must remain outside Chord
   definition. This is an observed coupling with unresolved architectural
   classification, not a proven violation.
3. **Registry layering is intentionally non-centralized in authority.**
   ADR-0097 describes RegistryHub as a composite substrate and explicitly
   excludes selection, registration, discovery, and freeze ownership. The
   evaluator pipeline and X.9 are participation/enforcement surfaces; they
   do not imply that the Hub is the sole semantic authority.
4. **Query and resolution are separate layers.** ADR-0106 owns expression
   and collection semantics; ADR-0104 owns candidate formation, selection,
   resolution, admission, and outcome concepts; ADR-0105 owns provenance,
   trust, integrity, and governance consequences. This is a coherent
   separation on paper. Implementation alignment for ADR-0106’s
   language-level semantics is not established by the reviewed anchors.
5. **Plugin architecture is intentionally staged.** ECOS-D first pass
   recorded a delegated provider substrate as Implemented + Demonstrated,
   not Operational/Production-Proven; remaining architecture questions
   route to a plugin-architecture ADR stream. The plan’s staging is not a
   layer failure.
6. **Runtime model documents have different vintages and scopes.**
   `runtime_data_model.md` is “Locked for X.5.4.0”; its status is a
   version-scoped data-model baseline, not evidence that every later
   ADR-defined integration or plugin concept is implemented. Its invariant
   document itself calls logical-time monotonicity a future-ticket
   enforcement item while the data-model section presents a locked
   baseline.

### Layering verdict

No confirmed dependency-direction violation is established by the evidence
reviewed. Two implementation edges (Chord bootstrap and Chord standard-library
loading into Chorais services) deserve explicit classification in future
architecture records. Registry, governance, provider, plugin, and query
responsibilities are conceptually separable, but several source summaries use
“Registry,” “RegistryHub,” “query,” “plugin,” or “governance” at more than one
layer.

## 6. Part D — ADR consistency matrix

This matrix evaluates decision clusters and cross-cluster interfaces, not every
possible pair of 109 ADRs. “No conflict found” means no direct contradiction
was established from the records cited, not proof that no conflict exists.

| ADR cluster | Recorded decision and relationship | Consistency result | Evidence / bounded uncertainty |
|---|---|---|---|
| **0001–0029: registry, provenance, version, security, precedence** | Establish registry foundations and then model precedence, trust, provenance, security, and invariants. | Conceptually coherent decomposition; status metadata is mixed and not a reliable global ratification index. | Individual records include Proposed status; the ADR README is a landing page, not a full corpus/status catalogue. |
| **0030–0059: governance metadata, shims, tests, federation, drift** | Further divide merge/override semantics, shim lifecycle, test contracts, federation, and architecture-drift governance. | No direct inter-ADR contradiction established in this pass. Accepted status is not treated as equivalent to ratification. | [ADR-0057](../../../docs/adr/0057-architecture-drift-governance.md) is Accepted and requires explicit drift governance; detailed status/authority linkage varies by record. |
| **0060–0073: knowledge reintegration, IDE, blueprints, publishing, docs, diagnostics** | Mostly ecosystem and developer-surface decisions; multiple records authorize bounded documentation/tooling scope. | **Identifier/subject overlap:** two different proposed ADR-0064 files cover the blueprint ecosystem/framework. The README links only `0064-blueprints.md`; the second record is not presented as a successor or amendment. | [ADR-0064 blueprints](../../../docs/adr/0064-blueprints.md), [ADR-0064 ecosystem blueprints](../../../docs/adr/0064-ecosystem-blueprints.md), and [ADR index](../../../docs/adr/README.md). Their decisions overlap substantially but are not shown to conflict substantively. |
| **0074–0089: runtime loop, error handling, IR, debugger/observability, CLI** | Path-B and observability records describe a staged runtime/compiler/tooling evolution; statuses include Proposed, Accepted, and implementation-qualified claims. | Scope/version distinctions matter; status words alone do not establish a single current implementation baseline. | ADR-0078 carries a conditional ratification record later adopted by ECOS-A; the record’s original Proposed design status is retained alongside disposition. |
| **0090–0094: grammar, ownership, EBA-P, stage/action** | Formalize language/grammar coupling, Chord/Chorais and Cognition ownership, Host/Boundary/Engine, and stage/action semantics. | The six-authority and three-layer models are complementary. ADR-0093 is explicitly an engine-family-neutral extension from Cognition evidence; its generic application is architectural law, while evidence depth is strongest for the Cognition instance. | [ADR-0092](../../../docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md), [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md), [ADR-0094](../../../docs/adr/ADR-0094-unified-stage-action-semantic-contract.md), and ADR-0093 supporting report. |
| **0095–0100: semantic domains, selection/freeze, Hub role, participation, vocabulary, identity** | Ratify semantic separation, selection/freeze lifecycle, RegistryHub role, domain participation, canonical terms, and distributed identity forms. | Strong internal alignment around “many inputs/surfaces, layered enforcement, distinct domains”; RegistryHub’s provisional definitive-entrypoint status is an explicit limitation, not an inconsistency. | Ratified records cross-reference one another; ADR-0097 preserves non-responsibilities and ADR-0099 preserves unevidenced ranking/unified discovery. |
| **0101–0106: plugin, capability/trait, resource, candidate/selection, trust/integrity, query/collection** | A ratified dependent sequence; ADR-0104 depends on 0095–0103 and blocks 0105/0106; 0105 blocks 0106. | The series explicitly limits redefinition and assigns concept ownership by ADR. ADR-0106 owns expression, not queried concepts; its syntax is illustrative and no concrete grammar is ratified. | [ADR-0104](../../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md), [ADR-0105](../../../docs/adr/ADR-0105-provenance-trust-integrity.md), [ADR-0106](../../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md). |
| **Cross-cluster: Host registry authority vs RegistryHub role** | ADR-0093 says Host owns registry authority; ADR-0097 says RegistryHub hosts composition/enforcement but is not the authority for selection, registration, or identity freeze. | Not a direct contradiction if Host authority is distinct from the Hub implementation surface. The word “owns” is broad enough to be misread as Hub-level ownership. | ADR-0093 “Host Responsibilities — Registry”; ADR-0097 “non-responsibilities” and authority-location decision. |
| **Cross-cluster: plugin registrations vs RegistryHub registration** | ADR-0101 sends plugin-origin registrations to the Registry; ADR-0097 says RegistryHub is not a registration host. | Not a direct contradiction if Registry and RegistryHub are distinct; their relationship and registration endpoint are not explicit in these statements. | ADR-0101 registration model; ADR-0097 non-responsibilities. |
| **Cross-cluster: resource dimension vs registry category** | ADR-0103 establishes Resource as a separate domain and records a Shared Understanding position that Resources should become a first-class RegistryHub category. ADR-0097 characterizes current Hub responsibilities and says it does not host registration. | Current/future and domain/category statements are not necessarily inconsistent. Whether Resource category adoption is ratified, implemented, or merely an earlier position is not demonstrated by the reviewed extracts. | ADR-0103’s Shared Understanding acknowledgement and ADR-0097’s current role boundary. |
| **Cross-cluster: programme target vs demonstrated RegistryHub state** | ECOS programme-map target calls for a definitive local registry entrypoint; ADR-0097 leaves that designation “Not Yet Proven.” | Temporal/goal distinction is material; avoid treating the programme objective as achieved. No inference of defect is made. | ECOS programme-map ECOS-C scope and ADR-0097 authority posture. |

### ADR consistency finding

The strongest internal pattern is **bounded ownership with staged ratification**.
The clearest record-level inconsistency is the duplicated ADR-0064 identifier and
overlapping blueprint scope. Most other apparent conflicts reduce to a
distinction that is present but easy to lose in summaries: Host versus
RegistryHub; Registry versus RegistryHub; programme target versus current
evidence; accepted versus ratified; language-level query versus discovery
query.

## 7. Part E — Architecture-to-implementation alignment register

“Implemented” below means that an implementation surface was located; it does
not mean the entire ratified architecture is complete or production-proven.

| Architectural claim / area | Implementation evidence located | Alignment assessment | Evidence limits / status |
|---|---|---|---|
| **Chord source-to-runtime pipeline** | Public `run_chord.py` documents source → canonical scena → runtime context → plan → runtime loop; Chord parser, IR, EffectiveIR, and bootstrap modules are present. | **Implemented integration path; boundary classification partial.** | The bootstrap is a composition surface that imports Chorais services. No prohibition or explicit exception was located in the reviewed architecture. |
| **Chord definition vs Chorais execution ownership** | ADR-0092 assigns parse/lowering/EffectiveIR to Chord and workflow execution to Chorais; `chord/bootstrap/run_chord.py` and `chord/stdlib/loader.py` import Chorais runtime/governance services. | **Partial alignment evidence; cross-package coupling is real.** | Whether each import is an authorized adapter or a boundary leak is not resolved by the cited decision text. |
| **RuntimeRegistryHub** | [hub.py](../../../chorais/execution/hub.py) implements a `RuntimeRegistryHub` facade over category registries; ADR-0097 inventories composition, evaluator, X.9, routing, diagnostics, and convergence responsibilities. | **Implemented substrate; definitive-entrypoint claim remains not proven.** | ADR-0097 explicitly records O3-R4 as Partially Satisfied / Not Yet Proven and names outside-accessor surfaces. |
| **Semantic resolution and deterministic selection/freeze** | ADR-0095/0096/0098/0099 cite registry access, evaluator ordering, domain selection, frozen records, and replay re-derivation. Runtime modules for registry, admissibility, orchestration, and replay are present. | **Substantial implementation evidence for the recorded patterns.** | ADR-0099 explicitly says lookup-time capability ranking is unevidenced and a unified model across discovery surfaces is not evidenced. |
| **Plugin distribution architecture** | Runtime `user_runtime` plugin registry and web plugin/UI metadata exist; ECOS-D closure records a delegated-provider substrate as Implemented + Demonstrated. | **Partial; architecture is not equivalent to all extant plugin mechanisms.** | ECOS-D closure explicitly does not classify the substrate as Operational/Production-Proven. Successor inputs route plugin-architecture questions to the ADR stream. |
| **Capability and Resource architecture** | Provider/capability registries, resource-related records, and provider catalogues exist in the repository. | **Partial / evidence-bounded.** | The ADRs define architectural concepts; this pass did not establish end-to-end conformance for all categories or a Resource category in RegistryHub. |
| **Chord query and collection semantics (ADR-0106)** | Existing CLI registry query/inspection surfaces and RegistryLoader field matching are referenced in ADR-0099/0106. | **Existing discovery/filtering is evidenced; ADR-0106 language-level semantics are not demonstrated here.** | ADR-0106 calls syntax illustrative and says no concrete grammar is ratified unless explicitly stated. Absence of such implementation is not classified as a defect. |
| **Runtime governance / evaluator pipeline** | Runtime evaluator, admissibility, and governance modules are present and described in ADR-0097/0098/0093. | **Implemented enforcement surfaces; programme maturity is separately owned.** | GOV programme ownership for maturity, posture, compliance, and drift is explicit; this pass does not re-audit those controls. |
| **Runtime invariants / data model** | `runtime_data_model.md` is marked Locked for X.5.4.0; `runtime_invariants.md` marks logical-time monotonicity as enforced by the runtime loop in future tickets. | **Version-scoped baseline with at least one explicit enforcement deferral.** | “Locked” should not be generalized to all future architecture; a locked model and future invariant enforcement are different claims. |
| **Fugue/FM governance analysis** | `.fugue/state/fm-m4/` contains a completed governance gap analysis and per-ADR evidence reviews for ADR-0101…0106. | **Existing assigned working-state evidence.** | FM-M4 artifacts are Working State, not ratified architecture. Their findings are not restated as new recommendations here. |

## 8. Part F — Top 20 architectural consistency findings

Ranks are by potential future impact if left unclear, **not** by present failure
severity. Ownership is the best evidenced likely destination; it is not a new
work assignment. Confidence is about the finding’s stated scope.

| # | ID / type | Description and evidence | Affected artefacts | Current status | Likely owning programme | Evidence value | Future utility | Confidence |
|---:|---|---|---|---|---|---|---|---:|
| 1 | **AC-01 — Open architectural question** | RegistryHub’s definitive-entrypoint designation is a programme target but explicitly Not Yet Proven in ratified ADR-0097; it is also explicitly not a “Registry of Registries.” | ECOS programme-map; [ADR-0097](../../../docs/adr/ADR-0097-registryhub-architectural-role.md); RegistryHub implementation | Planned Programme Work | ECOS (ECOS-C baseline; successor work only if authority routes it) | Critical | Registry / ADR / Ecosystem | 9/10 |
| 2 | **AC-02 — Terminology ambiguity** | “Host owns registry authority” in ADR-0093 and “RegistryHub is not the authority” in ADR-0097 are compatible only when authority ownership is distinguished from Hub hosting/participation. | [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md); [ADR-0097](../../../docs/adr/ADR-0097-registryhub-architectural-role.md) | Partial | ECOS | Critical | ADR / Registry / Runtime | 9/10 |
| 3 | **AC-03 — Boundary leakage candidate** | Chord bootstrap and standard-library loading import Chorais runtime, registry, and governance services. The composition is explicit, but the architecture does not classify every such edge as adapter, shared substrate, or prohibited dependency. | [run_chord.py](../../../chord/bootstrap/run_chord.py); [loader.py](../../../chord/stdlib/loader.py); ADR-0092; ADR-0093 | Implemented | ECOS (compiler/registry boundary); GOV only for governance-service ownership | High | Compiler / Runtime / ADR | 8/10 |
| 4 | **AC-04 — Terminology ambiguity** | “Plugin” refers to the ADR-0101 distribution architecture and to existing `user_runtime` and UI plugin mechanisms with different capabilities/lifecycles. | ADR-0101–0106; [runtime plugin registry](../../../chorais/runtime/user_runtime/plugins/registry.py); [web plugin schema](../../../chorais/web/plugins/schema.py) | Partial | ECOS (plugin architecture stream) | High | Ecosystem / Runtime / Documentation | 9/10 |
| 5 | **AC-05 — Governance defect** | Two distinct proposed ADR-0064 records have overlapping blueprint-framework/ecosystem subject matter; the ADR landing page points to one, with no explicit amendment/supersession relationship. | [ADR-0064 blueprints](../../../docs/adr/0064-blueprints.md); [ADR-0064 ecosystem blueprints](../../../docs/adr/0064-ecosystem-blueprints.md); [ADR index](../../../docs/adr/README.md) | Partial | Other (ADR corpus governance); likely FM/GOV coordination | High | ADR / Governance / Documentation | 10/10 |
| 6 | **AC-06 — Open architectural question** | ADR-0099 records multiple Discovery surfaces and says no unified discovery model across the six O8 domains is evidenced; this is in ECOS’s owned discovery scope. | [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md); ECOS programme-charter §6 | Planned Programme Work | ECOS | High | Ecosystem / Registry / Documentation | 9/10 |
| 7 | **AC-07 — Terminology ambiguity** | “Registry query”/CLI inspection is a discovery/filter surface; ADR-0106’s Chord Query Surface is language-level expression/collection semantics. Existing CLI behavior does not prove implementation of ADR-0106. | ADR-0099; [ADR-0106](../../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md); RegistryLoader | Planned Programme Work | ECOS (language/extension architecture); DX for operator-facing usability | High | Compiler / Ecosystem / Documentation | 9/10 |
| 8 | **AC-08 — Future programme concern** | ADR-0103 records Resource as a separate dimension and a Shared Understanding position for a first-class RegistryHub category; ADR-0097 does not establish that category as current implementation or settled Hub ownership. | [ADR-0103](../../../docs/adr/ADR-0103-resource-architecture.md); ADR-0097; RegistryHub | Planned Programme Work | ECOS | High | Registry / Ecosystem / ADR | 8/10 |
| 9 | **AC-09 — Terminology ambiguity** | “Governance” denotes runtime authority/enforcement and also GOV’s programme-level maturity remit. Short summaries can accidentally imply that runtime enforcement completes GOV’s mandate. | ADR-0092/0093; ECOS programme-charter §4.1 | Planned Programme Work | GOV | High | Governance / Runtime / Documentation | 9/10 |
| 10 | **AC-10 — Implementation evidence boundary** | ADR-0101–0106 are ratified architecture, while ECOS-D’s closure classifies its delegated-provider substrate as Implemented + Demonstrated, not Operational/Production-Proven; successor inputs route remaining questions to an ADR stream. | ADR-0101–0106; ECOS-D closure report and successor inputs | Planned Programme Work | ECOS | Critical | Ecosystem / Runtime / ADR | 10/10 |
| 11 | **AC-11 — Governance defect** | The ADR corpus has 109 Markdown records and nonuniform status formats. `docs/adr/README.md` is a curated landing page, not a complete status/authority index; a separate comprehensive index was not established in this pass. | [ADR index](../../../docs/adr/README.md); individual ADRs; authority records | Partial | FM-M4 / GOV (existing governance-analysis boundary) | High | Governance / ADR / Documentation | 9/10 |
| 12 | **AC-12 — Terminology ambiguity** | Blueprint ecosystem records exist, but ADR-0099 explicitly leaves “blueprint” undefined as a resolution-domain concept. The scopes may differ; there is no explicit scope crosswalk. | ADR-0064, ADR-0065, ADR-0069; [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md) | Planned Programme Work | ECOS | Medium | Ecosystem / ADR / Documentation | 9/10 |
| 13 | **AC-13 — Documentation alignment** | `runtime_data_model.md` is “Locked” for X.5.4.0 while `runtime_invariants.md` records logical-time monotonicity as a future-ticket enforcement item. Version scope and implementation maturity are easy to conflate. | [runtime data model](../../../docs/design/architecture/runtime_data_model.md); [runtime invariants](../../../docs/design/architecture/runtime_invariants.md) | Partial | Other (runtime architecture baseline); ECOS if reopened | Medium | Runtime / Documentation / ADR | 9/10 |
| 14 | **AC-14 — Evidence limitation** | The Chord/Chorais integration is demonstrated by public bootstrap and loader code, but reviewed ADRs do not state a full allowed-dependency matrix for compiler, loader, registry, and runtime packages. | ADR-0092/0093; Chord bootstrap and standard-library loader | Partial | ECOS | High | Compiler / Runtime / ADR | 8/10 |
| 15 | **AC-15 — Governance scope distinction** | FM-M4 D6 already analyzes governance capabilities and gaps across ADR-0101…0106; it is a completed Working State analysis, not a ratified architecture decision. Its status and scope should remain visible when later evidence is consumed. | `.fugue/state/fm-m4/fm-m4-governance-gap-analysis.md`; ADR-0101…0106 | Implemented | FM-M4 | High | Governance / ADR | 10/10 |
| 16 | **AC-16 — Evidence limitation** | ADR-0106 owns query/collection/operator semantics but states that examples are illustrative and concrete grammar is not ratified unless explicitly stated. Query-language implementation status is therefore not established by the ADR alone. | [ADR-0106](../../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md); Chord grammar/specs | Planned Programme Work | ECOS | High | Compiler / ADR / Ecosystem | 9/10 |
| 17 | **AC-17 — Architectural scope distinction** | ADR-0093 generalizes a Host/Boundary/Engine model from the M.4 Cognition evidence to future engine families. The general rule is ratified, but cited operational evidence is deepest for the Cognition integration. | [ADR-0093](../../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md); supporting evidence report | Planned Programme Work | ECOS (for future engine-family adoption) | High | Runtime / Ecosystem / ADR | 8/10 |
| 18 | **AC-18 — Open architectural question** | ADR-0099 defines ranking but explicitly says lookup-time capability ranking is unevidenced; ADR-0104’s selection/admission model must not be read as retroactive evidence of that runtime behavior. | [ADR-0099](../../../docs/adr/ADR-0099-common-resolution-vocabulary.md); [ADR-0104](../../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md) | Planned Programme Work | ECOS | Medium | Registry / Runtime / ADR | 9/10 |
| 19 | **AC-19 — Documentation/status ambiguity** | Accepted, ratified, implemented, and production-proven are distinct statuses in the corpus, but mixed formatting and layered status fields impede reliable corpus-level interpretation. | ADR status fields; ADR-0078 disposition; ECOS-D closure report | Partial | FM-M4 / GOV | High | Governance / ADR / Documentation | 9/10 |
| 20 | **AC-20 — Programme boundary evidence** | ECOS owns discovery, registries, provider integrations, and plugin architecture; GOV owns governance maturity; DX is a recognized but not formally sequenced candidate; RC owns release qualification. Future findings cannot be assigned from surface name alone. | ECOS programme-charter §§4–6; programme-map; roadmap | Planned Programme Work | ECOS / GOV / DX / RC (by bounded remit) | High | Governance / Ecosystem / Documentation | 10/10 |

## 9. Existing ownership and evidence to preserve

This pass records, but does not duplicate or supersede:

- **ECOS:** The programme is open. ECOS-C’s registry/semantic-resolution
  decisions are ratified. ECOS-D’s first-pass plugin formalisation tranche is
  closed. Its successor inputs route remaining plugin-architecture questions
  to the designated ADR stream; ECOS-E remains not opened in the reviewed
  successor record.
- **GOV:** Governance maturity, posture, enforcement/compliance, and drift
  territory is explicitly outside ECOS ownership and assigned to
  GOV-governance-integration.
- **DX:** Developer tooling, usability, and adoption are a recognized future
  programme candidate, with placement/sequencing unresolved.
- **RC:** Release qualification, release surface freezing, and
  artifact-set-wide SHA pinning are assigned to RC-release-candidate.
- **FM-M4:** The governance gap analysis and six per-ADR-0101…0106 evidence
  reviews already exist under `.fugue/state/fm-m4/`. Those are Working State
  analysis records, not new ratified architecture.

The source for these allocations is the ECOS programme charter/map, ECOS-D
closure/successor records, and FM-M4 D6. Their status and locator should be
checked before any later pass treats them as current assignments.

## 10. Assumptions, unknowns, and exclusions

- **Assumption:** The `docs/adr/` files are the ADR corpus for this pass; the
  catalogue is not assumed to be a complete authority index.
- **Assumption:** A programme outcome is a target until its authority record
  and evidence establish completion.
- **Unknown:** Whether every import from Chord to Chorais is an explicitly
  sanctioned adapter boundary or an unintended dependency.
- **Unknown:** Whether the RegistryHub definitive-entrypoint outcome has
  subsequently been resolved by authority beyond the cited ADR-0097 record.
- **Unknown:** Whether ADR-0106’s language-level query and collection
  semantics have implementation evidence outside the anchors reviewed here.
- **Unknown:** The final ownership/implementation status of every ECOS successor
  question at the date this report is consumed.
- No architectural defect is asserted solely because an implementation is
  absent, a status is partial, or future work remains assigned.
- The modified worktree files and the read-only attached snapshot were not
  edited as part of this deliverable.

## 11. Pass 1 result

Pass 1 has produced the terminology inventory, terminology conflict matrix,
responsibility allocation matrix, architectural layer analysis, ADR
consistency matrix, implementation alignment register, and ranked evidence
findings required by the commission.

**Pass 2 has not started. The review pauses here for confirmation.**
