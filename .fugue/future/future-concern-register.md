# Future concern register

## 1. Record contract

ED identifiers are mutable consumption records, not new findings or work units.
The [mapping register](programme-mapping-register.md) is the complete inverse
source index. Each CF-centred record retains all related EP/UP/SU/SF edges there.
Source meaning/grade is unchanged; disposition rationale and potential work/
evidence areas are Inferred. File/component locators are Supported inspection
observations in the linked target dossiers.

Destination Programme is a suggested reader, not ownership. Destination Release
is a consumption window, not delivery. No release is assigned to the four
UNESTABLISHED records. "Blocking" is epistemic/claim-scoped, not a stop-work,
release gate or authority veto. Constraint classifications have the
[user-confirmed non-enacting meaning](README.md#reading-and-change-rules).
Candidate ADR areas are subjects only; they neither reserve an ADR nor authorise
amendment. Potential tests are starting points, not passing/complete proofs.

## ED-01

| Field | Record |
|---|---|
| Concern ID | ED-01 |
| Title | Preserve technical identity without settling product positioning |
| Source Finding | [CF-01](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-01); EP-01, SU-09, SF-01 |
| Finding Type | Established architectural baseline; unresolved positioning boundary |
| Current Status | Technical identity Supported; definitive product-family meaning not established |
| Primary Category | DX |
| Destination Programme | DX suggested consumer; GOV/ECOS readers, no assignment |
| Destination Release | pre-1.0 explanation; 1.x re-consumption if identity claims change |
| Consumption Stage | Author/contributor entry and claim drafting |
| Constitutional Domain | Architectural identity and authority/implementation separation |
| Description | Retain Chord-to-workflow identity independently of implementation language |
| Why It Matters | Product breadth cannot replace an accurate technical centre |
| Potential Repository Areas | [A01 bootstrap/plan/loop](EVIDENCE-DISPOSITION-CATALOGUE.md#a01---architectural-identity-and-the-execution-boundary), [A13 developer routes](EVIDENCE-DISPOSITION-CATALOGUE.md#a13---developer-and-audience-routes) |
| Potential ADR Areas | [ADR-0092](../../docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md); product-family interpretation only if separately commissioned |
| Potential Runtime Areas | [bootstrap](../../chord/bootstrap/run_chord.py), `run_chord_source` |
| Potential Governance Areas | [A14 source/authority classes](EVIDENCE-DISPOSITION-CATALOGUE.md#a14---authority-history-and-unresolved-meaning) |
| Potential Tests | [example workflows](../../tests/examples/); future task-scoped author observations |
| Potential Evidence Requirements | Source-to-workflow explanation plus separately attributed user evidence for user claims |
| Dependencies | ED-02/03/20/28; source non-transfer boundary |
| Blocking Status | Informational Constraint, TOC-DX-01; no execution block |
| Disposition Rationale | DX can consume explanation evidence; unresolved product meaning remains ED-28 |
| Future Tranche Candidates | DX-T* identity explanation, suggestion only |

## ED-02

| Field | Record |
|---|---|
| Concern ID | ED-02 |
| Title | Keep authority, host and engine responsibilities separate |
| Source Finding | [CF-02](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-02); EP-02, UP-11, SU-10, SF-01 |
| Finding Type | Established responsibility boundary; future programme concern |
| Current Status | Complementary models Supported; definitive hub entrypoint achievement Unsupported |
| Primary Category | GOV |
| Destination Programme | GOV suggested consumer; ECOS reader |
| Destination Release | pre-1.0 baseline consumption; 1.x boundary-change review |
| Consumption Stage | Opening scope and responsibility review |
| Constitutional Domain | Authority allocation versus hosting |
| Description | Hub access/enforcement hosting is not universal resolution or freeze ownership |
| Why It Matters | A future integration must not silently transfer architectural responsibility |
| Potential Repository Areas | [A02 hub/builder/domain registries](EVIDENCE-DISPOSITION-CATALOGUE.md#a02---registry-participation-and-resolution) |
| Potential ADR Areas | [ADR-0097](../../docs/adr/ADR-0097-registryhub-architectural-role.md), [EBA-P](../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md); unresolved entrypoint subject only |
| Potential Runtime Areas | [hub](../../chorais/execution/hub.py), `RuntimeRegistryHub`; domain selection engines |
| Potential Governance Areas | ADR owner/host/consumer distinction; ED-27 authority boundaries |
| Potential Tests | [real hub wiring](../../tests/unit/test_ecosd5_provider_transport_real_wired.py) as bounded integration evidence |
| Potential Evidence Requirements | Responsibility-to-interface trace without claiming universal integration |
| Dependencies | ED-03/14/23/28; existing ADR dispositions |
| Blocking Status | Mandatory Opening Constraint, TOC-ECOS-01, conditional on boundary changes |
| Disposition Rationale | Governance interpretation precedes any claim that hosting confers authority |
| Future Tranche Candidates | GOV-T* boundary interpretation; ECOS-T* integration consumption, suggestions only |

## ED-03

| Field | Record |
|---|---|
| Concern ID | ED-03 |
| Title | Preserve resolution, admission and query vocabulary |
| Source Finding | [CF-03](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-03); EP-02, UP-11, SU-10, SF-01 |
| Finding Type | Established terminology baseline; open composition question |
| Current Status | Scoped decomposition Supported; outcome/version/distributed query composition uncertain |
| Primary Category | GOV |
| Destination Programme | GOV suggested consumer; ECOS/DX readers |
| Destination Release | pre-1.0 terminology consumption; 1.x semantic-change review |
| Consumption Stage | Scope and semantic applicability review |
| Constitutional Domain | Selection, resolution, admission and expression meaning |
| Description | Candidate sets, discovery, filtering, trust, freeze and query expression are not synonyms |
| Why It Matters | Collapsed vocabulary creates unsupported authority or comparison assumptions |
| Potential Repository Areas | [A02 resolution](EVIDENCE-DISPOSITION-CATALOGUE.md#a02---registry-participation-and-resolution), [A03 expressions](EVIDENCE-DISPOSITION-CATALOGUE.md#a03---scalars-expressions-and-query-composition) |
| Potential ADR Areas | [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md), [0106](../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md); reserved composition held in ED-28 |
| Potential Runtime Areas | [predicate evaluator](../../chorais/runtime/predicate_evaluator.py); registry/admission boundaries |
| Potential Governance Areas | Applicable vocabulary and source-reserved decisions |
| Potential Tests | [query cases](../../tests/unit/test_hitl_3_batch_m_s6_renderer_query_unit.py), [predicate cases](../../tests/unit/test_predicate_evaluator_x543b.py) |
| Potential Evidence Requirements | Named operation/input/result semantics and applicable authority, not syntax inference |
| Dependencies | ED-02/08/28 |
| Blocking Status | Mandatory Review Constraint, TOC-ECOS-02, when semantic composition is claimed |
| Disposition Rationale | GOV/ECOS can consume existing distinctions; missing meaning is not allocated implementation |
| Future Tranche Candidates | GOV-T* terminology; ECOS-T* composition evidence, suggestions only |

## ED-04

| Field | Record |
|---|---|
| Concern ID | ED-04 |
| Title | Consume existing constitutional obligations before compliance claims |
| Source Finding | [CF-04](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-04); EP-01/03, SF-02 |
| Finding Type | Established constitutional baseline |
| Current Status | 26 explicit CB rules Supported; four implied premises remain Inferred |
| Primary Category | GOV |
| Destination Programme | GOV suggested consumer; RC reader |
| Destination Release | pre-1.0 applicability consumption; 1.x re-consumption on changed claims |
| Consumption Stage | Opening claim/applicability declaration |
| Constitutional Domain | Derivation, failure, admission, freeze and provenance |
| Description | Obligations pre-exist complete implementation proof; Python details do not all become law |
| Why It Matters | Missing proof cannot erase a rule; local convention cannot enact one |
| Potential Repository Areas | [A04 normative/retirement chain](EVIDENCE-DISPOSITION-CATALOGUE.md#a04---normative-semantics-and-retirement-context) |
| Potential ADR Areas | [conditioned ADR-0078](../../docs/adr/0078-effective-ir-v2.md) and its bound annex |
| Potential Runtime Areas | [plan builder](../../chorais/runtime/executable_plan.py), [transition router](../../chorais/runtime/transition_router.py) |
| Potential Governance Areas | [B5 authority map](../../docs/audit/constitutional-execution-and-conformance-review-2026/CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md#2-authority-and-evidence-map) |
| Potential Tests | [plan builder suite](../../tests/unit/test_executable_plan_builder_x541b.py); applicable CB coverage, not count |
| Potential Evidence Requirements | PO-01/03/09; preserve explicit/implied/implementation/ambiguous/undefined distinctions |
| Dependencies | ED-18/24; existing ratification and retirement records |
| Blocking Status | Mandatory Opening Constraint, TOC-GOV-01, for authorised governance/semantic changes |
| Disposition Rationale | Consume existing law without creating an additional constitutional rule |
| Future Tranche Candidates | GOV-T* applicability; RC-T* rule-to-evidence trace, suggestions only |

## ED-05

| Field | Record |
|---|---|
| Concern ID | ED-05 |
| Title | Separate runtime-neutral direction from demonstrated substitution |
| Source Finding | [CF-05](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-05); EP-01/04, UP-03, SF-03 |
| Finding Type | Established direction; unestablished capability boundary |
| Current Status | Genuine pre-existing direction Supported; achieved runtime neutrality Unsupported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; ECOS/GOV readers |
| Destination Release | pre-1.0 claim qualification; 1.x scoped reassessment; post-1.0 independent-evidence horizon |
| Consumption Stage | Neutrality claim opening and evaluation |
| Constitutional Domain | Runtime substitution and applicable conformance |
| Description | Portable groundwork does not demonstrate a complete independently supplied execution chain |
| Why It Matters | Neither "neutrality achieved" nor "never designed" preserves the accepted finding |
| Potential Repository Areas | [A01 execution boundary](EVIDENCE-DISPOSITION-CATALOGUE.md#a01---architectural-identity-and-the-execution-boundary), [A05 interchange](EVIDENCE-DISPOSITION-CATALOGUE.md#a05---interchange-ingress-and-continuation) |
| Potential ADR Areas | [0078](../../docs/adr/0078-effective-ir-v2.md), [0100](../../docs/adr/ADR-0100-architectural-identity-model.md); potential substitution-scope clarification |
| Potential Runtime Areas | [bootstrap](../../chord/bootstrap/run_chord.py), plan/context/loop and adapters |
| Potential Governance Areas | [A15 applicable proof scope](EVIDENCE-DISPOSITION-CATALOGUE.md#a15---claim-indexed-proof-consumption) |
| Potential Tests | [plan tests](../../tests/unit/test_executable_plan_builder_x541b.py) as baseline only; future actual independent comparisons |
| Potential Evidence Requirements | Applicable PO-10 through PO-21; independent production and complete declared observables |
| Dependencies | ED-06/07/08/09/10/11/13/24/26 |
| Blocking Status | Mandatory Review Constraint, TOC-RC-02, when neutrality is asserted |
| Disposition Rationale | RC consumes the claim boundary; post-1.0 records evidence distance, not a promise |
| Future Tranche Candidates | RC-T* substitution comparison, suggestion only |

## ED-06

| Field | Record |
|---|---|
| Concern ID | ED-06 |
| Title | Locate the complete supplied execution substrate |
| Source Finding | [CF-06](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-06); EP-05, UP-02, SU-03, SF-03 |
| Finding Type | Established implementation boundary; future conformance concern |
| Current Status | Python-supplied retained chain Supported; independent complete replacement Unsupported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer |
| Destination Release | pre-1.0 boundary consumption; 1.x scope review; post-1.0 independent execution horizon |
| Consumption Stage | Comparison-subject and interchange definition |
| Constitutional Domain | Execution substrate and runtime substitution |
| Description | IR/AST derivation, context, state, adapters, outcomes and replay exceed loop/IR serialization |
| Why It Matters | A comparison can inherit hidden Python behaviour outside its declared loop |
| Potential Repository Areas | [A01](EVIDENCE-DISPOSITION-CATALOGUE.md#a01---architectural-identity-and-the-execution-boundary), [A05](EVIDENCE-DISPOSITION-CATALOGUE.md#a05---interchange-ingress-and-continuation) |
| Potential ADR Areas | [0078](../../docs/adr/0078-effective-ir-v2.md) with retirement context; potential independent-ingress scope |
| Potential Runtime Areas | [context builder](../../chorais/runtime/context_builder.py), [runtime classes](../../chorais/runtime/runtime_classes.py), loop |
| Potential Governance Areas | Claim applicability and hidden dependency disclosure, ED-24 |
| Potential Tests | [plan builder](../../tests/unit/test_executable_plan_builder_x541b.py); independent continuation cases only if later produced |
| Potential Evidence Requirements | PO-04/05/10/11; actual independent input-to-outcome path |
| Dependencies | ED-07/08/24/26; ST-02/03 |
| Blocking Status | Mandatory Opening Constraint, TOC-RC-01, for independent conformance scope |
| Disposition Rationale | Concrete runtime/ingress targets support RC consumption without creating another runtime |
| Future Tranche Candidates | RC-T* boundary and continuation comparison, suggestion only |

## ED-07

| Field | Record |
|---|---|
| Concern ID | ED-07 |
| Title | Preserve canonical portability without inflating interchange proof |
| Source Finding | [CF-07](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-07); EP-06, UP-02, SU-03, SF-03 |
| Finding Type | Bounded established seam; compatibility uncertainty |
| Current Status | Reconstruction/local projection Supported; complete independent ingress/continuation Unsupported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; ECOS reader |
| Destination Release | pre-1.0 seam documentation; 1.x compatibility consumption; post-1.0 independent proof horizon |
| Consumption Stage | Ingress/schema and continuation review |
| Constitutional Domain | Representation, executable carriage and compatibility |
| Description | Diagnostic reflection, canonical data, provenance and executable objects are distinct carriers |
| Why It Matters | A JSON round-trip or frozen API cannot stand in for complete runnable interchange |
| Potential Repository Areas | [A05 canonical and context paths](EVIDENCE-DISPOSITION-CATALOGUE.md#a05---interchange-ingress-and-continuation) |
| Potential ADR Areas | [0078](../../docs/adr/0078-effective-ir-v2.md); potential complete interchange/version target only |
| Potential Runtime Areas | [canonical scena](../../chorais/scena/canonical.py), [IR raising](../../chord/ir/raising.py) |
| Potential Governance Areas | Permitted claim scope and applicable local freeze contract |
| Potential Tests | [API freeze](../../tests/unit/test_runtime_api_freeze_x141.py), [plan construction](../../tests/unit/test_executable_plan_builder_x541b.py) |
| Potential Evidence Requirements | PO-04/05/10/11; admitted input/version and complete observable trace |
| Dependencies | ED-06/24/26; SU-03/ST-03 |
| Blocking Status | Mandatory Review Constraint, TOC-RC-02, for portable/neutral execution claims |
| Disposition Rationale | Reuse real seams while retaining their non-transfer boundaries |
| Future Tranche Candidates | RC-T* schema/continuation evidence, suggestion only |

## ED-08

| Field | Record |
|---|---|
| Concern ID | ED-08 |
| Title | Retain scalar and operator meaning boundaries |
| Source Finding | [CF-08](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-08); EP-05, UP-08, SU-05, SF-06 |
| Finding Type | Implementation-defined behaviour; open normative composition |
| Current Status | Material Python choices Supported; complete universal composition uncertain |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; GOV meaning reader |
| Destination Release | pre-1.0 applicable-meaning consumption; 1.x changed-operator review |
| Consumption Stage | Input/operator/comparator review |
| Constitutional Domain | Scalar, regex, rendering and extension semantics |
| Description | Exercised Python convenience is neither universal law nor unconstrained detail |
| Why It Matters | Independent matching can copy a discrepancy or compare inadmissible helper inputs |
| Potential Repository Areas | [A03 scalar/query paths](EVIDENCE-DISPOSITION-CATALOGUE.md#a03---scalars-expressions-and-query-composition) |
| Potential ADR Areas | [0106](../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md), bound semantic annex; possible scoped operator interpretation |
| Potential Runtime Areas | [predicate evaluator](../../chorais/runtime/predicate_evaluator.py), [filter evaluator](../../chord/ir/filter_evaluator.py) |
| Potential Governance Areas | Applicable meaning clarification, not automatic promotion of implementation |
| Potential Tests | [predicate tests](../../tests/unit/test_predicate_evaluator_x543b.py), [query unit tests](../../tests/unit/test_hitl_3_batch_m_s6_renderer_query_unit.py) |
| Potential Evidence Requirements | PO-04/06/19/20; admitted scalar/operator/byte domains and justified exclusions |
| Dependencies | ED-03/09/18/24/26; ST-06 |
| Blocking Status | Mandatory Review Constraint, TOC-RC-03, for scalar/equality claims |
| Disposition Rationale | RC needs comparison meaning; GOV consumption does not resolve it here |
| Future Tranche Candidates | RC-T* scalar comparison; GOV-T* scoped interpretation, suggestions only |

## ED-09

| Field | Record |
|---|---|
| Concern ID | ED-09 |
| Title | Declare determinism and equality domains explicitly |
| Source Finding | [CF-09](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-09); EP-07, UP-06/08, SU-02/05, SF-06 |
| Finding Type | Established domain separation; unclosed aggregate relation |
| Current Status | Scoped ordering/time/hash rules Supported; universal equality target Unsupported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; GOV reader |
| Destination Release | pre-1.0 comparator consumption; 1.x scoped comparisons; post-1.0 independent composition horizon |
| Consumption Stage | Equality definition and claim evaluation |
| Constitutional Domain | Determinism, normalization and required observables |
| Description | Raw audit, normalized replay, CIR, state projection and approval are different comparisons |
| Why It Matters | Shared hashes or omitted fields cannot prove whole-execution equivalence |
| Potential Repository Areas | [A06 deterministic domains](EVIDENCE-DISPOSITION-CATALOGUE.md#a06---determinism-and-equality) |
| Potential ADR Areas | [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md), [0106](../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md); aggregate target held ED-26 |
| Potential Runtime Areas | [state transition](../../chorais/runtime/state_transition.py), [replay contract](../../chorais/runtime/replay_contract.py) |
| Potential Governance Areas | Required equalities and permitted differences, not universal byte unification |
| Potential Tests | [state digest](../../tests/unit/test_state_transition_digest.py), [communication goldens](../../tests/golden/test_sutarti_communication_golden.py) |
| Potential Evidence Requirements | PO-06/11/14/19/20; required difference detection and comparator scope |
| Dependencies | ED-08/10/12/24/26; ST-02/06 |
| Blocking Status | Mandatory Review Constraint, TOC-RC-03, for deterministic equivalence |
| Disposition Rationale | Domain-specific RC consumption retains legitimate differences rather than inventing one codec |
| Future Tranche Candidates | RC-T* comparator/aggregate evidence, suggestion only |

## ED-10

| Field | Record |
|---|---|
| Concern ID | ED-10 |
| Title | Preserve identity role, seed and version scope |
| Source Finding | [CF-10](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-10); EP-07, UP-06, SU-05, SF-06 |
| Finding Type | Established layered identity; unestablished complete equivalence |
| Current Status | Distinct identity forms Supported; complete independent composition Unsupported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; ECOS/GOV readers |
| Destination Release | pre-1.0 identity-scope consumption; 1.x role/version review; post-1.0 independent composition horizon |
| Consumption Stage | Identity input definition and comparison |
| Constitutional Domain | Participant, invocation, execution, message and provenance identity |
| Description | Byte/seed/namespace/version inputs matter beyond a shared UUID or hash algorithm |
| Why It Matters | Legitimate local identity differences must not be mistaken for divergence |
| Potential Repository Areas | [A07 identity derivation](EVIDENCE-DISPOSITION-CATALOGUE.md#a07---layered-identity) |
| Potential ADR Areas | [0100](../../docs/adr/ADR-0100-architectural-identity-model.md), [0101](../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md); source-unclosed seed composition |
| Potential Runtime Areas | [execution identity](../../chorais/natos/execution_identity.py), [core identity](../../chorais/core_identity.py), admissibility |
| Potential Governance Areas | Role-specific identity/authority bindings and frozen evidence |
| Potential Tests | [delegation identity](../../tests/unit/test_hitl_3_batch_m_s4_determinism_identity_unit.py), [identity replay](../../tests/runtime_validation/test_identity_replay_x596.py) |
| Potential Evidence Requirements | PO-20/21 and applicable PO-10/22; exact input and allowed-difference relations |
| Dependencies | ED-09/13/15/24; ST-07 |
| Blocking Status | Mandatory Review Constraint, TOC-RC-03, when identity equivalence is asserted |
| Disposition Rationale | RC comparison and ECOS participation share evidence without sharing one identity authority |
| Future Tranche Candidates | RC-T* identity evidence; ECOS-T* admission consumption, suggestions only |

## ED-11

| Field | Record |
|---|---|
| Concern ID | ED-11 |
| Title | Carry original replay inputs and frozen findings |
| Source Finding | [CF-11](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-11); EP-03/08, UP-04, SU-04, SF-02/07 |
| Finding Type | Existing constitutional obligation; incomplete independent proof |
| Current Status | Reconstruction/frozen-input obligations Supported; complete independent package Unsupported |
| Primary Category | GOV |
| Destination Programme | GOV suggested consumer; RC reader |
| Destination Release | pre-1.0 input-scope consumption; 1.x replay review; post-1.0 independent replay horizon |
| Consumption Stage | Replay/governance opening scope and review |
| Constitutional Domain | Recorded decision inputs, immutable provenance and reconstructability |
| Description | Replay consumes original material and frozen consumed findings, not fresh substituted observations |
| Why It Matters | A reproducible decision needs the inputs actually used |
| Potential Repository Areas | [A08 replay](EVIDENCE-DISPOSITION-CATALOGUE.md#a08---replay-reconstruction-addressing-and-commitment), [A09 evaluators](EVIDENCE-DISPOSITION-CATALOGUE.md#a09---governance-evaluation-and-frozen-evidence) |
| Potential ADR Areas | [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md), [0105](../../docs/adr/ADR-0105-provenance-trust-integrity.md); retrieval relation only if commissioned |
| Potential Runtime Areas | [replay harness](../../chorais/runtime/replay_harness.py), [provenance chain](../../chorais/runtime/provenance_chain.py) |
| Potential Governance Areas | Consumed trust/integrity, unknown representation, historical causality |
| Potential Tests | [harness cases](../../tests/runtime_validation/test_replay_harness_x593.py), [governance goldens](../../tests/golden/governance/) |
| Potential Evidence Requirements | PO-05/12/15; original-input retrieval and causal lineage; PO-10 when independence claimed |
| Dependencies | ED-12/13/24; ST-04/05, ME-03 |
| Blocking Status | Mandatory Opening Constraint, TOC-GOV-01, when replay/governance behaviour changes |
| Disposition Rationale | GOV consumes obligations; RC consumes the corresponding proof boundary |
| Future Tranche Candidates | GOV-T* frozen-input consumption; RC-T* replay evidence, suggestions only |

## ED-12

| Field | Record |
|---|---|
| Concern ID | ED-12 |
| Title | Separate replay lookup, commitment, comparison and approval |
| Source Finding | [CF-12](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-12); EP-07/08, UP-04, SU-04, SF-07 |
| Finding Type | Established comparison boundary; future governance/replay concern |
| Current Status | Projected address/commitment limits Supported; full equivalence or collision claim Unsupported |
| Primary Category | GOV |
| Destination Programme | GOV suggested consumer; RC reader |
| Destination Release | pre-1.0 claim qualification; 1.x replay changes; post-1.0 independent replay horizon |
| Consumption Stage | Replay addressing/comparator review |
| Constitutional Domain | Content addressing, provenance and approval semantics |
| Description | Policy-distinct inputs may share a projected key; approval may coexist with non-equivalence |
| Why It Matters | A lookup key or confidence decision is not a commitment to all required fields |
| Potential Repository Areas | [A08 address/commitment surfaces](EVIDENCE-DISPOSITION-CATALOGUE.md#a08---replay-reconstruction-addressing-and-commitment) |
| Potential ADR Areas | [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md), [0105](../../docs/adr/ADR-0105-provenance-trust-integrity.md); possible scoped commitment interpretation |
| Potential Runtime Areas | [ReplayArtifactRegistry](../../chorais/runtime/replay_harness.py), [ReplayResult/hash functions](../../chorais/runtime/replay_contract.py) |
| Potential Governance Areas | Admissibility approval versus required equivalence; immutable provenance scope |
| Potential Tests | [replay harness](../../tests/runtime_validation/test_replay_harness_x593.py), [engine tests](../../tests/unit/test_runtime_replay_engine_x8133.py) |
| Potential Evidence Requirements | PO-13/14/20; full addressed/material/compared-field trace and required-difference tests |
| Dependencies | ED-09/11/13/24; ST-05 |
| Blocking Status | Mandatory Review Constraint, TOC-GOV-02, for replay equivalence |
| Disposition Rationale | Consume the exact accepted omission witness without relabelling it a cryptographic collision |
| Future Tranche Candidates | GOV-T* replay meaning; RC-T* commitment comparisons, suggestions only |

## ED-13

| Field | Record |
|---|---|
| Concern ID | ED-13 |
| Title | Preserve complete governance inputs and lifetime |
| Source Finding | [CF-13](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-13); EP-08, UP-05, SU-04, SF-07 |
| Finding Type | Established local mechanisms; Inferred complete-input comparison premise |
| Current Status | Local fixed-input goldens Supported; independent complete evaluator equivalence Unsupported |
| Primary Category | GOV |
| Destination Programme | GOV suggested consumer; RC reader |
| Destination Release | pre-1.0 policy/input consumption; 1.x evaluator review; post-1.0 independent evaluator horizon |
| Consumption Stage | Governance opening, outcome/lifetime comparison |
| Constitutional Domain | Policy, context, backend, history, epochs and authority consequences |
| Description | Foundation rules do not make organisation policies or live observations identical |
| Why It Matters | Fresh engines and advanced engines do not necessarily have equal complete inputs |
| Potential Repository Areas | [A09 evaluator/governor chain](EVIDENCE-DISPOSITION-CATALOGUE.md#a09---governance-evaluation-and-frozen-evidence) |
| Potential ADR Areas | [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md), [0105](../../docs/adr/ADR-0105-provenance-trust-integrity.md); unresolved lifetime relation |
| Potential Runtime Areas | [admissibility](../../chorais/runtime/admissibility.py), [pipeline](../../chorais/execution/evaluators/pipeline.py), [governor](../../chorais/execution/governor/runtime.py) |
| Potential Governance Areas | Frozen findings, policy/backend identity, denial/escalation and lifetime |
| Potential Tests | [governance goldens](../../tests/golden/governance/), [replay fixture consumers](../../tests/runtime_validation/test_replay_harness_x593.py) |
| Potential Evidence Requirements | PO-15/16/17/18/21; complete related inputs/outcomes; independent production when claimed |
| Dependencies | ED-10/11/12/24; ST-04, ME-03 |
| Blocking Status | Mandatory Opening Constraint, TOC-GOV-01; review additionally TOC-GOV-02 |
| Disposition Rationale | GOV and RC consume related evidence without demanding identical live-policy judgements |
| Future Tranche Candidates | GOV-T* evaluator inputs; RC-T* independent comparison, suggestions only |

## ED-14

| Field | Record |
|---|---|
| Concern ID | ED-14 |
| Title | Distinguish provider diversity from host-runtime substitution |
| Source Finding | [CF-14](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-14); EP-09, SF-08 |
| Finding Type | Established provider seam; unsupported stronger substitution inference |
| Current Status | Capability/binding/service seams Supported; host-neutrality inference Unsupported |
| Primary Category | ECOS |
| Destination Programme | ECOS suggested consumer; RC/DX readers |
| Destination Release | pre-1.0 integration/explanation; 1.x provider participation review |
| Consumption Stage | Provider integration scope and evidence review |
| Constitutional Domain | Provider selection, host invocation and external response |
| Description | Deterministic binding does not guarantee deterministic external output or a replacement host |
| Why It Matters | Real service diversity is useful but answers a different claim |
| Potential Repository Areas | [A10 provider substrate](EVIDENCE-DISPOSITION-CATALOGUE.md#a10---provider-and-engine-boundaries) |
| Potential ADR Areas | [EBA-P](../../docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md), [0101](../../docs/adr/ADR-0101-plugin-distribution-manifest-identity.md), [0102](../../docs/adr/ADR-0102-capability-trait-architecture.md) |
| Potential Runtime Areas | [binding](../../chorais/runtime/provider_binding_v1.py), [delegated execution](../../chorais/runtime/delegated_provider.py), provider runtime |
| Potential Governance Areas | Host-owned routing, admission and authored governance carriage |
| Potential Tests | [real-wired provider transport](../../tests/unit/test_ecosd5_provider_transport_real_wired.py), [binding cases](../../tests/fastlane/test_provider_binding_fastlane_x13.py) |
| Potential Evidence Requirements | Selected candidate, exact binding, invocation path and attributed external result; no newest-semver inference from lexical ordering |
| Dependencies | ED-02/03/05/15 |
| Blocking Status | Mandatory Review Constraint, TOC-ECOS-02, for integration/interoperability claims |
| Disposition Rationale | ECOS consumes actual participation seams without claiming foreign execution proof |
| Future Tranche Candidates | ECOS-T* provider participation; RC-T* boundary evidence, suggestions only |

## ED-15

| Field | Record |
|---|---|
| Concern ID | ED-15 |
| Title | Carry heterogeneous federation proof boundaries |
| Source Finding | [CF-15](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-15); EP-09, UP-07, SU-07, SF-08 |
| Finding Type | Established federation seams; unestablished joint capability |
| Current Status | Real/local/simulated seams Supported; heterogeneous governed outcomes/recovery Unsupported |
| Primary Category | ECOS |
| Destination Programme | ECOS suggested consumer; RC/GOV readers; POST-1.0 evidence-horizon view |
| Destination Release | pre-1.0 boundary qualification; 1.x seam review; post-1.0 joint execution evidence horizon |
| Consumption Stage | Participation/admission opening and joint-claim evaluation |
| Constitutional Domain | Federation, authority, causal execution and recovery |
| Description | Signed messages, topology labels or service crossings do not prove joint received-IR execution |
| Why It Matters | Communication evidence and governed heterogeneous outcome evidence are different populations |
| Potential Repository Areas | [A11 federation/distributed targets](EVIDENCE-DISPOSITION-CATALOGUE.md#a11---federation-and-distributed-participation) |
| Potential ADR Areas | [0103](../../docs/adr/ADR-0103-resource-architecture.md), [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md), [0105](../../docs/adr/ADR-0105-provenance-trust-integrity.md); unclosed joint target |
| Potential Runtime Areas | [federation evaluator](../../chorais/execution/evaluators/federation.py), [Sutarti transport](../../sutarti/engine/communication/transport.py), distributed service |
| Potential Governance Areas | Participant admission, frozen observations, authority and permitted recovery outcomes |
| Potential Tests | [communication goldens](../../tests/golden/test_sutarti_communication_golden.py), [federation evaluator](../../tests/unit/test_federation_evaluator_x82f.py) |
| Potential Evidence Requirements | PO-10/22/23/24 plus applicable execution/governance/replay/identity relations; actual causal participants |
| Dependencies | ED-05/06/09/10/11/13/24/26; ST-08, ME-05 |
| Blocking Status | Mandatory Opening Constraint, TOC-ECOS-01; joint claims reviewed under TOC-ECOS-02 |
| Disposition Rationale | ECOS is a participation reader, not assigned owner of independent-runtime production |
| Future Tranche Candidates | ECOS-T* participation evidence; RC-T* joint comparison; GOV-T* authority scope, suggestions only |

## ED-16

| Field | Record |
|---|---|
| Concern ID | ED-16 |
| Title | Reuse bounded Python comparison targets without grade transfer |
| Source Finding | [CF-16](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-16); EP-10, SF-04/11 |
| Finding Type | Partially established composite reference position |
| Current Status | Five B6 Ready targets Supported; not the same population as five B7 Sufficient uses |
| Primary Category | RC |
| Destination Programme | RC suggested consumer |
| Destination Release | pre-1.0 scoped comparison consumption; 1.x re-evaluation for changed scope/version |
| Consumption Stage | Reference target selection and evidence review |
| Constitutional Domain | Bounded reference evidence and sufficiency |
| Description | State projection, fallback UUID, ASCII binding, CIR and replay primitives retain their exact scopes |
| Why It Matters | A useful local target must not be inflated into whole-role readiness |
| Potential Repository Areas | [A06 comparisons](EVIDENCE-DISPOSITION-CATALOGUE.md#a06---determinism-and-equality), [A15 proof populations](EVIDENCE-DISPOSITION-CATALOGUE.md#a15---claim-indexed-proof-consumption) |
| Potential ADR Areas | [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md), [0100](../../docs/adr/ADR-0100-architectural-identity-model.md); no new designation ADR presumed |
| Potential Runtime Areas | [state transition](../../chorais/runtime/state_transition.py), binding, canonical and replay surfaces |
| Potential Governance Areas | Separate Ready/Sufficient/claim/authority decisions |
| Potential Tests | [state digest](../../tests/unit/test_state_transition_digest.py), [binding fastlane](../../tests/fastlane/test_provider_binding_fastlane_x13.py), replay cases |
| Potential Evidence Requirements | Identify actual B6 target/B7 use and justified applicability; retain fallback-UUID versus selected-validation difference |
| Dependencies | ED-09/10/12/17/24/25 |
| Blocking Status | Mandatory Review Constraint, TOC-RC-04, for reference/sufficiency claims |
| Disposition Rationale | Reuse bounded targets while preserving the original population identities |
| Future Tranche Candidates | RC-T* bounded comparison consumption, suggestion only |

## ED-17

| Field | Record |
|---|---|
| Concern ID | ED-17 |
| Title | Separate reference candidate, readiness and designation |
| Source Finding | [CF-17](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-17); EP-10, UP-01, SU-01/06, SF-04 |
| Finding Type | Unestablished whole-role readiness; established authority boundary |
| Current Status | Candidate prerequisite Supported; five Ready/36 Partial/six Not Ready/four Undefined retained; designation Unsupported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; GOV reader; meaning held ED-25 |
| Destination Release | pre-1.0 candidate/claim assessment only; 1.x future evidence consumption, no designation date |
| Consumption Stage | Reference-role opening and designation-support evaluation |
| Constitutional Domain | Constitutional reference scope and authority |
| Description | Necessity of a stable Python comparison substrate neither establishes stability nor designates it |
| Why It Matters | Technical sufficiency support and a designation act must remain separate |
| Potential Repository Areas | [A12 candidate/stability targets](EVIDENCE-DISPOSITION-CATALOGUE.md#a12---stability-validation-and-release-facing-evidence), [A15](EVIDENCE-DISPOSITION-CATALOGUE.md#a15---claim-indexed-proof-consumption) |
| Potential ADR Areas | [0078](../../docs/adr/0078-effective-ir-v2.md), existing runtime contracts; complete role interpretation held ED-25 |
| Potential Runtime Areas | [API manifest](../../chorais/runtime/api_freeze_manifest.json), full applicable bootstrap/plan/loop chain |
| Potential Governance Areas | Claim applicability, discrepancy treatment and separate designation authority |
| Potential Tests | [API freeze](../../tests/unit/test_runtime_api_freeze_x141.py); applicable behavioural/stability evidence, not shape alone |
| Potential Evidence Requirements | PO-01 through PO-09 and applicable domain dependencies; ME-06 joined package; no universal other-language prerequisite |
| Dependencies | ED-04/16/18/19/24/25/26 |
| Blocking Status | Mandatory Opening Constraint, TOC-RC-05, for a reference-role claim; evaluation under TOC-RC-04 |
| Disposition Rationale | RC can assess scoped evidence while unresolved complete-role meaning remains unallocated |
| Future Tranche Candidates | RC-T* reference-support evidence; GOV-T* authority consumption, suggestions only |

## ED-18

| Field | Record |
|---|---|
| Concern ID | ED-18 |
| Title | Retain discrepancy and failed collection in later comparisons |
| Source Finding | [CF-18](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-18); EP-11, UP-09, SF-05 |
| Finding Type | Accepted counterevidence; implementation/evidence boundary |
| Current Status | Historical constructed never/always plan discrepancy and 189 passes plus two collection errors Supported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; GOV reader for normative disagreement |
| Destination Release | pre-1.0 evidence assessment; 1.x re-consumption with any superseding evidence |
| Consumption Stage | Behavioural comparison and closure-claim review |
| Constitutional Domain | Constitutional agreement versus reference matching |
| Description | Accepted adverse observations cannot be cancelled by positive target counts |
| Why It Matters | Matching a reference discrepancy is not proof of conformity |
| Potential Repository Areas | [A04 semantic chain](EVIDENCE-DISPOSITION-CATALOGUE.md#a04---normative-semantics-and-retirement-context), [A12 validation](EVIDENCE-DISPOSITION-CATALOGUE.md#a12---stability-validation-and-release-facing-evidence) |
| Potential ADR Areas | [0094](../../docs/adr/ADR-0094-unified-stage-action-semantic-contract.md) through bound annex; no law change to bless a discrepancy |
| Potential Runtime Areas | [ExecutablePlanBuilder](../../chorais/runtime/executable_plan.py), PredicateIR construction |
| Potential Governance Areas | Applicable normative target and authorised discrepancy disposition |
| Potential Tests | [plan-builder suite](../../tests/unit/test_executable_plan_builder_x541b.py); B6's exact uncollected suites only under a later commission |
| Potential Evidence Requirements | PO-03/08/09; exact command/exit/collection record; distinguish constructed input from authored grammar/full execution |
| Dependencies | ED-04/08/17/19/24 |
| Blocking Status | Mandatory Closure Constraint, TOC-RC-06, when a closure asserts corresponding compliance |
| Disposition Rationale | Preserve counterevidence, not a new repair task or current test-health verdict |
| Future Tranche Candidates | RC-T* discrepancy evidence consumption, suggestion only |

## ED-19

| Field | Record |
|---|---|
| Concern ID | ED-19 |
| Title | Attribute stability evidence to actual subjects and environments |
| Source Finding | [CF-19](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-19); EP-11, UP-09, SU-06, SF-05 |
| Finding Type | Established attribution boundary; unestablished general stability |
| Current Status | Local revisions/goldens Supported; full temporal/multi-environment stability Unsupported |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; DX reader for workflow explanation |
| Destination Release | pre-1.0 attributed evidence consumption; 1.x declared-scope reassessment; independent populations may extend post-1.0 |
| Consumption Stage | Validation provenance and release-claim review |
| Constitutional Domain | Stability, reproducibility and admissible evidence |
| Description | Platform labels and repeated calls are not executed interpreter/OS substitutions |
| Why It Matters | Evidence must fit the actual breadth of a stability claim |
| Potential Repository Areas | [A12 workflows/manifests/harness](EVIDENCE-DISPOSITION-CATALOGUE.md#a12---stability-validation-and-release-facing-evidence) |
| Potential ADR Areas | [runtime contract suite ADR](../../docs/adr/0071-runtime-contract-suite.md); no new environment-count rule |
| Potential Runtime Areas | [API manifest](../../chorais/runtime/api_freeze_manifest.json), package and dependency attribution |
| Potential Governance Areas | Historical result preservation and scoped release authority |
| Potential Tests | [freeze tests](../../tests/unit/test_runtime_api_freeze_x141.py), actual later command/environment populations |
| Potential Evidence Requirements | PO-02/07/08/09; relevant actual versions/platforms/lifetimes; failures and collection totals retained |
| Dependencies | ED-17/18/24; ME-01 |
| Blocking Status | Mandatory Closure Constraint, TOC-RC-06, for stability/validation claims |
| Disposition Rationale | RC consumes attributable results without creating CI changes or release gates |
| Future Tranche Candidates | RC-T* stability evidence; DX-T* reproducible workflow explanation, suggestions only |

## ED-20

| Field | Record |
|---|---|
| Concern ID | ED-20 |
| Title | Consume audience-specific explanation evidence |
| Source Finding | [CF-20](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-20); EP-12, UP-10, SU-09, SF-09 |
| Finding Type | Established documentation finding; unestablished comprehension outcome |
| Current Status | Thirteen profiles: three Good/seven Partial/three Weak; actual comprehension Unsupported |
| Primary Category | DX |
| Destination Programme | DX suggested consumer; GOV/ECOS explanatory readers |
| Destination Release | pre-1.0 audience entry review; 1.x role/workflow consumption |
| Consumption Stage | Documentation/audience claim review |
| Constitutional Domain | Explainability, analytical Shared Understanding and claim boundaries |
| Description | Rubric scores describe repository explanation, not people or runtime correctness |
| Why It Matters | A polished narrative cannot validate author productivity or constitutional compliance |
| Potential Repository Areas | [A13 developer/contributor/tooling routes](EVIDENCE-DISPOSITION-CATALOGUE.md#a13---developer-and-audience-routes) |
| Potential ADR Areas | [0061](../../docs/adr/0061-docs-index-refinement.md), [0062](../../docs/adr/0062-ide-vscode.md), [0063](../../docs/adr/0063-ide-zed.md); no new record class |
| Potential Runtime Areas | [bootstrap](../../chord/bootstrap/run_chord.py) and diagnostic/CLI surfaces as explanation targets only |
| Potential Governance Areas | Distinguish analytical explanations from normative records |
| Potential Tests | [example tests](../../tests/examples/); later consented task-based observation if commissioned |
| Potential Evidence Requirements | Original role rubric and source lineage; actual corresponding user evidence for comprehension claims |
| Dependencies | ED-01/21/22/28 |
| Blocking Status | Mandatory Review Constraint, TOC-DX-02, if audience outcome claims are made |
| Disposition Rationale | DX consumes useful explanation evidence without assigning authoring or user-research work |
| Future Tranche Candidates | DX-T* audience/workflow consumption, suggestion only |

## ED-21

| Field | Record |
|---|---|
| Concern ID | ED-21 |
| Title | Keep adoption and operational outcomes distinct from repository breadth |
| Source Finding | [CF-21](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-21); EP-12, UP-10, SU-09, SF-09 |
| Finding Type | Unestablished external outcome; supported evidence boundary |
| Current Status | Adoption/customer/enterprise/production outcomes Unsupported, not universally absent |
| Primary Category | DX |
| Destination Programme | DX suggested consumer; ECOS reader; POST-1.0 operational-evidence horizon |
| Destination Release | pre-1.0 claim qualification; 1.x scoped user evidence; post-1.0 substantial operational proof horizon |
| Consumption Stage | External-value/deployment/operations claim evaluation |
| Constitutional Domain | Evidence scope and external outcome attribution |
| Description | Catalogues, local observability and scenarios are not measured adoption or production SRE results |
| Why It Matters | Internal implementation evidence cannot answer external outcome questions |
| Potential Repository Areas | [A13 author/blueprint routes](EVIDENCE-DISPOSITION-CATALOGUE.md#a13---developer-and-audience-routes), [deployment surfaces](../../chorais/deployment/) |
| Potential ADR Areas | [0064 blueprints](../../docs/adr/0064-blueprints.md), [0064 ecosystem](../../docs/adr/0064-ecosystem-blueprints.md); candidate claim-scope clarification only |
| Potential Runtime Areas | [observability](../../chorais/observability/), deployment as future observation surfaces, not production proof |
| Potential Governance Areas | Evidence consent/scope and valid claim authority; no commercial commitments |
| Potential Tests | [examples](../../tests/examples/); real scoped adoption/deployment observations are separate evidence |
| Potential Evidence Requirements | Corresponding actual practitioner/customer/deployment/operational records, not proxy counts or scenarios |
| Dependencies | ED-01/14/20/24 |
| Blocking Status | Mandatory Review Constraint, TOC-DX-02, for external-outcome claims |
| Disposition Rationale | DX/ECOS are readers; release windows neither predict customers nor commission deployment |
| Future Tranche Candidates | DX-T* external-claim evidence; ECOS-T* participation consumption, suggestions only |

## ED-22

| Field | Record |
|---|---|
| Concern ID | ED-22 |
| Title | Preserve bounded authority and historical continuity |
| Source Finding | [CF-22](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-22); EP-13, UP-12, SU-08, SF-02/10 |
| Finding Type | Established historical boundary; open constitutional procedure question |
| Current Status | Substantial authority/handoffs Supported; universal procedure/exhaustive consistency Unsupported |
| Primary Category | GOV |
| Destination Programme | GOV suggested consumer; DX and historical FM-M4 context readers |
| Destination Release | pre-1.0 authority consumption; 1.x changed-record interpretation |
| Consumption Stage | Opening authority/context review |
| Constitutional Domain | Precedence, chronology, record class and succession |
| Description | Preserve overlapping ADR-0064 records, conditioned authority and activity-state discrepancy |
| Why It Matters | An index or synthesis cannot silently decide precedence between same-level records |
| Potential Repository Areas | [A14 authority/history locators](EVIDENCE-DISPOSITION-CATALOGUE.md#a14---authority-history-and-unresolved-meaning) |
| Potential ADR Areas | [ADR directory](../../docs/adr/), separate 0064 records; permitted procedure interpretation held ED-27 |
| Potential Runtime Areas | [evaluator pipeline](../../chorais/execution/evaluators/pipeline.py) is a consumer, not constitutional succession authority |
| Potential Governance Areas | Historical source rank, recorded authority and contradictory activity context |
| Potential Tests | Documentary lineage/record-class checks; no runtime test decides authority conflict |
| Potential Evidence Requirements | Attributed authority chain with explicit unresolved conflict; no invented acceptance/closure acts |
| Dependencies | ED-23/27; existing closure act |
| Blocking Status | Mandatory Opening Constraint, TOC-GOV-03, if authority/record interpretation changes |
| Disposition Rationale | GOV can consume known context; ED-27 retains unallocated universal-procedure meaning |
| Future Tranche Candidates | GOV-T* authority context, suggestion only |

## ED-23

| Field | Record |
|---|---|
| Concern ID | ED-23 |
| Title | Preserve existing concern routes without inventing ownership |
| Source Finding | [CF-23](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-23); EP-13, UP-12, SU-10, SF-10 |
| Finding Type | Established programme/authority boundary |
| Current Status | Existing contexts/routes Supported; new assignments/mandates Unsupported |
| Primary Category | GOV |
| Destination Programme | GOV suggested reader; ECOS/DX/RC readers, FM-M4 context only |
| Destination Release | pre-1.0 consumption; 1.x re-consumption on proposed allocation |
| Consumption Stage | Opening inherited-concern review |
| Constitutional Domain | Concern disposition versus ownership/execution authority |
| Description | Known assigned work is not newly unowned because another review mentions it |
| Why It Matters | Consumer labels must not overwrite accepted routes or claim accepted transfers |
| Potential Repository Areas | [A14 inherited registers and ECOS state](EVIDENCE-DISPOSITION-CATALOGUE.md#a14---authority-history-and-unresolved-meaning) |
| Potential ADR Areas | [B1 conditional ADR candidates](../../docs/audit/architectural-evidence-review-2026/ADR-DISCOVERY.md); no new commission from repetition |
| Potential Runtime Areas | [registry/discovery](../../chorais/execution/discovery.py) only if a future authorised scope selects it |
| Potential Governance Areas | Original concern/consumer records and source-explicit routed/deferred states |
| Potential Tests | Documentary source-route comparison, not code execution |
| Potential Evidence Requirements | Existing destination evidence or explicit unknown; new authority for any actual transfer |
| Dependencies | ED-22/27/28; source B1-B3 concern scope |
| Blocking Status | Mandatory Opening Constraint, TOC-GOV-03, for inherited allocation consumption |
| Disposition Rationale | Future records remain guidance; historical consumer context is not rewritten as ownership |
| Future Tranche Candidates | GOV-T* inherited-context consumption; programme-specific T* readers, suggestions only |

## ED-24

| Field | Record |
|---|---|
| Concern ID | ED-24 |
| Title | Consume the complete claim-indexed sufficiency model |
| Source Finding | [CF-24](../../docs/audit/strategic-constitutional-synthesis-review-2026/CONSOLIDATED-CONSTITUTIONAL-FINDINGS.md#cf-24); EP-14, UP-02/03/12, SU-06, SF-11/12 |
| Finding Type | Supported model existence; Inferred sufficiency relationships |
| Current Status | 32 populations/24 PO/eight ES domains retained; no complete ES domain Sufficient |
| Primary Category | RC |
| Destination Programme | RC suggested consumer; GOV/ECOS/DX claim readers |
| Destination Release | pre-1.0 claim assessment; 1.x renewed evidence; post-1.0 independent/federated scope where asserted |
| Consumption Stage | Claim opening, evaluation and closure assertion |
| Constitutional Domain | Authority, meaning, inputs, comparator, coverage and decision separation |
| Description | Evidence existence, adequacy, valid claim and authority decision are distinct |
| Why It Matters | Counts, signatures or accumulated reports cannot replace a justified claim argument |
| Potential Repository Areas | [A15 complete proof containers](EVIDENCE-DISPOSITION-CATALOGUE.md#a15---claim-indexed-proof-consumption) and applicable A01-A14 targets |
| Potential ADR Areas | [B5 authority map](../../docs/audit/constitutional-execution-and-conformance-review-2026/CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md#2-authority-and-evidence-map); no new PO law |
| Potential Runtime Areas | [bootstrap](../../chord/bootstrap/run_chord.py), [replay engine](../../chorais/execution/replay_engine.py), applicable declared subject |
| Potential Governance Areas | Separate sufficient-support assessment and designation/certification/release act |
| Potential Tests | Applicable [unit](../../tests/unit/), [golden](../../tests/golden/) and independent populations, with exact execution provenance |
| Potential Evidence Requirements | All PO-01 through PO-24 retained by [source register](../../docs/audit/constitutional-evidence-sufficiency-review-2026/CONSTITUTIONAL-EVIDENCE-SUFFICIENCY-CATALOGUE.md#3-proof-obligation-register); applicability justified; all ST/ME/AB preserved |
| Dependencies | ED-04/18/19/25/26; domain concerns as applicable; no universal fixed proof method |
| Blocking Status | Mandatory Review Constraint, TOC-RC-04; independent claims TOC-RC-01/02; closure TOC-RC-06 |
| Disposition Rationale | Shared proof consumption prevents both silent exclusions and universal overrequirements |
| Future Tranche Candidates | RC-T* claim-indexed evidence; GOV-T* authority consumption, suggestions only |

## ED-25

| Field | Record |
|---|---|
| Concern ID | ED-25 |
| Title | Hold complete reference-role applicability meaning |
| Source Finding | [SU-01 and UP-01](../../docs/audit/strategic-constitutional-synthesis-review-2026/UNESTABLISHED-POSITION-REVIEW.md); CF-17/24, SF-04 |
| Finding Type | Open constitutional meaning question |
| Current Status | Supported uncertainty boundary; complete role/applicability target unestablished |
| Primary Category | UNESTABLISHED |
| Destination Programme | UNESTABLISHED; no valid allocated programme; RC/GOV interested readers only |
| Destination Release | Unestablished; no valid release destination while meaning is materially unresolved |
| Consumption Stage | Before an unqualified reference-role assertion is evaluated |
| Constitutional Domain | Reference role, applicability and authority |
| Description | Existing candidate evidence does not settle the complete operative role |
| Why It Matters | Extra tests cannot define what a designation would claim |
| Potential Repository Areas | [A15 role/proof sources](EVIDENCE-DISPOSITION-CATALOGUE.md#a15---claim-indexed-proof-consumption), [A12 candidate surfaces](EVIDENCE-DISPOSITION-CATALOGUE.md#a12---stability-validation-and-release-facing-evidence) |
| Potential ADR Areas | Applicable [0078](../../docs/adr/0078-effective-ir-v2.md)/local contracts; potential role clarification, no ADR commissioned |
| Potential Runtime Areas | [API manifest](../../chorais/runtime/api_freeze_manifest.json) is candidate context, not a complete role definition |
| Potential Governance Areas | Permitted scope interpretation and separate designation authority |
| Potential Tests | No test alone resolves role meaning; subsequent applicable behavioural/stability tests |
| Potential Evidence Requirements | ST-01/RF source scope, permitted interpretation or accurately bounded claim; then applicable ME-06 evidence |
| Dependencies | ED-17/24; authority for any actual meaning decision |
| Blocking Status | Mandatory Opening Constraint, TOC-HOLD-01, only for the corresponding complete claim |
| Disposition Rationale | Holding is not rejection or a new programme assignment |
| Future Tranche Candidates | None allocated; RC-T*/GOV-T* consumption suggestions after separate scope authority |

## ED-26

| Field | Record |
|---|---|
| Concern ID | ED-26 |
| Title | Hold unclosed aggregate execution equality meaning |
| Source Finding | [SU-02 and UP-08](../../docs/audit/strategic-constitutional-synthesis-review-2026/UNESTABLISHED-POSITION-REVIEW.md); CF-09/24, SF-06 |
| Finding Type | Open constitutional comparison-target question |
| Current Status | Supported uncertainty; complete aggregate relation not established |
| Primary Category | UNESTABLISHED |
| Destination Programme | UNESTABLISHED; no valid allocated programme; RC/GOV interested readers only |
| Destination Release | Unestablished; no valid release destination for unresolved aggregate meaning |
| Consumption Stage | Before whole-execution equivalence scope is claimed |
| Constitutional Domain | Full output/state/effect/termination/diagnostic equality |
| Description | Legitimate local comparators do not define a universal aggregate target |
| Why It Matters | Two implementations can agree only on an omitted projection |
| Potential Repository Areas | [A06 comparison targets](EVIDENCE-DISPOSITION-CATALOGUE.md#a06---determinism-and-equality), [A15 ST-02/ME-04](EVIDENCE-DISPOSITION-CATALOGUE.md#a15---claim-indexed-proof-consumption) |
| Potential ADR Areas | [0096](../../docs/adr/ADR-0096-deterministic-selection-identity-freeze.md), [0106](../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md); possible scoped aggregate interpretation |
| Potential Runtime Areas | [RuntimeState carriers](../../chorais/runtime/runtime_classes.py), [state transition](../../chorais/runtime/state_transition.py), result/effect boundaries |
| Potential Governance Areas | Required observables and permitted differences under applicable authority |
| Potential Tests | [state digest cases](../../tests/unit/test_state_transition_digest.py) expose a bounded projection, not the missing full target |
| Potential Evidence Requirements | ST-02/PO-06/11; permitted target interpretation or bounded claim, then actual aggregate comparisons |
| Dependencies | ED-09/24; applicability/authority, not universally one codec |
| Blocking Status | Mandatory Review Constraint, TOC-HOLD-01, for complete aggregate claims only |
| Disposition Rationale | Keep undefined aggregate meaning visible rather than assign codec implementation |
| Future Tranche Candidates | None allocated; RC-T*/GOV-T* readers after separately authorised scope |

## ED-27

| Field | Record |
|---|---|
| Concern ID | ED-27 |
| Title | Hold universal authority-conflict and succession meaning |
| Source Finding | [SU-08 and UP-11](../../docs/audit/strategic-constitutional-synthesis-review-2026/UNESTABLISHED-POSITION-REVIEW.md); CF-22, SF-10 |
| Finding Type | Open constitutional authority question |
| Current Status | Supported boundary; universal conflict/succession/exception procedures unestablished |
| Primary Category | UNESTABLISHED |
| Destination Programme | UNESTABLISHED; GOV interested reader, not newly allocated owner |
| Destination Release | Unestablished; authority meaning is not a release deliverable |
| Consumption Stage | Before relying on an asserted universal authority procedure |
| Constitutional Domain | Same-level conflict, handoff, exception and succession |
| Description | Substantial recorded authority does not prove complete general procedures |
| Why It Matters | Execution determinism cannot determine which constitutional source governs |
| Potential Repository Areas | [A14 chronology and record classes](EVIDENCE-DISPOSITION-CATALOGUE.md#a14---authority-history-and-unresolved-meaning) |
| Potential ADR Areas | [ADR estate](../../docs/adr/) and ratification records; possible procedure question, not an enacted arbiter |
| Potential Runtime Areas | [governance evaluator pipeline](../../chorais/execution/evaluators/pipeline.py) only as potential consumer of a later authorised rule |
| Potential Governance Areas | Source precedence, activity-state discrepancy, same-level conflict and authority grant |
| Potential Tests | Documentary consistency/lineage checks; no runtime experiment decides constitutional meaning |
| Potential Evidence Requirements | Source-explicit procedure or permitted authority clarification with unresolved scope preserved |
| Dependencies | ED-22/23; no implied decision from this commission |
| Blocking Status | Mandatory Opening Constraint, TOC-HOLD-01, if a proposed scope relies on the unresolved procedure |
| Disposition Rationale | GOV relevance does not establish a valid current execution destination |
| Future Tranche Candidates | None allocated; GOV-T* interpretive consumption suggestion only |

## ED-28

| Field | Record |
|---|---|
| Concern ID | ED-28 |
| Title | Hold reserved taxonomy, product and distributed composition meaning |
| Source Finding | [SU-10, SU-09 and UP-11](../../docs/audit/strategic-constitutional-synthesis-review-2026/UNESTABLISHED-POSITION-REVIEW.md); CF-01/03/23, SF-10 |
| Finding Type | Open architectural/constitutional composition question |
| Current Status | Source-reserved product/category/result/query/version/multi-family meanings remain unresolved |
| Primary Category | UNESTABLISHED |
| Destination Programme | UNESTABLISHED; ECOS/GOV/DX interested readers, no accepted allocation |
| Destination Release | Unestablished; no valid release destination for the unresolved target |
| Consumption Stage | Before relying on definitive taxonomy or distributed composition |
| Constitutional Domain | Architectural identity, registry outcomes and query/compatibility composition |
| Description | Existing vocabulary and known routes do not decide reserved complete meanings |
| Why It Matters | Treating a likely consumer as owner would bypass the recorded unknowns |
| Potential Repository Areas | [A02 registry](EVIDENCE-DISPOSITION-CATALOGUE.md#a02---registry-participation-and-resolution), [A03 query](EVIDENCE-DISPOSITION-CATALOGUE.md#a03---scalars-expressions-and-query-composition), [A13 explanation](EVIDENCE-DISPOSITION-CATALOGUE.md#a13---developer-and-audience-routes) |
| Potential ADR Areas | [0097](../../docs/adr/ADR-0097-registryhub-architectural-role.md), [0104](../../docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md), [0106](../../docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md); only source-conditional candidates |
| Potential Runtime Areas | [hub](../../chorais/execution/hub.py), [query integration](../../cognition/query/query_runtime_integration.py), registry/domain consumers |
| Potential Governance Areas | Reserved decision boundaries and existing explicit routes, not new ownership |
| Potential Tests | [query cases](../../tests/unit/test_hitl_3_batch_m_s6_renderer_query_unit.py), documentary taxonomy trace after permitted scope clarification |
| Potential Evidence Requirements | Source-specific interpretation and existing route evidence; distinguish separately conditional syntax from implementation obligations |
| Dependencies | ED-01/02/03/22/23; original B1 questions retain their distinct meanings |
| Blocking Status | Mandatory Review Constraint, TOC-HOLD-01, only for claims relying on these unclosed targets |
| Disposition Rationale | Holding prevents speculative allocation while retaining ECOS/GOV/DX consumption visibility |
| Future Tranche Candidates | None allocated; ECOS-T*/GOV-T*/DX-T* reader suggestions only |

## ED-29

| Field | Record |
|---|---|
| Concern ID | ED-29 |
| Title | Registry Family Federation Model |
| Retirement Note | AD-PRR-01-01 §4 (2026-11-25): future-concern status retired; FFM-05 locality, FFM-03 advertisement and federated responsibilities explained by adopted Registry Architecture doctrine (FED-4, DIS-5, AD-1, FED-1); FFM-01/02 governance and lifecycle, FFM-06 sub-lattice and FFM-07 flattening residue transfers to Families ADR scope (ADR-FAM-01, ADR-FAM-02). The concern document (linked below) is a historical source and is not edited |
| Source Finding | PSU-005 Governance And Core Boundary; ECOS-F pre-concern analyses ([concern document](ED-29-registry-family-federation-model.md)) — outside the CF/EP/UP/SU/SF lineage; see the concern document's Placement Note |
| Finding Type | Open ecosystem registry federation question |
| Current Status | RETIRED — SUBSTANTIALLY EXPLAINED (authority AD-PRR-01-01 §4, 2026-11-25; evidence: PRR-01 findings §12 and Stream B, `.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md`; replacement destination: Families ADR scope, ADR-FAM-01/ADR-FAM-02 per ARM-01). Recorded future update per README change rule 5 |
| Primary Category | ECOS |
| Destination Programme | ECOS-F Part Two suggested consumer; no assignment |
| Destination Release | Unassigned; not scheduled work |
| Consumption Stage | Before designing cross-system registry federation or family participation |
| Constitutional Domain | Registry ownership, federation, locality and governance boundaries |
| Description | RegistryHub evolves toward a reusable registry-entrypoint implementation inside independently owned Registry Families; the long-term federation model is unresolved |
| Why It Matters | Cross-system discovery, exchange and registry governance depend on a resolved federation model |
| Potential Repository Areas | [Concern document](ED-29-registry-family-federation-model.md); [ECOS-F platform-decision analyses](../history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/) |
| Potential ADR Areas | Families ADR scope per AD-PRR-01-01 and ARM-01: ADR-FAM-01 Family Governance; ADR-FAM-02 Family Federation (Wave 3). Previously: future ADR work only if separately commissioned by the ECOS-F Architecture Authority |
| Potential Runtime Areas | Registry/entrypoint surfaces only as potential consumers of later authorised work |
| Potential Governance Areas | Registry family governance boundaries; no new ownership created by registration |
| Potential Tests | None allocated |
| Potential Evidence Requirements | PRR-01 findings §12 disposition table; AD-PRR-01-01 §4; adopted doctrine FED-1/FED-4/DIS-5/AD-1/TM-1/FM-7 |
| Dependencies | F10-OQ1, F10-FC8, F11-FC12, F10-FC3 (ECOS-F concern space, recorded in `../history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/`); supplements them, does not replace them |
| Blocking Status | Informational Constraint; no execution block |
| Disposition Rationale | Retired by AD-PRR-01-01 §4 (2026-11-25) following PRR-01 findings §12: substantially explained by the completed Registry Architecture; open residue (family governance/lifecycle, sub-lattice specifics, flattening, FFM-08 mechanics) carries into Families ADR scope. Historical finding unchanged |

## ED-30

| Field | Record |
|---|---|
| Concern ID | ED-30 |
| Title | Registry Identity, Addressability And Resolution Semantics |
| Retirement Note | AD-PRR-01-01 §5 (2026-11-25): future-concern status retired; the Identifier/Locator/Discovery Expression boundary is resolved in substance by adopted doctrine (registry identity grammar `namespace/name@version`, locator discipline, INV-4, DIS-6/DIS-8); KQ-05 identity stability, RIA-10 reference churn repair and contextual-resolution scope transfer to Identity, Addressability and Resolution ADR scope. The concern document (linked below) is a historical source and is not edited |
| Source Finding | Registry Identity, Addressability And Resolution Semantics Pre-Future Concern Analysis; subsequent Platform Shared Understanding work ([concern document](ED-30-registry-identity-addressability-resolution-semantics.md)) — outside the CF/EP/UP/SU/SF lineage; see the concern document's Placement Note |
| Finding Type | Open registry identity, addressability and resolution question |
| Current Status | RETIRED — PARTIALLY RESOLVED (authority AD-PRR-01-01 §5, 2026-11-25; evidence: PRR-01 findings §13 and Stream I, `.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md`; replacement destination: Identity ADR, Addressability ADR and Resolution ADR scope, ADR-ID-01/ADR-ADDR-01/ADR-RES-01 per ARM-01). Recorded future update per README change rule 5 |
| Primary Category | ECOS |
| Destination Programme | ECOS-F Part Two suggested consumer; no assignment |
| Destination Release | Unassigned; not scheduled work |
| Consumption Stage | Before designing registry federation, cross-family references or identity resolution |
| Constitutional Domain | Registry identity, addressability, resolution semantics and reference integrity |
| Description | The boundary between Identifier, Locator and Discovery Expression is unresolved; registry-family emergence exposes unresolved concern space on identity ownership, addressability and resolution distinct from federation (ED-29) |
| Why It Matters | Cross-family references, exchange (F11-FC12) and discovery depend on stable identity, addressability and resolution semantics |
| Potential Repository Areas | [Concern document](ED-30-registry-identity-addressability-resolution-semantics.md); [ECOS-F platform-decision analyses](../history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/) |
| Potential ADR Areas | ADR scope per AD-PRR-01-01 and ARM-01: ADR-ID-01 Registry Identity; ADR-ADDR-01 Registry Addressability; ADR-RES-01 Registry Resolution (all Wave 1). Previously: future ADR work only if separately commissioned by the ECOS-F Architecture Authority |
| Potential Runtime Areas | Registry/resolution surfaces only as potential consumers of later authorised work |
| Potential Governance Areas | Registry taxonomy and identity governance boundaries; no new ownership created by registration |
| Potential Tests | None allocated |
| Potential Evidence Requirements | PRR-01 findings §13 disposition table; AD-PRR-01-01 §5; adopted doctrine (identity grammar, locator discipline, INV-4, DIS-8, RL-M, FED-4) |
| Dependencies | ED-29, F10-OQ1, F10-FC8, F11-FC12 (ECOS-F concern space, recorded in `../history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/`); supplements them, does not replace or supersede them |
| Blocking Status | Informational Constraint; no execution block |
| Disposition Rationale | Retired by AD-PRR-01-01 §5 (2026-11-25) following PRR-01 findings §13: partially resolved — concept boundary embodied in substance by adopted doctrine; KQ-05, RIA-10 and contextual-resolution scope carry into Identity/Addressability/Resolution ADR scope. Historical finding unchanged |

## ED-31

| Field | Record |
|---|---|
| Concern ID | ED-31 |
| Title | Stimulus Surface, Reinforcement And Memory Telemetry |
| Source Finding | Authority Directive — Register ED-31 (2026-11-16) following PSU-008 evidence analysis ([concern document](ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md)) — outside the CF/EP/UP/SU/SF lineage; see the concern document's Placement Note |
| Finding Type | Observed architectural gap — conceptual home for interaction/behavioural signals |
| Current Status | FUTURE CONCERN — Unresolved, Not Scheduled |
| Primary Category | ECOS |
| Destination Programme | ECOS-F Part Two suggested consumer; no assignment |
| Destination Release | Unassigned; not scheduled work |
| Consumption Stage | Before designing any signal, telemetry, reinforcement or lifecycle-input mechanism spanning grades |
| Constitutional Domain | Behavioural signals, usage telemetry, reinforcement and stimulus conceptual ownership |
| Description | Interaction-influenced characteristics (confidence, trust, priority, decay, corroboration, challenge, review, maturity) evolve through signals with no unified conceptual home; signals exist only as grade-local inputs (placement evidence, decay indicators, relationship evidence, ranking surfaces); whether a unified Stimulus Surface is required is the recorded open question |
| Why It Matters | Any future confidence, decay, materialisation or maturity mechanism depends on a resolved stimulus concept; ratified boundaries (ADR-0128 no-tenth-surface, ADR-0131/0138 source-anchoring) already constrain the answer space |
| Potential Repository Areas | [Concern document](ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md); [ECOS-F shared-understanding models](../history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/) |
| Potential ADR Areas | Future ADR work only if separately commissioned by the ECOS-F Architecture Authority |
| Potential Runtime Areas | Observation/telemetry surfaces only as potential consumers of later authorised work |
| Potential Governance Areas | No new governance; stimulus signals must not confer authority; review/authorisation remains Governance-owned |
| Potential Tests | None allocated |
| Potential Evidence Requirements | Trigger-condition assessment and corpus-composition verification per the concern document (§6 evidence review, §7 ownership analysis) |
| Dependencies | F9-FC5, F5-FC1, F5-OQ5, F6-FC7, F12-FC1, F8-FC2, F8-FC6, DA-FC1, GC-01; F10-FC2/FC3/FC4 preserved; supplements them, does not replace or supersede them |
| Blocking Status | Informational Constraint; no execution block |
| Disposition Rationale | Registered for future pickup; records the stimulus-classification question without answering it |
| Future Tranche Candidates | None allocated |

## ED-32

| Field | Record |
|---|---|
| Concern ID | ED-32 |
| Title | Chorais And Lattice Event Model Consolidation |
| Source Finding | Authority Directive — Register ED-32 (2026-11-18) following IA-06 Stimulus Surface Contract implementation-architecture work ([concern document](ED-32-chorais-and-lattice-event-model-consolidation.md)) — outside the CF/EP/UP/SU/SF lineage; see the concern document's Placement Note |
| Finding Type | Open event-model convergence question — relationship between Lattice Stimulus Events and Chorais Execution Events undetermined |
| Current Status | FUTURE CONCERN — Unresolved, Not Scheduled |
| Primary Category | ECOS |
| Destination Programme | Cross-part suggested consumer (ECOS-F Part Two and Chorais execution surfaces); no assignment |
| Destination Release | Unassigned; not scheduled work |
| Consumption Stage | After implementation experience exists for IA-06 Stimulus Surface and the currently planned Chorais execution/event system |
| Constitutional Domain | Event architecture, observation models, execution eventing and subsystem autonomy boundaries |
| Description | Lattice introduces IA-06 Stimulus Events as an immutable observation model (usage, understanding telemetry, aggregation, evolution-policy inputs); Chorais already possesses execution-oriented event concepts through Scena execution, workflow orchestration, runtime behaviour and platform event processing; whether these are different views of one architectural concept or fundamentally different event families is undetermined — current evidence is insufficient to warrant convergence |
| Why It Matters | A potential future ECOS-F Event Contract would affect ownership boundaries, subsystem autonomy, Scena execution and Governance eventing; IA-06 §12.2 explicitly places platform-wide event convergence outside IA-06 scope, so any convergence determination requires separate authority and evidence |
| Potential Repository Areas | [Concern document](ED-32-chorais-and-lattice-event-model-consolidation.md); [IA-06 Stimulus Surface Contract](../history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-06-stimulus-surface-contract.md); [ECOS-F implementation-architecture](../history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/) |
| Potential ADR Areas | Future ADR work only if separately commissioned by the ECOS-F Architecture Authority |
| Potential Runtime Areas | Event/observation and execution surfaces only as potential consumers of later authorised work |
| Potential Governance Areas | No new governance; no ownership boundary affected by registration; convergence effects on ownership boundaries and Governance eventing remain the recorded Research Questions (RQ-4, RQ-7) |
| Potential Tests | None allocated |
| Potential Evidence Requirements | Implementation experience for IA-06 Stimulus Surface and the currently planned Chorais execution/event system, per the concern document's Recommended Trigger |
| Dependencies | ED-31 (supplements, does not replace or supersede); IA-06 Stimulus Surface Contract; Chorais execution model surfaces (`.fugue/codebase-guide.md`); ED-29/ED-30 RegistryHub evolution cited as analogy only — must not be used as proof of convergence |
| Blocking Status | Informational Constraint; no execution block |
| Disposition Rationale | Registered for future pickup; records the event-model convergence question without answering it; no assumption of convergence and no changes to IA-06 or existing Chorais execution models |
| Future Tranche Candidates | None allocated |

## ED-33

| Field | Record |
|---|---|
| Concern ID | ED-33 |
| Title | Registry Precedence-Overlay Reconciliation (AP-M / INV-2) |
| Retirement Note | AD-ADR-RES-02-SUBMISSION-01 §17 (2026-11-25): ED-33 DISCHARGED — the reconciliation ordered by AD-PRR-01-01 §8 is performed by ADR-0154 (Resolution Overlay Reconciliation / Declaration Admission Governance), promoted from CAND-0154; OB-1..OB-10 dispositioned with no silent migration; the reconciliation outcome is governed doctrine and deferred implementation-alignment items (OB-2 ordering alignment, OB-4 rename, OB-7 retirement, test rework) remain future authority work. The register entry is a historical record and is not edited beyond this retirement note |
| Source Finding | Authority determination AD-PRR-01-01 §8 (2026-11-25), commissioning a future reconciliation activity; conflict recorded in [PRR-01 findings](../history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md) §5 A-4 — evidence verified at `ECOS-F/platform-decisions/registryhub-topology-node-vs-implementation-analysis-2026-11.md` L192-194 |
| Finding Type | Commissioned reconciliation activity — recorded unresolved conflict between RegistryHub precedence-overlay resolution mechanics and adopted Registry Architecture doctrine |
| Current Status | RETIRED — DISCHARGED (authority AD-ADR-RES-02-SUBMISSION-01 §17, 2026-11-25; evidence: CAND-0154 discovery/analysis packages, `.fugue/work/adr-candidates/`; destination: ADR-0154 Resolution Overlay Reconciliation, `docs/adr/ADR-0154-resolution-overlay-reconciliation.md`). Recorded future update per README change rule 5 |
| Primary Category | ECOS |
| Destination Programme | REGISTRY-ARCHITECTURE Architecture Adoption phase or successor; no assignment |
| Destination Release | Unassigned; not scheduled work |
| Consumption Stage | Before any RegistryHub migration that realigns resolution mechanics toward AP-M / INV-2 (PRR-01 Stream E condition) |
| Constitutional Domain | Declared-state exercise semantics (AP-M); exercise-chain integrity and failure posture (INV-2, OC-01B, FR-CAN-1); resolution mechanics |
| Description | The RegistryHub precedence-overlay chain — runtime_hub > workspace_overlay > scena_overlay > plugin_override > loader_discovery > stdlib_default, a governed coercion funnel terminating in hub construction — stands unreconciled against AP-M (declarations are exercised) and INV-2 (seven-gate chain; failures are conditions, not records; fail-closed). AD-PRR-01-01 §8 determines that reconciliation requires an explicit authority act; no silent migration permitted |
| Why It Matters | Chorais/RegistryHub migration readiness (PRR-01 Stream E recommendation) is conditional on this reconciliation; proceeding silently would violate the adopted failure doctrine and the Authority's explicit prohibition |
| Potential Repository Areas | RegistryHub registry/resolution surfaces; [PRR-01 findings](../history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md) |
| Potential ADR Areas | Resolution ADR scope (ADR-RES-01, Wave 1) is the natural home; the reconciliation may be executed within or alongside it per authority direction |
| Potential Runtime Areas | RegistryHub resolution/precedence surfaces only as consumers of later authorised work |
| Potential Governance Areas | Explicit authority reconciliation required; no silent migration (AD-PRR-01-01 §8) |
| Potential Tests | `test_registry_precedence_overlay_contract_x64.py` and related overlay/precedence tests encode current mechanics (per PRR-01 Stream E — inference from test names; bodies unread) and are expected to require rework when the reconciliation lands |
| Potential Evidence Requirements | The recorded conflict in PRR-01 findings §5 A-4; RegistryHub resolution mechanics evidence; INV-2 gate semantics |
| Dependencies | AP-M, INV-2, OC-01B, FR-CAN-1, INV-4; AD-PRR-01-01; supplements them, does not replace or supersede them |
| Blocking Status | Informational Constraint with explicit migration gate — migration realignment must not proceed silently ahead of the authority reconciliation |
| Disposition Rationale | Commissioned by AD-PRR-01-01 §8 as an explicit reconciliation activity; performed by ADR-0154 (CAND-0154) under the commissioned Discover → Analyse → Draft sequence and DISCHARGED by AD-ADR-RES-02-SUBMISSION-01 §17 upon adoption of O-RES2-A Reconciliation By Reclassification; the register entry records the commission and its discharge, does not itself perform the reconciliation |
| Future Tranche Candidates | None allocated |

## ED-34

| Field | Record |
|---|---|
| Concern ID | ED-34 |
| Title | Confidence Recommendation Carriage Hardening (Synthesis Understanding Formation) |
| Source Finding | Authority direction (2026-12-11) during the `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04` follow-up field-completeness audit over the `WSG-D04-Evidence-Dereference/` corpus ([concern document](ED-34-confidence-recommendation-carriage-hardening.md)) — outside the CF/EP/UP/SU/SF lineage; see the concern document's Placement Note |
| Finding Type | Provider-contract/schema hardening family — three enhancements (ECH-01..03) identified by evidence audit; one negative determination recorded |
| Current Status | FUTURE CONCERN — Unresolved, Not Scheduled. Negative determination of record: `confidence_recommendations` deliberately NOT made a required provider field (recommendation-never-decision posture ACM-3/ACM-5; no-fabrication discipline RAT-SUN-F4; 99/100 accepted live captures omit the field) |
| Primary Category | ECOS |
| Destination Programme | RC suggested consumer (Reference Conformance consumption lens — provider-contract/schema hardening); POST-1.0 evidence-horizon view (declared-confidence corpus expansion) |
| Destination Release | pre-1.0 optional hardening under the RC lens if independently authorised; ECH-02 corpus expansion is a post-1.0-scale evidence horizon |
| Consumption Stage | Before any change to the formation request envelope or provider schema, and before any declared-confidence corpus work |
| Constitutional Domain | Confidence recommendation carriage; provider-request explicitness; two-tier replay visibility (Tier R1 deterministic, Tier R2 witnessed-request); recommendation-never-decision posture |
| Description | Three hardening enhancements: ECH-01 declare the confidence posture (Absent/Declared) in the materialised provider-request instruction envelope (currently journal-side disclosure only) so posture is explicit and request-identity-visible under both replay tiers; ECH-02 a declared-confidence fixture exercising the optional `producer_confidence_recommendation` per-proposal locus (used 0 times in 100 live captures — corpus exercises only the Absent posture); ECH-03 enum-constrain the confidence `recommendation` value vocabulary, contingent on ECH-02 |
| Why It Matters | The ratified ownership model makes confidence a recommendation, never a decision; strengthening the recommendation's carriage and visibility must not harden into mandatory fabrication — the recorded negative determination preserves the honest-absence posture while the enhancements improve explicitness and conformance |
| Potential Repository Areas | [Concern document](ED-34-confidence-recommendation-carriage-hardening.md); lattice formation surfaces (`cmd/lattice/synthesis.go`, `cmd/lrv/provider_llm.go`, `internal/generation/`) as potential consumers of later authorised work |
| Potential ADR Areas | Future ADR work only if separately commissioned; no subject reserved |
| Potential Runtime Areas | Provider-request envelope and schema construction only as consumers of later authorised work |
| Potential Governance Areas | No new governance; confidence recommendations remain advisory inputs to Governance admissibility evaluation and confer no authority |
| Potential Tests | Declared-confidence fixture corpus (ECH-02) as a future validation-corpus extension; evidence-ordinal range refusal (DG-09) already verified in place |
| Potential Evidence Requirements | The Implementation-04 field-completeness audit observations (100/100 required-field completeness; uniform record shapes; Absent-posture-only corpus); Design-04 ratified Minimum Useful Context and Two-Tier Replay doctrine |
| Dependencies | ACM-3/ACM-5; RAT-SUN-F4; DP-1/DP-2/DP-3 (Design-04); D04-A4 provider determinism declaration; supplements them, does not replace or supersede them |
| Blocking Status | Informational Constraint; no execution block; non-blocking for the pending Implementation-04 disposition |
| Disposition Rationale | Registered for future pickup at the Authority's direction (2026-12-11); records the hardening family and the negative determination without executing either |
| Future Tranche Candidates | None allocated |
