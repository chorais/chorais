# Replay and Governance Conformance

## 1. Review identity

| Field | Record |
|---|---|
| Review / pass | Burn Batch 05 / Pass 4 - Replay and Governance Conformance Review |
| Date / baseline | 2026-10-31 / `bdf56e96248d167532fd74fe7e13c08938b692e5`, inspected working tree |
| Inputs | [Behaviour inventory](CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md), [substrate assessment](EXECUTION-SUBSTRATE-CONSTITUTION-REVIEW.md), [domain analysis](CONFORMANCE-DOMAIN-ANALYSIS.md), accepted Batch 04 |
| Status | Evidence only; no evaluator standard, policy change, replay certification or authority act |

This pass separates replay equivalence, evaluator equivalence, governance
participation and admissibility. It does not repeat Batch 04's probes or convert
their accepted observations into independent re-execution proof.

## 2. Existing constitutional obligations

**Supported written obligations:**

- [ADR-0096](../../adr/ADR-0096-deterministic-selection-identity-freeze.md):
  Selection -> Freeze -> Audit -> Replay -> Recovery; recorded tie-break,
  canonical identity, auditable freeze and selection re-derivation.
- [ADR-0104 NR-4 through NR-7](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md#4a-normative-requirements):
  explicit admission/failures, equivalent-input outcomes and reconstructable
  decisions. [Section 13.2](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md#132-replay-inputs)
  says replay operates from recorded decision inputs without alternate logic.
- [ADR-0105 NR-1 through NR-10](../../adr/ADR-0105-provenance-trust-integrity.md:199):
  representable unknown provenance; evidence-consuming, auditable
  trust/integrity; explicit consequences following findings; immutable history.
  [Section 18B](../../adr/ADR-0105-provenance-trust-integrity.md:843)
  freezes trust/integrity findings at consumption.
- [ADR-0097](../../adr/ADR-0097-registryhub-architectural-role.md) and the
  [semantic annex 3.3](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#33-action-vs-evaluator-boundary-resolves-a6):
  registry-admission evaluation is not action dispatch or universal selection
  authority.

**Supported boundary:** ADR-0105 establishes foundation, not organisation policy,
trust decisions or organisation-specific integrity rules. ADR-0104's
[admission discussion](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md#104-admission-concerns)
does not mandate its illustrative inexpensive-first order and distinguishes
admission concern evaluation from resolution-time evaluators. A fixed local
registry pipeline is not a universal requirement to evaluate every concern in
that same order.

## 3. Actual replay and comparison boundaries

The [ReplayContext](../../../chorais/runtime/replay_contract.py:192) carries
governance-IR/RGE addresses, identity chain, ceiling/scena snapshots, simulation
plan and schema version. It is not the complete executable Chord/EffectiveIR,
all original runtime state or a portable fetch protocol.

The [orchestrator](../../../chorais/runtime/replay_harness.py:166):

1. resolves governance and RGE objects from its registry;
2. reconstructs context/identity, including drift state;
3. creates a governance evaluator and evaluates the resolved inputs;
4. checks replay schema compatibility;
5. consumes provider/operational simulations and restart/lowering material;
6. produces replay result/provenance and comparison/confidence reports.

The [snapshot reconstruction](../../../chorais/runtime/replay_harness.py:529)
resets selected fields, initializes several epochs and rebuilds operational
counters. The [provider-simulation path](../../../chorais/runtime/replay_harness.py:339)
uses recorded/supplied attempt outcomes. This is meaningful local reconstruction,
not the original whole program being independently executed.

The [provenance comparator](../../../chorais/runtime/provenance_chain.py:71)
compares identity, governance, operational, restart/lowering and provider chains,
final outcome and scoped provenance hashes, with prior-report composition when
supplied. The [provenance hash helper](../../../chorais/runtime/replay_contract.py:353)
clears `canon_confidence` before hashing. The actual bundle carries chains,
final outcome, confidence and schema version, not every ReplayResult audit/trace
field. [ReplayResult and mismatch types](../../../chorais/runtime/replay_contract.py:214)
also expose audit/trace domains. Their presence is not proof that every complete
program field or independent evaluator outcome is compared by one call.

### Three different success claims

| Claim | Actual existing basis | What it establishes |
|---|---|---|
| Normalized provenance equivalence | Comparator has no mismatches and compares hashes within replay serialization. | Supported equality of the compared recorded domain. |
| Replay governance approval | [Policy helper](../../../chorais/runtime/replay_harness.py:514), default confidence threshold 0.85 and concurrency-drift guard. | Supported approval under that policy, not necessarily exact equivalence. |
| Independent replay/evaluator/program conformance | Would require complete inputs, independent execution and agreed output domains. | Unsupported by local provenance matching or policy approval alone. |

**Supported:** equal provenance identity hashes do not compare confidence scores;
the separate approval helper consumes confidence. Shape, identity commitment
and approval therefore remain distinct even inside the replay implementation.
No executed new equal-hash/different-approval scenario is claimed here.

## 4. Replay and Governance Register

| ID | Finding / CB and CD lineage | Status | Evidence basis | Unestablished stronger claim |
|---|---|---|---|---|
| RG-01 | Recorded decision-input replay and frozen selection are constitutional; CB-13/14/20, CD-07. | Supported | ADR-0096 decision; ADR-0104 13.2-13.3. | The architecture supplies a complete portable retrieval and full execution-input package. |
| RG-02 | Frozen trust/integrity findings participate as consumed inputs; CB-21/22/51, CD-10. | Supported | ADR-0105 4A/4B/18B. | Equal fresh live trust judgements are guaranteed across nodes, policies or times. |
| RG-03 | ReplayContext and simulations describe a bounded reconstruction; CB-36/37/48, CD-07. | Supported | ReplayContext, ReplayOrchestrator and snapshot reconstruction source. | Complete source-program replay, original full memory state or independent execution. |
| RG-04 | The replay EffectiveIR address resolves a governance projection, not the complete executable IR; CB-08/37/45. | Supported | [Registry](../../../chorais/runtime/replay_harness.py:66), accepted [B4 D06](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes). | One label/hash identifies every executable or governance input domain. |
| RG-05 | Replay RGE addressing omits policy material capable of changing local admissibility; CB-37/48, CD-09/10. | Supported | [Replay key](../../../chorais/runtime/replay_harness.py:84), [fuller RGE hash](../../../chorais/runtime/admissibility.py:2246), B4 D06. | Cryptographic collision, completed full-harness divergence or foreign-runtime mismatch was demonstrated. |
| RG-06 | Same-input fresh Python evaluators agree on a bounded fixed fixture; CB-26/39/48, CD-09. | Supported | Accepted B4 D05: complete matching requirements/RGE/context/fixed identity, allowed selection and equal audits. | Two independent evaluator implementations or all policies were tested. |
| RG-07 | Engine lifetime changes raw audit records without proving normalized hash drift; CB-09/39, CD-07/14. | Supported | Accepted B4 D07/D10; [identity helper](../../../chorais/runtime/admissibility.py:2303), replay normalization. | Every raw time difference violates constitutional semantic time or replay equivalence. |
| RG-08 | Provenance equality, mismatch reporting and approval are distinct; CB-15/36/44, CD-07/08. | Supported | Comparator and approval helper; B4 D09. | A non-equivalent but approved report demonstrates universal strict conformance. |
| RG-09 | Governance foundation constrains participation, not every organisation policy; CB-18/19/21/26, CD-09/10. | Supported | ADR-0097, ADR-0104 10.4, ADR-0105 4B. | One common evaluator ordering, identical trust decisions or universal permissive policy is constitutionally mandated. |
| RG-10 | Admissibility consumes more than EffectiveIR; CB-20/21/26/37/39/48. | Supported | [Admissibility source](../../../chorais/runtime/admissibility.py), [B4 governance analysis](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#75-governance-evaluation-complete-inputs-and-logical-state-matter). | EffectiveIR-only evaluation is sufficient to reproduce all decisions/audits. |
| RG-11 | Schema and missing-simulation failures are explicit local mechanisms; CB-19/28/43/46. | Supported | [Schema rejection path](../../../chorais/runtime/replay_harness.py:189), provider missing-attempt path and replay failure types. | All version/profile/recovery/error semantics are completely specified for independent evaluators. |
| RG-12 | An independent evaluator comparison needs equivalent consumed evidence, policy and initial state; CB-26/48, CD-09/10. | Inferred | Equivalent-input obligation plus RG-02/05/06/07/10. | A new universal policy or evaluator transcript format has been ratified here. |
| RG-13 | Complete independent replay/governance/admissibility equivalence is not established; CB-48/49/50, CD-18. | Unsupported | Local-source and accepted-test population boundaries above. | Possibility, structural JSON or matched local fixture counts as independent proof. |
| RG-14 | Historical provenance cannot be repaired by replacing it with current trust interpretation; CB-51, CD-10. | Supported | ADR-0105 NR-10; changing findings frozen at consumption. | A changed later judgement permits rewriting the original evidence. |

## 5. Which replay inputs and state are significant?

This table distinguishes an architectural significance rule from an actual
retrieval/constructor detail. It is not a newly prescribed replay schema.

| Material | Significance and current evidence | Remaining boundary |
|---|---|---|
| Authoritative semantic derivation and projected/merge evidence | Constitutional CB-06/07/08; materially wider than a governance hash. | Complete executable input availability is not supplied by the local governance registry. |
| Recorded decision inputs and frozen selection | Constitutional CB-13/14/20; replay re-derives selection. | Full candidate/binding/precedence/resource input coverage and retrieval are not demonstrated independently. |
| RGE ceilings, capability constraints and policy layers | Actual consumed inputs; policy is wider than the replay address projection. | Replay key cannot be presumed to commit workspace/override/audit policy material merely by being a hash. |
| Identity, activity/drift and governance epochs | RuntimeContext/identity reconstruction and evaluator inputs. | Snapshot defaults and reconstruction need not reproduce every original engine/context lifetime. |
| Trust/integrity findings and observations | Constitutional frozen-consumption and honest freshness rules. | Live trust evaluation and latest advertised observations are not immutable universal truth. |
| Provider and operational outcomes | Actual simulation/retry/backoff/restart/lowering material. | Equal chosen provider does not fix response contents, side effects or complete source execution. |
| Original provenance and comparison scope | Recorded comparator reference input; immutable historical evidence. | Presence in a record is not automatically verified authenticity, policy admissibility or every program outcome. |
| Normalizer, schema and confidence model | Actual local technical contracts and rejection/approval mechanisms. | Complete constitutional cross-domain byte/policy compatibility remains unestablished. |

**Supported:** the constitutionally significant state is the recorded/frozen
material applicable to the consumed decision and its identity/evidence scope.
The registry is a retrieval mechanism, not a grant of architectural truth.
Reference records, canonical commitments, current policy judgements and live
observations therefore cannot be treated as one authoritative state object.

## 6. Evidence that would support independent evaluator equivalence

**Inferred evidential dependencies, not work instructions:**

- A declared evaluator boundary and applicable constitutional/policy versions.
- Equivalent complete consumed requirements, candidates, ceilings, overrides,
  identities, epochs, frozen findings and initial backend/engine state.
- Traceable original records and retrieval that preserves policy-distinct inputs.
- Declared compared decisions, selected identities, diagnostics, audit/trace
  projections, normalized bytes and failure/recovery outcomes.
- Independent results on equivalent allowed, denied, drift, missing-input,
  incompatible-schema and state-history cases.
- Separate reporting of exact equivalence, normalized-domain matches and
  policy approval rather than one success flag.

No format, test population, tolerance or certification threshold is chosen by
this review. Current availability of these complete proof elements is
**Unsupported**; the necessary relationships are **Supported** or **Inferred**
as identified above.

## 7. Determination

Replay and governance are constitutionally structured, not wholly undefined.
Their complete independently assessable input/evaluator/equality package is
nevertheless unestablished. Local replay approval is not strict conformance;
changing live policy is not automatically deterministic drift; stable RGE
addresses are not complete policy commitments.

The [master catalogue](CONSTITUTIONAL-CONFORMANCE-CATALOGUE.md) preserves
RG-01 through RG-14 without certifying replay, selecting a governance policy,
assigning work or changing historical findings.
