# Conformance Domain Analysis

## 1. Review identity

| Field | Record |
|---|---|
| Review / pass | Burn Batch 05 / Pass 3 - Conformance Domain Analysis |
| Date / baseline | 2026-10-31 / `bdf56e96248d167532fd74fe7e13c08938b692e5`, inspected working tree |
| Inputs | [Pass 1](CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md), [Pass 2](EXECUTION-SUBSTRATE-CONSTITUTION-REVIEW.md), accepted Batch 04 comparison evidence |
| Status | Prepared evidence; no new comparator, conformance standard, certification or authority act |

Domain records are a bounded inventory of the equivalence surfaces material to
the commissioned execution/replay/governance/identity/determinism/federation
question. They are not an assertion that every possible runtime domain has been
exhaustively found. Evidence labels retain their [shared meanings](README.md#reading-the-determinations).

## 2. What equivalence means in this corpus

**Supported:** the corpus contains several different relations:

- semantic derivation and field/projection preservation;
- canonical byte/hash equality within a particular codec;
- equality of a projected state-transition chain;
- equality of selected/frozen identity given consumed inputs;
- normalized structural provenance comparison;
- confidence/concurrency-based governance approval; and
- signature/claim/freshness validation.

The [replay schema compatibility helper](../../../chorais/runtime/replay_contract.py:302)
defines same-major/same-minor compatibility plus the directed 1.1-to-1.0 case.
This is an existing local version rule, not evidence of universal EffectiveIR
ingress compatibility.

None is automatically complete independently executed outcome equality. A schema
is a shape constraint, a digest is an input commitment, a comparator is a relation
over chosen fields, and approval is a policy decision. These distinctions are
supported by [Batch 04's equality table](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#4-what-does-identical-outcomes-mean),
not newly defined architectural categories.

## 3. Conformance Domain Register

In the "difference" column, explicit permission is distinguished from exclusion
by a scoped comparator. Exclusion from one comparator is not blanket permission
for an implementation to vary that behaviour.

| ID | Domain | Existing definition / evidence and CB lineage | Equivalent material | Difference boundary | Definition gap / status |
|---|---|---|---|---|---|
| CD-01 | Semantic ingress and derivation | CB-01/02/03/06/07/08; [ADR-0078 C1-C4](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16) | Authoritative fields, kinds, merge/projection evidence and authored-order derivation. | Internal model layouts may differ while external semantics/evidence are preserved; a hash is not recovered content. | Supported obligations; complete portable request/value schema Unsupported. |
| CD-02 | Executable graph and plan | CB-04/05/12/32; [plan builder](../../../chorais/runtime/executable_plan.py:152) | Entry fallback, predicate/priority, ordered graph and layer-specific policies. | Map storage order is not necessarily graph execution order. | Supported declared rules and local plan; complete derivation/arbitration equivalence Ambiguous. |
| CD-03 | Predicate/filter and dispatch semantics | CB-03/11/12/30/31/42 | Closed transitions and invocation intent; value-dependent decisions and failure/recovery classes. | Internal evaluator implementation can differ, not silently change external meaning. | Supported kinds/local witnesses; complete scalar, regex, coercion and error closure Ambiguous. |
| CD-04 | CanonicalScena bytes | CB-06/07/08/34; [codec](../../../chorais/scena/canonicalisation/serialisation.py), [hashing](../../../chorais/scena/canonicalisation/hashing.py) | Exact bytes under that codec, included fields and hash-clearing procedure. | Out-of-domain provenance is not committed by semantic bytes. | Supported local byte definition/reconstruction; universal constitutional byte profile Unsupported. |
| CD-05 | Program outputs | CB-29/35/49; [runtime result](../../../chorais/runtime/runtime_loop.py) | A named result projection can be compared; complete outputs depend on external result material. | Same provider selection does not establish equal model/tool outputs. | Full outcome relation, tolerances and effect coverage Undefined. |
| CD-06 | State and continuation | CB-09/10/32/39/47/49; [transition engine](../../../chorais/runtime/state_transition.py) | Ordered carried transitions, prior root and projected evolved state. | Different internal accumulation is not automatically a change to canonical fold; raw state has wider scope. | Supported projection; complete memory/locals/output/continuation relation Undefined. |
| CD-07 | Replay provenance equality | CB-14/20/22/36/37; [replay specification](../../spec/runtime/replay-contract.md), [comparator](../../../chorais/runtime/provenance_chain.py) | Identity/governance/operational/provider/restart/lowering chains, final outcome, scoped provenance hashes and any supplied prior-report mismatches. | Subsecond time and nearby floats may normalize equally; provenance identity hashing clears confidence. | Supported local structural/byte domain; every ReplayResult audit/trace field and complete independently reconstructed evaluator equivalence are not established by this comparator alone. |
| CD-08 | Replay governance approval | CB-15/44; [approval helper](../../../chorais/runtime/replay_harness.py:514), [B4 D09](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes) | Confidence and concurrency policy applied to the declared report. | Approval can coexist with non-equivalence; this is not permission to call the records identical. | Supported scoped policy; extension to universal conformance Ambiguous. |
| CD-09 | Evaluator/admissibility outcomes | CB-18/19/20/21/26/39/48; [admissibility](../../../chorais/runtime/admissibility.py) | Allowed/denied outcome, consumed requirements/ceilings/candidates/identity and explicit diagnostics. | Different policy inputs can legitimately produce different outcomes; not a same-input equivalence result. | Supported rules and fixed local witnesses; complete independent evaluator transcript Undefined. |
| CD-10 | Frozen trust, policy and environmental inputs | CB-20/21/22/23/51; [ADR-0105 18B](../../adr/ADR-0105-provenance-trust-integrity.md:843) | Frozen findings and recorded decision inputs at consumption, with historical provenance preserved. | Later trust or observations may change without rewriting history; different inputs are not drift on identical inputs. | Supported constitution; complete portable input coverage/freshness policy remains unestablished. |
| CD-11 | Registry/plugin identity | CB-16/24; [ADR-0100](../../adr/ADR-0100-architectural-identity-model.md), [ADR-0101 6](../../adr/ADR-0101-plugin-distribution-manifest-identity.md#6-identity-model) | Concrete identity including deployment version; shorthand resolves before execution. | Identity and compatibility differ; stable names alone do not identify the same version. | Supported identity rules; final address grammar and all cross-version equivalence unresolved. |
| CD-12 | Execution/invocation identity | CB-16/17/38/45; [execution helper](../../../chorais/runtime/admissibility.py:2303), [tool helper](../../../chorais/runtime/tool_invoker.py:546) | Scoped seed fields, namespace, encoding and deterministic derivation. | A stable execution UUID does not make raw start/audit records equal; families are not interchangeable. | Supported derivation/formula witnesses; complete independent seed/domain contract Ambiguous. |
| CD-13 | Hash families | CB-08/34/35/36/37/45 | CIR, compact runtime, governance projection, replay and signed communication each commit their own material. | Distinct domains may correctly yield distinct hashes for related data. | Supported scoped mechanisms; universal hash-family equivalence is Unsupported. |
| CD-14 | Ordering, clocks and deterministic records | CB-04/05/09/25/33/39/40 | Authored order, graph keys, logical time and comparator-specific event ordering. | Legitimate unordered collections exist; raw wall-clock fields outside semantic hashes are not logical ticks. | Supported constitutional scope; universal scalar/version/Unicode/order comparator closure Ambiguous. |
| CD-15 | Providers, tools and effects | CB-02/12/13/19/29/33 | Binding identity, selection evidence, declared request/result/error relationships. | Stable binding does not guarantee equal network response or side effect. | Supported binding; complete service-result/effect conformance target Undefined within CD-05/06 aggregate limits. |
| CD-16 | Errors, trace and metadata | CB-11/19/27/46; [trace schema](../../spec/runtime/runtime_trace_schema.json), [API freeze](../../runtime/api_freeze_contract.md) | Closed fields/kinds, explicit failures, canonical classes and metadata presence. | Internal exceptions need not be the same Python type; exact text equivalence is not established. | Supported shape/taxonomy; full diagnostic byte/equality scope Ambiguous. |
| CD-17 | Federation observations, messages and claims | CB-16/23/41/50; [B4 mesh register](../runtime-neutrality-and-mesh-federation-review-2026/MESH-FEDERATION-READINESS.md) | Scoped signed content, identity, advertised capabilities, freshness and claim checks. | Latest observation is not guaranteed current state; a verified claim is not executed IR. | Supported seams and observation rules; complete joint runtime execution equivalence Unsupported. |
| CD-18 | Complete heterogeneous program execution | CB-47/48/49/50; [B4 authority limits](../runtime-neutrality-and-mesh-federation-review-2026/RUNTIME-NEUTRALITY-AUTHORITY-FINDINGS.md) | Would join complete inputs, semantics, effects, governance, identity and named equality domains. | No broad legitimate-difference policy is inferred from local omissions or simulations. | Complete aggregate relation and independent demonstration Undefined / Unsupported. |

## 4. Apparent conflicts and translation boundaries

| ID | Observed tension | Evidence / status | Preserved interpretation |
|---|---|---|---|
| CT-01 | Historical v2 authority names versus retained DefaultRuntimeLoop | [ADR-0078 companion ruling](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16), [retirement map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md); Supported | Reconciled chronology, not an unresolved mandate to restore v2 or proof of two constitutional spines. |
| CT-02 | CIR integer/float equality versus compact runtime inequality | [B4 D01](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes); Supported | Different codec domains; contradiction requires evidence that they purport to implement the same relation. |
| CT-03 | Structural replay non-equivalence versus approval | [B4 D09](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes); Supported | Exact comparator and confidence policy answer different questions. |
| CT-04 | Same RGE address versus changed consumed policy | [B4 D06](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes); Supported | Actual coverage mismatch within retrieval, not SHA-256 collision or a new universal conformance failure. |
| CT-05 | Deterministic identity architecture versus Python-text invocation seed | [ADR-0100 A4](../../adr/ADR-0100-architectural-identity-model.md#identity-participation-model), [B4 D11](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes); Supported | Architecture supplies a pattern; one seed implementation does not exclusively define it. |
| CT-06 | Governance foundation versus changing organisation policy | [ADR-0105 4B/18B](../../adr/ADR-0105-provenance-trust-integrity.md:199); Supported | Same frozen findings/inputs are a comparison premise; fresh policy changes are not automatically nondeterminism. |
| CT-07 | Ordered semantic execution versus legitimate unordered traversal | [ADR-0106 NR-4](../../adr/ADR-0106-chord-query-surfaces-collection-semantics.md:211); Supported | Ordered-model obligations cannot be extended to every unordered collection without an applicable ordering rule. |

No broad newly discovered constitutional contradiction is inferred from these
different scopes. The repeated unresolved issue is the mapping between a named
obligation, its complete consumed inputs and the exact comparison relation.

## 5. What may legitimately differ?

**Supported explicit architectural allowance:** different internal
implementations behind one external semantic contract; identity freeze is not
exclusive to a runtime implementation; unordered traversal remains legitimate
where the ordered model is not the applicable model.

**Supported domain exclusion, not universal permission:** raw timestamps can
differ while normalized replay fields compare equal; semantic CIR does not hash
separate provenance; state projections need not include every raw field. These
facts limit the proof obtained by a comparator. They do not authorise changes
to fields constrained by another rule.

**Unsupported:** arbitrary changes to public outputs, errors, governance
decisions, identity seeds, effects or admission are legitimate just because
the inventory calls their complete comparison domain unresolved.

## 6. Evidence needed to assert conformance

**Inferred:** an objectively assessable assertion would identify the applicable
rule/version, complete consumed inputs and frozen state, compared outputs,
normalization, equality predicate, permitted exclusions, expected failure
behaviour, reference artefact/environment and observed comparison results.

This is the logical evidential content of a claim, not a new conformance schema,
certification bar, proposed implementation or programme instruction. Existing
ratified obligations remain authoritative; no new tolerance or equality domain
is chosen here.

[Pass 4](REPLAY-AND-GOVERNANCE-CONFORMANCE.md) develops CD-07 through CD-10.
[Pass 5](DETERMINISM-AND-IDENTITY-CONFORMANCE.md) develops CD-04, CD-11 through
CD-14 and CD-16/17. The [master record](CONSTITUTIONAL-CONFORMANCE-CATALOGUE.md)
preserves all 18 domains and all seven translation records.
