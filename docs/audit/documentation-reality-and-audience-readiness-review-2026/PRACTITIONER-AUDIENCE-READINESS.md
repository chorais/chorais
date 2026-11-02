# Burn Batch 03 — Practitioner Audience Readiness

| Field | Value |
|---|---|
| **Review** | Chorais Strategic Review Programme |
| **Pass** | 3 — Practitioner Audience Readiness |
| **Audiences** | Runtime Engineer; QA Engineer; AI Engineer; Plugin Author; Provider Author; Governance Engineer; Operator / SRE |
| **Status** | Complete; awaiting confirmation before Pass 4 |
| **Purpose** | Assess how much of a practitioner-facing explanation can be generated from existing repository evidence. This evaluates communication readiness, not implementation quality. |

## 1. Scope and evidence discipline

This assessment uses current practitioner and contributor documentation, technical references, specifications, examples, selected ADRs, and the accepted [Architectural Evidence Review 2026](../architectural-evidence-review-2026/README.md) and [Adoption and Discoverability Review 2026](../adoption-and-discoverability-review-2026/README.md) corpora. It consumes their findings rather than repeating their audits.

Scores apply the five dimensions and grade bands in Burn Batch 03 Addendum A. A score measures how well an explanation for the named role can be generated and found in repository evidence; it does not measure architecture quality or validate operation. Evidence coverage percentages are reasoned estimates of narrative coverage, not instrumented measurements.

Evidence labels:

- **Supported:** directly documented in the inspected repository material or accepted evidence.
- **Inferred:** a reasonable interpretation, but not stated as a settled fact.
- **Unsupported:** the reviewed repository evidence is insufficient to make the explanation.

The assessment does not execute examples, audit tests, interview practitioners, or validate production deployments. Missing explanation is an evidence or translation gap, not proof that a feature, workflow, or capability is absent.

## 2. Executive findings

| Audience | Documentation Reality Assessment | Documentation Readiness | Evidence Coverage | Narrative Coherence | Workflow Readiness | Discoverability Readiness | Total / 25 | Grade |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Runtime Engineer | Good | 4 | 4 | 3 | 4 | 3 | **18** | **Good** |
| QA Engineer | Good | 4 | 4 | 4 | 4 | 3 | **19** | **Good** |
| AI Engineer | Partial | 3 | 3 | 3 | 3 | 2 | **14** | **Partial** |
| Plugin Author | Weak | 3 | 3 | 2 | 2 | 2 | **12** | **Weak** |
| Provider Author | Partial | 3 | 3 | 3 | 3 | 3 | **15** | **Partial** |
| Governance Engineer | Partial | 3 | 4 | 2 | 3 | 2 | **14** | **Partial** |
| Operator / SRE | Partial | 3 | 3 | 3 | 3 | 3 | **15** | **Partial** |

The best-supported practitioner explanations concern runtime contracts and QA/replay validation. The repository gives specific artifacts, invariants, examples, and test guidance for these roles. AI and provider engineering have useful entrypoints but require synthesis across implementation and architecture sources. Plugin architecture is normatively detailed, while the practical author path is less apparent in the accepted discovery evidence. Governance behavior is specified more fully than its top-level navigation page suggests. Operations guidance exposes useful observability workflows, but the reviewed material does not establish a complete production SRE operating model.

---

## 3. Runtime Engineer Readiness Assessment

### 3.1 Audience question

> How do I build and extend the runtime?

### 3.2 Documentation Reality Assessment

**Rating: Good**

Runtime overview, entrypoint, API freeze contract, invariants, provider binding, MCP documentation, examples, and architecture references support a strong technical guide. Extension guidance can be assembled across these sources, but the exact relationship between every runtime extension surface and its maturity is not consolidated for this role.

### 3.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 4/5 | A substantial runtime build/extend explanation can be assembled from current technical references with some cross-source synthesis. |
| Evidence Coverage | 4/5 | Approximately 75–90% of the documented runtime model and contracts is covered; full operational and cross-component readiness is not. |
| Narrative Coherence | 3/5 | Runtime contracts are specific, while the broader relationship to language, governance, and ecosystem extension requires cross-reading. |
| Workflow Readiness | 4/5 | Entrypoint composition, provider examples, pipeline diagnostics, and replay-inspection procedures provide concrete technical paths. |
| Discoverability Readiness | 3/5 | Runtime landing and developer materials exist, but relevant extension and governance details span multiple categories. |
| **Total** | **18/25** | **Grade: Good** |

### 3.4 What can be explained

**Supported**

- The runtime overview documents the frozen API version, modules, execution flow, provider/tool lanes, MCP bridge, and determinism properties.
- The runtime entrypoint page identifies frozen exports and shows typical adapter/invoker composition.
- The API freeze contract identifies the manifest and test that enforce exports, envelopes, error codes, and frozen metadata fields.
- Runtime invariants document context, plan, state, routing, tool, trace, and serialization constraints.
- Provider binding documentation explains capability mapping, provider-hint validation, deterministic candidate ordering, and error codes.
- MCP documentation describes the provider lane and envelope mapping.
- Provider and replay examples describe expected metadata and replay checks and identify their validating tests.

### 3.5 What requires inference

**Inferred**

- A runtime engineer can derive an implementation map by combining the frozen entrypoint, architecture boundaries, provider contracts, governance rules, and extension ADRs.
- The frozen exports and invariants imply compatibility-sensitive change boundaries, but the impact of a proposed change must be determined against its specific contract and tests.
- Runtime and compiler work can be described as a staged pipeline; how each planned or scaffolded ecosystem component relates to implemented runtime behavior requires separate status evidence.

### 3.6 What cannot be explained

**Unsupported**

- A complete role-specific map of every extension hook, supported customization boundary, and maturity state.
- Runtime performance, scale envelope, reliability, and resource-consumption evidence for a specific deployment.
- A universal production operations or migration playbook.
- A consolidated implementation-to-contract coverage report for every runtime capability.

### 3.7 Example documentation outline

**Title: Runtime Engineer Guide**

1. Runtime architecture and boundaries
2. Entrypoint composition
3. Execution context and runtime invariants
4. Provider and MCP adapters
5. Governance and admissibility handoff
6. API freeze and compatibility constraints
7. Replay metadata and diagnostics
8. Extension points and evidence maturity

### 3.8 Narrative assessment

The runtime story is concrete: entrypoints, components, invariants, errors, envelopes, provider ordering, and replay structures are named. The engineer can learn how the runtime is composed and constrained. The reader still needs to reconcile the runtime with the Chord pipeline and governance model and to distinguish normative architecture, implementation references, and scaffolded ecosystem material.

### 3.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Consolidated runtime extension and maturity map | Partially supported | Detailed component documents exist, but one role-facing map of extension points and their maturity was not found in reviewed materials. | RC; DX |
| Runtime change-impact guide | Partially supported | Freeze rules and tests are documented, but no single decision path maps a proposed change to all affected contracts. | RC |
| Deployment-specific runtime limits | Unsupported | No workload-specific scale, performance, or reliability evidence was assessed. | RC; ECOS |

### 3.10 Future programme evidence

Routing is informational only and creates no programme mandate.

---

## 4. QA Engineer Readiness Assessment

### 4.1 Audience question

> What is testable and what are the invariants?

### 4.2 Documentation Reality Assessment

**Rating: Good**

The repository gives QA practitioners explicit runtime invariants, CLI run/test distinctions, replay metadata expectations, canonicalization gates, golden/dark/fastlane guidance, and independent replay-oracle procedures. A strong testability explanation can be generated, although the materials are spread across runtime, example, and restored testing-contributor notes, and not every historical testing note is a current role-specific quality plan.

### 4.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 4/5 | A thorough testability document can be generated from runtime invariants and test guidance, with some source-status qualification. |
| Evidence Coverage | 4/5 | Approximately 75–90% of stated invariants and selected validation patterns is documented; a complete current coverage map is not. |
| Narrative Coherence | 4/5 | Replay/oracle independence, deterministic fixtures, and invariant categories form a mostly coherent test narrative. |
| Workflow Readiness | 4/5 | Replay guide describes cross-validation and safe fixture updates; contributor notes describe canon and regression gates. |
| Discoverability Readiness | 3/5 | Testing material exists but is distributed among runtime docs, examples, and contributing notes; some restored notes contain TODOs. |
| **Total** | **19/25** | **Grade: Good** |

### 4.4 What can be explained

**Supported**

- Runtime invariants enumerate constraints for context, plans, runtime state, routing, tools, traces, and canonical serialization.
- Chord documentation distinguishes `run`, `test`, and read-only `explain`/`inspect` behavior.
- Replay inspection specifies execution and replay metadata fields and the expected sealing relationship for successful entries.
- Replay contributor guidance describes independent expected-output and replay-snapshot oracles, cross-validation, safe updates, schema versions, and canonical assertion helpers.
- Canon-confidence guidance describes fixtures, full-pipeline suites, critical units, regression gates, matrix contexts, and a local `make canon-check` target.
- Provider examples identify tests that validate described success and capability-mismatch behavior.
- Governance failure semantics specify hard-stop, no-partial-output, deterministic diagnostic, and governance-versus-operational failure distinctions.

### 4.5 What requires inference

**Inferred**

- QA can organize the available evidence into layers: syntax/pipeline validation, runtime invariants, replay semantics, provider behavior, governance denial, and integration tests.
- A role-specific test matrix can be assembled from the described suites, but the reviewed documents do not provide one current matrix covering every practitioner surface.
- Historical or restored contributor notes describe useful procedures; their applicability to every present test suite needs confirmation before treating them as current authoritative testing policy.

### 4.6 What cannot be explained

**Unsupported**

- A complete, current traceability matrix mapping every normative invariant to implementation and automated test.
- A complete coverage or test-effectiveness report across the entire repository.
- Current CI results or the status of all named workflows, suites, and platform matrices.
- A single QA release-acceptance model covering the product family and all ecosystem scaffolds.

### 4.7 Example documentation outline

**Title: QA and Runtime Validation Guide**

1. Testable system boundaries
2. Runtime and language invariants
3. `run`, `test`, and diagnostics semantics
4. Golden, dark, and fastlane test roles
5. Replay oracle independence and cross-validation
6. Provider and MCP integration scenarios
7. Governance failure and no-partial-output tests
8. Test evidence limits and source status

### 4.8 Narrative assessment

The testability narrative is comparatively strong because it names observable outputs, invariant categories, test roles, and procedures for keeping replay oracles independent. Its main weakness is aggregation: quality evidence is distributed across several sources, and the reviewed material does not supply a single live coverage or release-quality view. The assessment describes documented test guidance, not the result of running those tests.

### 4.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Invariant-to-test traceability | Partially supported | Invariants and suites are described, but a complete current mapping was not found. | RC; GOV |
| Unified current test coverage/status view | Unsupported | Documentation describes test structures; this review did not establish current run results or full coverage. | RC |
| Role-specific test strategy for all ecosystem surfaces | Partially supported | Catalogue acceptance discipline exists, but a complete system-wide quality model is not evidenced. | ECOS; RC |
| Status and currency of restored testing notes | Partially supported | Some notes are marked restored and contain TODOs; their current authoritative applicability is not established by this pass. | FM-M4; RC |

### 4.10 Future programme evidence

The report preserves the testability baseline and its limits for future consumers; it does not declare test suites passing or assign testing work.

---

## 5. AI Engineer Readiness Assessment

### 5.1 Audience question

> How does AI interact with Chorais?

### 5.2 Documentation Reality Assessment

**Rating: Partial**

The repository contains cognition architecture and runtime guides, provider modes, persona/cluster concepts, governance context, and trace output descriptions. These support a partial explanation of AI interaction. The material does not by itself establish general model-provider behavior, production suitability, complete safety/evaluation workflows, or the boundary between the cognition engine and the broader Chorais product family.

### 5.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 3/5 | A partial AI interaction guide can be assembled from cognition, provider, governance, and runtime material. |
| Evidence Coverage | 3/5 | Approximately 50–75% of the documented execution path and provider modes is covered; model quality, production behavior, and evaluation evidence are not. |
| Narrative Coherence | 3/5 | Cognition runtime and architecture entrypoints describe a pipeline, but the relationship to core Chord/runtime surfaces requires synthesis. |
| Workflow Readiness | 3/5 | CLI/runtime invocation and trace outputs are documented, but a full AI engineer workflow for integration, evaluation, and production governance is not. |
| Discoverability Readiness | 2/5 | Cognition documentation is present in specialized locations rather than as one clear AI-engineer journey. |
| **Total** | **14/25** | **Grade: Partial** |

### 5.4 What can be explained

**Supported**

- The cognition architecture describes validation, hook/memory initialization, persona prompt construction, execution simulation, epistemic scoring, consensus, trace finalization, and governance output gating.
- The cognition runtime documents CLI and shim entrypoints, local/OpenAI-compatible/Azure-compatible provider modes, required runtime inputs, and result fields including trace hash and trace.
- Cognition documentation names trace viewing, benchmarking, and persona-diagnostic commands.
- Chord and runtime materials describe personas, clusters, execution contexts, provider capabilities, governance constraints, and runtime invocation surfaces.
- The repository includes governance and failure semantics for admissibility and provider selection.

### 5.5 What requires inference

**Inferred**

- AI engineers may integrate model behavior through provider abstractions and persona/cluster execution concepts, but the complete relationship between the cognition engine and all Chord/runtime provider paths must be assembled from separate sources.
- The trace and benchmark tooling suggests inspectability and evaluation workflows; the documentation alone does not establish model-quality measurement validity or production evaluation standards.
- Governance can constrain AI-related execution and provider selection; the exact practical integration process depends on the selected runtime and provider path.

### 5.6 What cannot be explained

**Unsupported**

- Comparative model quality, accuracy, safety, or task success.
- A validated production architecture for serving or scaling AI workloads.
- A comprehensive AI evaluation, red-teaming, or model-change acceptance workflow.
- Complete behavior, reliability, and security evidence for every provider mode.
- A definitive product boundary between the cognition engine and broader Chorais capabilities.

### 5.7 Example documentation outline

**Title: AI Engineer Guide to Chorais**

1. AI-related system components
2. Persona, cluster, and cognition concepts
3. Runtime inputs and provider modes
4. Governance context and admissibility
5. Trace outputs and observability tools
6. Integration examples
7. Evaluation and production evidence boundaries

### 5.8 Narrative assessment

The repository can explain that AI interaction is mediated by runtime and cognition abstractions, provider modes, governance context, and traceable outputs. It provides concrete invocation surfaces and describes what a result contains. The guide would need to distinguish multiple runtime paths and explicitly limit claims about model quality, safety validation, and production use.

### 5.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Unified AI integration map | Partially supported | Cognition and provider surfaces are documented separately; their full system relationship is not summarized in one path. | ECOS; RC; DX |
| Model evaluation and quality evidence | Unsupported | Runtime and trace descriptions do not establish model quality or evaluation results. | Unknown |
| Provider-mode operational evidence | Unsupported / partial | Modes are named, but this pass did not establish reliability, security, or production fitness for each. | RC; ECOS |
| AI-specific safety and governance workflow | Partially supported | Governance semantics exist, but a full practitioner workflow for model-specific validation is not established. | GOV; ECOS |

### 5.10 Future programme evidence

This is informational routing only. It does not evaluate AI system safety, validate provider deployments, or create a programme mandate.

---

## 6. Plugin Author Readiness Assessment

### 6.1 Audience question

> How is functionality extended?

### 6.2 Documentation Reality Assessment

**Rating: Weak**

The normative architectural model is detailed: ADR-0101 establishes Plugin, Distribution, Manifest, Registration, and Registry Object distinctions, and successor ADRs define related capabilities, resources, selection, provenance, and query semantics. However, the accepted Burn Batch 02 evidence found the sampled newcomer route architecture-first and did not identify one obvious practical plugin author journey. A full author-facing workflow cannot be generated from normative architecture alone.

### 6.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 3/5 | A conceptual and architectural explanation can be produced; practical authoring and validation steps are materially less complete in the sampled journey. |
| Evidence Coverage | 3/5 | Approximately 50–75% of the architecture vocabulary and intended model is evidenced; practical build, package, test, publish, and support workflow is not fully covered. |
| Narrative Coherence | 2/5 | The ADR sequence is normative and detailed but requires prior context and does not itself form a practitioner tutorial. |
| Workflow Readiness | 2/5 | Distribution and manifest concepts are defined, but the reviewed entrypoints do not establish an end-to-end author workflow. |
| Discoverability Readiness | 2/5 | Accepted Burn Batch 02 evidence records that plugin discovery is architecture-first and the practical author path is not obvious in sampled navigation. |
| **Total** | **12/25** | **Grade: Weak** |

### 6.4 What can be explained

**Supported**

- ADR-0101 defines Plugin, Distribution, Manifest, Registration, and Registry Object as distinct concepts and identifies identity, versioning, provenance, trust, deployment, and replay concerns.
- ADR-0102 through ADR-0106 establish ratified architectural models for capability/trait, resource/observation/filtering, candidate selection/admission, provenance/trust/integrity, and query/collection semantics.
- The ADR landing page and contributor navigation identify architectural and ecosystem decision records.
- The accepted Burn Batch 02 report records that “plugin” has multiple repository uses and that plugin-author entry was architecture-first in the scoped newcomer route.

### 6.5 What requires inference

**Inferred**

- A plugin may package registrations and related objects under a manifest and identity model, but the practical author steps must be inferred from normative architecture unless additional specific workflow material is located.
- Plugin architecture can be related to provider and ecosystem contribution paths, but “plugin,” “provider,” and editor/application extension should not be assumed to mean the same mechanism.
- The dependent ADR sequence provides a basis for a conceptual curriculum, not proof that every normative surface has an implemented authoring workflow.

### 6.6 What cannot be explained

**Unsupported**

- A complete from-zero workflow to create, validate, package, install, upgrade, and troubleshoot a plugin.
- A clear mapping from architectural concepts to currently supported tooling and implementation status.
- A complete local development, testing, publishing, compatibility, and lifecycle workflow for plugin authors.
- Evidence of external plugin authorship, adoption, or successful operation.

### 6.7 Example documentation outline

**Title: Plugin Author Guide**

1. What Chorais means by Plugin
2. Plugin, Distribution, Manifest, and Registration
3. Capability, resource, and registry relationships
4. Authoring and validating a manifest
5. Packaging and identity
6. Installation, upgrade, and replay implications
7. Testing and compatibility
8. Publishing and lifecycle
9. Implemented surfaces and evidence limits

The conceptual sections can be outlined from ratified ADRs. Practical authoring and publishing sections cannot be completed without additional workflow evidence.

### 6.8 Narrative assessment

The architecture explains why a first-class plugin model matters and establishes precise conceptual boundaries. This is strong material for architects and governance readers. It does not automatically answer a plugin author's operational questions: what files to create, what commands to run, how to test, how to publish, and which behaviors are available today. This difference is also recorded in accepted Burn Batch 02 evidence.

### 6.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| End-to-end authoring workflow | Unsupported | The reviewed evidence does not establish create-to-publish steps and tooling. | ECOS; DX |
| Normative-to-implemented surface map | Partially supported | ADR concepts are detailed, but a role-facing implementation/maturity crosswalk is not established here. | ECOS; RC |
| Practical plugin test and compatibility workflow | Unsupported | Conceptual invariants do not establish a complete author-side validation procedure. | ECOS; RC |
| Terminology and extension-mechanism boundary | Partially supported | Accepted evidence identifies multiple uses of plugin and related provider/editor surfaces requiring distinction. | DX; ECOS |

### 6.10 Future programme evidence

The readiness gap is recorded as evidence only. Existing ECOS, DX, and other ownership boundaries remain unchanged; no authoring work is commissioned here.

---

## 7. Provider Author Readiness Assessment

### 7.1 Audience question

> How are capabilities integrated?

### 7.2 Documentation Reality Assessment

**Rating: Partial**

Runtime provider binding, capability namespaces, MCP integration, provider examples, and contributor guidance for the provider capability catalogue support a useful explanation. However, the catalogue explicitly identifies itself as a Prompt B implementation scaffold, and a provider implementation author must distinguish runtime adapter work from catalogue content work. A single end-to-end author workflow covering both is not established by the reviewed material.

### 7.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 3/5 | A partial integration and catalogue-contribution guide can be generated from current docs. |
| Evidence Coverage | 3/5 | Approximately 50–75% of capability matching, binding, MCP, and catalogue structure is covered; the full author lifecycle is not. |
| Narrative Coherence | 3/5 | Runtime binding is explained directly, but catalogue and implementation authoring paths are distinct and require synthesis. |
| Workflow Readiness | 3/5 | A provider-backed example, binding rules, MCP lane, and catalogue contributor rules exist; one complete author workflow is not established. |
| Discoverability Readiness | 3/5 | Provider and contributor entrypoints exist, though the accepted adoption review notes distributed ecosystem navigation. |
| **Total** | **15/25** | **Grade: Partial** |

### 7.4 What can be explained

**Supported**

- Capability identifiers use dotted semantic namespaces, distinct from canonical underscore tool IDs.
- Provider binding validates enabled state and capability membership and applies deterministic selection ordering when no hint is provided.
- Provider-backed examples describe configured provider IDs, capability namespaces, success/error paths, and replay metadata; the example identifies its validation test.
- MCP documentation describes a runtime provider lane, descriptor requirements, and envelope/error mapping.
- The provider capability catalogue defines categories and rules for deterministic ordering, versioning, compatibility, governance, and lifecycle.
- Contributor notes specify allowed catalogue changes, required section surfaces, governance rules, test discipline, and review checklist.
- The provider capability catalogue index labels itself a Prompt B implementation scaffold; this constrains what its presence proves.

### 7.5 What requires inference

**Inferred**

- A provider author may need both runtime integration knowledge and catalogue contribution knowledge, but the relationship and sequencing of those tasks are not made into one workflow.
- The examples indicate how a runtime consumer selects a provider; they do not fully specify how an external provider implementation is created, packaged, secured, or operated.
- Catalogue validation requirements imply author obligations, but the current stage label means intended catalogue structure must not be conflated with a production provider marketplace.

### 7.6 What cannot be explained

**Unsupported**

- A complete implementation guide for adding a new provider across adapter, configuration, testing, packaging, security, and lifecycle.
- A validated production onboarding process for third-party providers.
- Compatibility and operational evidence for every listed provider/capability combination.
- Evidence of external provider author participation or ecosystem operation.

### 7.7 Example documentation outline

**Title: Provider Author and Capability Integration Guide**

1. Provider implementation versus catalogue contribution
2. Capability and tool identifier model
3. Runtime binding and selection
4. Provider adapter integration
5. MCP provider lane
6. Examples and validation
7. Catalogue entry, metadata, governance, and lifecycle
8. Compatibility and operational evidence limits

### 7.8 Narrative assessment

The provider binding story is relatively precise: identifiers, capability matching, deterministic ordering, errors, and an example are documented. The contribution story is more divided. Catalogue contributor guidance is detailed for catalogue surfaces, while the reviewed materials do not provide an equally complete single workflow for implementing and operationalizing a provider. The scaffold label is essential context for any explanation of ecosystem readiness.

### 7.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Provider implementation lifecycle | Partially supported | Runtime binding is described, but a complete create-to-operate provider workflow is not. | ECOS; RC |
| Runtime integration versus catalogue contribution crosswalk | Partially supported | Both surfaces are documented, but their end-to-end relationship is not explicit. | DX; ECOS |
| Third-party provider operational requirements | Unsupported | Production onboarding, security, compatibility, and operational evidence were not established. | ECOS; RC; GOV |
| Catalogue implementation maturity | Supported boundary / operational status unsupported | The catalogue identifies itself as a scaffold; readiness beyond that statement is not proven here. | ECOS; FM-M4 |

### 7.10 Future programme evidence

Potential consumers are noted for evidence routing only. This assessment does not certify provider readiness or assign implementation responsibilities.

---

## 8. Governance Engineer Readiness Assessment

### 8.1 Audience question

> What governs execution and behaviour?

### 8.2 Documentation Reality Assessment

**Rating: Partial**

Governance specifications describe merge, validation, runtime admissibility, provider constraints, audit surfaces, and failure semantics in detail. However, the governance landing page is explicitly a Draft Stub with TODOs, and some cross-links point through older path conventions. A governance engineer can generate a semantic explanation but must assemble it from specifications, ADRs, architecture documents, and policy pages.

### 8.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 3/5 | Detailed semantic sources support a substantial explanation, but navigation and audience-level synthesis are incomplete. |
| Evidence Coverage | 4/5 | Approximately 75–90% of the documented governance model and enforcement boundaries is covered; system-wide current implementation/validation status is not. |
| Narrative Coherence | 2/5 | The model is described across several sources and the landing page itself disclaims completeness through draft/TODO status. |
| Workflow Readiness | 3/5 | Compile-time and runtime gates, failure semantics, and audit surfaces are described; a complete governance-engineer operating workflow is not. |
| Discoverability Readiness | 2/5 | Governance entrypoints exist, but their content status and relationship to specifications and implementation require cross-reading. |
| **Total** | **14/25** | **Grade: Partial** |

### 8.4 What can be explained

**Supported**

- The Chorais governance model documents a merge and validation pipeline, load-time and EffectiveIR gates, runtime governance handoff, provider constraints, and audit surfaces.
- Governance failure semantics distinguish hard-stop governance failures from operational stasis/retry and specify deterministic diagnostics and no-partial-output behavior.
- Execution-model documentation describes admission and runtime ceiling enforcement boundaries.
- Governance-related ADRs and specifications distinguish architectural decisions, policy surfaces, implementation references, and failure semantics.
- Accepted Burn Batch 01/02 findings preserve authority and record-class distinctions and state that review evidence does not itself create governance policy.

### 8.5 What requires inference

**Inferred**

- A governance engineer can assemble lifecycle responsibilities from policy, merge, runtime enforcement, audit, and authority documents, but the practitioner workflow is not stated as one continuous process.
- The detailed semantics imply test and evidence needs for governance changes; the full current source-of-truth and validation matrix must be determined across implementation and test records.
- The governance narrative may be presented as an execution control model, but the audience-facing framing is not consistent across the landing page and longer narrative material.

### 8.6 What cannot be explained

**Unsupported**

- A unified governance engineer playbook covering policy authoring, validation, release, monitoring, exception handling, and authority escalation.
- A complete current traceability map from each governance rule through implementation, tests, and runtime audit output.
- An authoritative consolidated glossary and navigation map; the governance landing page lists these as TODOs.
- A measured account of how governance is understood or experienced by practitioners.

### 8.7 Example documentation outline

**Title: Governance Engineer Guide**

1. Governance concepts and authority boundaries
2. Policy and governance block inputs
3. Merge, validation, and admission gates
4. Runtime governance envelope and provider constraints
5. Failure and recovery semantics
6. Audit identity, records, and trace surfaces
7. Testing and validation evidence
8. Authority, record classes, and lifecycle workflow

### 8.8 Narrative assessment

The semantic and enforcement explanation is substantial, including gate scope, hard-stop behavior, provider constraints, and audit output. The narrative is not equally strong at the navigation layer: the category landing page remains a draft stub and does not summarize the full model. A governance engineer must also preserve the essential distinction between policy, implementation, review, and authority disposition.

### 8.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Practitioner governance playbook | Partially supported | Semantics exist, but no single end-to-end governance-engineer workflow was found. | GOV; DX |
| Governance rule-to-test-to-audit traceability | Partially supported | Model and test/evidence surfaces exist separately; a complete map is not established here. | GOV; RC |
| Consolidated glossary and source navigation | Supported gap statement | The governance landing page itself lists a glossary and summary as TODOs. | GOV; DX |
| Governance interpretation by actual practitioners | Unsupported | No role interviews or task studies were conducted. | Unknown |

### 8.10 Future programme evidence

These are informational consumers only. This pass does not create policy, change authority, or reassign governance responsibilities.

---

## 9. Operator / SRE Readiness Assessment

### 9.1 Audience question

> How is Chorais operated and observed?

### 9.2 Documentation Reality Assessment

**Rating: Partial**

The observability guide gives concrete trace, debug, profile, determinism, lineage, and envelope replay workflows. The Presence CLI reference describes starting a frontend against a Sutarti runtime endpoint. This supports an explanation of how to inspect and locally interact with runtime behavior, but the reviewed evidence does not establish a complete production SRE guide, deployment architecture, service objectives, alerting model, or incident-response process.

### 9.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 3/5 | A monitoring/inspection guide can be assembled, but production operation and incident-response sections would remain unsupported. |
| Evidence Coverage | 3/5 | Approximately 50–75% of the documented observability and local UI interaction narrative is covered; SRE service operation evidence is not. |
| Narrative Coherence | 3/5 | Observability tools share an execution-envelope concept, while operator UI, runtime, installation, and governance context are distributed. |
| Workflow Readiness | 3/5 | Trace, debug, profile, determinism, lineage, replay, and Presence startup workflows are documented; production incident workflows are not. |
| Discoverability Readiness | 3/5 | Dedicated observability and CLI pages exist, but they are not a complete operations/SRE information set. |
| **Total** | **15/25** | **Grade: Partial** |

### 9.4 What can be explained

**Supported**

- The observability guide describes trace, debug, profile, determinism, lineage, and replay commands, their prerequisites, and example workflows.
- The guide describes execution envelopes as the shared basis for observability views and advises saving envelopes for later replay and debugging.
- The Presence CLI reference documents endpoint, host, port, and server-mode options for a frontend connecting to a Sutarti runtime backend.
- Cognition and runtime documentation identifies trace artifacts, hashes, replay metadata, and selected observability tools.
- Governance specifications describe audit records, identity attribution, provider selection logging, and deterministic diagnostics.

### 9.5 What requires inference

**Inferred**

- An operator can combine envelopes, traces, lineage, replay, runtime logs, and Presence views to investigate execution behavior; the complete relationship among these surfaces is not presented as one operational model.
- These tools could support post-incident analysis, but the repository material reviewed here does not establish a production incident procedure, retention policy, or support commitment.
- The CLI's configurable endpoint and bind options identify deployment parameters for the UI, not an approved secure production deployment architecture.

### 9.6 What cannot be explained

**Unsupported**

- Production deployment, hardening, secrets management, access-control, backup, upgrade, rollback, and disaster-recovery procedures for an SRE team.
- Service-level objectives, availability targets, alert thresholds, escalation routes, and on-call responsibilities.
- Validated production telemetry coverage, data retention, storage capacity, or observability overhead limits.
- A complete incident response and operational readiness model for the runtime and Presence surface.

### 9.7 Example documentation outline

**Title: Chorais Operator and SRE Guide**

1. Runtime and Presence components
2. Starting and connecting the operator interface
3. Execution envelopes and trace artifacts
4. Debug, replay, determinism, profiling, and lineage workflows
5. Governance and audit event surfaces
6. Security, access, and deployment assumptions
7. Alerting, service objectives, and incident response
8. Retention, recovery, upgrade, and rollback
9. Documented operation versus unvalidated production assumptions

Sections 1–5 can be outlined from current observability, CLI, runtime, and governance material. Sections 6–8 cannot be completed as production procedures from the evidence assessed here.

### 9.8 Narrative assessment

The repository can explain how to observe and inspect an execution, and how to start a local Presence frontend connected to a runtime endpoint. That is a useful practitioner workflow, but it is not equivalent to an SRE operating model. A production operator would still need evidence for security, availability, incident response, retention, recovery, and supported topology.

### 9.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Production deployment and hardening | Unsupported | CLI startup options do not establish a secure production architecture. | RC; GOV |
| SLO, alerting, and on-call model | Unsupported | No service objectives or escalation model were established by the reviewed materials. | RC; Unknown |
| Incident response and recovery procedures | Unsupported | Observability tools are documented, but no complete production response/recovery workflow is evidenced. | RC; GOV |
| Telemetry retention and capacity limits | Unsupported | The reviewed guides do not establish retention or storage/capacity policies. | RC |
| Unified operations map | Partially supported | Runtime, Presence, cognition traces, and governance audit surfaces are separate entrypoints. | DX; RC; FM-M4 |

### 9.10 Future programme evidence

Routing is informational only. This assessment does not certify operational readiness or establish an SRE mandate.

---

## 10. Pass 3 conclusion

**Strongest readiness:** QA Engineer and Runtime Engineer. Both can be supported with concrete invariants, interfaces, example workflows, replay artifacts, and validation guidance, although coverage and current execution status were not independently checked.

**Partial readiness:** AI Engineer, Provider Author, Governance Engineer, and Operator / SRE. Each has relevant technical material, but requires translation across architecture, implementation, governance, or operational source classes. For AI and operations in particular, repository evidence does not establish production outcomes.

**Weakest readiness:** Plugin Author. The ratified conceptual model is substantial, but the accepted repository discovery evidence and reviewed contributor surfaces do not yield a complete practical author workflow.

These ratings concern explanation readiness only. They do not prove capability absence, implementation defects, test success, production fitness, or ecosystem activity. The review does not change programme ownership.

**Pass 3 is complete.** This report records practitioner audience readiness only. It does not recommend documentation work, change programme ownership, or create authority.
