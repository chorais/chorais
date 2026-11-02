# Evidence disposition catalogue

## 1. Commission and evidential method

Date: 2026-11-02. This is future-facing disposition guidance, not a ninth Burn
Batch, successor programme, review of correctness or new constitutional finding.
The [historical act](../history/governance/strategic-review-programme/programme-history/AD-STRATEGIC-REVIEW-RATIFICATION-01.md)
and [canonical synthesis](../../docs/audit/strategic-constitutional-synthesis-review-2026/STRATEGIC-REVIEW-PROGRAMME-SYNTHESIS.md)
remain controlling. No historical text, implementation, shared state or
authority record is changed.

The analysis consumed all 72 canonical CF/EP/UP/SU/SF records, their complete
91-parent coverage map, B5's authority map, B7's complete 24-PO/eight-ST/six-ME/
eight-AB registers, the closure residual inventory and historical consumer map.
It then inspected actual source, imports, interfaces, selected test bodies,
package entry points, developer routes and workflow configuration to locate
consumption targets. This is not a document-only routing exercise.

Repository-wide structural census found 624 Python files under
[chorais](../../chorais/), 74 under [chord](../../chord/), 222 under
[cognition](../../cognition/), 178 under [sutarti](../../sutarti/), 38 under
[ensemble](../../ensemble/), and 1,362 under [tests](../../tests/).
These are file populations, not implementation or coverage scores. They guided
target selection; they do not mean every file was correctness-reviewed.
The [ADR directory](../../docs/adr/) contains 110 Markdown files, including its
index and supporting/amendment records. Metadata scanning found heterogeneous
Proposed, Accepted, Ratified and missing/uniform-header cases. File counts,
numbered sequences and headers alone do not settle constitutional status.

The dossiers below are the substantive component trace. Location statements
are **Supported inspection observations**, not fresh validation of old
behavioural findings. Candidate work/evidence subjects are **Inferred utility**.
No new runtime experiment, test run, external service call or release
assessment occurred. The prior 189 passes/two collection errors remain
historical, not this commission's results.

## 2. Source and authority lineage

```text
ratified ADRs / governance / applicable authority records
    -> accepted B1-B7 findings and their bounded evidence
    -> B8 CF + EP + UP + SU + SF (canonical interpretation)
    -> programme ratification/closure (evidence status only)
    -> 72-row mapping -> 28 mutable future concerns
    -> conditional programme/release/tranche consumption
```

The [B5 authority map](../../docs/audit/constitutional-execution-and-conformance-review-2026/CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md#2-authority-and-evidence-map)
preserves conditioned ADR-0078 ratification, the bound semantic annex,
retirement chronology and the independent ranks of local technical contracts.
The [B1 ADR discovery](../../docs/audit/architectural-evidence-review-2026/ADR-DISCOVERY.md)
preserves dependency families and conditional candidate subjects; this
commission does not appoint those candidates as ADRs.

Architecture -> implementation -> observed result -> evidence sufficiency ->
authority decision remains a sequence of different propositions. None of the
arrows confers the next status automatically.

## 3. Repository target dossiers

File path + component/symbol + conceptual purpose are the stable locator tuple.
Line numbers are deliberately unnecessary. For each dossier the tests named
are potential evidence-consumption points, **not asserted passing results**.

### A01 - Architectural identity and the execution boundary

- **File targets:** [bootstrap API](../../chord/bootstrap/run_chord.py),
  [canonical ingestion](../../chord/bootstrap/chord_to_scena.py),
  [plan builder](../../chorais/runtime/executable_plan.py),
  [loop](../../chorais/runtime/runtime_loop.py),
  [IR types](../../chord/ir/types.py).
- **Components:** `run_chord_source`, `ExecutablePlanBuilder`,
  `DefaultRuntimeLoop`; source -> canonical scena -> context -> plan -> loop.
  Bootstrap imports expose governor, provider, memory and tool dependencies.
  The inspection follows that concrete chain, not every legacy API whose
  name includes "execution".
- **Concepts:** architectural versus product identity; complete runtime
  substitution boundary; responsibility rather than package-name ownership.
- **ADR consumption:** [ADR-0092](../../docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md),
  [EBA-P](../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md),
  [ADR-0078](../../docs/adr/0078-effective-ir-v2.md) with its ratification
  and retirement context. The similarly numbered ADR-0093 amendment is a
  different record, not a substitute EBA-P locator.
- **Potential evidence:** [plan tests](../../tests/unit/test_executable_plan_builder_x541b.py),
  [runtime invariants](../../docs/design/architecture/runtime_invariants.md);
  claim-bound source/IR/context/observable trace, not just serialized IR.

### A02 - Registry participation and resolution

- **File targets:** [hub](../../chorais/execution/hub.py),
  [builder/discovery](../../chorais/execution/discovery.py),
  [registry protocol](../../chorais/execution/runtime_registry.py),
  [base registry](../../chorais/registry/base_registry.py),
  [persona resolution](../../chorais/persona/capability_resolution.py).
- **Components:** `RuntimeRegistryHub`, `RuntimeRegistryHubBuilder`,
  `RegistryExtensionLoader`; builder imports domain registries, evaluators,
  boundary adapters and identity helpers. Category access and discovery are
  not selection/freeze authority merely because the hub hosts them.
- **ADR consumption:** [0095](../../docs/adr/ADR-0095-semantic-resolution-domains.md),
  [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md),
  [0097](../../docs/adr/ADR-0097-registryhub-architectural-role.md),
  [0098](../../docs/adr/ADR-0098-semantic-resolution-participation-model.md),
  [0099](../../docs/adr/ADR-0099-common-resolution-vocabulary.md),
  [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md).
- **Potential evidence:** [real-wired provider-path tests](../../tests/unit/test_ecosd5_provider_transport_real_wired.py)
  instantiate the hub and shipped adapter; read their fixture and assertion
  scope before claiming live services or independent execution.
- **Candidate subject:** only a source-unresolved category/entrypoint or
  policy-composition decision under separate authority; not a new hub mandate.

### A03 - Scalars, expressions and query composition

- **File targets:** [predicate evaluator](../../chorais/runtime/predicate_evaluator.py),
  [IR filter evaluator](../../chord/ir/filter_evaluator.py),
  [IR builder](../../chord/ir/builder.py),
  [query integration](../../cognition/query/query_runtime_integration.py),
  [query normalizer](../../cognition/query/query_normalizer.py).
- **Components:** `DefaultPredicateEvaluator.evaluate`, structured predicate
  nodes, query normalization and IR scalar carriers.
- **ADR consumption:** [0094](../../docs/adr/ADR-0094-unified-stage-action-semantic-contract.md)
  through the bound annex; [0102](../../docs/adr/ADR-0102-capability-trait-architecture.md)
  and [0106](../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md).
- **Potential tests:** [predicate cases](../../tests/unit/test_predicate_evaluator_x543b.py),
  [renderer/query unit cases](../../tests/unit/test_hitl_3_batch_m_s6_renderer_query_unit.py).
  Helper inputs, authored syntax and admitted canonical data are distinct.
- **Candidate subject:** material scalar/operator/comparator composition or
  separately conditional public query syntax; neither is commissioned here.

### A04 - Normative semantics and retirement context

- **Authority targets:** [conditioned ADR-0078](../../docs/adr/0078-effective-ir-v2.md),
  [bound semantic annex](../history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md),
  [ECOS-A ratification](../history/ECOS-ecosystem-expansion/ECOS-A/ratification-record.md),
  [post-retirement map](../history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md).
- **Runtime targets:** [plan builder](../../chorais/runtime/executable_plan.py),
  [transition router](../../chorais/runtime/transition_router.py),
  [loop](../../chorais/runtime/runtime_loop.py).
- **Concepts:** applicability of the 26 explicit CB rules; four inferred
  premises remain inferred. Historical v2 authority does not reactivate
  retired implementations.
- **Potential evidence:** [CB inventory](../../docs/audit/constitutional-execution-and-conformance-review-2026/CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md),
  [plan tests](../../tests/unit/test_executable_plan_builder_x541b.py).
  The accepted `never` witness remains plan construction only.
- **Candidate subject:** permitted interpretation of an applicable unclosed
  semantic target, not a rewrite of accepted law to match implementation.

### A05 - Interchange, ingress and continuation

- **File targets:** [IR raising](../../chord/ir/raising.py),
  [EffectiveIR builder](../../chord/ir/effective_builder.py),
  [canonical scena](../../chorais/scena/canonical.py),
  [runtime classes](../../chorais/runtime/runtime_classes.py),
  [context builder](../../chorais/runtime/context_builder.py),
  [bootstrap](../../chord/bootstrap/run_chord.py).
- **Components/concepts:** canonical reconstruction, context/state carriage,
  complete received-input execution and continuation; diagnostic reflection
  is not automatically a portable execution schema.
- **ADR/contracts:** [0078](../../docs/adr/0078-effective-ir-v2.md),
  [EffectiveIR specification](../../docs/spec/chord/chord-effective-ir.md),
  [API freeze](../../docs/runtime/api_freeze_contract.md).
- **Potential evidence:** [freeze tests](../../tests/unit/test_runtime_api_freeze_x141.py),
  [plan tests](../../tests/unit/test_executable_plan_builder_x541b.py).
  Existing Python shape tests are starting points, not another runtime.
- **Candidate subject:** independently consumable ingress/continuation and
  version compatibility, with applicable meaning clarified before broad claims.

### A06 - Determinism and equality

- **File targets:** [state transition](../../chorais/runtime/state_transition.py),
  [runtime classes](../../chorais/runtime/runtime_classes.py),
  [determinism contract](../../chorais/runtime/determinism_contract.py),
  [replay contract](../../chorais/runtime/replay_contract.py),
  [communication serialization](../../sutarti/engine/communication/).
- **Components:** `StateTransitionEngine.apply`, runtime canonical payloads,
  replay canonical hashes, communication `CanonicalSerializer`. These are
  named comparison domains, not one universal codec.
- **ADR consumption:** [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md),
  [0106](../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md).
- **Potential tests:** [state digest](../../tests/unit/test_state_transition_digest.py),
  [communication goldens](../../tests/golden/test_sutarti_communication_golden.py).
  Inspect supplied-state projections and local serializer instances; do not
  count either as aggregate independent execution.
- **Candidate subject:** applicable state/effect/output/termination/diagnostic
  relation and permitted differences, not mandatory unification of all hashes.

### A07 - Layered identity

- **File targets:** [admissibility](../../chorais/runtime/admissibility.py),
  [execution identity](../../chorais/natos/execution_identity.py),
  [registry core identity](../../chorais/core_identity.py),
  [execution envelope](../../chorais/scena/execution_envelope.py),
  [communication envelopes](../../sutarti/engine/communication/envelope.py).
- **Components:** `ExecutionIdentity.create`, `serialize_identity`,
  `compute_identity_hash`, delegation identity inputs and participant/message
  identity carriers. Each role has its own included/excluded inputs.
- **ADR consumption:** [0100](../../docs/adr/ADR-0100-architectural-identity-model.md),
  [0101](../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md),
  [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md).
- **Potential tests:** [delegation identity](../../tests/unit/test_hitl_3_batch_m_s4_determinism_identity_unit.py),
  [identity replay](../../tests/runtime_validation/test_identity_replay_x596.py).
- **Candidate subject:** unclosed role/seed/byte/domain/version composition,
  without requiring legitimate local participant IDs to be identical.

### A08 - Replay reconstruction, addressing and commitment

- **File targets:** [replay harness](../../chorais/runtime/replay_harness.py),
  [contract](../../chorais/runtime/replay_contract.py),
  [provenance](../../chorais/runtime/provenance_chain.py),
  [engine](../../chorais/execution/replay_engine.py),
  [runtime replay](../../chorais/execution/runtime_replay.py).
- **Components:** `ReplayArtifactRegistry.register_effective_ir/register_rge`,
  `replay_scena`, `ReplayEngineRequest`, `ReplayEngineResult`,
  `compare_provenance_bundles`. Register keys, original input carriage,
  result commitments, comparison and approval are separate targets.
- **ADR/contracts:** [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md),
  [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md),
  [0105](../../docs/adr/ADR-0105-provenance-trust-integrity.md),
  [local replay contract](../../docs/spec/runtime/replay-contract.md).
- **Potential tests:** [harness cases](../../tests/runtime_validation/test_replay_harness_x593.py),
  [replay-engine cases](../../tests/unit/test_runtime_replay_engine_x8133.py),
  [governance-divergence goldens](../../tests/golden/governance/test_x8133_replay_governance_security_divergence_golden.py).
- **Candidate subject:** full retrieval/commitment/equality relation;
  projected policy omission is not a SHA-256 collision.

### A09 - Governance evaluation and frozen evidence

- **File targets:** [admissibility](../../chorais/runtime/admissibility.py),
  [evaluator pipeline](../../chorais/execution/evaluators/pipeline.py),
  [governor](../../chorais/execution/governor/runtime.py),
  [envelope](../../chorais/scena/execution_envelope.py),
  [metadata family](../../chorais/governance_metadata_family.py),
  [operational governance](../../chorais/governance/).
- **Components:** `RuntimeAdmissibilityEngine`, logical audit clock,
  `EvaluatorPhase`/invocation-context order, `GovernorRuntime.evaluate`,
  frozen consumed trust/integrity and immutable provenance.
- **Boundary:** [top-level governance](../../governance/) holds documentation
  and governance material; it is not a replacement locator for the executable
  evaluator modules under `chorais.execution`.
- **ADR consumption:** [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md),
  [0105](../../docs/adr/ADR-0105-provenance-trust-integrity.md).
- **Potential evidence:** [governance goldens](../../tests/golden/governance/),
  [replay harness fixtures/tests](../../tests/runtime_validation/test_replay_harness_x593.py).
  Complete policy/backend/context/history/epoch inputs matter; equal Boolean
  decisions are not complete governance equivalence.

### A10 - Provider and engine boundaries

- **File targets:** [binding](../../chorais/runtime/provider_binding_v1.py),
  [delegated substrate](../../chorais/runtime/delegated_provider.py),
  [provider runtime](../../chorais/runtime/provider_runtime.py),
  [CLI transport](../../chorais/cli/provider_transport.py),
  [provider adapters](../../chorais/providers/).
- **Components:** `ProviderBindingEnvelopeV1`,
  `execute_delegated_provider_request`, `invoke_provider`; host and CLI
  callers consume one substrate with explicitly different carriage contexts.
- **ADR consumption:** [EBA-P](../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md),
  [0101](../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md),
  [0102](../../docs/adr/ADR-0102-capability-trait-architecture.md).
- **Potential tests:** [real-wired transport](../../tests/unit/test_ecosd5_provider_transport_real_wired.py),
  [provider binding fastlane](../../tests/fastlane/test_provider_binding_fastlane_x13.py).
  A shipped `MockProviderAdapter` through real wiring is neither a mocked
  host call chain nor live external/foreign-runtime proof.

### A11 - Federation and distributed participation

- **File targets:** [federation evaluator](../../chorais/execution/evaluators/federation.py),
  [metadata bridge](../../chorais/execution/federation_metadata_bridge.py),
  [distributed endpoints](../../chorais/distributed/endpoints/),
  [Sutarti transport](../../sutarti/engine/communication/transport.py),
  [distributed service](../../sutarti/engine/distributed_service/),
  [mesh](../../sutarti/mesh/).
- **Components/concepts:** `FederationEvaluator`, `TransportAdapter`,
  `LoopbackTransport`/`RemoteTransport`, signed envelopes, admission,
  received-IR execution and recovery. No fictitious `chorais/federation`
  directory is used as a locator.
- **ADR consumption:** [federation governance](../../docs/adr/0051-federation-governance-semantics.md),
  [0103](../../docs/adr/ADR-0103-resource-architecture.md),
  [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md),
  [0105](../../docs/adr/ADR-0105-provenance-trust-integrity.md).
- **Potential tests:** [communication goldens](../../tests/golden/test_sutarti_communication_golden.py),
  [federation evaluator](../../tests/unit/test_federation_evaluator_x82f.py),
  [production transport fixture](../../tests/test_hitl_3_batch_n_n1_production_transport.py).
  Source names/transport metadata are not observations of contacted foreign
  executors. Joint evidence must identify actual causal participants.

### A12 - Stability, validation and release-facing evidence

- **File targets:** [package manifest](../../pyproject.toml),
  [runtime API freeze](../../chorais/runtime/api_freeze_manifest.json),
  [beta workflow](../../.github/workflows/default-runtime-beta-gates-x140.yml),
  [tests](../../tests/), [validation harness](../../tests/runtime_validation/harness.py).
- **Components:** installed entry points, exact collection/execution command,
  candidate/environment attribution, support scope, fixture provenance.
  The inspected workflow declares Ubuntu/Python 3.12; it is configuration,
  not a multi-environment execution record.
- **Potential tests:** [API freeze](../../tests/unit/test_runtime_api_freeze_x141.py),
  [plan builder](../../tests/unit/test_executable_plan_builder_x541b.py).
  Keep the original B6 command's failures and single-environment boundary.
- **Candidate subject:** scoped stability/evidence package, not a new support
  matrix, mandated test count or release certification.

### A13 - Developer and audience routes

- **File targets:** [developer entry](../../docs/for-developers.md),
  [contributor entry](../../docs/for-contributors.md),
  [documentation index](../../docs/index-organisation.md),
  [CLI](../../chord/cli.py), [examples](../../examples/chord/),
  [VS Code tooling](../../editors/vscode/chord/README.md),
  [Zed tooling](../../editors/zed/chord/README.md),
  [blueprints](../../ecosystem/blueprints/).
- **Components/concepts:** source author -> inspect/explain -> execute ->
  interpret diagnostics; role-specific authority/context retrieval.
  Entry-point existence is not demonstrated end-to-end author success.
- **ADR consumption:** [0061](../../docs/adr/0061-docs-index-refinement.md),
  [0062](../../docs/adr/0062-ide-vscode.md),
  [0063](../../docs/adr/0063-ide-zed.md),
  [0064 blueprints](../../docs/adr/0064-blueprints.md),
  [0064 ecosystem blueprints](../../docs/adr/0064-ecosystem-blueprints.md).
  Preserve the distinct overlapping records; do not infer supersession.
- **Potential evidence:** [example tests](../../tests/examples/),
  B3's [audience findings](../../docs/audit/documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-AUTHORITY-FINDINGS.md),
  consented/task-scoped practitioner observations if later authorised.

### A14 - Authority, history and unresolved meaning

- **File targets:** [historical concern map](../history/governance/strategic-review-programme/cross-batch/consolidated-concern-register.md),
  [consumer map](../history/governance/strategic-review-programme/cross-batch/programme-consumer-register.md),
  [closure residuals](../history/governance/strategic-review-programme/programme-history/FUTURE-EVIDENCE-CONSUMPTION-REVIEW.md),
  [ECOS working map](../state/tranche-map.md),
  [Fugue governance](../../.agents/skills/fugue-governance/SKILL.md).
- **Components/concepts:** authority precedence, record classification,
  same-level conflict, succession/exception, existing routes and preserved
  unknowns. FM-M4 remains historical methodology context, not a newly created
  destination programme.
- **Potential evidence:** authority/chronology/source-class comparison;
  no runtime unit test can itself decide constitutional succession.
- **Candidate subjects:** only source-unclosed meaning in ED-25 through
  ED-28. No new procedure, charter or architectural taxonomy is supplied.

### A15 - Claim-indexed proof consumption

- **File targets:** [B7 proof, structural uncertainty and missing-evidence registers](../../docs/audit/constitutional-evidence-sufficiency-review-2026/CONSTITUTIONAL-EVIDENCE-SUFFICIENCY-CATALOGUE.md),
  [B6 readiness](../../docs/audit/reference-implementation-readiness-review-2026/README.md),
  [B8 inventory](../../docs/audit/strategic-constitutional-synthesis-review-2026/PROGRAMME-EVIDENCE-INVENTORY.md).
- **Components/concepts:** all PO-01 through PO-24; ST-01 through ST-08;
  ME-01 through ME-06; AB-01 through AB-08. Common PO-01 through PO-09 apply
  as analytical premises to the declared scope, with domain-specific
  dependencies justified rather than presumed.
- **Potential evidence:** rule/input/comparator/observable/coverage trace,
  adverse findings and actual independent production when claimed.
- **Boundary:** five B6 Ready targets and five B7 Sufficient uses are
  different populations. No complete ES domain is Sufficient. No fixed
  environment count or test count is legislated.

## 4. Disposition synthesis

Twenty-four CF-centred concerns retain shared EP/UP/SU/SF lineage; four
additional holding records preserve target meaning that cannot validly be
allocated as execution. This is not a ranking of 28 defects. Established
positions are reusable baselines; unestablished positions are claim boundaries;
uncertainties require meaning, evidence or implementation distinctions;
SF records carry constitutional memory.

Primary distribution: GOV eight (ED-02/03/04/11/12/13/22/23, no holding
record), ECOS two (ED-14/15), DX three (ED-01/20/21), RC eleven
(ED-05/06/07/08/09/10/16/17/18/19/24), UNESTABLISHED four (ED-25-28).
POST-1.0 is a cross-cutting evidence horizon, not a fifth owning programme.

The [mapping](programme-mapping-register.md) composes B8's complete parent AF
coverage with future routes. [Programme guidance](PROGRAMME-CONSUMPTION-GUIDE.md)
describes audiences; [release guidance](RELEASE-CONSUMPTION-GUIDE.md) describes
conditional windows; [constraints](tranche-opening-constraints.md) associate
each concern with claim-triggered consumption, not independent authority.

## 5. Validation record

**Supported documentary validation, 2026-11-02: PASS.**

| Check | Verified result |
|---|---|
| Output structure | 17 Markdown documents: seven named deliverable entry points, three canonical lowercase registers, README and six destination views |
| Source census | Exact 24 CF + 14 EP + 12 UP + ten SU + 12 SF = 72; one mapping row and one primary category per source |
| Concern contract | All 28 concerns have the 20 mandatory fields plus Primary Category and Future Tranche Candidates; no empty field |
| Lineage | Explicit concern-source edges checked against the inverse mapping; all 91 parent AF/addendum records compose through CF to future destinations |
| Proof population | All 24 PO, eight ST, six ME and eight AB source records retained through their canonical containers; analytical/authority boundaries preserved |
| Destination and lifecycle guidance | Exact primary category views, post-1.0 horizons, all 28 release-window and constraint associations; four explicit Unestablished non-allocations |
| Deep links | 761 existing local Markdown targets, including 418 valid heading anchors |
| Concrete targets | Fifteen repository dossiers; 20 named file/symbol locators checked without importing or executing the runtime |
| Preservation | All 12,465 baseline files unchanged; all 64 canonical corpus and seven supporting-context path/size/SHA-256 identities match the permanent historical manifest |
| Formatting | New records ASCII, newline-terminated and free of trailing whitespace; Git whitespace check passed |

The scoped validator compared source populations and inverse edges, parsed
all concern fields, checked target paths and heading slugs, checked actual
symbol definitions and verified preservation hashes. It did not re-grade
findings or infer passing runtime behaviour. No implementation tests, runtime
probes or release checks were executed; no new technical success is claimed.
