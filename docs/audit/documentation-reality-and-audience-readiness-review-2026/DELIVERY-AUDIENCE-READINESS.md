# Burn Batch 03 — Delivery Audience Readiness

| Field | Value |
|---|---|
| **Review** | Chorais Strategic Review Programme |
| **Pass** | 2 — Delivery Audience Readiness |
| **Audiences** | Technical Lead; Solutions Architect; Engineering Manager |
| **Status** | Complete; awaiting confirmation before Pass 3 |
| **Purpose** | Assess how much of a delivery-oriented explanation can be generated from existing repository evidence. This evaluates communication readiness, not architecture or implementation correctness. |

## 1. Scope and evidence discipline

This assessment uses the current developer, contributor, architecture, language, runtime, provider, example, and governance documentation together with the accepted [Architectural Evidence Review 2026](../architectural-evidence-review-2026/README.md) and [Adoption and Discoverability Review 2026](../adoption-and-discoverability-review-2026/README.md) corpora. It consumes those review findings rather than repeating architectural, adoption, or discoverability audits.

Scores apply the five dimensions and grade bands in Burn Batch 03 Addendum A. A score measures how well an explanation for the named audience can be generated and found in repository evidence; it does not measure architecture quality or prove an implementation claim. Evidence coverage percentages are reasoned estimates of narrative coverage, not instrumented measurements.

Evidence labels:

- **Supported:** directly documented in the inspected repository material or accepted evidence.
- **Inferred:** a reasonable interpretation, but not stated as a settled fact.
- **Unsupported:** the reviewed repository evidence is insufficient to make the explanation.

No enterprise deployment assessment, integration exercise, team-skills assessment, or external stakeholder interview was conducted. Missing explanations are evidence or translation gaps, not findings that the underlying capability is absent.

## 2. Executive findings

| Audience | Documentation Reality Assessment | Documentation Readiness | Evidence Coverage | Narrative Coherence | Workflow Readiness | Discoverability Readiness | Total / 25 | Grade | Narrative Strength |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Technical Lead | Good | 4 | 4 | 3 | 4 | 3 | **18** | **Good** | Strong implementation path; context and constraints require cross-reading |
| Solutions Architect | Partial | 3 | 3 | 2 | 2 | 3 | **13** | **Partial** | Clear internal model; incomplete enterprise integration and deployment story |
| Engineering Manager | Partial | 3 | 3 | 2 | 3 | 2 | **13** | **Partial** | Learning material exists; team onboarding and skill/operating model are not consolidated |

The strongest delivery explanation is for a Technical Lead: developer navigation, language and runtime guides, runnable examples, provider/MCP material, diagnostics, and API constraints support an implementation-oriented account. The Solutions Architect can obtain an internal boundary and integration model, but cannot derive validated enterprise deployment assumptions or fit from those materials alone. An Engineering Manager can find substantial learning and contributor resources, but must assemble the learning sequence and infer team skills and operational responsibilities.

---

## 3. Technical Lead Readiness Assessment

### 3.1 Audience question

> What can I build with Chorais?

### 3.2 Documentation Reality Assessment

**Rating: Good**

The repository supports a practical technical account of the Chord execution path, runtime interfaces, provider-backed execution, diagnostics, replay artifacts, and documented API constraints. Developer navigation and examples provide concrete routes into building and inspecting a scena. The explanation is less unified for the full extension model, product boundaries, and which maturity constraints apply across components.

### 3.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 4/5 | A strong implementation-oriented document can be generated from developer guides, technical references, and examples with some synthesis. |
| Evidence Coverage | 4/5 | Approximately 75–90% of the requested build/extend narrative is directly supported by technical references and examples; system-wide readiness and operational constraints are less complete. |
| Narrative Coherence | 3/5 | The compiler/runtime pipeline is explicit, but the wider extension and companion-system picture requires cross-reading. |
| Workflow Readiness | 4/5 | `run`, `test`, diagnostics, provider examples, and replay-inspection guidance provide concrete development workflows. |
| Discoverability Readiness | 3/5 | Developer and contributor landing pages are rich; Burn Batch 02 records fragmented first-contact paths and incomplete product/component orientation. |
| **Total** | **18/25** | **Grade: Good** |

### 3.4 What can be explained

**Supported**

- Chord source proceeds through parsing, AST/IR construction, validation, EffectiveIR resolution, and runtime execution.
- The unified CLI distinguishes `chord run` from `chord test`; diagnostics expose pipeline artifacts without executing the runtime.
- The runtime overview and API freeze contract document the frozen API surface, modules, invocation/provider lanes, envelope sets, and freeze constraints.
- Provider binding documentation explains capability mapping, explicit provider hints, deterministic selection ordering, and binding errors.
- MCP is documented as a provider lane behind the runtime's tool-invoker contract.
- Examples describe basic scenes, provider-backed scenes, MCP usage, and replay inspection; the provider and replay examples identify validating tests.
- Runtime invariants document context, plan, state, routing, tool, trace, and serialization invariants.
- The contributor guide links architecture, governance, ADR, tranche, and ecosystem materials; ADR-0101 defines a ratified plugin distribution/manifest/identity foundation.

### 3.5 What requires inference

**Inferred**

- A technical lead can assemble a build-and-extend model around Chord, runtime execution, providers, MCP, plugins, and reusable ecosystem artefacts. The precise division between product components and extension surfaces is not fully unified in one developer-facing map.
- The documents and examples suggest a workflow from authoring through execution, diagnostic inspection, and replay validation. They do not establish that every example or capability is equally mature or production-supported.
- The frozen API and runtime invariants suggest compatibility constraints for implementation planning. Their consequences for every downstream component require case-by-case source interpretation.

### 3.6 What cannot be explained

**Unsupported**

- A complete, single document mapping every supported build target and extension point to its current implementation and maturity status.
- A complete list of supported production deployment environments, scaling limits, service objectives, and operational constraints.
- Performance, reliability, or cost results for a proposed workload.
- A definitive cross-component maturity map or a general guarantee that all listed ecosystem structures are production-ready.
- The exact team capability or staffing profile needed to deliver a particular integration.

### 3.7 Example documentation outline

**Title: Technical Lead Guide to Building with Chorais**

1. System components and boundaries
2. Authoring a Chord scena
3. Compile, validate, and execute
   - `chord run`
   - `chord test`
   - Diagnostics and inspection
4. Runtime contracts and constraints
   - API freeze
   - Runtime invariants
   - Envelopes and error codes
5. Integrating capabilities
   - Provider binding
   - MCP provider lane
   - Plugin distribution model
6. Examples and validation evidence
7. Maturity and operational evidence boundaries

### 3.8 Narrative assessment

The technical story has useful, concrete anchors: a visible language pipeline, a runtime API surface, capability-based provider selection, diagnostics, and runnable example descriptions. This allows a technical lead to move beyond a feature list and understand several implementation paths. The weakness is synthesis across the language, runtime, architecture, ecosystem, and ADR layers; accepted Burn Batch 02 findings also caution that a catalogue or documented design does not itself establish readiness.

### 3.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Unified build/extension capability map | Partially supported | Detailed references exist, but a single current map of extension points, components, and their maturity is not established by the reviewed surfaces. | RC; ECOS; DX |
| Implementation-to-contract status by capability | Partially supported | Selected examples and tests are identified; the repository material reviewed here does not provide one audience-specific coverage map for all capabilities. | RC |
| Operational constraints for implementation planning | Unsupported | No workload-specific performance, scaling, cost, or reliability evidence was assessed here. | RC; ECOS |
| Product/component boundary | Partially supported | The accepted Burn Batch 02 corpus records multiple product framings and an unresolved component relationship. | DX; ECOS |

### 3.10 Future programme evidence

These are informational evidence consumers only. They do not establish ownership, mandate work, or restate implementation status.

---

## 4. Solutions Architect Readiness Assessment

### 4.1 Audience question

> How does Chorais fit inside enterprise architecture?

### 4.2 Documentation Reality Assessment

**Rating: Partial**

The repository can explain internal system boundaries, provider and MCP integration surfaces, governance concepts, runtime contracts, and the Chord execution flow. It cannot, from the reviewed sources alone, establish a validated enterprise deployment model, supported topology, organization-specific interoperability, or deployment guarantees. Burn Batch 02 explicitly records deployment fit as unvalidated.

### 4.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 3/5 | An internal integration and boundary briefing can be generated, but significant enterprise deployment and fit sections would remain open. |
| Evidence Coverage | 3/5 | Approximately 50–75% of the internal model is documented; deployment, enterprise interoperability, and organization-specific assurance evidence is limited or absent. |
| Narrative Coherence | 2/5 | The internal technical model is present but distributed, and the accepted evidence records unresolved product and “distributed” scope interpretations. |
| Workflow Readiness | 2/5 | Provider and MCP integration paths are described; enterprise architecture evaluation and deployment workflows are not established in the assessed material. |
| Discoverability Readiness | 3/5 | Architecture, governance, runtime, and provider entrypoints exist and cross-link, but an enterprise-oriented route requires assembling them. |
| **Total** | **13/25** | **Grade: Partial** |

### 4.4 What can be explained

**Supported**

- The architecture landing page describes system decomposition, boundaries, and conceptual structure, and links the Chord/Chorais boundary, runtime data model, invariants, IR dependency graph, and canonicalization architecture.
- The runtime and provider guides describe provider selection, capability requirements, the runtime tool-invoker contract, and the MCP integration lane.
- Governance and ADR landing pages connect policy, oversight, specifications, architecture, and recorded decisions.
- The README provides installation commands and mentions Docker deployment guidance; this is a repository claim, not validation of a production topology.
- The accepted Burn Batch 02 corpus records that the phrase “distributed execution platform” has unresolved deployment meaning and that deployment capability was not validated in that review.

### 4.5 What requires inference

**Inferred**

- The provider and MCP contracts suggest potential integration boundaries for enterprise systems, but compatibility with any particular identity, data, network, or control-plane environment must be separately established.
- Governance, replay, and runtime invariants may be relevant to enterprise control and audit concerns. The repository does not establish that they satisfy a particular organization's regulatory or assurance requirements.
- The README's Docker reference suggests an installation/deployment path is contemplated, but the existence of that reference alone does not establish a supported enterprise deployment architecture.

### 4.6 What cannot be explained

**Unsupported**

- A definitive supported deployment topology, including whether and how multi-node or distributed deployment is supported.
- Validated infrastructure, network, identity, security, data-retention, or disaster-recovery integration patterns for an enterprise environment.
- Organization-specific interoperability, compliance, or procurement fit.
- Operational service levels, scale envelope, performance, availability, and support model.
- A complete product boundary and maturity statement suitable for enterprise architecture approval.

### 4.7 Example documentation outline

**Title: Chorais Enterprise Architecture Context**

1. System purpose and scope
2. Internal component and execution boundaries
3. Integration surfaces
   - Provider capabilities
   - MCP lane
   - CLI and language pipeline
4. Governance, authority, and runtime contracts
5. Deployment model
   - Documented installation/deployment statements
   - Validated topology evidence
   - Explicit unknowns
6. Interoperability and trust assumptions
7. Maturity and evidence boundaries

Sections 1–4 can be generated in a qualified form from existing documentation. Sections 5–7 cannot be completed as a validated enterprise fit assessment from the reviewed evidence.

### 4.8 Narrative assessment

The internal architecture is explainable to a technically experienced reader, and the source material gives clear entrypoints to boundaries, provider integration, runtime behavior, and governance. The enterprise story is less complete: internal contracts do not by themselves establish external interoperability, deployment suitability, or operational assurances. The accepted Burn Batch 02 evidence prevents reading “distributed” as a validated multi-node deployment guarantee.

### 4.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Supported deployment and topology model | Unsupported | The reviewed evidence does not establish deployment guarantees or topology for enterprise design. | RC; ECOS |
| Enterprise interoperability mapping | Unsupported / partial | Provider and MCP surfaces are described, but no mapping to a specified enterprise environment was assessed. | ECOS; RC |
| Enterprise assurance and operational evidence | Unsupported | No regulatory, service-level, availability, recovery, or workload evidence was assessed. | GOV; RC |
| “Distributed” scope crosswalk | Partially supported | The phrase exists, but its architectural, workflow, and deployment meanings are not resolved in accepted evidence. | ECOS; RC; DX |
| Product and component boundary for architecture approval | Partially supported | The repository describes components, but the overall product boundary remains a recognized open question. | DX; ECOS |

### 4.10 Future programme evidence

Potential consumers are named for evidence routing only. This assessment does not assert an architectural defect, production gap, ownership transfer, or implementation mandate.

---

## 5. Engineering Manager Readiness Assessment

### 5.1 Audience question

> What skills and knowledge would a team require?

### 5.2 Documentation Reality Assessment

**Rating: Partial**

The repository contains developer onboarding, contributor navigation, examples, architecture references, governance material, and specialized contribution notes. These resources indicate areas a team may need to learn, but they do not form a consolidated team learning path, role/skill map, effort estimate, or operating-responsibility model. Burn Batch 02 records that journeys were inferred from repository surfaces and not validated with contributors.

### 5.3 Readiness Scorecard

| Category | Score | Evidence-based rationale |
|---|---:|---|
| Documentation Readiness | 3/5 | A partial learning and contributor guide can be assembled from current docs, but team-level onboarding and skill planning remain important gaps. |
| Evidence Coverage | 3/5 | Approximately 50–75% of technical learning topics are evidenced; staffing, ramp-up, role boundaries, and operational ownership are not established. |
| Narrative Coherence | 2/5 | Learning resources are spread across developer, contributor, architecture, governance, example, and ecosystem routes. |
| Workflow Readiness | 3/5 | Getting started, examples, tests, and contributor guides provide partial learning and contribution workflows, but no end-to-end team onboarding workflow is established. |
| Discoverability Readiness | 2/5 | Multiple relevant landing pages exist, while the accepted Burn Batch 02 report records split contributor routes and first-contact friction. |
| **Total** | **13/25** | **Grade: Partial** |

### 5.4 What can be explained

**Supported**

- Developers can be directed to the language, CLI, runtime, examples, diagnostics, and IDE integration materials.
- Contributors can find architecture, governance, ADRs, tranches, documentation contribution notes, and specialized ecosystem guides.
- The examples and runtime documentation expose concepts a team would encounter: Chord syntax, stages/transitions, provider binding, MCP, replay metadata, and inspection.
- Architecture and governance documentation show that understanding Chorais involves both technical system concepts and explicit governance/authority material.
- Accepted Burn Batch 02 evidence identifies the likely newcomer context-assembly burden and distinguishes repository journey analysis from observed contributor behavior.

### 5.5 What requires inference

**Inferred**

- A team working on Chorais may need skills spanning Python/runtime engineering, Chord language and compiler concepts, provider integration, testing/replay, and governance interpretation.
- Operational roles may need familiarity with traces, envelopes, replay metadata, provider selection, and the Presence dashboard; the exact role allocation is not specified in one team-facing document.
- The order of learning could be assembled from Start Here, getting started, developer/contributor guides, examples, and architecture references, but no single sequence is established as the team curriculum.

### 5.6 What cannot be explained

**Unsupported**

- A validated skill matrix by role, seniority, or team responsibility.
- Expected onboarding duration, ramp-up effort, or productivity timeline.
- Team composition, staffing levels, support model, or ownership of operational duties.
- A complete curriculum or competency assessment for contributors and maintainers.
- The actual difficulty experienced by a team or contributor; no interviews or task studies were conducted.

### 5.7 Example documentation outline

**Title: Engineering Team Readiness for Chorais**

1. Team interaction model and system map
2. Learning sequence
   - Chord and the execution pipeline
   - Runtime and providers
   - Diagnostics, replay, and tests
   - Architecture and governance
3. Contributor workflows
   - Local development and validation
   - Documentation and ecosystem changes
4. Role-specific knowledge areas
   - Runtime and language engineering
   - Integration and provider work
   - Testing and quality
   - Operations and governance
5. Team responsibilities and operational boundaries
6. Evidence limits
   - No validated skill or staffing model
   - No measured onboarding duration
   - No observed contributor outcomes

Sections 1–4 can be outlined from current documentation, but team responsibility, competency, and ramp-up claims would remain unsupported.

### 5.8 Narrative assessment

The repository gives an engineer a relatively rich learning landscape and several technical entrypoints. An Engineering Manager can identify the breadth of knowledge areas, but cannot reliably translate them into a team plan: the materials are organized by document category and programme artefact, not by validated role progression or competency. The accepted Burn Batch 02 review confirms the distinction between an inferred journey and an observed contributor experience.

### 5.9 Gap register

| Gap | Evidence class | Explanation that cannot be generated | Likely future evidence consumers |
|---|---|---|---|
| Role-based skill and competency map | Unsupported | The repository describes technical areas but does not establish a team role/skill matrix. | DX; RC; ECOS |
| Validated onboarding sequence | Partially supported | Resources exist, but no single validated learning sequence or task progression is evidenced. | DX |
| Ramp-up and staffing assumptions | Unsupported | No effort, staffing, productivity, or time-to-competency evidence was assessed. | Unknown |
| Operational responsibility model | Partially supported | Observability and runtime concepts are documented, but team ownership and on-call boundaries are not established. | RC; GOV |
| Contributor experience validation | Unsupported | Pass 1 journeys were analytical and no contributor behavior or comprehension was measured. | DX; ECOS |

### 5.10 Future programme evidence

Potential programme consumers are recorded as informational context only. No team model, staffing recommendation, or programme assignment is made.

---

## 6. Pass 2 conclusion

**Strongest readiness:** Technical Lead. Existing guides and examples support a good build/extend explanation, including pipeline, runtime, provider, MCP, diagnostic, replay, and API-contract evidence.

**Partial readiness:** Solutions Architect. Internal boundaries and integration surfaces can be explained, but enterprise deployment, interoperability, operational assurance, and deployment meaning are not validated by the reviewed evidence.

**Partial readiness:** Engineering Manager. Technical learning areas and several contributor routes are visible, but a team competency model, validated onboarding sequence, ramp-up evidence, and operational responsibility model are not established.

Across the three audiences, the repository is better at explaining internal technical mechanisms than translating them into enterprise fit or team planning. The score reflects evidence and discoverability, not architectural quality. Accepted ownership boundaries remain unchanged.

**Pass 2 is complete.** This report records delivery audience readiness only. It does not recommend documentation work, change programme ownership, or create authority.
