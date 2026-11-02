# Replay and Governance Reference Readiness

## 1. Pass identity and equality boundary

Burn Batch 06, Pass 4; [shared evidence populations](README.md#evidence-populations).
Accepted [Batch 05 replay/governance findings](../constitutional-execution-and-conformance-review-2026/REPLAY-AND-GOVERNANCE-CONFORMANCE.md)
remain the constitutional/equality baseline, not a new test total.

Local codec equality, selected provenance-chain equality, replay approval,
evaluator decisions, raw audits and complete execution equivalence are distinct.
Fresh replay/identity/provenance and engine-matrix tests are useful bounded
evidence; none compares independently implemented evaluators.

## 2. Replay/Governance Reference Register

| ID | Scope | Readiness | Evidence | Basis | Remaining boundary |
|---|---|---|---|---|---|
| G-01 | Replay primitive/schema comparison | Ready | Supported | R-36; E-07/13 | Local codec only; complete execution/result equality excluded. |
| G-02 | Complete replay input retrieval | Not Ready | Supported | R-20/37; E-08/13 | Projected RGE key omits policy material and retrieves in-memory objects. |
| G-03 | Local context reconstruction/re-derivation | Partially Ready | Supported | R-14; E-08/09 | Selected fields reset; epochs/lifetime/backend and full candidates not independently closed. |
| G-04 | Selected provenance comparator | Partially Ready | Supported | E-07/09; R-46/49 | Scope is selected chains/outcome/hash composition, not all ReplayResult fields. |
| G-05 | Confidence/concurrency approval | Partially Ready | Supported | R-15/44; E-08/13 | Defined scoped approval is not strict full execution equivalence. |
| G-06 | Local governance matrix outputs | Partially Ready | Supported | E-10; R-18/19 | Current Python golden alignment, not an independent complete evaluator oracle. |
| G-07 | Equivalent complete evaluator inputs | Partially Ready | Inferred | I-01; R-26/48 | Necessary premise; complete capture and independent replay unestablished. |
| G-08 | Raw audit comparison without fixed lifetime | Not Ready | Supported | R-39; E-10/13/16 | History/time vary; raw changes do not prove normalized replay drift. |
| G-09 | Frozen consumed trust/integrity findings | Partially Ready | Supported | C-22; E-01/08/09 | Full capture of findings actually consumed remains insufficiently evidenced. |
| G-10 | Governance foundation versus policy | Partially Ready | Supported | C-21; E-01/10 | Different policies/fresh observations may legitimately yield different outcomes. |
| G-11 | Admission/resolution/dispatch separation | Partially Ready | Supported | C-18/19; E-01/06/10 | Local fixtures do not close every policy/candidate/backend/evaluator path. |
| G-12 | Complete independent evaluator transcript | Undefined | Unsupported | R-48; E-01/08/10 | Full authoritative input/output/lifetime package unestablished. |
| G-13 | Replay with equivalent outcome-affecting external results | Partially Ready | Inferred | I-04; R-29; E-06/08 | Simulation is not equivalent live provider execution. |
| G-14 | Complete replay/governance reference role | Undefined | Unsupported | R-47/48/49; E-01/08/09/10 | Useful scoped contracts do not establish the complete aggregate target. |

## 3. Actual replay input and commitment scopes

**Supported:** [ReplayContext](../../../chorais/runtime/replay_contract.py:192)
carries governance-IR/RGE hashes, identity, ceiling/scena snapshots, simulation
plan and schema. [ReplayResult](../../../chorais/runtime/replay_contract.py:214)
adds decisions, diagnostics, audit, overlay and outcome.
[ProvenanceBundle](../../../chorais/runtime/replay_contract.py:289)
carries selected identity/governance/operational/restart/lowering/provider
chains, outcome, confidence and schema.

[Hashing the bundle](../../../chorais/runtime/replay_contract.py:353) clears
`canon_confidence`. The bundle is not every ReplayResult audit/trace field.
Consequently identical provenance hashes do not directly certify identical
approval scores or all diagnostics/audits. The
[comparator](../../../chorais/runtime/provenance_chain.py:71) does real selected
comparisons; its successful tests must not be renamed full execution equality.

**Supported:** [Registry EffectiveIR lookup](../../../chorais/runtime/replay_harness.py:61)
stores `GovernanceEnvelopeIR`, not a complete independently executable IR.
[RGE address construction](../../../chorais/runtime/replay_harness.py:84)
commits runtime version, ceilings and provider capabilities, not every policy
input consumed by [admissibility](../../../chorais/runtime/admissibility.py).
The accepted [D06 witness](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes)
shows policy-distinct objects can share that address and later registration
can change the resolved object and strict-posture decision. This is input
omission, not a cryptographic collision. Full harness or foreign-runtime
divergence was not demonstrated.

## 4. Approval, policy and lifecycle

**Supported:** The [approval helper](../../../chorais/runtime/replay_harness.py:517)
rejects/escalates below the default 0.85 confidence threshold or for
non-equivalence with concurrency drift. A different non-equivalence can
coexist with approval. That bounded architectural regression bar is not
a newly defined universal certification threshold.

[Reconstruction](../../../chorais/runtime/replay_harness.py:529) clears
selection fields and initializes selected epochs/counters. This is genuine
re-derivation evidence but not proof the snapshot commits every prior input.
The [engine fixture](../../../tests/runtime_validation/fixtures/runtime_governance_x588.py:61)
explicitly supplies policy defaults, capabilities, overrides and audit input;
fixture reproducibility cannot be generalized to unspecified live state.

[ADR-0105's frozen consumed findings](../../adr/ADR-0105-provenance-trust-integrity.md:843)
are constitutionally significant. Fresh trust evaluation against changed live
observations and replay of an identical frozen finding are different tasks.
[Its foundation/policy boundary](../../adr/ADR-0105-provenance-trust-integrity.md:199)
does not require different organisations to make identical policy judgements.

## 5. What evidence bears on reference suitability

| Evidence category | Population already present | Unclosed sufficiency boundary |
|---|---|---|
| Versioned replay primitive inputs/bytes | Local codec and selected passing tests, G-01 | Complete independently retrieved executable/policy package, G-02/12. |
| Positive and negative replay comparisons | Selected identity/provenance tests, G-03/04 | All outcome/state/effect/evaluator fields and permitted differences, G-14. |
| Governance outputs for fixed inputs | Python golden matrix, G-06 | Complete policy/epoch/finding/history/backend input closure, G-07/12. |
| Consumed evidence and provenance | Written obligations and selected chains, G-09/10 | Full demonstration of frozen consumed trust/integrity and immutable history. |
| Independent reproduction | No performed independent evaluator run | Complete target plus independent evidence, not more repetitions of one auditor. |

**Inferred:** These categories describe evidence necessary to evaluate the
claimed scope; they do not create new schema requirements or implementation
assignments. Matching Python where Python does not preserve a constitutional
rule would not establish conformance.

**Unsupported:** Complete replay or governance reference readiness is established.
Useful bounded codec and fixture comparisons remain Supported.
