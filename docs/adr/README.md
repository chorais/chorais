# ADRs

Status: Category landing page
Purpose: Durable decision records and architectural rationale

## How To Navigate

Use ADRs when you need to understand why a design or governance decision exists, not just what the current implementation or contract says.

## Governing Doctrine (Convergence)

The convergence ADRs consolidate the accepted ECOS-F:12 architectural determination estate (Topology, Authority, Addressability and Discovery, Registry Architecture, Collaboration and Federation, Mesh, Lattice 1.0 Completeness) into a promoted doctrine layer. Commissioned by AUTHORITY-ADR-CONVERGENCE-01; identifiers ADR-0145..ADR-0150 reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2). For subject-area questions a convergence ADR is the preferred entry point; legacy records remain discoverable through the supersession and convergence pointers they carry. Note that this reserved band is an authority allocation that supersedes the "continue from the highest ratified number" guidance for identifiers ADR-0145..ADR-0150 (architectural dependency governs, not numerical order — AD-NR-3).

- [ADR-0145 Authority-Boundary Topology of Lattice 1.0](ADR-0145-authority-boundary-topology.md) (CONV-01)
- [ADR-0146 Addressability and Discovery Architecture](ADR-0146-addressability-and-discovery-architecture.md) (CONV-02)
- [ADR-0147 Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03)
- [ADR-0148 Collaboration and Federation Across Authority Boundaries](ADR-0148-collaboration-and-federation-across-authority-boundaries.md) (CONV-04)
- [ADR-0149 Mesh Architecture and the Federation Seam](ADR-0149-mesh-architecture-and-the-federation-seam.md) (CONV-05)
- [ADR-0150 Lattice 1.0 Definition](ADR-0150-lattice-1.0-definition.md) (CONV-06)

Status: Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-4..9, 2026-12-02). The ADR corpus is architecturally aligned, discovery-stable and F:13-ready; future discovery tooling shall prefer convergence ADRs when retrieving governing doctrine for Topology, Addressability, Registry, Collaboration, Federation, Mesh and Lattice 1.0 (AD-CONV-3, AD-CONV-11).

## Important Documents

- [ADR-0057 Architecture Drift Governance](0057-architecture-drift-governance.md)
- [ADR-0058 Scena Lifecycle Contract](0058-scena-lifecycle-contract.md)
- [ADR-0059 Scena Retention Policy Specification](0059-scena-retention-policy-specification.md)
- [ADR-0060 Fugue Knowledge Reintegration](0060-fugue-knowledge-reintegration.md)
- [ADR-0061 Docs Index Refinement](0061-docs-index-refinement.md)
- [ADR-0062 IDE VS Code Extension](0062-ide-vscode.md)
- [ADR-0063 IDE Zed Extension](0063-ide-zed.md)
- [ADR-0064 Chord/Chorais Blueprint Ecosystem](0064-blueprints.md)
- [ADR-0064 Ecosystem Blueprints Canonical Framework](0064-ecosystem-blueprints.md) *(duplicate ADR number — see note below)*
- [ADR-0065 Blueprint Multi-Pass Audit Gate](0065-blueprints-audit.md)
- [ADR-0066 Agent Context Bundles](0066-agent-context-bundles.md)
- [ADR-0067 Scena Pattern Library](0067-scena-pattern-library.md)
- [ADR-0068 Provider Capability Catalogue](0068-provider-capability-catalogue.md)
- [ADR-0069 Blueprints Publishing Workflow](0069-blueprints-publishing.md)
- [ADR-0070 Docs-Site Automation System](0070-docs-site-automation.md)
- [ADR-0071 Runtime Contract Suite](0071-runtime-contract-suite.md)
- [ADR-0072 Agent Bundle Publishing Workflow](0072-agent-bundle-publishing.md)
- [ADR-0073 CLI Diagnostics Entrypoints Through Unified Adapter Pipeline](0073-cli-diagnostics-entrypoints.md)
- [ADR-0074 Runtime Loop v2](0074-runtime-loop-v2.md)
- [ADR-0075 Error Propagation and Recovery Semantics v2](0075-error-propagation-and-recovery-v2.md)
- [ADR-0076 Scena Semantics v2](0076-scena-semantics-v2.md)
- [ADR-0077 IR v2 Semantic Contract](0077-ir-v2.md)
- [ADR-0078 EffectiveIR v2 Semantic Contract](0078-effective-ir-v2.md)
- [ADR-0079 Runtime Debugger v1](0079-runtime-debugger-v1.md)
- [ADR-0080 Debugger CLI Integration](0080-debugger-cli-integration.md)
- [ADR-0081 CLI Boundary Split](0081-cli-boundary-split.md)
- [ADR-0082 Trace Viewer v1](0082-trace-viewer-v1.md)
- [ADR-0083 Profiler v1](0083-profiler-v1.md)
- [ADR-0084 Distributed Execution Visualiser v1](0084-distributed-execution-visualiser-v1.md)
- [ADR-0085 Replay Inspector v1](0085-replay-inspector-v1.md)
- [ADR-0086 Determinism Visualiser v1](0086-determinism-visualiser-v1.md)
- [ADR-0087 Lineage Debugger v1](0087-lineage-debugger-v1.md)
- [ADR-0088 Integration Completion Plan (V1)](0088-integration-completion-plan.md)
- [ADR-0089 Timeout Duration Literal — Grammar/Raising Defect and Remediation](0089-timeout-duration-grammar-defect.md)
- [ADR-0090 Unified Persona Grammar](ADR-0090-unified-persona-grammar.md)
- [ADR-0091 Persona EBNF/ANTLR Coupling](ADR-0091-persona-ebnf-antlr-coupling.md)
- [ADR-0092 Ownership Boundaries and Cognition Delegation](ADR-0092-ownership-boundaries-and-cognition-delegation.md)
- [ADR-0093 Engine Boundary Architecture and Protocol (EBA-P)](ADR-0093-engine-boundary-architecture-and-protocol.md)
- [ADR-0093 Amendment Review — Registry / Capability Registry / Registry Ownership](ADR-0093-amendment-review-registry-ownership.md) *(duplicate ADR number — see note below)*
- [ADR-0093 Supporting Evidence Report](ADR-0093-supporting-evidence.md)
- [ADR-0094 Unified Stage & Action Semantic Contract](ADR-0094-unified-stage-action-semantic-contract.md)
- [ADR-0095 Semantic Resolution Domains](ADR-0095-semantic-resolution-domains.md)
- [ADR-0096 Deterministic Selection & Identity Freeze](ADR-0096-deterministic-selection-identity-freeze.md)
- [ADR-0097 RegistryHub Architectural Role](ADR-0097-registryhub-architectural-role.md)
- [ADR-0098 Semantic Resolution Participation Model](ADR-0098-semantic-resolution-participation-model.md)
- [ADR-0099 Common Resolution Vocabulary](ADR-0099-common-resolution-vocabulary.md)
- [ADR-0100 Architectural Identity Model](ADR-0100-architectural-identity-model.md)
- [ADR-0101 Plugin Distribution, Manifest & Identity](ADR-0101-plugin-distribution-manifest-identity.md)
- [ADR-0102 Capability & Trait Architecture](ADR-0102-capability-trait-architecture.md)
- [ADR-0103 Resource Architecture](ADR-0103-resource-architecture.md)
- [ADR-0104 Resolution, Selection, Admission & Candidate Sets](ADR-0104-resolution-selection-admission-candidate-sets.md)
- [ADR-0105 Provenance, Trust & Integrity](ADR-0105-provenance-trust-integrity.md)
- [ADR-0106 Chord Query Surfaces & Collection Semantics](ADR-0106-chord-query-surfaces-collection-semantics.md)
- [ADR-0107 Memory Layer Separation (Execution Memory / Provider Memory)](ADR-0107-memory-layer-separation.md)
- [ADR-0108 Execution Memory Contract (ExecutionMemoryAdapter)](ADR-0108-execution-memory-contract.md)
- [ADR-0109 Provider Memory Contract (ProviderMemoryAdapter)](ADR-0109-provider-memory-contract.md)
- [ADR-0110 Memory Boundary Layer (Promotion / Persistence / Restoration)](ADR-0110-memory-boundary-layer.md)
- [ADR-0111 Identity Carriage Model (Execution Identity into Persisted Memory)](ADR-0111-identity-carriage-model.md)
- [ADR-0112 Memory Space Topology (Taxonomy / Ownership / Visibility / Sharing / Composition / Namespace / Governance)](ADR-0112-memory-space-topology.md)
- [ADR-0113 Memory Lifecycle, Persistence & Recovery Model](ADR-0113-memory-lifecycle-persistence-recovery-model.md)
- [ADR-0114 Memory Provider Capability Model](ADR-0114-memory-provider-capability-model.md)
- [ADR-0115 Knowledge Ontology and Stewardship Foundations](ADR-0115-knowledge-ontology-stewardship-foundations.md)
- [ADR-0116 Knowledge Assertion Model](ADR-0116-knowledge-assertion-model.md)
- [ADR-0117 Fact Status and Behaviour Profiles](ADR-0117-fact-status-and-behaviour-profiles.md)
- [ADR-0118 Relationship Model](ADR-0118-relationship-model.md)
- [ADR-0119 Relationship Vocabulary](ADR-0119-relationship-vocabulary.md)
- [ADR-0120 Relationship Storage Representation](ADR-0120-relationship-storage-representation.md)
- [ADR-0121 Perspective and Lens Registry Model](ADR-0121-perspective-and-lens-registry-model.md)
- [ADR-0122 Engram Model](ADR-0122-engram-model.md)
- [ADR-0123 Understanding Model](ADR-0123-understanding-model.md)
- [ADR-0124 Governance Stewardship Model](ADR-0124-governance-stewardship-model.md)
- [ADR-0125 Collection Model](ADR-0125-collection-model.md)
- [ADR-0126 Discovery Model](ADR-0126-discovery-model.md)
- [ADR-0127 Discovery Context Model](ADR-0127-discovery-context-model.md)
- [ADR-0128 Discovery Ranking Strategy Model](ADR-0128-discovery-ranking-strategy-model.md)
- [ADR-0129 Distributed Discovery Model](ADR-0129-distributed-discovery-model.md)
- [ADR-0130 Federated Discovery Exchange Model](ADR-0130-federated-discovery-exchange-model.md)
- [ADR-0131 Discovery Analytics Model](ADR-0131-discovery-analytics-model.md)
- [ADR-0132 Mesh Re-Evaluation and Contradiction Model](ADR-0132-mesh-re-evaluation-and-contradiction-model.md)
- [ADR-0151 Registry Identity Model](ADR-0151-registry-identity-model.md)
- [ADR-0152 Registry Addressability Model](ADR-0152-registry-addressability-model.md)
- [ADR-0153 Registry Resolution Model](ADR-0153-registry-resolution-model.md)
- [ADR-0154 Resolution Overlay Reconciliation — Declaration Admission Governance](ADR-0154-resolution-overlay-reconciliation.md)
- [ADR-0155 Federation Architecture Model](ADR-0155-federation-architecture-model.md)
- [ADR-0156 Registry Discovery Model](ADR-0156-registry-discovery-model.md)
- [ADR-0157 Registry Trust And Provenance Model](ADR-0157-registry-trust-and-provenance-model.md)
- [ADR-0158 Registry Family Governance Model](ADR-0158-registry-family-governance-model.md)
- [ADR-0159 Registry Family Federation Model](ADR-0159-registry-family-federation-model.md)
- [ADR-0160 Tension Primitive](ADR-0160-tension-primitive.md)
- [ADR-0162 Execution Recovery Model (Execution Suspension, Checkpointing, Rehydration and Failure Recovery)](ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md) — ARCHITECTURALLY RATIFIED, IMPLEMENTATION PENDING

## Numbering Notes

Two ADR numbers have been used more than once: **ADR-0064** (Blueprint Ecosystem; Ecosystem Blueprints Canonical Framework) and **ADR-0093** (Engine Boundary Architecture and Protocol; Amendment Review — Registry). Both pairs are distinct documents retained in this index under their existing filenames. New ADRs should continue from the highest ratified number; candidate numbering is reserved in `.fugue/work/adr-candidates/`.

ECOS-F candidate/corpus numbering offset (authority-recorded, see the Numbering Note in ADR-0116): corpus numbers follow ratification order, not candidate-reservation order — CAND-0117 was promoted as **ADR-0116**, CAND-0118 as **ADR-0117**, CAND-0119 as **ADR-0118**, CAND-0120 as **ADR-0119**, CAND-0121 as **ADR-0120**, CAND-0122 as **ADR-0121**, CAND-0123 as **ADR-0122**, CAND-0124 as
**ADR-0123**, CAND-0126 as **ADR-0124**, CAND-0128 as **ADR-0125**, CAND-0130 as **ADR-0126**, CAND-0131 as
**ADR-0127**, CAND-0132 as **ADR-0128**, CAND-0134 as **ADR-0129**, CAND-0135 as **ADR-0130**, CAND-0136 as **ADR-0131**, and CAND-0137 as **ADR-0132**. No candidate numbered
CAND-0129 appears in the ECOS-F-01 register. The optional-track candidate CAND-0116 (Declaration, Storage and Execution Independence, not yet drafted) will take the next available corpus identifier at the time of its ratification.

CAND-0162 was promoted as **ADR-0162** (2026-12-15) under **explicit Authority allocation** — the ratification disposition AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01 names "Ratification target: ADR-0162" — superseding the continue-from-highest convention for this promotion (consistent with the AD-NR-2/AD-NR-3 authority-allocation precedent). At the time of promotion the highest ratified corpus number was ADR-0160; **ADR-0161 remains unallocated and available**, and candidate CAND-0161 (Registry Conformance Pathways, SUBMITTED, unratified) is unaffected.

## Related Categories

- [Specifications](../spec/README.md)
- [Governance](../governance/README.md)
- [Architecture](../design/architecture/README.md)
- [Tranches](../design/tranches/README.md)
