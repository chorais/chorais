# Execution Substrate Constitution Review

## 1. Review identity

| Field | Record |
|---|---|
| Review / pass | Burn Batch 05 / Pass 2 - Execution Substrate Assessment |
| Date / baseline | 2026-10-31 / `bdf56e96248d167532fd74fe7e13c08938b692e5`, inspected working tree |
| Inputs | [Pass 1 inventory](CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md), accepted Batch 04 and cited source/authority records |
| Status | Prepared evidence, not substrate approval, RC certification or architecture amendment |
| Activity | Boundary analysis; no new executor, experiments or technical test runs |

Supported / Inferred / Unsupported and constitutional classifications retain
their [Pass 1 meanings](CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md#classification-and-evidence-are-separate-axes).
The question is what makes a substrate assessable against the architecture,
not what language or object model it must use.

## 2. Actual retained boundary

**Supported by source and accepted evidence:**

```text
Chord source / Chord IR
  -> lowering and EffectiveIR construction
  -> EffectiveIR-to-ScenaAST bridge
  -> validation / expansion / CanonicalScena
  -> persona/runtime context + ExecutablePlan + RuntimeStep material
  -> DefaultRuntimeLoop
       -> stage execution
       -> predicate evaluation / transition routing
       -> tool / provider / memory / governance adapters
  -> RuntimeResult / trace / error / projected state / provenance
```

The [source bootstrap](../../../chord/bootstrap/run_chord.py),
[bridge](../../../chord/bootstrap/chord_to_scena.py),
[plan builder](../../../chorais/runtime/executable_plan.py:152) and
[loop protocol](../../../chorais/runtime/runtime_loop.py:142) are actual source
locations. They are not a newly executed end-to-end source run. The accepted
[Batch 04 substitutability assessment](../runtime-neutrality-and-mesh-federation-review-2026/RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md)
retains its ANTLR collection boundary and its separate isolated test results.

The loop accepts context, plan, state and steps. EffectiveIR is not directly
handed to a demonstrated language-independent runtime entrypoint. Canonical
JSON reconstruction is real, but it covers a different boundary from diagnostic
EffectiveIR reflection or complete executable ingress.

### Historical names versus operative obligations

[ADR-0078's companion ruling](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16)
retains ADR-0074 as historical/convergence authority, not operative execution
authority. The [retirement map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md)
records semantic/lowering/DefaultRuntimeLoop authority and assimilation of state,
error and recovery concepts. The bound annex's old v2 names are therefore not
evidence that a second live spine exists, nor instructions to restore retired
classes. Constitutional semantic rules and historical implementation names must
be read separately.

## 3. Substrate boundary register

SB rows map a real surface to both the observed dependency and the existing
constitutional constraint. Missing comparison closure is not a new defect
designation.

| ID | Surface and evidence | Actual substrate assumption | Constitutional reach / CB lineage | Evidential determination |
|---|---|---|---|---|
| SB-01 | [Chord semantic types](../../../chord/ir/types.py), [bootstrap bridge](../../../chord/bootstrap/chord_to_scena.py) | Typed ValueIR, references, nulls, resolved envelopes and bridge conversions precede execution. | CB-01/02/03/06/07/08: lossless or explicitly evidenced derivation. | Supported source boundary; complete independent ingress Unsupported. |
| SB-02 | [Canonical codec](../../../chorais/scena/canonicalisation/serialisation.py), [provenance](../../../chorais/scena/canonical.py) | Semantic canonical bytes and separate provenance are different carriers. | CB-06/07/08/34/51: no silent loss; semantic hashing and historical evidence are not identical scopes. | Supported codec/reconstruction; automatic full provenance carriage Unsupported. |
| SB-03 | [Plan builder](../../../chorais/runtime/executable_plan.py:152) | Consumes canonical scena, persona context, governance resolver and tool registry; validates entry/graph/policies. | CB-04/05/12/32: authored derivation, declared entry and policy separation. | Supported local construction; full foreign plan equivalence Unsupported. |
| SB-04 | [Context builder](../../../chorais/runtime/context_builder.py), [runtime classes](../../../chorais/runtime/runtime_classes.py) | Host defaults, initial counters, memory/output/locals and concrete Python constructors matter. | CB-09/10/32/39/47: logical/state rules exist without mandating Python dataclasses. | Supported named state; complete continuation and initial-state closure Unsupported. |
| SB-05 | [DefaultRuntimeLoop](../../../chorais/runtime/runtime_loop.py:179) | Sequencing derives from plan and configured router; steps carry observability material. | CB-03/05/12/32: explicit navigation is not implicit parallelism or step substitution. | Supported retained loop; notes alone do not prove enforcement on every path. |
| SB-06 | [Predicate evaluator](../../../chorais/runtime/predicate_evaluator.py:253), [filters](../../../chord/ir/filter_registry.py) | Equality, numeric conversion, filter dialect and arbitrary payload conversion are implementation-sensitive. | CB-03/25/30/31/42: closed operator families do not completely settle value semantics. | Supported local witnesses; constitutional primitive-value closure Ambiguous. |
| SB-07 | [Provider binding](../../../chorais/runtime/provider_binding_v1.py), [tool invoker](../../../chorais/runtime/tool_invoker.py) | Candidate metadata, hints, lexical comparison, service responses and callback behaviour matter. | CB-02/12/13/19/24/29/33/38: intent, deployment, selection and invocation are distinct. | Supported binding mechanics; same selected provider does not prove same response/effect. |
| SB-08 | [Admissibility](../../../chorais/runtime/admissibility.py), [governor](../../../chorais/execution/governor/runtime.py) | Requirements, RGE, identity, context, configured backend and engine history affect evaluation. | CB-18/20/21/22/26/39/48: decision inputs/evidence are consumed, not invented. | Supported local evaluation and broader input scope; independent evaluator equivalence Unsupported. |
| SB-09 | [State-transition fold](../../../chorais/runtime/state_transition.py), [result construction](../../../chorais/runtime/runtime_loop.py:734) | Recorded transitions fold into a projected snapshot beside accumulated outputs. | CB-08/09/10/49: canonical fold cannot be equated with all mutable execution state. | Supported bounded chain; full state/effect commitment Unsupported. |
| SB-10 | [Replay registry](../../../chorais/runtime/replay_harness.py:61), [codec](../../../chorais/runtime/replay_contract.py) | Governance objects are looked up by projected hashes; snapshots/simulations reconstruct context. | CB-14/15/20/22/36/37/44/48: frozen decision inputs and approval domains remain scoped. | Supported reconstruction; self-contained portable whole-program replay Unsupported. |
| SB-11 | [Error constructor](../../../chorais/runtime/runtime_classes.py), [error registry](../../../chorais/runtime/error_registry.py), [API freeze](../../runtime/api_freeze_contract.md) | Frozen Python exports, envelope fields and namespace subsets constrain this implementation. | CB-11/19/27/46: semantic failures are explicit; internal exception types need not be identical. | Supported local contract; universal diagnostic byte equivalence Ambiguous. |
| SB-12 | [Sutarti core](../../../sutarti/runtime/core.py), [communication verifier](../../../sutarti/engine/communication/verifier.py), [mesh assessment](../runtime-neutrality-and-mesh-federation-review-2026/MESH-FEDERATION-READINESS.md) | Presence, signatures, routing, claims, HTTP and execution are different surfaces. | CB-16/23/41/50: contract-shaped federation does not prove execution compatibility. | Supported seams; complete heterogeneous execution Unsupported. |

## 4. What constitutes a valid execution substrate?

The corpus does not provide one complete, versioned substrate-conformance
certificate or universally sufficient validity predicate.

Three distinct meanings can nevertheless be evidenced:

1. **Supported - valid local invocation:** the supplied loop accepts its
   plan/context/state/step inputs, with actual constructor and plan checks.
   This is a Python API boundary, not constitutional qualification.
2. **Supported - architectural constraints:** the bound semantic rules, lossless
   derivation, canonical error/state/identity, selection/freeze, explicit
   governance participation and replay inputs constrain execution. These
   obligations are not created by this review.
3. **Inferred - assessable independent substrate:** comparison would need a
   declared boundary, complete input meaning and explicit equality domain
   against those obligations. This is the evidence dependency of a conformance
   assertion, not a newly ratified validity rule.

Python object identity, exception classes, tuple/frozen-dataclass mechanisms,
loader/import machinery and process-local registries are actual dependencies
of the supplied implementation. [ADR-0100 amendment A4](../../adr/ADR-0100-architectural-identity-model.md#identity-participation-model)
precludes treating one implementation as the exclusive definition of identity
freeze. The [external-contract rule](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#63-sutarti-boundary-g5-resolves-o6)
similarly permits different internals, not different external semantics.

## 5. Execution invariants and implicit dependencies

| Invariant / dependency | Existing rule or local evidence | Unestablished comparison |
|---|---|---|
| Ordered derivation, valid entry and closed edge predicates | CB-03/04/05, plan checks and bound annex | A complete mapping proof for every current path and independent plan. |
| Logical clocks, nonnegative counters and explicit termination | [Runtime invariants](../../design/architecture/runtime_invariants.md), [trace schema](../../spec/runtime/runtime_trace_schema.json), CB-09 | Whether every counter, event and termination field participates in one authoritative equality relation. |
| Canonical state fold versus mutable state | CB-10 and SB-09 | Commitment to every memory delta, external effect and output, not only stage/counter projection. |
| Policy/context/environment completeness | SB-03/04/07/08 and CB-20/22 | Reconstructing host defaults, epochs, policy state and external decisions independently. |
| Immutable historical provenance | CB-51; separate provenance carriers | Portable availability of complete historical evidence, not rewriting it from current judgements. |
| Explicit failure and recovery semantics | CB-11/12/19/27 | Complete rejection/retry/compensation outcome vectors and diagnostic equivalence. |

**Supported:** the bootstrap's particular governed router/backend is material.
The accepted [CD-DR10](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#6-six-area-determination-register)
records backend/policy/history dependence. A generic default router, a permissive
backend or a fixture does not represent every governance path.

**Unsupported:** complete semantic closure follows from successful local
construction, API freeze or a trace that satisfies its JSON schema.

The [API freeze manifest](../../../chorais/runtime/api_freeze_manifest.json:2)
records `1.0.0-beta` as an API-surface version. It is not a reference-stability
designation or evidence that every execution-domain version is the same.
The [runtime contract-suite index](../../../ecosystem/runtime-contract-suite/README.md)
explicitly identifies an implementation scaffold. Its category coverage and
stated release-gate intent are not independently executed conformance results.

## 6. Python constitutional-reference readiness

The [accepted addendum BB4-AC-02](../runtime-neutrality-and-mesh-federation-review-2026/BURN-BATCH-04-AUTHORITY-ADDENDUM.md)
establishes the stable-reference prerequisite, not its satisfaction.

| ID | Question | Evidence currently available | Evidence boundary for a stronger reference claim |
|---|---|---|---|
| RR-01 | Is an executable substrate evidenced? | Supported: retained Python source and bounded local execution evidence in Batch 04. | No second evidenced runtime; no new complete source execution in this pass. |
| RR-02 | Is the comparison build completely identified? | Supported: reviewed HEAD and working-tree source locations. | A HEAD plus historical fixtures is not a released/stable RC artefact with complete environment and dependency identity. |
| RR-03 | Are constitutional rules distinguishable from source behaviour? | Supported: Pass 1 identifies rules, source details and limits. | Current implementation cannot serve as legislative authority for its ambiguous details. |
| RR-04 | Is executable ingress/version acceptance closed? | Supported: canonical codec and local API shapes. | CB-42/43/47 retain value, compatibility and full independent ingress boundaries. |
| RR-05 | Are decision/state inputs complete? | Supported: RGE/context/identity and recorded-input/frozen-finding obligations. | CB-37/39/48 retain address coverage, backend lifetime, epochs and reconstruction limits. |
| RR-06 | Are output equivalence and legitimate differences declared? | Supported: local canonical, replay, identity and approval domains. | CB-44/46/49 retain full state/effect/diagnostic and aggregate comparison boundaries. |
| RR-07 | Are stable outcomes repeatedly demonstrated at the complete boundary? | Supported: Batch 04 bounded probes and suites, with overlapping populations. | No fresh whole-suite or complete end-to-end stability demonstration; historical passing tests are not RC certification. |
| RR-08 | Is constitutional correctness independently distinguishable from Python matching? | Supported: explicit rules and counterexamples to sufficiency claims. | No complete obligation-to-input-to-expected-outcome corpus or independent evaluator/executor result set established here. |
| RR-09 | Are external inputs and time/history scoped? | Supported: provider, clock, policy and trust boundaries are identified. | Equal live responses, equal current trust and reset engine history cannot be assumed. |
| RR-10 | Has designation been evidenced by this commission? | Supported: commission is evidence-only; Batch 04 did not certify stability. | Current review cannot designate or certify Python RC. |

**Inferred:** a meaningful reference assertion would be supported by identified
artefact/environment provenance, scoped constitutional interpretations, complete
input/equality definitions, and reproducible expected outcomes including failure
and policy-state cases. These are descriptions of proof missing from the claim,
not a release checklist, work allocation, implementation proposal or ratification
request.

**Unsupported:** the present evidence establishes a sufficiently stable
constitutional-reference Python RC. This is not proof that Python is incapable,
that the architecture must be redesigned, or that a stable RC can never exist.

## 7. Determination

**Supported:** the execution substrate is materially wider than EffectiveIR
serialization or a single loop class. It includes derivation, context, initial
state, policy, adapters, effects, recorded evidence and comparison surfaces.

**Supported:** current execution remains Python-supplied, but its constitutional
obligations are not Python-exclusive. The constitution is neither absent nor
identical to every observed Python behaviour.

**Inferred:** objective reference-based validation depends on joining existing
rules to explicit, bounded input/output domains. [Pass 3](CONFORMANCE-DOMAIN-ANALYSIS.md)
records those domains; the [master catalogue](CONSTITUTIONAL-CONFORMANCE-CATALOGUE.md)
preserves SB-01 through SB-12 and RR-01 through RR-10.
