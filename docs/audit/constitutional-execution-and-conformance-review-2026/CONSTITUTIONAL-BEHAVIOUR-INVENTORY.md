# Constitutional Behaviour Inventory

## 1. Review identity and method

| Field | Record |
|---|---|
| Review | Burn Batch 05 - Constitutional Execution and Conformance Reality Review |
| Pass | 1 - Constitutional Behaviour Inventory |
| Commission | 2026-10-31T16:46:46.354+00:00 |
| Date / baseline | 2026-10-31 / `bdf56e96248d167532fd74fe7e13c08938b692e5`, inspected working tree |
| Status | Prepared evidence; no authority act or conformance designation |
| Scope | Execution, governance, replay, determinism and identity behaviours material to the accepted Batch 04 boundaries |
| Method | Read accepted evidence, reconcile binding records and inspect retained source; no new runtime probes or test execution |

This inventory is not an exhaustive census of every method, ADR sentence or
possible runtime behaviour. It catalogues the constitutionally material
behaviours and comparison gaps exposed by this commission's evidence chain.
No absence claim extends beyond that chain. All seven reports share the
[accepted lineage and evidence vocabulary](README.md#accepted-lineage).

### Classification and evidence are separate axes

| Classification | Meaning | CE-1 consolidation |
|---|---|---|
| Explicit Constitutional | A binding architectural rule directly states the scoped behaviour. | Constitutional |
| Implied Constitutional | A consequence inferred from binding rules; not a newly enacted rule. | Constitutional, inference only |
| Implementation Defined | A concrete implementation or local technical contract supplies the detail; universal constitutional adoption is not established. | Implementation Defined |
| Ambiguous | Relevant rules exist, but their scope, composition or exact comparison target does not settle the question. | Ambiguous |
| Undefined | A complete rule for the identified comparison boundary was not established in the reviewed corpus. | Undefined |

Supported / Inferred / Unsupported describe evidential strength, not legislative
rank. Support for a written rule is not evidence that every path obeys it.
Implementation Defined does not mean unconstrained, arbitrary or safe to change:
API freezes, local contracts and tests remain real compatibility constraints.
Undefined does not mean no architectural groundwork exists.

## 2. Authority and evidence map

Precedence remains: ratified ADRs, ratified governance artefacts, authority
records, Shared Understanding, technical documentation, implementation, informal
notes. Acceptance of a review does not ratify every source it discusses.

| Source | Status and constitutional reach | Limit |
|---|---|---|
| [ADR-0078 ratification record](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16) | Conditioned ratification; C1-C4 bind preservation, vocabulary, merge evidence and digest derivation; consumes ADR-0094. | Does not license defective projection or provide a complete independent executor schema. |
| [ADR-0094](../../adr/ADR-0094-unified-stage-action-semantic-contract.md) and [bound normative annex](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md) | Header remains Accepted submission-candidate history. The semantic annex is the bound contract consumed by ratified ADR-0078; the [ECOS-A ratification record](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/ratification-record.md#findings-accepted-by-authority) accepts the commissioned semantic package. | No header is silently upgraded or edited. Historical v2 implementation names require chronology, not resurrection. |
| [Retirement map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md#2-authoritative-pipeline--lowering--runtime-paths) and ADR-0078 companion ruling | Retained source authority is Chord IR, bootstrap/lowering and DefaultRuntimeLoop; ADR-0074 is historical/convergence authority, not operative execution authority. | A historical source-map census is not current independent-runtime certification. |
| [ADR-0096](../../adr/ADR-0096-deterministic-selection-identity-freeze.md) | Ratified selection, freeze, audit, replay and recovery baseline, including its scoped reference regression bar. | No universal new freeze format; cognition reference evidence is bounded. |
| [ADR-0097](../../adr/ADR-0097-registryhub-architectural-role.md) | Ratified composite local resolution/enforcement role. | Does not designate the definitive entrypoint or transfer identity/selection authority to the hub. |
| [ADR-0100](../../adr/ADR-0100-architectural-identity-model.md) | Ratified with incorporated amendments: layered identity; access distinct from authority; freeze is a pattern, not an exclusive runtime. | No universal identity byte format or identity-retirement proof. |
| [ADR-0101](../../adr/ADR-0101-plugin-distribution-manifest-identity.md) and [ADR-0102](../../adr/ADR-0102-capability-trait-architecture.md) | Ratified distribution/plugin identity and distinct capability/trait concepts; substitution groundwork. | Exact addressing syntax may evolve; compatibility is not version identity or proof of interchangeable execution. |
| [ADR-0103](../../adr/ADR-0103-resource-architecture.md) | Ratified observations, freshness and integrity separation. | Latest advertised state is not guaranteed current state or runtime compatibility. |
| [ADR-0104](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md) | Ratified explicit selection/resolution/admission, equivalent-input outcomes and recorded decision-input replay. | Does not define every scheduling algorithm, policy or evaluator order. |
| [ADR-0105](../../adr/ADR-0105-provenance-trust-integrity.md) | Ratified auditable evidence-consuming governance, immutable provenance and frozen trust/integrity inputs. | Foundation, explicitly not organisation-specific policy or identical live trust judgements. |
| [ADR-0106](../../adr/ADR-0106-chord-query-surfaces-collection-semantics.md) | Ratified implementation-independent collection semantics and ordered traversal where ordering matters. | Unordered traversal is legitimate; conceptual operator stability is not a complete scalar/regex execution specification. |
| [Replay technical contract](../../spec/runtime/replay-contract.md), [API freeze](../../runtime/api_freeze_contract.md), [runtime invariants](../../design/architecture/runtime_invariants.md) | Concrete local contracts and compatibility/equality material. | Implemented status or Python shape freeze is not automatic constitutional ratification of all details. |
| [Batch 04 authority findings](../runtime-neutrality-and-mesh-federation-review-2026/RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md), [addendum](../runtime-neutrality-and-mesh-federation-review-2026/BURN-BATCH-04-AUTHORITY-ADDENDUM.md) and [acceptance](../runtime-neutrality-and-mesh-federation-review-2026/BURN-BATCH-04-CLOSURE-RECORD.md#authority-acceptance-record) | Accepted bounded observations; neutrality direction and stable-reference prerequisite. | Neither source grants Python exclusive constitutional status, certifies stable RC or demonstrates conformance. |

## 3. Constitutional Behaviour Register

Each row identifies a scoped proposition, its basis and the stronger claim that
the evidence does not establish. CB identifiers are local to this review.

| ID | Behaviour / domain | Classification | Evidence status | Source basis | Comparison boundary |
|---|---|---|---|---|---|
| CB-01 | Stage intent and execution shape are separate closed axes. | Explicit Constitutional | Supported | [Annex 2.1](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#21-two-axis-stage-descriptor-resolves-s1--the-5-vocabulary-proliferation) | Internal enum names do not demonstrate lossless external descriptor agreement. |
| CB-02 | Invocation kinds are tool, persona, cluster, memory, custom; provider is binding material. | Explicit Constitutional | Supported | [ADR-0078 C2 and companion ruling](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16) | Provider deployment compatibility is not action-semantic equivalence. |
| CB-03 | Authored transitions map once to always, conditional, error; default/condition/priority rules apply. | Explicit Constitutional | Supported | [Annex 4.1](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#41-one-vocabulary-one-mapping-applied-once-resolves-a2-a3) | Closed predicate kinds do not settle every primitive comparison. |
| CB-04 | Authored source order derives canonical indices and ordering digests; name is a tie-break. | Explicit Constitutional | Supported | [Annex 2.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#22-stage-identity-ordering-and-entry-resolves-s8-x6-s10), ADR-0078 C4 | Map-key ordering and transition arbitration are distinct operations. |
| CB-05 | Entry fallback and directed graph iteration are declared deterministic rules. | Explicit Constitutional | Supported | [Annex 2.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#22-stage-identity-ordering-and-entry-resolves-s8-x6-s10), [4.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#42-graph-obligations) | Explicit hint, root fallback and cycle fallback are not arbitrary router choice. |
| CB-06 | Every L1 field is carried or has explicit hashed projection evidence; authored absence is recorded. | Explicit Constitutional | Supported | [ADR-0078 C1 and checkpoint defaults ruling](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16) | A projection hash does not reconstruct dropped content. |
| CB-07 | Fragment merge is L1-authoritative; merge reports, conflicts, inheritance and origins survive into L2. | Explicit Constitutional | Supported | [ADR-0078 C3](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16) | Canonical semantic bytes alone do not necessarily carry separate provenance. |
| CB-08 | Semantic digests cover authoritative forms, predicate plus priority and authored-order derivation. | Explicit Constitutional | Supported | [ADR-0078 C4 and digest ruling](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16) | A governance-only hash is not automatically the complete semantic IR digest. |
| CB-09 | Semantic hashed time is logical tick; wall-clock start is outside semantic hashes, ordering and identity. | Explicit Constitutional | Supported | [Annex 6.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#62-clock-posture-resolves-o5) | Separate raw audit or serialization timestamps are not the semantic hashed-time domain. |
| CB-10 | Canonical state advance is a pure digest-chain fold, not mutable adapter accumulation. | Explicit Constitutional | Supported | [Annex 3.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#32-planning-and-execution-resolves-a4) | Current projected chain is not evidence that every memory/output mutation is covered. |
| CB-11 | One canonical error/recoverability model and recovery-policy authority cross adapter projections. | Explicit Constitutional | Supported | [Annex 3.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#32-planning-and-execution-resolves-a4), [retirement assimilation](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md#3-assimilated-concepts-now-authoritative-native) | Historical class names do not require a foreign executor to instantiate retired Python classes. |
| CB-12 | Invocation, binding and execution are joined explicitly; capability, plan policy and recovery are separate layers. | Explicit Constitutional | Supported | [Annex 5.1-5.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#51-separation-of-concerns-g3-resolves-t1t8-directionally) | Multiple catalogues are not permission for parallel external semantic contracts. |
| CB-13 | Selection freezes a deterministic winner, recorded tie-break, canonical identity and auditable envelope. | Explicit Constitutional | Supported | [ADR-0096 decision](../../adr/ADR-0096-deterministic-selection-identity-freeze.md#decision-vt-6) | Exact winning service responses are not guaranteed by stable candidate selection. |
| CB-14 | Replay re-derives selection with selected fields unset; it does not merely trust the saved winner. | Explicit Constitutional | Supported | [ADR-0096 freeze requirements](../../adr/ADR-0096-deterministic-selection-identity-freeze.md#decision-vt-6) | Re-derivation needs actual recorded candidates/policy/context, not just a selected ID. |
| CB-15 | The recorded reference replay policy has a confidence bar and concurrency-drift boundary. | Explicit Constitutional | Supported | [ADR-0096 evidence and consequences](../../adr/ADR-0096-deterministic-selection-identity-freeze.md), [CD-DR15 and D09](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#6-six-area-determination-register) | Its 0.85 regression bar and approval are not universal exact-execution equivalence. |
| CB-16 | Identity is layered; freeze is an architectural pattern rather than an exclusive implementation. | Explicit Constitutional | Supported | [ADR-0100 identity participation, amendment A4](../../adr/ADR-0100-architectural-identity-model.md#identity-participation-model) | No single identifier or Python object is the identity model. |
| CB-17 | Execution identity derives from scena/effective-IR identity rather than per-run wall-clock start. | Explicit Constitutional | Supported | [ADR-0100 execution identity](../../adr/ADR-0100-architectural-identity-model.md#identity-categories) | Actual input digest scope, caller identity and seed encoding still matter. |
| CB-18 | Registry admission evaluation and final rejection are distinct from action dispatch and selection authority. | Explicit Constitutional | Supported | [ADR-0097 decision](../../adr/ADR-0097-registryhub-architectural-role.md#decision-vt-6), [annex 3.3](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#33-action-vs-evaluator-boundary-resolves-a6) | A hosted pipeline is not the universal evaluator or definitive-entrypoint designation. |
| CB-19 | Selection consumes candidates; resolution consumes selection; admission follows explicitly; failures are explicit. | Explicit Constitutional | Supported | [ADR-0104 NR-1 through NR-8](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md#4a-normative-requirements) | Admission concern order is not mandated by its illustrative inexpensive-first example. |
| CB-20 | Decision replay uses recorded inputs and preserves ADR-0096 frozen composition without alternate logic. | Explicit Constitutional | Supported | [ADR-0104 13.2-13.3](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md#132-replay-inputs) | This is not a fully enumerated portable input/retrieval schema. |
| CB-21 | Trust, integrity and explicit governance consequences consume findings/evidence; foundation is not policy. | Explicit Constitutional | Supported | [ADR-0105 NR-2 through NR-9 and 4B](../../adr/ADR-0105-provenance-trust-integrity.md:199) | Different organisation-specific policies need not yield identical judgements on an observation. |
| CB-22 | Trust and integrity findings are frozen as consumed inputs to deterministic processes. | Explicit Constitutional | Supported | [ADR-0105 18B](../../adr/ADR-0105-provenance-trust-integrity.md:843) | Replay of the same frozen finding is not fresh evaluation against changed live trust state. |
| CB-23 | Local resource observation is just-in-time where possible; federation uses latest advertised observations. | Explicit Constitutional | Supported | [ADR-0103 11.5-11.6](../../adr/ADR-0103-resource-architecture.md#115-evaluation-topology) | Most Recently Known State is not Guaranteed Current State or proof of transport integrity. |
| CB-24 | Plugin identity includes deployment version, is immutable after admission, and shorthand resolves concretely. | Explicit Constitutional | Supported | [ADR-0101 6.2-6.6](../../adr/ADR-0101-plugin-distribution-manifest-identity.md#62-fully-qualified-identity) | The exact evolving address syntax is not an independently certified byte grammar. |
| CB-25 | Collections are implementation-independent; ordered traversal is required where order matters, not everywhere. | Explicit Constitutional | Supported | [ADR-0106 NR-2 through NR-8](../../adr/ADR-0106-chord-query-surfaces-collection-semantics.md:192) | A legitimate unordered collection is not a semantic ordering violation merely because its raw sequence differs. |
| CB-26 | Equivalent governance outcomes presuppose equivalent complete consumed decision inputs. | Implied Constitutional | Inferred | [ADR-0104 NR-6 and replay inputs](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md#4a-normative-requirements), CB-22 | Application to every runtime evaluator is an inference, not a new universal evaluator specification. |
| CB-27 | Independent failure comparison would preserve canonical semantic classes across internal error implementations. | Implied Constitutional | Inferred | CB-11; [annex conformance expectations](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#11-conformance--verification-expectations-how-closure-will-be-evidenced) | Exact diagnostic text, stack traces and every wire field are not settled by one taxonomy. |
| CB-28 | Meaningful equality presupposes compatible declared representation/domain versions. | Implied Constitutional | Inferred | CB-06, CB-08, CB-24; [B4-P3 schema boundary](../runtime-neutrality-and-mesh-federation-review-2026/EFFECTIVEIR-PORTABILITY-REVIEW.md#51-serialization-and-schema-boundaries) | No new version-negotiation or rejection rule is enacted. |
| CB-29 | Complete outcome comparison presupposes equivalent external-result material wherever that material affects outcomes. | Implied Constitutional | Inferred | CB-13, CB-20; [B4 provider-selection boundary](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#4-what-does-identical-outcomes-mean) | Does not require equal live model responses or commission a recording mechanism. |
| CB-30 | Predicate equality uses Python equality, including the exercised Boolean/integer equality. | Implementation Defined | Supported | [predicate comparator](../../../chorais/runtime/predicate_evaluator.py:253), [B4 P2 probes](../runtime-neutrality-and-mesh-federation-review-2026/PYTHON-COUPLING-AUDIT.md#4-local-falsification-probes) | Observed eq behaviour is not automatically the constitutional scalar rule. |
| CB-31 | Numeric predicates use float conversion; filters use Python regex and string conversion. | Implementation Defined | Supported | [numeric conversion](../../../chorais/runtime/predicate_evaluator.py:270), [B4 P2 P05](../runtime-neutrality-and-mesh-federation-review-2026/PYTHON-COUPLING-AUDIT.md) | Precision loss and regex dialect are local witnesses, not foreign execution tests. |
| CB-32 | Execution interfaces use concrete Python context/plan/state/step classes and adapters. | Implementation Defined | Supported | [RuntimeLoopProtocol](../../../chorais/runtime/runtime_loop.py:142), [plan builder](../../../chorais/runtime/executable_plan.py:152) | Protocol conformance and Python immutability are not a portable execution-request contract. |
| CB-33 | Binding and key comparison use concrete lexical name/version/id and Python code-point behaviour. | Implementation Defined | Supported | [provider binding](../../../chorais/runtime/provider_binding_v1.py), [B4 D02/D04](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes) | Broad lexical tie-break obligations do not identify every version/Unicode comparator. |
| CB-34 | CIR codec fixes particular scalar rendering, canonical fields and hash-clearing bytes. | Implementation Defined | Supported | [serializer](../../../chorais/scena/canonicalisation/serialisation.py), [hashing](../../../chorais/scena/canonicalisation/hashing.py), B4 D01 | A real local byte target, not a universal canonical encoding for all runtime domains. |
| CB-35 | Compact runtime JSON/hashes use their own structural/scalar rules. | Implementation Defined | Supported | [runtime canonicalization](../../../chorais/runtime/canonical.py), B4 D01 | CIR integer/float equality does not transfer to this domain. |
| CB-36 | Replay normalizes floats to six decimals and typed time to UTC seconds, preserving explicit nulls. | Implementation Defined | Supported | [replay contract/source](../../spec/runtime/replay-contract.md), [codec](../../../chorais/runtime/replay_contract.py), B4 D01/D08 | Strong local technical contract; no automatic ratification of every byte detail for every runtime. |
| CB-37 | Replay registry keys omit some RGE policy inputs and resolve in-memory governance objects. | Implementation Defined | Supported | [registry payload](../../../chorais/runtime/replay_harness.py:84), [fuller admissibility hash](../../../chorais/runtime/admissibility.py:2246), B4 D06 | Same address can resolve changed policy material; not a cryptographic collision or demonstrated full replay divergence. |
| CB-38 | Tool invocation UUID uses Python dictionary text as its UUIDv5 seed. | Implementation Defined | Supported | [invocation helper](../../../chorais/runtime/tool_invoker.py:546), B4 D11 | UUIDv5 algorithm agreement alone does not fix seed bytes. |
| CB-39 | Raw evaluator audits depend on engine history/logical counter position and carried start timestamps. | Implementation Defined | Supported | [admissibility identity helper](../../../chorais/runtime/admissibility.py:2303), B4 D07/D10 | Raw differences do not establish normalized provenance/hash differences. |
| CB-40 | Local determinism validation audits the same trace twice with one Python auditor. | Implementation Defined | Supported | [validator](../../../chorais/runtime/determinism_contract.py:458) | Does not independently rerun the program or validate another evaluator. |
| CB-41 | Included mesh presence and transport use local records and Python-object queues. | Implementation Defined | Supported | [core](../../../sutarti/runtime/core.py:55), [transport](../../../sutarti/engine/communication/transport.py:112), [B4 MF-F04/05](../runtime-neutrality-and-mesh-federation-review-2026/MESH-FEDERATION-READINESS.md#11-durable-findings) | Real HTTP and signed JSON seams coexist; these mechanisms do not prove remote execution. |
| CB-42 | Constitutional closure of Boolean/integer, numeric precision, string/regex and arbitrary payload semantics. | Ambiguous | Supported | CB-03, CB-25, CB-30/31; [B4 open questions](../runtime-neutrality-and-mesh-federation-review-2026/RUNTIME-NEUTRALITY-CATALOGUE.md#10-open-questions-register) | Rules and observable semantics exist; a complete independent scalar/operator specification is not established. |
| CB-43 | Accepted schema/version declarations versus complete independent ingress compatibility rules. | Ambiguous | Supported | CB-28, CB-34; [B4-P3 schema probe](../runtime-neutrality-and-mesh-federation-review-2026/EFFECTIVEIR-PORTABILITY-REVIEW.md#8-focused-validation) | The exercised 99.0.0 loader acceptance is not a universal policy or declaration that invalid versions are legal. |
| CB-44 | Extension of bounded replay approval into strict whole-execution conformance. | Ambiguous | Supported | CB-15; [B4 D09](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes) | Scoped approval is defined; its use as a universal conformance test is not. |
| CB-45 | Effective-IR hash and identity labels across semantic, governance, replay and caller-supplied domains. | Ambiguous | Supported | CB-08/17/37/38; [B4 CD-F05/06/13/14](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings) | Matching labels do not establish equal seed material, provenance or address coverage. |
| CB-46 | Exact diagnostic, trace metadata and error-message equality across independent execution. | Ambiguous | Supported | CB-11/27; [API freeze](../../runtime/api_freeze_contract.md), [trace schema](../../spec/runtime/runtime_trace_schema.json) | Fields/classes are constrained; required byte equality of every diagnostic is not settled. |
| CB-47 | Complete independent executable ingress and continuation/state contract. | Undefined | Unsupported | [B4-P1 boundary](../runtime-neutrality-and-mesh-federation-review-2026/RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#4-substitutability-surface-assessment), CB-06/32 | Full alternate-runtime input closure was not established, despite real canonical reconstruction. |
| CB-48 | Complete independent evaluator transcript with policy, epochs, backend state and frozen evidence. | Undefined | Unsupported | CB-20/21/22/26/37/39; [B4 governance boundary](../runtime-neutrality-and-mesh-federation-review-2026/RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md) | Necessary input relationships exist; a complete independently reproduced evaluator package does not. |
| CB-49 | Complete program equivalence over outputs, full state, effects, termination and diagnostics. | Undefined | Unsupported | CB-10/29/40/46; [B4 equality domains](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#4-what-does-identical-outcomes-mean) | Local canonical/projection/replay matches do not define the complete aggregate relation. |
| CB-50 | Joint heterogeneous execution conformance and participant interoperability protocol. | Undefined | Unsupported | CB-23/41; [B4 mesh findings](../runtime-neutrality-and-mesh-federation-review-2026/MESH-FEDERATION-READINESS.md#11-durable-findings) | Message verification, observation freshness and compatible runtime execution are separate claims. |
| CB-51 | Unknown provenance is representable; historical provenance is immutable and cannot be rewritten by trust outcomes. | Explicit Constitutional | Supported | [ADR-0105 NR-1 and NR-10](../../adr/ADR-0105-provenance-trust-integrity.md:199) | Later judgements can change without changing the original observation/provenance. |

## 4. What the inventory establishes

**Supported:** 51 scoped records: 26 Explicit Constitutional, 4 Implied
Constitutional, 12 Implementation Defined, 5 Ambiguous and 4 Undefined.
The four implied rows are Inferred; the four undefined complete-target claims
are Unsupported. The remaining 43 propositions are Supported within their
stated scope. These are coverage counts, not a readiness score.

**Supported:** Ratified architecture already binds significant behaviour. It is
incorrect to call all replay inputs, failure behaviour or trust-state freezing
undefined. Equally, Python's observed scalar conversions, UUID seed text and
engine lifetime are not automatically constitutional.

**Inferred:** An independent implementation would need a scoped conformance
interpretation joining these existing obligations to complete input and equality
domains. This describes the missing basis for an objective comparison, not a
new obligation, implementation programme or specification proposal.

**Unsupported:** Complete conformance, universal policy equality or sufficiently
stable Python RC designation follows from this inventory.

## 5. Evidence preservation and onward traceability

The inventory feeds [Pass 2](EXECUTION-SUBSTRATE-CONSTITUTION-REVIEW.md),
[Pass 3](CONFORMANCE-DOMAIN-ANALYSIS.md), the focused [Pass 4](REPLAY-AND-GOVERNANCE-CONFORMANCE.md)
and [Pass 5](DETERMINISM-AND-IDENTITY-CONFORMANCE.md). The
[master catalogue](CONSTITUTIONAL-CONFORMANCE-CATALOGUE.md) retains every CB row
and the uncertainty/evidence boundaries; [Pass 7](CONSTITUTIONAL-CONFORMANCE-AUTHORITY-FINDINGS.md)
preserves their authority-facing interpretation.

Batch 04 probes D01-D11 and its other local tests are cited as accepted historical
evidence, not rerun or added into a new unique test total. Source inspection here
does not claim a successful complete Chord source execution, independent
evaluator, foreign runtime or live heterogeneous mesh.
