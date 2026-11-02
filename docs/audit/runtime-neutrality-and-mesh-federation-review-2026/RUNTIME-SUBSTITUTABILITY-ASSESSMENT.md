# Runtime Substitutability Assessment

## Review Identity

| Field | Value |
|---|---|
| Programme | Chorais Strategic Review Programme |
| Burn batch | 04 - Runtime Neutrality and Mesh Federation Reality Review |
| Pass | 1 - Runtime Substitutability Assessment |
| Question | What would a second runtime actually need to implement? |
| Review date | 2026-10-31 |
| Repository snapshot | HEAD `bdf56e9`, with the existing working tree inspected; not a clean-checkout certification |
| Status | Pass 1 evidence report complete; not an acceptance or authority act |
| Method | Targeted contract and source inspection, historical-path reconciliation, local falsification probes, and focused Python tests |
| Boundary | No second runtime, cross-language execution, network federation, or end-to-end source execution was demonstrated by this pass |

This is an architectural reality assessment, not a code-remediation package,
roadmap, runtime commission, governance change, or release-readiness assessment.
Passes 2-7 remain separate work. Their conclusions are not presumed here.

## 1. Executive Assessment

**Chorais has explicit semantic, governance, envelope, and deterministic-processing
contracts, but the inspected evidence does not establish a fully substitutable,
implementation-neutral runtime boundary.**

The executable path inspected is more precise than either simplified chain in
the commission:

```text
Chord source
  -> Chord AST / file IR
  -> ScenaEffectiveIR
  -> ScenaAST
  -> validation / expansion / CanonicalScena
  -> runtime context / ExecutablePlan / RuntimeStep records
  -> DefaultRuntimeLoop and Python adapters
  -> RuntimeResult / trace / digest surfaces
```

The bridge declares the intermediate forms explicitly [E04]; the bootstrap
constructs concrete Python adapters and invokes the concrete loop [E05].
EffectiveIR is present in this source path, but it is not the direct public
input to `RuntimeLoopProtocol.run` [E06]. Consequently, a second runtime cannot
be presumed to replace the final box by merely parsing EffectiveIR JSON.

- **Supported:** explicit construction rules, closed vocabularies, structural
  envelopes, governance relations, trace schema, provider-binding rules, replay
  serialization, and Python execution interfaces exist.
- **Inferred:** significant parts of these contracts could be implemented in
  another language, given independently matched value semantics and boundary
  transformations.
- **Unsupported:** a complete runtime replacement that executes the same
  EffectiveIR without deriving behavior from Python, identical cross-runtime
  outcomes, portable replay execution, or heterogeneous mesh participation.

The strong claim that Python contributes *no* execution semantics fails a local
falsification check: the predicate evaluator uses Python equality and truthiness
[E14, V02]. This does not prove that a non-Python runtime is impossible. It shows
that a substitute must know which behavior is contractual and which behavior is
currently supplied by the reference implementation.

## 2. Evidence Interpretation and Rating Rubric

### Claim labels

| Label | Meaning in this report |
|---|---|
| Supported | Directly supported by the cited contract, source, recorded history, or explicitly described local execution |
| Inferred | Plausible architectural consequence of supported evidence; not independently demonstrated |
| Unsupported | Not established by the evidence inspected; not a proof of impossibility or universal absence |

Support for a *written rule* does not certify its implementation. Support for a
*Python behavior* does not establish that behavior as architectural law.
Confidence describes the bounded finding, not confidence in universal absence.

### Surface ratings

These are review-local substitutability ratings, not new governance categories,
evidence classes, or acceptance thresholds.

| Rating | Substitutability interpretation |
|---|---|
| Excellent | Independently consumable contract, complete material semantics, and demonstrated replacement/conformance evidence |
| Good | Substantial explicit rules with limited translation required; independent conformance not demonstrated |
| Partial | Useful contract material exists, but material shapes, semantics, or transformations still depend on interpreting source |
| Weak | Primarily implementation-specific interfaces or scope outlines; insufficient independent replacement boundary |
| Absent | No relevant contract or implementation evidence found within the inspected surface |

The seven ratings are not averaged. A strong invariant description cannot
compensate for an incomplete execution or replay boundary. No surface earns
Excellent without independent replacement evidence.

### Accepted review lineage

- [Burn Batch 01 authority findings](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md):
  architectural law, implementation evidence, demonstration, and operational
  proof remain different; generalized integration patterns are bounded evidence.
- [Burn Batch 02 authority findings](../adoption-and-discoverability-review-2026/ADOPTION-AUTHORITY-FINDINGS.md):
  catalogue breadth and documented technical relationships do not prove
  capability absence, ecosystem readiness, or adoption.
- [Burn Batch 03 authority findings](../documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-AUTHORITY-FINDINGS.md):
  runtime-engineer explainability does not establish runtime correctness,
  current suite health, or interoperability.

Those reviews are consumed as accepted context, not repeated or converted into
proof of runtime neutrality.

## 3. Primary Evidence Catalogue

Line locations refer to the inspected working tree. Historical test results
remain historical unless this pass explicitly reran them.

| ID | Artefact and concrete location | Evidence and limitation |
|---|---|---|
| E01 | [ADR-0094](../../adr/ADR-0094-unified-stage-action-semantic-contract.md), Decision and Conformance | Closed invocation/predicate vocabularies, two-axis stage descriptor, derivation obligations, and one external contract with multiple internal implementations. Names v2 implementation anchors; not proof of a second language runtime. |
| E02 | [ADR-0078](../../adr/0078-effective-ir-v2.md), Ratification Record, lines 192-240 | Conditioned semantic ratification; lossless carriers, convergence, merge evidence, and digest obligations. Earlier B2.4 implementation/test entries cannot establish current source availability. |
| E03 | [RET-1 post-retirement map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md), sections 1-6; [retirement implementation](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-RETIREMENT-IMPLEMENTATION.md), phases R2/R3 and sections 9-12 | Records retirement of `pipeline_v2` and runtime-v2 modules, assimilation into retained forms, and the current source path. Implementation report header says validation executed, awaiting authority acceptance; this review does not supply that acceptance. |
| E04 | [Chord bridge](../../../chord/bootstrap/chord_to_scena.py), lines 1-48; [ScenaAST projection](../../../chorais/scena/ast.py), lines 218-295 | EffectiveIR is projected through AST, validation, expansion, and canonicalisation. Projection sorts records, unwraps values, resolves stage names, and converts non-string predicates to JSON strings. |
| E05 | [Bootstrap execution](../../../chord/bootstrap/run_chord.py), lines 584-625 and 665-749 | Source entry constructs context, in-memory memory backend, provider/tool/governance adapters, predicate evaluator, and `DefaultRuntimeLoop`; calls the loop with plan, state, and runtime steps. Source inspection, not an end-to-end run in this pass. |
| E06 | [Runtime loop](../../../chorais/runtime/runtime_loop.py), lines 48-110 and 142-220 | Structural execution-contract declarations and a Python Protocol whose inputs are concrete context/plan/state/step classes. Sequencing follows plan/router; specification placeholders do not by themselves demonstrate enforcement. |
| E07 | [Runtime classes](../../../chorais/runtime/runtime_classes.py), lines 180-281 and 771-855; [ScenaRuntime](../../../chorais/runtime/scena_runtime.py), lines 1-42 | Logical clock, frozen context, mapping/tuple normalization, governance defaults, dataclass-shaped serialization, and explicit session container. These are Python model and constructor behaviors. |
| E08 | [Runtime invariants](../../design/architecture/runtime_invariants.md), Context through Serialization; [data model](../../design/architecture/runtime_data_model.md) | Substantial context/plan/state/routing/tool/trace rules, expressed partly in Python terms. Older frozen baseline and future-enforcement wording are not a complete current-path audit. |
| E09 | [API freeze manifest](../../../chorais/runtime/api_freeze_manifest.json); [API freeze contract](../../runtime/api_freeze_contract.md) | Frozen Python modules, exported symbols, envelope field sets, metadata fields, and selected error codes. Python API compatibility is not an independent runtime protocol. |
| E10 | [Runtime envelopes](../../runtime/envelopes.md), lines 1-62; [trace JSON schema](../../spec/runtime/runtime_trace_schema.json), lines 1-95 | Named tool/MCP envelopes, replay-metadata checks, and a language-independent JSON trace shape with required fields, closed enums, and nonnegative logical time. Trace schema is not a complete execution schema. |
| E11 | [Governance runtime envelope](../../spec/runtime/governance-runtime-envelope.md), lines 1-145 | RGE/RIE/RAR shapes; capability subset/narrowing rules; empty lists mean no capability; execution identity excludes wall-clock start time. Includes Python-style type notation. |
| E12 | [Admissibility source](../../../chorais/runtime/admissibility.py), `RuntimeAdmissibilityEngine` and lines 2294-2328 | Concrete Python governance evaluator and UUIDv5 identity construction. The inspected identity helper uses `"<unknown_scena>"` as its scena ID; actual-scena identity propagation cannot be inferred from the general rule alone. |
| E13 | [Replay specification](../../spec/runtime/replay-contract.md), lines 1-110 | Explicit replay domains, no live provider/network variability, compact canonical JSON, six-decimal float normalization, timestamps, SHA-256 hashes, and equivalence rules. Specification explicitly references foundational dataclasses. |
| E14 | [Predicate evaluator](../../../chorais/runtime/predicate_evaluator.py), lines 180-276; [PredicateIR](../../../chorais/runtime/executable_plan.py), lines 21-34 | Python `bool`, equality, tuple indexing, attribute lookup, and numeric conversion determine local behavior. `expression` is annotated string/None while evaluator tests construct mapping expressions. |
| E15 | [Replay source](../../../chorais/runtime/replay_contract.py), lines 330-412 and 525-580 | Serialization/deserialization and normalization implemented. Dataclasses expand structurally; unsupported objects fall through to `str(value)`. Helper acceptance does not define valid public wire values. |
| E16 | [Replay harness](../../../chorais/runtime/replay_harness.py), lines 1-124 | Imports Python admissibility/provider/operational simulation; hash lookup stores concrete `GovernanceEnvelopeIR` and RGE objects in memory. Replay parsing is not the full replay execution dependency. |
| E17 | [Canonical digest family](../../../chorais/runtime/canonical.py), lines 1-72; [state transition chain](../../../chorais/runtime/state_transition.py), lines 1-131 | Compact canonical JSON and SHA-256; chain includes predicate kind/expression/raw, priority, topology, and state. Source explicitly distinguishes this family from pretty runtime and replay families. |
| E18 | [Provider adapter](../../../chorais/runtime/provider_adapter.py), lines 1-123 | Capability/target/result records, Python workspace and adapter Protocols, concrete `PersonaRuntimeContext`, and host callback invocation. Local adapter substitution exists; cross-language substitution is not shown. |
| E19 | [Provider binding v1](../../../chorais/runtime/provider_binding_v1.py), lines 1-58 and 128-180 | Declarative provider name/version/capability/parameters; hint validation and deterministic candidate sorting by name, version, ID. Selection rule is source-evidenced, not cross-language tested. |
| E20 | [EffectiveIR specification](../../spec/chord/chord-effective-ir.md), lines 1-107; [ScenaEffectiveIR model](../../../chord/ir/types.py), lines 912-954 | Frozen construction/ordering/governance rules and explicit effective stage/entry/registry/resource/replay/merge fields. Dataclass declaration alone does not establish a wire schema or full execution semantics. |
| E21 | [Contract-suite index](../../../ecosystem/runtime-contract-suite/README.md); [invocation entry](../../../ecosystem/runtime-contract-suite/evaluator-runtime/entries/invocation-contract.md); [replay-debug contract](../../../ecosystem/runtime-contract-suite/replay-debug/contract.md); [ADR-0071](../../adr/0071-runtime-contract-suite.md) | Suite identifies itself as an implementation scaffold; inspected entries list scope/rules, not complete executable independent-runtime conformance. ADR-0071 is documentation-only. |
| E22 | [Sutarti runtime](../../../sutarti/runtime/core.py), lines 1-130; [mesh guide](../../guides/mesh-configuration.md), Concepts and Quick Start | Mesh mode and presence/capability/endpoint structures exist in Python source. Guide describes networking workflows. Neither establishes independently implemented runtime participation. |
| E23 | [Package manifest](../../../pyproject.toml), lines 1-40 | Installed toolchain declares Python requirement, ANTLR Python dependency, and Python CLI entrypoints. This is packaging evidence, not proof that the architectural model inherently requires Python. |
| E24 | [IR bridge tests](../../../tests/unit/test_effective_ir_to_scena_ast_x5410a1.py); [predicate tests](../../../tests/unit/test_predicate_evaluator_x543b.py); [API-freeze tests](../../../tests/unit/test_runtime_api_freeze_x141.py) | Focused local behavioral/API evidence; this pass's executed results and collection failure are recorded in section 9. |

### Historical path reconciliation

The source absence of `chord/pipeline_v2` modules and runtime-v2 modules was
initially a possible discrepancy with older ADR implementation entries.
RET-1 records explain their archive retirement [E03]. It is therefore **not**
classified here as a newly discovered missing-runtime defect.

ADR-0094's original decision names a v2 spine, while RET-1 records the retained
`DefaultRuntimeLoop` path and future ADR/blueprint housekeeping [E01, E03].
This report preserves that chronology rather than silently rewriting the ADR,
assuming retirement acceptance, or treating stale implementation names as live
execution evidence. The semantic obligations and current module names must be
read separately.

## 4. Substitutability Surface Assessment

| Surface | Rating | What a second runtime would actually need to implement | Supported evidence | Unresolved replacement boundary |
|---|---|---|---|---|
| Contracts | Partial | Effective-stage/action vocabulary, transition mapping, ordered derivation, governance/default/profile interpretation, and admissibility/error outcomes | Explicit semantic and EffectiveIR rules [E01, E02, E20] | A complete independent contract binding input values to every execution outcome was not established. Suite scaffold does not fill that boundary [E21]. |
| Interfaces | Weak | Define an ingestion boundary; reproduce any upstream EffectiveIR-to-canonical/plan translation inside the substitute, or consume an independently specified translated form; implement loop, stage, router, provider/tool/memory interactions | Real Python Protocols and source entry path [E04-E07, E18] | Loop receives Python plan/context/state/step objects, not a versioned portable EffectiveIR execution request. Existing Protocols are local extension seams. |
| Invariants | Good | Immutable logical context and plan, valid entry/edges, nonnegative counters/ticks, explicit termination, error/result consistency, closed trace kinds and ordering | Substantial written rules, constructors, and trace schema [E07, E08, E10] | Python immutability mechanisms are not mandatory cross-language representations. Complete current-path enforcement and value-domain closure were not tested. |
| Envelopes | Partial | Preserve tool request/success/error/MCP fields, governance/identity/audit structure, replay metadata, required/optional distinctions, and exact validation/error outcomes | Field freezes, concrete envelope docs, JSON trace schema [E09-E12] | Field sets do not completely define nested arbitrary payloads, numeric domains, object conversion, or a universal runtime wire protocol. |
| Replay | Partial | Parse provenance/context/result/simulation records; resolve exact input artefacts; reproduce governance/provider/operational/identity domains; match serialization, hashes, and equivalence | Serialization/deserialization, explicit replay domains, Python harness [E13, E15, E16] | Non-Python execution, independent artefact retrieval, and identical replay semantics are not demonstrated. Hash-addressed Python in-memory objects are not a portable retrieval protocol. |
| Governance | Partial | Preserve envelope/profile/default precedence, ceiling and capability narrowing, identity propagation, admissibility, decisions, and audit/hash relationships | Explicit relation and envelope rules, Python evaluator/identity code [E11, E12] | General rules do not establish complete independent evaluation semantics or actual identity propagation in every path; placeholder identity observed in one helper. |
| Provider contracts | Partial | Capability declaration, hint validation, deterministic binding, request/result normalization, tool governance, and error/replay records, while separating binding from action intent | Binding data and sorted selection; adapter Protocol; envelope fields [E01, E10, E18, E19] | Concrete host callbacks and context objects remain Python. Provider wire compatibility is not equivalent to runtime-replacement compatibility. |

Good for invariants means substantial *specified constraints*, not certified
runtime neutrality. No Excellent rating is supported. Absent would incorrectly
erase the real contract and implementation evidence on these seven surfaces.

## 5. Concrete Replacement Burden

### 5.1 Choose and preserve the actual boundary

**Supported:** the public bootstrap accepts Chord source; the runtime loop
accepts translated context, plan, state, and steps [E04-E06].

**Inferred:** a substitute consuming EffectiveIR would also require the
semantics currently exercised between EffectiveIR and the loop: value
unwrapping, stage and edge mapping, default/priority derivation, profile and
governance propagation, canonicalisation, and plan construction.

**Unsupported:** that EffectiveIR serialization alone already supplies all of
those transformations, or that a non-Python runtime can currently plug into the
bootstrap without changing its construction of concrete Python components.

### 5.2 Separate wire values from implementation objects

The trace schema and named envelopes provide useful structural boundaries
[E10]. Context and plan classes also serialize structurally [E07]. However,
Python constructor checks, read-only mappings, tuples, dataclass reflection,
and open payload values participate in the implementation.

A substitute needs equivalent observable constraints, not Python's object
layout. Determining exactly which fields and value conversions are observable
remains necessary. For example, compile-time-only IR provenance is not
automatically a public wire field simply because it is stored on a dataclass.

### 5.3 Match execution values, not just vocabulary

`always`, `conditional`, and `error` are explicit predicate categories.
Within conditional evaluation, Python supplies truthiness, equality,
attribute/path behavior, and float conversion [E14].

The public evaluator probe returned true for `eq(true, 1)` [V02]. Tests also
construct mapping expressions despite the string annotation in `PredicateIR`
[E14, E24]. This is a concrete boundary inconsistency, not proof that every
compiled Chord condition exercises the same case. A substitute using a strictly
typed string field or type-distinct boolean/numeric equality cannot assume it
matches the exercised Python behavior.

### 5.4 Preserve canonicalization domains

At least three inspected families are intentionally distinct:

| Family | Inspected behavior | Relevant source |
|---|---|---|
| Runtime object display/serialization | Sorted JSON keys, two-space indentation, no replay six-decimal normalization | [E07] |
| Canonical transition/digest family | Compact JSON, ASCII escapes, SHA-256, ordered transition-chain parts | [E17] |
| Replay/provenance family | Compact JSON, six-decimal float normalization, canonical timestamps/UUID strings, SHA-256 | [E13, E15] |

Their difference is explicitly recorded in the canonical source [E17], so this
pass does **not** call different whitespace/precision a contradiction.
Cross-runtime equivalence must match the correct family and hash-input domain,
not a generic label of "canonical JSON."

The replay normalizer's unknown-object string fallback is a further boundary
hazard [E15, V03]. A local object representation included an address. That is
evidence about permissive helper behavior, **not** proof that such an object is a
valid replay artefact or that conforming replay records are nondeterministic.

### 5.5 Reproduce replay dependencies and governance decisions

Parsing serialized provenance is supported [E15]. Running replay also involves
Python governance and simulation logic and artefact lookup [E16].

The harness's EffectiveIR lookup stores a governance envelope, not necessarily
an entire executable EffectiveIR program. Consequently, a replay artefact
parser, a governance replay engine, and a full replacement runtime are three
different capabilities. None is interchangeable proof of the others.

### 5.6 Bind capabilities independently of execution identity

The provider-binding envelope is value-oriented, and deterministic candidate
sorting is concrete [E19]. The adapter interface, however, takes Python context
objects and calls a workspace implementation [E18].

**Inferred:** provider name/version/capability/parameters can be represented in
other languages. **Unsupported:** current provider integration establishes
complete non-Python runtime substitution, or that provider selection and
recovery policies have identical behavior across untested implementations.

## 6. RN-1 to RN-7 Preliminary Register

These are Pass 1 judgments, not the final Burn Batch 04 register.

| Criterion | Supported | Inferred | Unsupported / evidence boundary |
|---|---|---|---|
| RN-1 Replaceable implementations | Local Python interfaces and component injection [E06, E18] | Some interfaces and semantic transformations are reimplementable | Replacement without deriving behavior from Python has not been demonstrated; bootstrap constructs Python components [E05]. |
| RN-2 Python-independent contracts | Structural trace/envelope rules and many value-level invariants [E08, E10, E11] | Equivalent data models can exist in other languages | Complete independence of state/context/plan/error/replay semantics is not established by dataclasses and Protocols [E07, E14-E16]. |
| RN-3 Portable EffectiveIR | Explicit effective fields, construction and semantic derivation rules [E01, E02, E20] | Other languages could represent these structures | Independent ingestion plus complete execution without Python semantics is unproven. Portability remains Pass 3's question. |
| RN-4 Contract-based determinism | Explicit ordering, logical time, canonical families, hash/digest rules [E08, E13, E17, E19] | Many deterministic outcomes could be reproduced with exact rule matching | Full semantic closure is not established; Python equality/truthiness and numeric formatting still contribute behavior [E14, V02]. |
| RN-5 Independent replay | Explicit serialized artefacts and equivalence domains [E13, E15] | Non-Python parsing is structurally plausible | Independent artefact resolution, governance/simulation execution, and matching equivalence are unproven [E16]. |
| RN-6 Independent provider integration | Binding records and request/result fields [E10, E19] | Capability binding has a value-oriented subset | Python callback/context seam and untested behavioral equivalence remain [E18]. |
| RN-7 Contract-based mesh participation | Python mesh/presence structures and networking documentation [E22] | Presence fields suggest a representable participation boundary | No independently verified execution-admission/compatibility protocol or heterogeneous participation demonstrated in Pass 1; full assessment deferred to Pass 5. |

**All-seven runtime neutrality is not established.** This conclusion preserves
the substantial supported contracts rather than equating incomplete proof with
architectural impossibility.

## 7. Durable Pass 1 Findings

Likely consumers below are informational evidence-use observations only. No
work, responsibility, authority, or programme scope is created.

| ID | Description | Evidence / affected artefacts | Claim / confidence | Current evidence status | Likely consumers | Evidence value / future utility |
|---|---|---|---|---|---|---|
| B4-P1-01 | Actual execution crosses EffectiveIR-to-canonical-to-plan boundaries before the loop; direct EffectiveIR execution cannot be presumed | E04-E06, E20 | Supported / High | Implemented source; full source run not demonstrated here | ECOS, DX | High / Runtime, Compiler |
| B4-P1-02 | Semantic contracts survive as explicit obligations even though concrete runtime-v2 modules were retired | E01-E03, E17 | Supported / High | Recorded semantic decisions plus retirement evidence; acceptance not supplied by this review | ECOS, GOV | High / ADR, Historical |
| B4-P1-03 | Frozen Python API and local Protocols are not independent-runtime conformance | E06, E09, E18, E21 | Supported / High | Implemented API and documentation scaffold | ECOS, RC | High / Runtime, Ecosystem |
| B4-P1-04 | Invariant and trace descriptions provide genuine value-level replacement material | E07, E08, E10 | Supported / High | Specified rules and selected implementation checks; complete enforcement unverified | ECOS, RC | High / Runtime |
| B4-P1-05 | Predicate values include Python-defined equality/truthiness and a string-versus-mapping expression boundary | E14, E24, V02 | Supported / High | Locally exercised evaluator; compiled-source reachability not established | ECOS | High / Runtime, Compiler |
| B4-P1-06 | Canonicalization is domain-specific; three inspected families have deliberately different forms | E07, E13, E15, E17, V01 | Supported / High | Implemented serializers; no cross-language byte comparison | ECOS, RC | High / Runtime, Replay |
| B4-P1-07 | Replay wire records do not establish independent replay execution or full executable-IR retrieval | E13, E15, E16 | Supported / High | Python serialization and harness; external execution unproven | ECOS, RC | High / Runtime, Replay |
| B4-P1-08 | Governance relation and identity rules are explicit, but one concrete helper substitutes an unknown scena identity | E11, E12 | Supported / High | Implemented helper observed; universal identity behavior not audited | GOV, ECOS | High / Governance, Runtime |
| B4-P1-09 | Provider-binding data is more portable-looking than the Python host invocation seam | E18, E19 | Supported structure; portability Inferred / High | Implemented records/selection and Python callbacks | ECOS | High / Ecosystem, Runtime |
| B4-P1-10 | Mesh labels and presence structures do not demonstrate heterogeneous runtime conformance | E22 | Supported bounded observation / High | Python source and guide; mixed-runtime participation unproven | ECOS, RC | High / Ecosystem, Runtime |

## 8. Critical Questions and Open Evidence Boundaries

| Question | Pass 1 answer |
|---|---|
| Is Python an implementation or the architecture? | Explicit architecture exists beyond Python packaging; current execution is Python and some material behavior is Python-defined. Neither "purely neutral" nor "only Python-specific architecture" is established. |
| What breaks if Python disappears tomorrow? | The inspected installed parser/toolchain, bootstrap, IR/context/plan objects, adapters, evaluator, and replay harness cannot run as implemented [E04-E07, E14-E16, E18, E23]. Their written contracts remain; no replacement was demonstrated. |
| What contracts survive replacement? | Semantic vocabularies/derivation, invariants, trace schema, envelope rules, governance relations, binding fields, and replay/hash obligations remain identifiable [E01, E08, E10, E11, E13, E19, E20]. Survival of a rule is not proof of sufficient executable semantics. |
| Can EffectiveIR execute without Python semantics? | Not established. Representation and execution are different; the inspected bridge and evaluator require further semantic matching. |
| Can replay survive replacement? | Serialized records survive structurally; independent replay execution and input resolution remain unsupported. |
| Can determinism survive replacement? | Explicit deterministic obligations survive; identical cross-runtime outcomes and bytes remain unproven. |
| Can governance survive replacement? | Relation/precedence/capability rules survive as written contracts; equivalent complete evaluation remains unproven. |
| Is mesh execution contract-based or implementation-based? | Python source and presence records are observed; the participation-versus-execution boundary is not settled by this pass. |
| Is the architecture genuinely runtime-neutral? | It has reusable contract material, but RN-1 through RN-7 collectively are not established. |
| Which files provide evidence? | E01-E24 provide concrete source, schema, specification, history, and test locations; unsupported claims are not backed by aspirations. |

| Open question ID | Evidence boundary to preserve | Later review relevance, not a commission |
|---|---|---|
| B4-P1-OQ-01 | Which independent input/output schema closes every material value domain between EffectiveIR, CanonicalScena, and ExecutablePlan? | Passes 2 and 3 |
| B4-P1-OQ-02 | Which predicate truthiness/equality/numeric/path rules are explicitly normative, and which are only Python behavior? | Passes 2-4 |
| B4-P1-OQ-03 | How are canonical domains, numeric bounds/rounding, UUID/timestamp normalization, and legal payload rejection matched independently? | Passes 3 and 4 |
| B4-P1-OQ-04 | What input package and resolution boundary lets another implementation replay the same governance and simulation artefacts? | Passes 3 and 4 |
| B4-P1-OQ-05 | What mesh protocol binds participant identity/capabilities to compatible execution, governance, and replay semantics? | Pass 5 |
| B4-P1-OQ-06 | How do later recorded retirement acts and acceptance relate to ADRs retaining original v2 spine names? | Historical interpretation in synthesis; no authority finding reinterpreted here |

Rust, Go, .NET, and WASM are candidate implementation environments in the
commission, not implementations observed by this pass. A bounded file search
for `.rs`, `.go`, `.cs`, `.wasm`, and `.proto` under `chorais`, `chord`, `sutarti`,
`spec`, and the runtime contract suite found no matches. That search is not a
repository-wide or external-runtime census and does not prove no such runtime
exists elsewhere.

## 9. Executed Validation and Falsification Evidence

Environment: repository venv, Python 3.12.3. No provider/network calls or mesh
launches were made. No implementation or dependencies were changed.

### V01 - Three canonical families

Safe imported-helper probe input:

```json
{"number": 1.23456789, "letter": "\u00e9", "null": null}
```

Observed:

```text
runtime: sorted keys, two-space indentation, number 1.23456789
chain:   {"letter":"\u00e9","null":null,"number":1.23456789}
replay:  {"letter":"\u00e9","null":null,"number":1.234568}
```

This validates different local output rules, not a contradiction or an
independent-language equivalence test [E07, E15, E17].

### V02 - Public predicate evaluation

Constructed a conditional mapping expression using the same model pattern as
the existing tests, with an in-memory memory adapter and explicit context/state:

```json
{"op": "eq", "left": {"value": true}, "right": {"value": 1}}
```

`DefaultPredicateEvaluator.evaluate` returned:

```json
{"value": true, "details": {"kind": "conditional", "expression_type": "eq", "evaluated_value": true}}
```

This confirms Python equality contributes to the exercised evaluator result.
It does not establish that this mapping is a valid serialized compiler input or
that every bootstrap condition reaches this path [E14, E24].

### V03 - Replay helper input outside established wire values

Calling `canonical_json(object())` returned a JSON string containing a Python
object representation and a process-local address. This confirms the source's
string fallback [E15]. It does not establish that arbitrary objects are
contract-valid replay values or that conforming replay outputs vary.

### Focused tests

VS Code test invocation reported no discovered tests for the specified files.
The repository Python runner was then used:

```text
.venv/bin/python -m pytest \
  tests/unit/test_effective_ir_to_scena_ast_x5410a1.py \
  tests/unit/test_runtime_api_freeze_x141.py \
  tests/unit/test_predicate_evaluator_x543b.py -q
```

**Result:** collection error in the API-freeze suite's CLI/bootstrap import
chain. Generated `ChordLexer` reached ANTLR `ATNDeserializer`, which raised
`TypeError: ord() expected string of length 1, but int found`. No tests from
that combined invocation are counted as passed.

An isolated rerun excluding that failing collection path:

```text
.venv/bin/python -m pytest \
  tests/unit/test_effective_ir_to_scena_ast_x5410a1.py \
  tests/unit/test_predicate_evaluator_x543b.py -q
```

**Result: 15 passed in 0.35 seconds.**

The failure is preserved as a validation boundary, not repaired during this
review and not diagnosed here as architectural non-neutrality. API-freeze
health and end-to-end source execution remain unverified in this environment.
Pylance hover independently resolved the provider adapter's context parameter
to the concrete `PersonaRuntimeContext` class [E18]; that is type evidence, not
execution evidence.

## 10. Pass 1 Conclusion

A second runtime has identifiable work to reproduce: semantic derivation,
canonical/plan boundaries, context/state constraints, execution values,
governance and identity, binding and invocation, domain-specific
canonicalization, and replay dependencies. The inspected contracts are
substantial, but they are not a complete demonstrated implementation-neutral
replacement package.

Python is the current execution implementation and supplies some observable
semantics. Contract material exists that does not inherently require Python's
object layout. **Runtime substitutability is therefore partially evidenced,
not established in full; architectural impossibility is not established.**

This report preserves ten bounded findings and six open evidence questions.
It creates no decisions, assignments, obligations, or recommendations.
