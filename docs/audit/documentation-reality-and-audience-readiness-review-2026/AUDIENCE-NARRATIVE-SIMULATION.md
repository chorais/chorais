# Burn Batch 03 — Audience Narrative Simulation

| Field | Value |
|---|---|
| **Review** | Chorais Strategic Review Programme |
| **Pass** | 4 — Narrative Generation Simulation |
| **Status** | Complete; awaiting confirmation before Pass 5 |
| **Basis** | Existing repository evidence and completed Burn Batch 03 Passes 1–3 only |
| **Purpose** | Simulate representative outlines for all charter audiences and identify where narrative generation repeats, loses evidence, or fails. This is not final documentation. |

## 1. Simulation method

This simulation reuses the documentation sources and audience assessments already recorded in [Strategic Audience Readiness](STRATEGIC-AUDIENCE-READINESS.md), [Delivery Audience Readiness](DELIVERY-AUDIENCE-READINESS.md), and [Practitioner Audience Readiness](PRACTITIONER-AUDIENCE-READINESS.md). It does not conduct another repository audit or add external evidence.

Each outline is a hypothetical audience document, not a proposed deliverable or writing recommendation. Markers describe whether a section can be generated from the existing evidence:

- **Supported** — direct repository evidence can populate the section.
- **Inferred** — content requires synthesis or interpretation, and must remain qualified.
- **Unsupported** — the existing evidence cannot supply the requested factual explanation.

“Repetitive” identifies evidence that would recur across audience documents; it does not mean that repetition is wrong. “Evidence disappears” identifies where a section cannot be completed, or where a material qualification could be lost if the outline were written as a seamless story.

## 2. Strategic stakeholder outlines

### 2.1 CEO — “What is Chorais?”

1. **Executive identity** — Supported: README's governance-first, deterministic execution engine for Chord description.
2. **Why the system exists** — Supported as project-stated rationale: reproducibility, traceability, and knowing what ran and why.
3. **Product family and ecosystem** — Inferred: language, runtime, provider, Presence, and catalogue surfaces are visible, but their executive-level relationship is not settled.
4. **Strategic differentiation** — Inferred: documented design characteristics can be described; external uniqueness or market advantage cannot.
5. **Business opportunity and target customer** — Unsupported by the evidence used in this review.
6. **Evidence limits** — Supported: adoption, demand, customer value, and market fit remain unproven in the accepted Burn Batch 02 record.

**Simulation result:** A short technical identity note can be generated. The CEO-level opportunity narrative stops when it moves from repository-stated intent to customer, business, or market claims.

### 2.2 CTO — “Why is Chorais architecturally important?”

1. **System purpose and boundaries** — Supported: architecture landing page, Chord/Chorais boundary, runtime model, ADRs.
2. **Chord-to-runtime flow** — Supported: parse, IR, EffectiveIR, validation/materialization, runtime.
3. **Determinism and replay model** — Supported as documented: runtime overview, API freeze, envelopes, provider ordering, replay contracts.
4. **Governance and admissibility** — Supported by governance specifications and failure semantics; synthesis across sources is required.
5. **Ecosystem and provider architecture** — Supported as documented, with scaffold/status qualifiers.
6. **Deployment and enterprise consequences** — Unsupported where claims require validated topology, scale, interoperability, or reliability evidence.
7. **Open boundaries and evidence state** — Supported by accepted Burn Batch 01/02 findings; avoid implying unresolved questions are decisions.

**Simulation result:** A substantial technical architecture outline survives. Its strategic interpretation is strong for repository-defined mechanisms, but the enterprise and operating implications remain incomplete.

### 2.3 Product Executive — “What product or family of products is Chorais?”

1. **Product definition** — Inferred: multiple surfaces state engine, platform, distributed platform, and runtime stack identities.
2. **Component and product-family map** — Inferred: components can be assembled from README and technical entrypoints; one definitive family definition is not established.
3. **Capabilities by user task** — Partially supported: technical capabilities and commands are documented, but user-value and audience priority are not.
4. **Maturity by component** — Supported as distinct signals; a project-wide crosswalk is unsupported.
5. **Roadmap and lifecycle** — Unsupported as a coherent product-level planned/active/delivered/deferred narrative.
6. **Audience value and adoption** — Unsupported by repository-only evidence.

**Simulation result:** A capability inventory can be generated, but the narrative loses continuity at product boundaries, audience value, and roadmap interpretation.

## 3. Delivery audience outlines

### 3.1 Technical Lead — “What can I build with Chorais?”

1. **System map and boundaries** — Supported: architecture and contributor entrypoints.
2. **Author and execute Chord** — Supported: language overview, CLI, examples, pipeline.
3. **Use runtime interfaces** — Supported: runtime overview, entrypoint, API freeze and invariants.
4. **Integrate providers and MCP** — Supported: binding contract and examples; general provider lifecycle is incomplete.
5. **Inspect and validate behavior** — Supported: diagnostics, replay and example validation references.
6. **Extension model and current maturity** — Inferred/partial: normative plugin model exists; practical author and cross-component maturity paths remain incomplete.
7. **Operational constraints** — Unsupported for specific production workloads.

**Simulation result:** A hands-on implementation document is mostly generatable. The outline crosses compiler, runtime, governance, and ecosystem material and cannot claim that every intended extension is production-ready.

### 3.2 Solutions Architect — “How does Chorais fit inside enterprise architecture?”

1. **Internal system purpose and boundaries** — Supported by architecture, runtime, and language sources.
2. **Integration surfaces** — Supported: provider binding, MCP, CLI, runtime interfaces.
3. **Governance and audit context** — Supported as documented semantics; enterprise compliance fit is not.
4. **Deployment model and topology** — Unsupported as a validated enterprise model; accepted Burn Batch 02 explicitly leaves distributed deployment meaning open.
5. **Interoperability and trust assumptions** — Inferred from interfaces and governance; not validated for a specific environment.
6. **Operational assurance** — Unsupported for service levels, scale, availability, recovery, and support.

**Simulation result:** Internal architecture is explainable; external fit cannot be completed without environment-specific and operational evidence.

### 3.3 Engineering Manager — “What skills and knowledge would a team require?”

1. **System and learning map** — Supported across developer, contributor, and documentation indexes.
2. **Language, runtime, and integration topics** — Supported by learning sources and examples.
3. **Testing and governance topics** — Supported by test references and governance material.
4. **Role-specific competency matrix** — Unsupported; no validated team skills model was found in the evidence used.
5. **Onboarding sequence and ramp-up** — Inferred at best from existing reading paths; no observed or measured progression exists.
6. **Staffing and operational ownership** — Unsupported.

**Simulation result:** A map of technical topics is possible, but it does not become a staffing or team-readiness plan without adding unsupported assumptions.

## 4. Practitioner audience outlines

### 4.1 Runtime Engineer — “How do I build and extend the runtime?”

1. **Runtime components and entrypoints** — Supported.
2. **Context, state, and execution invariants** — Supported.
3. **Provider/MCP adapter behavior** — Supported in current references.
4. **Governance handoff and errors** — Supported across runtime and governance specifications.
5. **Replay, envelopes, and diagnostics** — Supported.
6. **Extension points and maturity** — Partially supported; requires cross-source interpretation.
7. **Performance and deployment constraints** — Unsupported for specific workloads.

**Simulation result:** Strong technical content is available, but a single end-to-end engineering story requires synthesis across source families.

### 4.2 QA Engineer — “What is testable and what are the invariants?”

1. **System and invariant boundaries** — Supported by runtime and governance specifications.
2. **Pipeline, run/test, and diagnostic semantics** — Supported.
3. **Replay schemas and independent oracles** — Supported by replay contributor guidance.
4. **Golden/dark/fastlane and canon gates** — Supported by restored testing notes, with source-currency qualifications.
5. **Provider and governance failure cases** — Supported by examples and failure semantics.
6. **Current coverage and run status** — Unsupported by this documentation-only assessment.
7. **Complete invariant-to-test traceability** — Partially supported; no complete map was established.

**Simulation result:** A detailed testing model can be outlined, but writing “the test suite passes” or “all invariants are covered” would exceed the evidence.

### 4.3 AI Engineer — “How does AI interact with Chorais?”

1. **AI-related system components** — Supported by cognition, Chord, and runtime material.
2. **Persona, cluster, and cognition pipeline** — Supported as documented.
3. **Runtime inputs and provider modes** — Supported at the level described by cognition runtime documentation.
4. **Governance and trace outputs** — Supported across runtime and governance sources.
5. **Integration workflow** — Inferred from separate CLI/runtime paths.
6. **Model quality, safety outcomes, and production fitness** — Unsupported by repository documentation alone.

**Simulation result:** A mechanism-level explanation is possible. A complete AI engineering account cannot bridge to model evaluation or production outcomes without additional evidence.

### 4.4 Plugin Author — “How is functionality extended?”

1. **Plugin terminology and architectural scope** — Supported by ratified ADRs; multiple uses must be distinguished.
2. **Plugin, distribution, manifest, and registration model** — Supported conceptually by ADR-0101 and successors.
3. **Capabilities, resources, selection, and query semantics** — Supported normatively by ADR-0102 through ADR-0106.
4. **Create, validate, package, and install a plugin** — Unsupported as an end-to-end practitioner workflow in the materials assessed.
5. **Compatibility, lifecycle, publishing, and troubleshooting** — Partially supported or unsupported at practical workflow level.
6. **Current implementation/maturity map** — Unsupported as a consolidated author-facing account.

**Simulation result:** The outline becomes architecture-heavy and then stops at the transition from normative model to practical author action. This is consistent with the accepted Burn Batch 02 discovery finding; it is not evidence that no implementation exists.

### 4.5 Provider Author — “How are capabilities integrated?”

1. **Provider implementation versus catalogue contribution** — Inferred distinction assembled from runtime and contributor sources.
2. **Tool IDs and capability namespaces** — Supported.
3. **Runtime binding and deterministic selection** — Supported.
4. **MCP provider path and envelopes** — Supported.
5. **Catalogue structure, metadata, governance, and tests** — Supported as scaffold/contribution rules.
6. **Third-party provider build-to-operate workflow** — Unsupported as a complete process.
7. **Provider ecosystem readiness** — Must preserve scaffold and adoption-evidence limits.

**Simulation result:** Runtime consumer behavior is explainable; the provider author's complete lifecycle is not. Mixing catalogue scaffolding with runtime provider contracts would risk overstating readiness.

### 4.6 Governance Engineer — “What governs execution and behaviour?”

1. **Governance concepts and authority boundaries** — Supported across specifications and accepted audit records.
2. **Merge and validation gates** — Supported by governance and execution specifications.
3. **Runtime admissibility, ceilings, and provider constraints** — Supported as documented semantics.
4. **Failure and recovery boundaries** — Supported by governance failure semantics.
5. **Audit identity and event surfaces** — Supported by the governance model.
6. **Policy-to-implementation-to-test workflow** — Partially supported; no complete traceability map was established.
7. **Glossary and authoritative navigation** — Weak: the governance landing page is a draft stub with TODOs.

**Simulation result:** Detailed policy and runtime semantics can populate the middle of the document. The introductory bridge, practitioner workflow, and consolidated navigation are less available.

### 4.7 Operator / SRE — “How is Chorais operated and observed?”

1. **Runtime and Presence surfaces** — Supported at CLI and component-description level.
2. **Trace, debug, profile, determinism, lineage, and replay workflows** — Supported by the observability guide.
3. **Execution envelopes and audit artifacts** — Supported by runtime and governance material.
4. **Production deployment and hardening** — Unsupported as a validated operations procedure.
5. **SLOs, alerting, on-call, and incident response** — Unsupported.
6. **Retention, recovery, upgrade, and rollback** — Unsupported as a complete SRE model.

**Simulation result:** The practitioner can be shown how to inspect an execution, but the outline cannot be completed as a production operating handbook. A local UI startup command is not evidence of deployment readiness.

## 5. Cross-audience simulation findings

### 5.1 What can be generated repeatedly

- **Core system explanation:** Chord-to-runtime flow, the runtime's documented invariants, and a set of diagnostic or execution surfaces recur in CTO, Technical Lead, Runtime Engineer, QA Engineer, and AI Engineer documents.
- **Governance explanation:** Governance semantics, admissibility, authority boundaries, and failure distinctions recur in CTO, Solutions Architect, Governance Engineer, QA Engineer, and operator-facing explanations.
- **Maturity qualifications:** README, package, runtime API, and catalogue stage signals recur whenever the audience asks what is currently usable or stable.
- **Evidence-boundary language:** The accepted Burn Batch 01/02 corpora repeatedly require distinctions among authority, documented design, implementation, demonstrations, operation, adoption, and market validation.
- **Technical capability inventory:** Provider, MCP, replay, diagnostics, and ecosystem surfaces can appear in several outlines but need audience-specific translation rather than repeated raw feature lists.

### 5.2 Where generation becomes repetitive

- The same introduction must repeatedly explain what Chorais, Chord, the runtime, and related tools are because no single product/component crosswalk resolves all audience needs.
- Governance and authority caveats recur because a technical decision, policy, implementation, review, and authority act have different meanings.
- Maturity disclaimers recur whenever a document bridges runtime API, package, product README, and scaffolded ecosystem surfaces.
- Historical context must be rebuilt from the same ADR, programme, ratification, and audit chains for different roles.
- Audience-specific outlines repeatedly need to state that repository evidence does not establish user outcomes, production deployment, external adoption, or market fit.

This repetition is evidence of shared source material and missing audience translation, not a claim that the underlying system concepts are duplicated or defective.

### 5.3 Where evidence disappears or narrative construction fails

| Narrative boundary | What the outline can retain | Where evidence is insufficient |
|---|---|---|
| Technical identity → business opportunity | Project-stated purpose, components, and design priorities | Customer, buyer, market, business value, and strategic opportunity |
| Internal architecture → enterprise fit | Components, interfaces, governance and runtime semantics | Validated topology, interoperability, scale, compliance, operational service levels |
| Product capabilities → product strategy | Capability inventory and technical workflows | Priority audiences, user value, roadmap status, prioritization, product-family authority |
| Normative architecture → practitioner action | Ratified conceptual plugin/capability models | Complete authoring, packaging, testing, publishing, installation, and lifecycle procedures |
| Observability → SRE operation | Inspection tools, traces, envelopes, and local Presence startup | Production hardening, SLOs, alerting, incident response, retention, recovery, and on-call |
| Governance semantics → governance practice | Merge, admissibility, constraints, failure, and audit definitions | One complete policy-to-test-to-operation workflow and practitioner interpretation evidence |
| Team topics → workforce plan | Technical areas and documentation locations | Validated skill matrix, team composition, ramp-up effort, responsibilities, staffing |
| Test guidance → quality assertion | Named invariants, suites, fixture procedures, and selected test references | Current CI results, complete coverage, and a full invariant-to-test traceability report |

An outline can be made to look complete by adding connective prose, but where the table says evidence is insufficient, that prose would be inference or unsupported assertion rather than repository-grounded explanation.

## 6. Pass 4 conclusion

The simulation demonstrates that the repository can generate technically substantial narratives for some roles, especially runtime and QA practitioners, but there is no one narrative that transfers unchanged across all thirteen audiences. Core architecture, governance, maturity, and historical context recur and must be translated repeatedly.

The most consequential breaks occur when a narrative crosses from technical evidence to business value, enterprise deployment, product strategy, practitioner workflows for plugin authors, production operations, or team planning. In those places, repository-only narrative generation either stops or must explicitly label its content as inference or unsupported.

**Pass 4 is complete.** This report contains representative outlines and evidence-boundary observations only. It does not write final audience documentation, recommend work, reassign programme ownership, or create authority.
