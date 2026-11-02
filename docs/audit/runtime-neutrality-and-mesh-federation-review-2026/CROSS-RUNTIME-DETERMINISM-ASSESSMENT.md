# Cross-Runtime Determinism Assessment

## 1. Review identity and evidence boundary

- **Programme:** Chorais Strategic Review Programme.
- **Commission:** Burn Batch 04, Runtime Neutrality and Mesh Federation Reality Review.
- **Pass:** 4, Cross-Runtime Determinism Review.
- **Question:** Would two independently implemented runtimes produce identical outcomes?
- **Date:** 2026-10-31.
- **Repository baseline:** `bdf56e9`, with the existing working tree preserved.
- **Status:** Review evidence; not an authority act, ratification, implementation proposal, or roadmap.
- **Execution environment:** Repository virtual environment, Python 3.12.3.

Burn Batches 01-03 remain accepted contextual evidence. This pass does not repeat their reviews, revise their findings, or treat their acceptance as a runtime-interoperability certificate. Passes 1-3 of this batch supply established contract, Python-coupling, and EffectiveIR-portability boundaries.

The terms **Supported**, **Inferred**, and **Unsupported** describe the strength of individual claims in this review:

- **Supported:** Directly evidenced by the cited contract, implementation, or bounded execution. The kind of support is stated; contract presence is not execution proof.
- **Inferred:** A reasoned consequence of the observed mechanism, without the independent implementation or complete execution needed to establish it.
- **Unsupported:** Not established by the reviewed evidence. This does not mean impossible.

**Contract Determined** and **Implementation Determined** identify the source of a behavior's rule, not new governance or evidence categories. The distinction is orthogonal to the three support labels:

- **Contract Determined:** A declared rule constrains conforming behavior, including an explicitly bounded identity, ordering, selection, normalization, or equality requirement.
- **Implementation Determined:** The currently executable conversion, comparator, seed representation, input lookup, state lifetime, or backend supplies behavior not independently demonstrated as a cross-runtime contract.

Mixed mechanisms are split into separate rows. Neither classification alone certifies independent conformance.

## 2. Executive determination

**Supported:** Chorais contains substantive deterministic contracts and executable local mechanisms. Authored ordering, canonical hashing, transition-chain binding, repeatable provider selection, logical audit time, selection re-derivation, and provenance comparison are not merely architectural aspirations. Eleven bounded probe groups and 95 focused tests provide positive Python evidence.

**Supported counterevidence:** A local replay registry addresses two policy-distinct Runtime Governance Envelopes (RGEs) by the same key. Registering the second replaces the object resolved through the first key; evaluating the same governance requirements and context then changes admissibility from allowed to denied. This establishes an underdetermined replay-input address in that implementation, not a cryptographic collision or a completed foreign-runtime replay failure.

**Supported Python representation boundary:** Tool invocation identity uses UUIDv5 over the Python text of a canonicalized dictionary, not over its JSON serialization. Reproducing those two seed encodings produces different UUIDs. A portable UUID algorithm does not itself make its seed representation portable.

**Unsupported:** The reviewed evidence does not establish identical complete outcomes from independently implemented Python, Rust, Go, .NET, or WASM runtimes. No foreign runtime was executed. Existing local repeatability checks do not settle numeric interpretation, complete replay input carriage, external-provider behavior, evaluator equivalence, or identical identity seed bytes across implementations.

**Overall answer:** Determinism is partly contract determined and partly supplied by the present Python implementation. Bounded local determinism is supported; complete cross-runtime determinism is not established.

## 3. Authority and accepted-evidence interpretation

| Basis | What is established | Limit retained by this review |
|---|---|---|
| [ADR-0078](../../adr/0078-effective-ir-v2.md) | Ratified conditions preserve L1 fields or explicit hashed projections, merge evidence, predicate and priority carriage, and authored ordering derivation. | Conditions are architectural constraints, not evidence that every independent runtime implements them. |
| [ADR-0094](../../adr/ADR-0094-unified-stage-action-semantic-contract.md) and its [normative annex](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md) | Authored ordering, canonical indices, entry selection, closed predicate mapping, graph iteration, and logical-versus-wall-clock rules are declared. Logical tick is the only hashed time in the annex's semantic contract. | Retained source execution and internal helper orderings must be inspected separately. The annex is not a foreign-runtime byte-comparison result. |
| [ADR-0096](../../adr/ADR-0096-deterministic-selection-identity-freeze.md) | Ratified Selection -> Freeze -> Audit -> Replay -> Recovery baseline, recorded tie-breaks, identity freeze, selection re-derivation, and bounded replay acceptance. | Evidence-bounded acceptance remains intact. It does not establish universal selector behavior, persistence completeness, or independently executed byte equality. |
| [ADR-0100](../../adr/ADR-0100-architectural-identity-model.md) | Ratified layered, distributed identity model; deterministic derivations and re-derive -> compare -> validate equivalence are recognized. | Multiple identity forms are intentional. The ADR does not design a universal identifier format, hashing schema, or foreign-runtime certificate. |
| [RET-1 post-retirement map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md) | Reconciles retired paths with the retained source execution path. | Retired v2 modules are not silently treated as the current executable spine. |
| Accepted [Batch 01 authority findings](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md), [Batch 02 authority findings](../adoption-and-discoverability-review-2026/ADOPTION-AUTHORITY-FINDINGS.md), and [Batch 03 authority findings](../documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-AUTHORITY-FINDINGS.md) | Accepted architectural, repository, and audience evidence supplies historical context. | Acceptance is preserved without reinterpretation as cross-runtime conformance. |

The source bootstrap uses a governed router and a particular governor backend. A generic default router or a historical governance-intent document cannot substitute for evidence about that execution path.

## 4. What does "identical outcomes" mean?

Different equality targets must not be conflated.

| Equality target | Supported meaning | Not implied |
|---|---|---|
| CanonicalScena byte/hash equality | Equality after that codec's specified rendering and hash-cleared serialization. | Equality of every internal IR representation, diagnostic dump, or runtime digest. |
| Compact runtime digest equality | Equality of the compact runtime canonical payload and its SHA-256 bytes. | Equality under the CIR or replay numeric normalization. |
| Selected provider identity | Repeatable selection given the same candidates, hints, policy, and comparator. | Identical provider responses, tool side effects, or network behavior. |
| State-transition chain equality | Equal ordered transition carriers and projected states produce equal chain digests. | Re-execution of predicates/providers or binding of every mutable output by this chain. |
| Normalized replay provenance equality | Equality within the replay codec and the comparator's recorded provenance scope. | Raw float, subsecond timestamp, full program, or live-provider equality. |
| Raw audit/identity record equality | Equality of all carried fields, including logical-clock position or wall-clock fields. | Guaranteed by stable execution UUID alone. |
| Replay governance approval | Acceptance under the explicit confidence and concurrency-drift policy. | Exact replay equivalence. |
| Complete independently executed outcome equality | Would require agreement over executable semantics, complete inputs/state, outputs, diagnostics, identity, and comparison domains. | Established by the local tests or probes in this pass. |

**Inferred:** Two implementations could agree on a bounded canonical or selection domain while disagreeing on another. A digest match cannot be promoted beyond its input and normalization scope.

## 5. Concrete repository evidence catalogue

All entries identify actual repository files. Contract statements and implementation observations remain separately interpreted.

| ID | Repository evidence | Relevant mechanism |
|---|---|---|
| CD-E01 | [ADR-0094 normative annex](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md) | Sections 2.2, 4.2, and 7: authored ordering, entry, graph iteration, logical hashed time. |
| CD-E02 | [ADR-0078](../../adr/0078-effective-ir-v2.md) | Ratification conditions C1-C4; fields/projections, merge evidence, predicate/priority, ordering derivation. |
| CD-E03 | [ADR-0096](../../adr/ADR-0096-deterministic-selection-identity-freeze.md) | Selection/freeze/replay baseline and acceptance boundaries. |
| CD-E04 | [ADR-0100](../../adr/ADR-0100-architectural-identity-model.md) | Layered identity model, deterministic derivation, equivalence interpretation. |
| CD-E05 | [ordering policy](../../../chorais/scena/canonicalisation/ordering.py) | Authored primary keys, fallback indices, tie-breaks, trace/error ordering, Python lexicographic object keys. |
| CD-E06 | [stage normalization](../../../chorais/scena/canonicalisation/passes/stage_normalisation.py) and [transition normalization](../../../chorais/scena/canonicalisation/passes/transition_normalisation.py) | Stage/transition normalization and index derivation. |
| CD-E07 | [executable plan builder](../../../chorais/runtime/executable_plan.py:152) | Stage/transition IDs, priority/index carriage, graph representation and adjacency iteration. |
| CD-E08 | [source bootstrap](../../../chord/bootstrap/run_chord.py) | Governed router priority/arbitration; permissive governor backend and bootstrap context. |
| CD-E09 | [CIR serializer](../../../chorais/scena/canonicalisation/serialisation.py) and [CIR hashing](../../../chorais/scena/canonicalisation/hashing.py) | Exact canonical bytes, integral-float normalization, decimal rendering, SHA-256 after clearing hash. |
| CD-E10 | [compact runtime canonicalization](../../../chorais/runtime/canonical.py) | Structural payload conversion, compact JSON, Python float rendering, SHA-256 and part digests. |
| CD-E11 | [replay contract](../../../chorais/runtime/replay_contract.py) | Six-decimal float normalization, UTC-second time, UUID normalization, structural conversion, compatibility and provenance hashes. |
| CD-E12 | [replay registry and harness](../../../chorais/runtime/replay_harness.py:61) | In-memory IR/RGE addressing, snapshot reconstruction, selection reset, confidence-based outcome policy. |
| CD-E13 | [provenance comparison](../../../chorais/runtime/provenance_chain.py) | Mismatch comparison, exact equivalence, logical execution-start identity chain. |
| CD-E14 | [provider binding](../../../chorais/runtime/provider_binding_v1.py) | Explicit hint validation; unhinted provider-name/version/id ordering. |
| CD-E15 | [provider adapter](../../../chorais/runtime/provider_adapter.py) | Discovery, binding, metadata interpretation, workspace/provider invocation. |
| CD-E16 | [orchestration surface](../../../chorais/runtime/orchestration_surface.py:8784) | Named-phase provider selection; candidate/tie-break records and frozen bundle material. |
| CD-E17 | [admissibility engine](../../../chorais/runtime/admissibility.py:1145) | EffectiveIR requirements, RGE/context/identity inputs, logical audit counters, provider and posture checks. |
| CD-E18 | [admissibility hash/identity helpers](../../../chorais/runtime/admissibility.py:2240) | `default=str` hash encoding, governance-only IR projection, fuller RGE hash, UUIDv5 fallback identity and start timestamp. |
| CD-E19 | [governor runtime](../../../chorais/execution/governor/runtime.py) | Backend/configuration resolution, budget/concurrency/rate checks, timestamp-bearing decision metadata. |
| CD-E20 | [determinism validator](../../../chorais/runtime/determinism_contract.py:452) | Repeated audit of the same trace; shape/order/counter/schema and heuristic nondeterminism checks. |
| CD-E21 | [state-transition engine](../../../chorais/runtime/state_transition.py) and [runtime result construction](../../../chorais/runtime/runtime_loop.py:734) | Pure digest projection and folding of executed transition carriers into a result snapshot. |
| CD-E22 | [tool invocation identity](../../../chorais/runtime/tool_invoker.py:545) and [runtime object conversion](../../../chorais/runtime/runtime_classes.py) | UUIDv5 seed from Python dictionary text; invocation-index-derived timestamp. |
| CD-E23 | [governance determinism intent specification](../../spec/governance/x.8.5-governance-determinism.md) | Explicit historical/intent interpretation boundary, not runtime or distributed re-execution. |
| CD-E24 | [governance fixtures](../../../tests/runtime_validation/fixtures/runtime_governance_x588.py) | Committed valid requirements, context, RGE and fixed identity used by D05-D07 and D10. |
| CD-E25 | [Pass 1 assessment](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md), [Pass 2 audit](PYTHON-COUPLING-AUDIT.md), [Pass 3 review](EFFECTIVEIR-PORTABILITY-REVIEW.md) | Previously executed contract, predicate/type, serialization, hash-seed, and portability evidence; not repeated as new experiments. |

## 6. Six-area determination register

"Supported" in a contract row means the rule is evidenced; it does not mean cross-runtime execution has passed.

| ID | Area / behavior | Determination | Support | Evidence and boundary |
|---|---|---|---|---|
| CD-DR01 | Ordering: authored derivation, entry and graph obligations | Contract Determined | Supported | CD-E01/E02: authored source order drives indices; entry fallback and graph iteration are declared. |
| CD-DR02 | Ordering: concrete comparators and internal navigation | Implementation Determined | Supported | CD-E05/E07/E08; D02. Python key ordering and internal ID sorts are executable facts. Source bootstrap priority/arbitration differs from a generic default router. |
| CD-DR03 | Canonicalization: declared, scoped canonical forms and hashes | Contract Determined | Supported | CD-E09/E10/E11 define separate canonical families. Hash/equality statements apply to the identified family and projection. |
| CD-DR04 | Canonicalization: scalar conversion and exact implementation bytes | Implementation Determined | Supported | D01; CD-E09/E10/E18. Python float/Decimal conversion, JSON rendering, and dictionary/object text affect actual bytes. Independent conformance is Unsupported. |
| CD-DR05 | Replay: normalized provenance, comparison and re-derivation | Contract Determined | Supported | CD-E03/E11/E13: selections are re-derived; recorded provenance is compared within declared normalization/equality boundaries. |
| CD-DR06 | Replay: actual input addressing and reconstruction | Implementation Determined | Supported | CD-E12/E18; D06. Concrete in-memory objects, different IR hash encodings and omitted RGE policy fields govern what is resolved. Complete portable replay input carriage is Unsupported. |
| CD-DR07 | Provider selection: selection/freeze/tie-break baseline | Contract Determined | Supported | CD-E03/E16: named-phase selection and recorded freeze material are evidenced. This is not a universal rule for all provider APIs. |
| CD-DR08 | Provider selection: binding comparator and provider execution | Implementation Determined | Supported | CD-E14/E15; D04. Binding uses lexical name/version/id, explicit hints fail explicitly, invocation crosses into provider code. External response determinism is Unsupported. |
| CD-DR09 | Governance: requirements, ceilings, constrained selection | Contract Determined | Supported | CD-E03/E17; D05 supports local fixed-input evaluation. Governance includes RGE and context, not EffectiveIR alone. |
| CD-DR10 | Governance: backend, policy inputs and engine history | Implementation Determined | Supported | CD-E08/E17/E19; D06/D10. Backend/counters and complete policy state matter; raw audit time changes with reused engine history. |
| CD-DR11 | Identity generation: nonrandom semantic identities and layered freeze | Contract Determined | Supported | CD-E01/E03/E04: stable derivation and layered identity are declared without inventing a universal identity format. |
| CD-DR12 | Identity generation: concrete seeds and carried timestamps | Implementation Determined | Supported | CD-E18/E22; D07/D11. Fallback UUID seed is explicit string material; tool seed uses Python dictionary text. Stable UUID does not imply equal raw records. |
| CD-DR13 | State/replay time: logical time rather than hashed wall-clock | Contract Determined | Supported | CD-E01/E02: semantic hashed-time boundary is explicit. This is not permission to substitute a wall-clock field into a semantic digest. |
| CD-DR14 | State/replay time: normalization and projected digest implementation | Implementation Determined | Supported | CD-E11/E21; D03/D08/D10. Replay truncates to seconds; transition chain projects specific state fields, not full provider execution. |
| CD-DR15 | Replay acceptance: confidence and concurrency policy | Contract Determined | Supported | CD-E03/E12: the bounded approval policy is explicit. D09 distinguishes approval from exact equivalence. |
| CD-DR16 | Determinism validation: executable certification scope | Implementation Determined | Supported | CD-E20: the same trace is audited twice by the same Python auditor. Independently implemented runtime certification is Unsupported. |

## 7. Detailed boundary analysis

### 7.1 Ordering: real rules, different roles

**Supported:** The normative annex declares authored ordering, deterministic entry selection and graph iteration. Canonical stage ordering retains authored `source_order`, or canonical index where authored material is absent, with deterministic tie-breaks. D02 demonstrates permutation stability on a bounded canonical stage input.

**Supported:** Canonical stage/transition ordering, canonical trace grouping, runtime logical trace order, adjacency iteration and next-transition arbitration are different operations:

- Canonical traces group by stage/event/timestamp.
- Runtime traces order by logical time/event identity.
- Plan construction orders transition material and adjacency by its internal keys.
- The generic default router uses transition-ID ordering for matches.
- The retained source bootstrap's governed router considers priority and arbitration, including a dominant winner and lifecycle constraints.

These are not automatically contradictions. They are also not interchangeable evidence of conformance to the annex's graph iteration rule.

**Supported comparator boundary:** The object-key helper expressly uses Python lexicographic ordering. D02 shows a Unicode code-point comparator and a constructed UTF-16 code-unit comparator can order the same pair differently. No foreign runtime or source-grammar acceptance of those keys was tested.

**Unsupported:** A complete proof that every retained ordering surface implements the normative semantic mapping and that independent runtimes reproduce it.

### 7.2 Canonicalization: no single undifferentiated "canonical hash"

**Supported:** At least three distinct byte families are present:

1. **CIR:** Sorted keys, indentation, UTF-8, non-ASCII string preservation, rejection of nonfinite floats, integral-float collapse, plain decimal rendering, and SHA-256 over serialization with the hash field cleared.
2. **Compact runtime:** Structural payload conversion, compact sorted JSON, ASCII escaping and Python JSON float rendering.
3. **Replay:** Compact sorted JSON with six-decimal float normalization, UTC-second time normalization and recorded structural conversion.

D01 proves that `1` and `1.0` are equal in the CIR family but not the compact runtime family. Nearby floats can have equal replay hashes after normalization while their compact unrounded hashes differ.

**Supported additional boundary:** Admissibility's stable hash uses `default=str`; a typed governance value can therefore enter through Python text rather than replay structural expansion. D06 demonstrates unequal hashes for the same typed governance envelope across these helpers.

Distinct intentional families are not, by themselves, architectural contradictions. The evidence does establish that a hash name or SHA-256 algorithm alone is insufficient to identify its semantic scope and exact bytes.

**Inferred:** A second implementation can reproduce selected families if it reproduces their complete input shape, conversion, comparator, numeric and byte rules. **Unsupported:** Executed conformance by any second implementation.

### 7.3 Replay: equality, simulation, and addressed input content

**Supported:** Replay reconstructs context from snapshots and resets selected fields for re-derivation. Governance invocation evaluates admissibility; provider/operational simulation consumes supplied recorded or simulated inputs. Missing provider attempts and duplicates fail explicitly.

This is positive replay evidence, not execution of the full original Chord program by a second runtime or a live provider. Exact provenance comparison and confidence-based acceptance are distinct.

**Supported addressing boundary:** `ReplayArtifactRegistry` stores concrete governance-envelope and RGE objects. Its "EffectiveIR" key addresses a governance projection, not the complete executable EffectiveIR. Its RGE key includes runtime version, ceilings and provider capabilities, but excludes workspace policy flags included by the admissibility hash.

D06 establishes all of the following locally:

- A typed governance envelope receives unequal admissibility and replay-registry hashes.
- Two RGEs differing in `allow_unsafe_operations` receive the same replay-registry key but different admissibility hashes.
- The second registration replaces the object resolved through the first key.
- Under committed strict-posture requirements, evaluating the resolved input changes from allowed to denied, with `runtime_admissibility.posture_requirement_violation`.

This is omitted hash input, not a SHA-256 collision. Both policy-distinct RGEs are valid fixture constructions; it is not an unknown-object fallback experiment.

**Unsupported:** A full replay-harness run demonstrating this replacement as an end-to-end execution divergence, or a foreign-runtime/network replay result. The local input-address and policy-decision witness stands without those stronger claims.

### 7.4 Provider selection: deterministic choice is not deterministic service

**Supported:** Binding validates explicit hints without silently falling back. Unhinted eligible records are sorted by provider name, version string and ID. D04 preserves the chosen provider under candidate reversal and rejects a disabled explicit hint.

The version comparison is lexical: the probe selects `1.10` before `1.2`. It is not a latest-semver assertion.

The orchestration named-phase mechanism separately records registry preference, annotation override, scena default and lexicographic fallback. ADR-0096 formalizes that bounded mechanism, not one universal selector for every binding lane.

**Supported:** Provider-capability envelopes sort and deduplicate allowed values; automatic selection and explicit-invalid rejection are exercised in D05. Provider metadata interpretation and invocation still cross Python/workspace/provider boundaries.

**Unsupported:** Identical live responses or side effects from identically selected providers. Selection repeatability cannot certify full runtime outcomes.

### 7.5 Governance evaluation: complete inputs and logical state matter

**Supported:** Fresh admissibility engines with matching requirements, complete RGE, context and fixed identity produce matching allowed decisions, selected provider and audit records in D05. This is meaningful local determinism evidence.

**Supported:** The workspace unsafe-operation flag is an actual policy input, not incidental metadata: strict posture diagnoses the enabled flag. D06 links omitted registry address material to differing evaluator results.

**Supported:** Each admissibility engine retains logical audit counter state. D10 repeats the same fixture call on one engine: both decisions remain allowed, but raw audit records and logical timestamps differ. Initial engine state/history is part of the observed audit behavior.

The two D10 start times differ by six milliseconds. Since replay normalizes timestamps to seconds, this probe does not establish different replay hashes. It establishes raw audit inequality and a state-lifetime boundary.

**Supported source-path qualification:** The source bootstrap constructs a permissive governor backend, fixed large limits and zero current concurrency/rate counters. Its allowed decisions carry wall-clock timestamps. A wrapper named GovernorRuntime does not prove all production backend policies were exercised, and the presence of these timestamps does not prove they enter the authoritative semantic digest.

The governance-intent specification explicitly excludes runtime/distributed re-execution. It is not evaluator reproduction evidence.

**Unsupported:** Full evaluator equivalence across independent runtimes, arbitrary backend states, concurrency histories and policy contexts.

### 7.6 Identity: portable algorithm versus supplied seed representation

**Supported:** The identity model is layered. Stable stage identity, frozen selection identity, execution identity and invocation identity need not share one format.

The admissibility fallback constructs UUIDv5 using the URL namespace and an explicit scena/hash seed. D07 reproduces that derivation. In this helper the scena identifier is `<unknown_scena>`; richer caller-supplied identities also exist, so the placeholder is not generalized to all executions.

Its wall-clock `timestamp_started` is outside the UUID seed. Repeated UUIDs can accompany unequal raw records. Provenance construction uses the logical execution-start audit event for its identity chain; raw start-time inequality is not proof of canonical provenance drift.

**Supported Python seed boundary:** The tool invocation helper canonicalizes a dictionary, then passes `str(canonical_seed)` to UUIDv5. This is Python dictionary representation, including its quotation and layout rules, rather than canonical JSON bytes. D11 reproduces that source formula and obtains different UUIDs from the dictionary-text and JSON-text encodings of the same fields.

Its invocation timestamp is derived from an epoch plus invocation index, providing a separate positive logical-time mechanism.

**Inferred:** A non-Python implementation can implement UUIDv5, but agreeing on the resulting identity requires agreement on the seed bytes. Using equivalent JSON fields is not sufficient for this helper.

**Unsupported:** Independently reproduced identities across all identity domains without relying on the current Python representation rules.

### 7.7 Transition chains and validation are bounded proofs

**Supported:** The state-transition engine hashes a prior-state root, then ordered transition records and evolved projected states. Predicate kind/expression/raw text and priority are carried. D03 shows priority changes affect the digest, repeated chains match and the input state is not mutated.

The projection advances stage position/counter. It does not evaluate predicates, call providers or reproduce all mutable runtime evolution. The runtime loop folds recorded executed carriers into this snapshot at result construction. This is a bounded causal record, not proof that every output or memory mutation is bound by that chain.

**Supported:** The determinism validator checks shape, ordering, counters, trace/schema/termination and heuristic nondeterminism indicators. Its replay-determinism helper audits the same trace twice with the same Python auditor and compares canonical report strings.

**Unsupported:** Treating that check as an independently rerun program, independent auditor implementation or cross-runtime certificate.

## 8. Executed falsification probes

These are eleven bounded Python probe groups, not eleven foreign-runtime tests. D01-D09 were completed during investigation; D06 was extended with the direct policy-decision witness, and D10-D11 refined state and identity boundaries. Assertions passed. No implementation files or dependency manifests were changed.

| Probe | Inputs / operation | Observed result | Evidence scope |
|---|---|---|---|
| D01 | CIR metadata `1` versus `1.0`; compact equivalents; replay `0.12345641` versus `0.12345644`; shuffled dictionary keys | CIR bytes/hash equal; compact integer/float hashes unequal; both replay floats become `0.123456` and hash equally; unrounded compact hashes unequal; compact key permutation stable. | Actual local codec/hash behavior, not independent numeric conformance. |
| D02 | Canonical stages A/index 9 and Z/index 2, permuted; key pair U+E000/U+10000 | Stage order Z,A remains stable. Python code-point helper orders U+E000 first; constructed UTF-16 comparator orders U+10000 first. | Comparator model only; no foreign runtime or source-grammar test. |
| D03 | State a; conditional a->b carrier with expression `ready`, raw `when ready`, priority 0; repeat and change priority to 1 | Repeated chain equal; priority change alters digest; carrier retains predicate/priority; projected state b/counter 1/logical time 0; original state unchanged. | Pure projection, not provider or predicate execution. |
| D04 | Enabled Alpha versions `1.2`/`1.10`, disabled candidate, reversed input and explicit disabled hint | Unhinted selection is `v110`/`1.10` under both orders; disabled hint raises `runtime.binding.provider_disabled`. | Local binding/version comparator; no live provider response. |
| D05 | Committed governance fixtures; reversed allowed-provider inputs; fresh engines/fixed identity; invalid explicit provider | Allowed values normalize to alpha,beta; both select `provider.alpha`, allow and produce equal audits. Unknown explicit provider is denied with `runtime_provider_capabilities.provider_not_allowed`. | Complete fixed local inputs and fresh engine state, not EffectiveIR-only equivalence. |
| D06 | Typed `StringIR("high")` risk value; admissibility/replay hashes; two RGEs with unsafe flag false/true in a new registry; strict-posture evaluation before/after replacement | Same typed envelope gets unequal hash values; RGE replay keys equal, admissibility hashes unequal; second registration replaces resolved flag with true; evaluator changes allowed true -> false with posture-requirement diagnostic. | Actual address omission and local policy divergence. Default global registry untouched; no full harness or foreign execution. |
| D07 | Repeat fallback identity with digest `probe-digest`; reproduce UUIDv5 URL seed | Execution UUID repeats and matches explicit seed; raw records differ in start timestamp. | This fallback helper only; no canonical provenance drift established. |
| D08 | CanonicalTimestamp 12:00+02 and 10:00Z; bare ISO string; datetimes one microsecond apart | Wrapped timestamps normalize/hash equally; bare ISO text retains its supplied form; subsecond datetime difference disappears in replay hash. | Typed replay normalization domain, not raw timestamp equality. |
| D09 | Construct non-equivalent replay report with OUTCOME mismatch/confidence 0.9; substitute CONCURRENCY_DRIFT | First helper result is `approve`; concurrency-drift result is `reject_or_escalate`; exact equivalent flag remains false. | Direct acceptance-policy helper; these particular reports were not generated by the confidence calculator/harness. |
| D10 | Same requirements/RGE/context/fixed identity evaluated twice on one admissibility engine | Both allowed; raw audits unequal; first event times `2026-01-01T00:00:00+00:00` and `2026-01-01T00:00:00.006000+00:00`. | Engine-history/logical-clock witness, not different replay hashes after second normalization. |
| D11 | Reproduce invocation helper seed for tool `llm_generate`, provider `p`, index 1, kind `tool`, stage `s`; compare Python text with compact sorted JSON | Python-text UUID `9766da39-7045-58fc-94cc-6e55efee923b`; JSON-text UUID `8e620de2-a423-516c-b0ab-030723e176fd`; unequal. | Source seed-formula reproduction and counterfactual JSON encoding, not a full tool invocation or foreign implementation. |

### 8.1 Recorded hash/identity witnesses

D06 typed-envelope hashes:

```text
Admissibility: 72b12592bb739653eb9f379303234e9eba219db33a9f24d6eb1f6fcfd62cc419
Replay:        9c1366a52d185f65b229dda2c1567ade6982170e7551646cf993f1bf640bee7c
```

D07 fallback execution UUID:

```text
Seed: <unknown_scena>|probe-digest
UUID: f899668d-56a7-582b-8c2a-12961dba007a
```

D11 seed reproduction:

```text
Python text:
{'value': {'call_kind': 'tool', 'invocation_index': 1, 'provider_id': 'p', 'stage_id': 's', 'tool_id': 'llm_generate'}}

JSON counterfactual:
{"value":{"call_kind":"tool","invocation_index":1,"provider_id":"p","stage_id":"s","tool_id":"llm_generate"}}
```

The JSON counterfactual demonstrates seed sensitivity. It is not a proposed replacement format.

### 8.2 Existing accepted local witnesses retained

Pass 2 already established Python predicate/type behavior, including Boolean/integer equality, large-number float conversion, regex behavior and a subsidiary Python hash-seed-sensitive metric. Pass 3 established diagnostic-versus-canonical representation and projection boundaries.

These remain contextual evidence. The subsidiary hash-seed witness is not promoted to a core canonical-digest, routing or mesh-divergence claim. Unknown-object string fallback is not treated as permission for contract-valid public input.

## 9. Focused test evidence

The editor test runner did not discover these tests. The existing configured virtual environment was used; no installation or dependency change was required.

Executed command:

```bash
.venv/bin/python -m pytest \
  tests/scena/canonicalisation/test_ordering_policy_x5390.py \
  tests/scena/canonicalisation/test_hashing_contract_x5360.py \
  tests/unit/test_state_transition_digest.py \
  tests/unit/test_provider_binding_v1_x1355.py \
  tests/runtime_validation/test_runtime_governance_engine_golden_x588.py \
  tests/runtime_validation/test_replay_contract_x590.py \
  tests/runtime_validation/test_replay_harness_x593.py \
  tests/unit/test_determinism_contract_x549a.py -q
```

**Result: 95 passed in 0.37 seconds.**

The suites are [canonical ordering](../../../tests/scena/canonicalisation/test_ordering_policy_x5390.py), [canonical hashing](../../../tests/scena/canonicalisation/test_hashing_contract_x5360.py), [state-transition digests](../../../tests/unit/test_state_transition_digest.py), [provider binding](../../../tests/unit/test_provider_binding_v1_x1355.py), [governance goldens](../../../tests/runtime_validation/test_runtime_governance_engine_golden_x588.py), [replay contract](../../../tests/runtime_validation/test_replay_contract_x590.py), [replay harness](../../../tests/runtime_validation/test_replay_harness_x593.py), and [determinism validation](../../../tests/unit/test_determinism_contract_x549a.py).

**Supported:** Existing bounded Python behavior remains tested. **Unsupported:** Cross-runtime conformance, full source-bootstrap execution, arbitrary concurrency, real provider/network comparisons, distributed recovery or federation.

## 10. Durable findings

These eighteen findings preserve observations, not remediation instructions. "Implemented" below describes a present mechanism, not a neutrality rating.

| ID | Finding | Current reality / support | Evidence | Future evidence utility |
|---|---|---|---|---|
| CD-F01 | Deterministic architectural obligations exist and are substantive. | Implemented/declared; Supported contract presence and bounded local execution. | CD-E01-E04; D02-D05; tests. | Preserve the positive baseline instead of equating absent foreign execution with absent contracts. |
| CD-F02 | "Identical outcome" has multiple noninterchangeable comparison scopes. | Implemented separate domains; Supported. | CD-E09-E13/E21; D01/D03/D08/D09. | Interpret hash, identity and replay claims at their actual scope. |
| CD-F03 | Authored ordering is constrained, but concrete comparator/navigation roles remain implementation-sensitive. | Partial cross-runtime evidence; Supported local ordering; independent agreement Unsupported. | CD-E01/E05-E08; D02. | Preserve authored, graph, trace and arbitration distinctions. |
| CD-F04 | CIR, compact runtime and replay hashes do not share one scalar-to-byte equivalence relation. | Implemented; Supported. | CD-E09-E11; D01. | Retain codec-specific number, escaping and byte boundaries. |
| CD-F05 | Replay normalization can erase float and subsecond differences. | Implemented explicit bounded equivalence; Supported. | CD-E11; D01/D08. | Do not read normalized equality as raw-value equality. |
| CD-F06 | Admissibility and replay registration can hash the same typed governance envelope differently. | Implemented representation boundary; Supported. | CD-E12/E18/E24; D06. | Preserve hash-family and governance-projection traceability. |
| CD-F07 | A replay RGE key omits a policy input capable of changing an evaluator result. | Implemented address incompleteness; Supported local replacement/decision witness. | CD-E12/E17/E18/E24; D06. | Same addressed projection is not complete policy-input identity; not a cryptographic collision. |
| CD-F08 | Replay approval and exact equivalence are distinct. | Implemented bounded policy; Supported. | CD-E03/E12/E13; D09. | Preserve accepted threshold/concurrency limits without redefining authority. |
| CD-F09 | Transition digests bind predicate/priority and projected state, not complete re-execution. | Implemented; Supported. | CD-E02/E21; D03. | Interpret causal chain coverage without extending it to every mutable output. |
| CD-F10 | Deterministic provider choice does not establish deterministic provider service. | Implemented selection; Supported. External outcome equality Unsupported. | CD-E03/E14-E16; D04/D05. | Separate candidate/selection/freeze evidence from response evidence. |
| CD-F11 | Governance audit repeatability depends on complete policy/context and initial logical state. | Implemented; Supported fresh-input equality and reused-engine raw inequality. | CD-E17/E24; D05/D06/D10. | Preserve state-lifetime and actual evaluator-input boundaries. |
| CD-F12 | Stable execution UUIDs can accompany unequal raw identity records. | Implemented fallback; Supported. Canonical provenance drift not established. | CD-E13/E18; D07. | Distinguish seed identity, carried wall time and logical provenance time. |
| CD-F13 | Tool invocation UUID seeds include Python dictionary text. | Implemented Python representation coupling; Supported source/formula reproduction. | CD-E22; D11. | Portable UUIDv5 does not settle cross-runtime seed-byte agreement. |
| CD-F14 | The determinism validator's repeated audit is not independent runtime execution. | Implemented bounded validator; Supported. | CD-E20; tests. | Preserve the exact meaning of a passing local determinism check. |
| CD-F15 | Source-bootstrap governance evidence has a permissive-backend boundary. | Implemented source path; Supported inspection. Full backend equivalence Unsupported. | CD-E08/E19/E23. | Do not infer production policy coverage or hashed wall-clock leakage from wrapper/field presence alone. |
| CD-F16 | Logical semantic time, raw audit time, wall-clock carriage and replay-normalized time are distinct. | Declared/implemented bounded domains; Supported. | CD-E01/E11/E13/E18/E22; D07/D08/D10. | Preserve hashed-time requirements and avoid false time-equality claims. |
| CD-F17 | Python expression/type and IR projection boundaries remain relevant to outcome agreement. | Previously evidenced; Supported local boundaries; independent semantics Unsupported. | CD-E25, Pass 2/3 executed witnesses. | Retain cross-pass lineage without repeating those reviews or overstating helper-valid inputs. |
| CD-F18 | No complete independent-runtime outcome comparison was established. | Unsupported cross-runtime certification; bounded Python repeatability Supported. | Entire catalogue, probes and test scope. | Future interpretation must distinguish conformance evidence from architectural possibility. |

## 11. Evidence boundary register

| ID | Boundary | What was established | What was not established |
|---|---|---|---|
| CD-B01 | Implementation population | Actual Python mechanisms and tests. | A second runnable implementation or jointly executed corpus. |
| CD-B02 | Authority acceptance | Ratified semantic/selection/identity requirements retained. | New authority or universal foreign-runtime certification. |
| CD-B03 | Canonical families | Concrete bytes, normalizations and hash differences. | One universal canonical encoding or cross-language agreement on all inputs. |
| CD-B04 | Registry address witness | Same RGE key, replaced policy object, changed local evaluator result. | Full harness, distributed persistence or foreign-runtime replay divergence. |
| CD-B05 | Comparator witness | Actual Python helper versus constructed UTF-16 comparator. | Actual .NET/Rust/Go comparison or grammar-valid Unicode identifiers. |
| CD-B06 | Provider evidence | Local selection and explicit-invalid behavior. | Identical live response, side effect, network or environment. |
| CD-B07 | State/time evidence | Pure transition projection, logical counter history, timestamp normalization and stable seed identity. | Complete mutable-state binding or wall-clock-driven canonical provenance drift. |
| CD-B08 | Replay/approval | Recorded-input reconstruction, simulation, provenance comparison and acceptance helper behavior. | Full independent program re-execution or exact equivalence implied by approval. |
| CD-B09 | Bootstrap governance | Particular permissive backend/context and governed router present. | All production backend behavior or timestamp inclusion in semantic digests. |
| CD-B10 | Invocation seed | Reproduction of source dictionary-text UUID formula and JSON counterfactual. | Full tool invocation, a foreign implementation, or a newly selected wire format. |

## 12. Open questions preserved

These are evidence questions, not work commissions.

1. **CD-Q01:** Which complete input domain and byte/comparator/numeric rules would an independent implementation use for each distinct canonical family?
2. **CD-Q02:** Which replay input projection, including workspace policy and contextual state, is sufficient to identify all evaluator-relevant material across implementations?
3. **CD-Q03:** Which independent execution evidence would demonstrate authored-order, graph-iteration and governed-arbitration conformance on the same executable inputs?
4. **CD-Q04:** How would independently generated identities agree on all seed bytes, including the currently Python-text-based invocation domain?
5. **CD-Q05:** Which exact equality target is intended when a result is called deterministic: selected identity, normalized provenance, raw audit, complete outputs, or threshold approval?
6. **CD-Q06:** What independent evidence exists for evaluator/backend/provider agreement beyond fixed local fixtures and supplied simulation plans?
7. **CD-Q07:** Which initial logical state and lifecycle boundaries are carried sufficiently to reproduce audit history rather than merely policy outcomes?
8. **CD-Q08:** Which retained runtime fields are proven to satisfy the normative logical-only hashed-time rule, rather than merely being present in raw records?

## 13. Runtime-neutrality criteria and critical questions

| Criterion | Determination |
|---|---|
| RN-4: determinism derives from contracts/canonicalization/governance rather than Python behavior | **Supported in bounded mechanisms:** declared semantic rules and local canonical/selection/governance evidence. **Supported counter-boundaries:** Python seed/encoding behavior and incomplete replay policy addressing. **Unsupported:** Complete cross-runtime determinism under this criterion. |
| RN-5: replay is independent of runtime implementation | **Supported in bounded data/normalization and replay mechanisms. Inferred:** independent implementation of some recorded domains is possible. **Unsupported:** Complete non-Python replay execution and complete portable replay input identity. |

| Commissioned critical question | Pass 4 answer |
|---|---|
| Is Python an implementation or the architecture? | Contracts exist beyond Python, but supplied encoding, identity, lookup and evaluator details remain Python implementations. Complete neutral execution is Unsupported. |
| What breaks if Python disappears tomorrow? | Current executable derivations, object lookups, evaluator state and Python-text identity production disappear. Contracts and recorded data remain; a runnable replacement is not evidenced. |
| What contracts survive implementation replacement? | Authored semantic rules, scoped canonical/replay requirements and ratified selection/identity baselines survive as recorded constraints, not executable replacement proof. |
| Can EffectiveIR execute without Python semantics? | This pass adds identity/hash/evaluator boundaries to Pass 3. Complete execution remains Unsupported; structured portable data alone is insufficient. |
| Can replay survive runtime replacement? | Bounded record/normalization mechanisms are Supported; complete replacement replay remains Unsupported. |
| Can determinism survive runtime replacement? | **Inferred** for precisely reproduced bounded rules; **Unsupported** for identical complete outcomes without independent conformance evidence. |
| Can governance survive runtime replacement? | Requirements and policy concepts survive as contracts; independent evaluator/context/backend equivalence is Unsupported. |
| Is mesh execution contract based or implementation based? | This pass establishes no heterogeneous mesh execution. Registry/snapshot mechanisms are local Python evidence, not federation proof. Pass 5 remains separate. |
| Is the architecture genuinely runtime neutral? | Pass 4 supports partial contract-based determinism, not complete runtime-neutral determinism. |
| Which files provide evidence? | CD-E01-CD-E25 identify concrete contract, implementation, fixture and prior-report sources. |

## 14. Closing evidence statement

This pass actively tested stronger interpretations instead of accepting deterministic intent as proof. It found both real positive local mechanisms and concrete limitations: differing canonical domains, policy-distinct inputs sharing a replay address, Python-text invocation seeds, state-dependent raw audit records, and approval that is not exact equivalence.

The evidence therefore supports **bounded Python repeatability with substantive deterministic contracts**, while **complete independently implemented cross-runtime outcome equality remains unestablished**. This conclusion neither rejects the ratified bounded selection/identity baseline nor establishes a replacement-runtime or federation mandate.
