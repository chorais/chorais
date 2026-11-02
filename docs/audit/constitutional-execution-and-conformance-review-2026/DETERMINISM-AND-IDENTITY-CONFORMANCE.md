# Determinism and Identity Conformance

## 1. Review identity

| Field | Record |
|---|---|
| Review / pass | Burn Batch 05 / Pass 5 - Determinism and Identity Conformance Review |
| Date / baseline | 2026-10-31 / `bdf56e96248d167532fd74fe7e13c08938b692e5`, inspected working tree |
| Inputs | [Pass 1](CONSTITUTIONAL-BEHAVIOUR-INVENTORY.md), [Pass 3](CONFORMANCE-DOMAIN-ANALYSIS.md), accepted Batch 04 and actual source |
| Status | Evidence only; no canonicalization redesign, new identity domain, tolerance or conformance certification |

## 2. Constitutional determinism is scoped

**Supported obligations:** authored-order derivation, predicate/priority carriage,
logical semantic hashed time, canonical state fold, deterministic
selection/freeze, re-derived replay identity and recorded-input replay.
[ADR-0078](../../adr/0078-effective-ir-v2.md#ratification-record-2026-10-16),
the [semantic annex](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md),
[ADR-0096](../../adr/ADR-0096-deterministic-selection-identity-freeze.md),
[ADR-0100](../../adr/ADR-0100-architectural-identity-model.md),
[ADR-0104](../../adr/ADR-0104-resolution-selection-admission-candidate-sets.md)
and [ADR-0105 18B](../../adr/ADR-0105-provenance-trust-integrity.md:843)
provide the basis.

**Supported qualification:** [ADR-0106](../../adr/ADR-0106-chord-query-surfaces-collection-semantics.md:211)
requires deterministic ordered traversal where ordering matters, while admitting
unordered traversal as a distinct model. Determinism is not a requirement that
all raw sequences, timestamps, unrelated hash families or live service responses
are identical.

**Inferred:** an independent deterministic match is meaningful only with an
identified input/state/environment domain and a declared comparator. No new
definition or certification bar is adopted here.

## 3. Hash-Family Register

These are observed/scoped comparison surfaces, not newly established
architectural identity categories.

Every HF row is **Supported** as a local mechanism or stated scoped rule, not as
independently demonstrated cross-runtime equality.

| ID | Family / concrete evidence | Input and byte scope | Existing equality meaning | Constitutional versus implementation boundary |
|---|---|---|---|---|
| HF-01 | CIR semantic hash: [serialization](../../../chorais/scena/canonicalisation/serialisation.py), [hashing](../../../chorais/scena/canonicalisation/hashing.py) | CanonicalScena fields under its codec, with hash cleared; separate provenance outside bytes. | Same canonical bytes give the same SHA-256 within this codec. | CB-06/07/08 obligations; CB-34 exact scalar/byte detail is locally defined. |
| HF-02 | Compact runtime/part digests: [canonical helper](../../../chorais/runtime/canonical.py) | Compact structural runtime payload and its own JSON/scalar rendering. | Same compact normalized payload/bytes; B4 D01 distinguishes integer and float. | CB-35, not automatic CIR/replay equivalence. |
| HF-03 | Admissibility governance/RGE hashes: [helpers](../../../chorais/runtime/admissibility.py:2240) | Governance IR projection; fuller RGE policy inputs; sorted compact JSON with default string conversion. | Commitment to this helper's included fields/encoding. | CB-20/21/26 significance; CB-37/45 actual encoding and scope differ from replay addresses. |
| HF-04 | Replay registry addresses: [registry](../../../chorais/runtime/replay_harness.py:61) | Governance projection and reduced RGE payload through replay canonical hashing. | Local lookup key, not complete executable/policy equality. | CB-37; accepted B4 D06 demonstrates omitted policy coverage and replacement. |
| HF-05 | Replay/provenance hashes: [codec](../../../chorais/runtime/replay_contract.py), [comparator](../../../chorais/runtime/provenance_chain.py:71) | Replay-normalized structural payload; six-decimal floats, typed UTC-second times; provenance identity hashing clears canon_confidence. | Equality of the scoped chain/outcome/schema commitment, not every ReplayResult audit/trace field or confidence/approval score. | CB-14/20/36; the technical byte profile is not universal semantic hashing. |
| HF-06 | State-transition digest chain: [fold](../../../chorais/runtime/state_transition.py) | Prior root, ordered carried transitions and projected evolved state. | Equal roots/carriers/projections yield equal chain digests locally. | Constitutional CB-08/09/10; complete memory/output/effect commitment is unestablished. |
| HF-07 | Persona capability lineage and provider invocation freeze: [lineage](../../../chorais/persona/capability_resolution.py), [orchestration](../../../chorais/runtime/orchestration_surface.py) | Domain-local resolved lineage or canonical invocation/frozen selection material. | Repeatable frozen domain identity; not one universal runtime ID. | CB-13/16; ADR-0100 preserves layered forms and the cognition evidence boundary. |
| HF-08 | Signed communication identity/content: [serializer](../../../sutarti/engine/communication/serializer.py), [signer](../../../sutarti/engine/communication/signer.py), [verifier](../../../sutarti/engine/communication/verifier.py) | Communication-specific scalar/Unicode/newline bytes, signed envelope fields and freshness checks. | Verified signed content in that envelope domain. | CB-16/23/41; not EffectiveIR execution, all admission or complete runtime-result equality. |

**Supported:** SHA-256 or the word "canonical" does not identify included fields,
normalization, version, seed or equality relation. [Batch 04 D01/D06](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes)
already provides concrete numeric and addressing witnesses.

## 4. Identity-family interpretation

The ratified model has its own ten identity categories and twelve evidenced
forms; this table samples material conformance surfaces without replacing that
model or claiming a new exhaustive identity census.

| Surface | Existing constitutional meaning | Current implementation / equality boundary |
|---|---|---|
| Registry and category identity | [ADR-0100 categories](../../adr/ADR-0100-architectural-identity-model.md#identity-categories): identity-keyed access and partitioned categories. | Access host is not identity authority; keys alone do not prove policy/admission equality. |
| Plugin identity | [ADR-0101 6](../../adr/ADR-0101-plugin-distribution-manifest-identity.md#6-identity-model): immutable realised identity includes deployment version; shorthand resolves concretely. | Evolving syntax and compatibility rules must not be silently reduced to name or latest-version labels. |
| Scena and semantic-stage identity | [Annex 2.2](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md#22-stage-identity-ordering-and-entry-resolves-s8-x6-s10), ADR-0100. | Authored/canonical/run IDs occupy different scopes; nonrandom identity does not imply one common format. |
| Execution identity | ADR-0100: scena/effective-IR-derived deterministic execution identity, not wall-clock start. | [Fallback](../../../chorais/runtime/admissibility.py:2303) uses URL-namespace UUIDv5 and placeholder scena identity; caller-supplied identity has a wider domain. |
| Selection identity | ADR-0096 and ADR-0100: frozen winner, tie-break, evidence and re-derivation. | A matching selected ID alone omits candidate/policy provenance. |
| Canonical provider-invocation identity | ADR-0100 invocation category and canonical invocation re-freeze. | Domain-local canonical invocation hash is not automatically the tool metadata UUID formula. |
| Runtime tool invocation metadata ID | Deterministic invocation architecture is relevant, but its exact seed implementation is not made exclusive by ADR-0100. | [Tool helper](../../../chorais/runtime/tool_invoker.py:546) uses Python dictionary text for UUIDv5; seed-byte agreement is necessary for this formula's equality. |
| Capability and lineage identity | ADR-0100 persona-domain composite identity and lineage digest. | Cognition provides evidence/patterns, not universal architectural identity authority. |
| Dependency identity | ADR-0100: identity-keyed graph references and routing participation. | Unknown references/graph order are not made valid by identical string representation. |
| Provenance identity | ADR-0100 and ADR-0105: committed/auditable lineage and immutable history. | A matching hash does not prove source truth, current trust or full historical retrieval. |
| Participant/envelope identity | Layered identity and federation observations are relevant constraints. | Presence ID, fallback communication ID and signed content ID are not interchangeable execution certificates. |

**Supported:** [ADR-0100 amendment A4](../../adr/ADR-0100-architectural-identity-model.md#identity-participation-model)
explicitly says current implementations evidence the freeze pattern but do not
exclusively define it. Its identity-retirement and durable-persistence bounds
remain unchanged. Neither this table nor the Python reference interpretation
collapses those bounds.

## 5. Determinism and Identity Register

| ID | Finding / lineage | Status | Evidence | Limit |
|---|---|---|---|---|
| DI-01 | Determinism obligations exist beyond source-language behaviour; CB-04/05/08/09/10/13/14/20/22/25. | Supported | Ratified/consumed semantic rules and ADR-0096/0104/0105/0106. | No complete cross-runtime execution certificate. |
| DI-02 | Byte equality is domain-specific; CB-34/35/36/45, CD-04/07/13, HF-01/02/05. | Supported | Accepted B4 D01: CIR 1/1.0 equal, compact unequal; nearby replay floats normalize equally. | Different profile results are not automatically a constitutional contradiction. |
| DI-03 | Lexical rules need their actual comparator scope; CB-04/25/33/42, CD-14. | Supported | B4 D02/D04: code-point versus constructed UTF-16 ordering; lexical provider version selection. | No foreign runtime or source-grammar acceptance of the Unicode keys was demonstrated. |
| DI-04 | Stable provider selection is not stable live response/effect; CB-13/29/33, CD-15. | Supported | B4 selection and provider boundaries, actual binding source. | Live provider or whole-outcome determinism is not established. |
| DI-05 | Semantic logical time differs from raw audit and normalized replay time; CB-09/36/39, CD-07/14. | Supported | B4 D07/D08/D10 and source codecs. | Raw six-millisecond audit differences do not prove replay hash differences. |
| DI-06 | State-transition equality commits a projected causal record, not all program effects; CB-10/49, CD-06, HF-06. | Supported | B4 D03 and state-transition/result-construction source. | Same chain is not complete predicate/provider/memory re-execution. |
| DI-07 | Layered identities and freeze are constitutional patterns, not one Python object/formula; CB-16/17/24. | Supported | ADR-0100 A3/A4 and ADR-0101 identity rules. | No universal identity byte grammar, authority transfer or exclusive Python designation. |
| DI-08 | UUIDv5 alone does not determine invocation equality; CB-38/45, CD-12. | Supported | B4 D11 and tool metadata helper: Python-text and JSON-text seeds yield different UUIDs. | Formula reproduction/counterfactual bytes are not independent tool/runtime execution or a proposed new encoding. |
| DI-09 | Stable execution UUID does not imply equal raw record or complete semantic input identity; CB-17/39/45. | Supported | B4 D06/D07; placeholder scena helper and governance-projection hashing. | Placeholder scope is not generalized to every caller-supplied identity. |
| DI-10 | Local determinism validation is repeated audit, not independent program/evaluator execution; CB-40/49. | Supported | [Validator](../../../chorais/runtime/determinism_contract.py:458) audits the same trace twice. | No complete constitutional-reference or foreign-runtime certificate. |
| DI-11 | Communication content identity is not runtime conformance; CB-23/41/50, CD-17, HF-08. | Supported | B4 signed JSON, routing, version and remote-claim evidence. | Verified envelopes/presence do not establish received-IR execution. |
| DI-12 | Complete independent identity/determinism equality requires agreed scoped input, bytes and relation; CB-28/42/43/44/45/46/49. | Inferred | DI-01 through DI-11 and [domain analysis](CONFORMANCE-DOMAIN-ANALYSIS.md). | No new profile, tolerance, seed grammar or standard is chosen. |

## 6. When are byte-for-byte matches evidenced as relevant?

| Comparison assertion | Byte equality relevance | Scope and unresolved issue |
|---|---|---|
| Same canonical payload/hash under an identified codec | Supported local exact byte target. | Included fields, scalar normalization, hash clearing and version must be the same; constitutional universal adoption is not established. |
| Same UUIDv5 under the inspected invocation helper | Supported exact seed sensitivity. | Namespace, field selection, ordering and Python text encoding matter; matching abstract JSON fields is insufficient. |
| Same normalized replay provenance | Supported normalized-domain relation and hash comparison. | Raw bytes/values can differ before normalization; full independent input/evaluator execution remains unestablished. |
| Same selected/frozen identity | Supported scoped deterministic identity requirement. | Exact complete encoded bundle/profile across all languages is not supplied merely by a selected-ID match. |
| Same signed envelope content | Supported communication byte/signature relation. | Does not identify full program, governance policy or heterogeneous execution results. |
| Same complete program outcome | Unsupported complete byte/equality assertion. | No universal requirement that every output, diagnostic, timestamp, memory/effect or unordered structure be byte-identical was established. |

This analysis neither selects JSON as a replacement UUID seed nor requires a
foreign implementation to copy incidental Python representations. It records
the difference between reproducing the observed formula and satisfying the
applicable constitutional identity pattern.

## 7. Comparator and scalar boundaries

**Supported:** broad lexical or closed-operator wording does not, by itself,
settle Unicode code points versus code units, version strings versus semver,
Boolean/integer equality, exact large-integer arithmetic, regex dialect, null
versus absence, non-finite scalars or arbitrary object conversion.

The accepted [Python-coupling audit](../runtime-neutrality-and-mesh-federation-review-2026/PYTHON-COUPLING-AUDIT.md)
contains explicit local examples, including a process-seed-sensitive subsidiary
metric. That metric is not proof that canonical execution hashes use Python
`hash`, nor that an entire distributed decision drifted.

**Ambiguous / Supported observation:** relevant architecture and local technical
rules exist, but complete normative value/comparator composition for independent
execution remains unestablished (CB-42/43/45/46).

**Unsupported:** identical algorithm names, hash labels, schemas or UUID strings
suffice to demonstrate all constitutional equality domains.

## 8. Determination

Constitutional deterministic behaviour is real and scoped. Canonicalization,
identity and audit records nevertheless depend on complete input/normalization
and comparison domains. Python supplies observable details that cannot all be
silently promoted into architectural law.

The missing evidence is agreement and demonstration at named domains, not an
absence of deterministic architecture. The [master catalogue](CONSTITUTIONAL-CONFORMANCE-CATALOGUE.md)
retains DI-01 through DI-12 and HF-01 through HF-08; no implementation, new
identity category or certification decision is created.
