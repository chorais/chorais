# EffectiveIR Portability Review

## Review Identity

| Field | Value |
|---|---|
| Programme | Chorais Strategic Review Programme |
| Burn batch | 04 - Runtime Neutrality and Mesh Federation Reality Review |
| Pass | 3 - EffectiveIR Portability Review |
| Question | Can EffectiveIR survive implementation replacement? |
| Date | 2026-10-31 |
| Snapshot | HEAD `bdf56e9` plus the existing working tree; not a clean-checkout certification |
| Status | Pass 3 evidence report complete; not acceptance or an authority act |
| Prior evidence | [Pass 1](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md) and [Pass 2](PYTHON-COUPLING-AUDIT.md), consumed without amendment |
| Method | Contract and codec inspection, boundary tracing, four local probe groups, and four focused Python test suites |
| Boundary | No Rust, Go, .NET, or WASM runtime, foreign-language decoder, cross-runtime execution, or heterogeneous mesh was demonstrated |

This report preserves architectural evidence. It makes no governance change,
programme assignment, implementation proposal, remediation recommendation, or
roadmap commitment. Passes 4-7 remain separate reviews.

## 1. Executive Assessment

**EffectiveIR contains substantial representable semantic data, but the evidence
does not establish it as a complete, independently executable, runtime-portable
interchange contract. A real canonical JSON boundary exists; it is not the same
thing as the EffectiveIR inspection dump or the complete execution package.**

- **Supported:** the compiler constructs typed EffectiveIR; diagnostic helpers
  project it into JSON-compatible structures for the exercised fixtures.
  CanonicalScena has a versioned, deterministic UTF-8 JSON codec and a Python
  deserializer. A simple two-stage canonical program survives that codec and
  produces an equivalent Python executable plan.
- **Inferred:** another implementation could represent much of this data and
  reproduce its transformations. JSON, explicit fields, stage indices,
  transitions, references, and declared governance relations do not inherently
  require Python object identity.
- **Unsupported:** an independently implemented runtime consumes the exported
  EffectiveIR, reconstructs every relevant semantic distinction, binds the same
  capabilities, and executes without relying on Python-supplied behavior.
  Complete replay, governance, and deterministic-outcome equivalence after
  replacement are also not established.

The falsification result is bounded but consequential: **parsing a JSON export
is not sufficient evidence of executable portability.** The inspected path has
multiple different forms, codecs, projections, and external execution inputs.
Conversely, the claim that there is *no* reusable serialization or reconstruction
boundary is contradicted by the CanonicalScena codec and the successful probes.

## 2. Evidence Discipline and Historical Context

### Claim labels

| Label | Meaning in this review |
|---|---|
| Supported | Directly evidenced by a cited contract, implementation, test, or executed probe, within its stated scope |
| Inferred | Plausible interpretation or implementation possibility, not demonstrated by an independent runtime |
| Unsupported | The reviewed evidence does not establish the claim; not a declaration of architectural impossibility |

A declared rule is Supported as a **contract statement**, not automatically as
implemented conformance. Python tests support Python behavior, not cross-runtime
agreement. A serializable fixture supports that fixture, not all possible values
accepted by annotations containing `Any`.

The accepted reviews remain contextual evidence:

- [Burn Batch 01 authority findings](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md):
  architectural law, implementation, demonstration, and operational proof are
  distinct.
- [Burn Batch 02 authority findings](../adoption-and-discoverability-review-2026/ADOPTION-AUTHORITY-FINDINGS.md):
  catalogue breadth and discoverability do not establish working capability.
- [Burn Batch 03 authority findings](../documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-AUTHORITY-FINDINGS.md):
  audience explainability does not establish underlying interoperability.

ADR-0078's conditioned ratification requires type fidelity or explicit hashed
projection records, merge-evidence preservation, and defined digest scope [E02].
It does not certify a language-neutral wire format. The historical v2 names in
the ADRs are interpreted alongside the recorded RET-1 retirement and retained
source path [E03], not as proof of unexplained missing runtime implementations.
This review adds no acceptance to the retirement records.

## 3. Evidence Catalogue

Locations identify the relevant definitions or sections, rather than implying
that every assertion in an entire file has been validated.

| ID | Repository evidence | Relevant surface |
|---|---|---|
| E01 | [Chord Effective IR specification](../../spec/chord/chord-effective-ir.md), Frozen Effective IR Rules and Entity Construction Contracts | Construction, ordering, governance resolution; frozen contract, not a full wire-schema document |
| E02 | [ADR-0078](../../adr/0078-effective-ir-v2.md), Ratification Record C1-C5; [ADR-0094](../../adr/ADR-0094-unified-stage-action-semantic-contract.md), Decision and Conformance | Semantic-layer obligations, explicit projection, vocabulary, ordering, binding separation |
| E03 | [RET-1 post-retirement map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md), sections 1-3 | Historical reconciliation of retained compiler and runtime paths |
| E04 | [IR types](../../../chord/ir/types.py), `ValueIR`, `value_ir_to_primitive`, `StageIR`, `ScenaEffectiveIR` | Typed values, references, provenance, stage metadata, entity shape |
| E05 | [EffectiveIR builder](../../../chord/ir/effective_builder.py), `build_scena_effective_ir` and `_copy_scena_stages`, lines 3154-3350 | Resolved envelopes, copied resources/bindings, sorted stage material, replay/concurrency metadata |
| E06 | [Chord-to-Scena bridge](../../../chord/bootstrap/chord_to_scena.py), `canonical_scena_from_file_ir`, lines 166-263 | EffectiveIR -> AST -> validation -> expansion -> canonical form; provenance attachment |
| E07 | [Scena AST](../../../chorais/scena/ast.py), `_to_python_value` and `ScenaAST.from_effective_ir` | Scalar/container unwrapping, retained typed values, stage/transition projection |
| E08 | [EffectiveIR diagnostics](../../../chord/test_runner/diagnostics/effective_ir_diagnostics.py), `collect_effective_ir_dump`; [diagnostic adapter](../../../chord/test_runner/effective_ir_adapter.py) | Inspection payload producer; first/default scena selection, not a wire decoder |
| E09 | [CLI dispatch](../../../chord/cli.py), inspect branch, lines 486 onward; [test-runner CLI](../../../chord/test_runner/cli.py), inspect targets; [diagnostic reporter](../../../chord/test_runner/diagnostics/reporter_diagnostics.py) | Inspection routes to diagnostic reporting, including a heading and JSON payload |
| E10 | [Canonical models](../../../chorais/scena/canonical.py), `_convert_value_ir`, `CanonicalStage`, `CanonicalProvenance`, `CanonicalScena` | Tagged intermediate value conversion, schema version `2.0.0`, canonical field set, separate provenance |
| E11 | [Canonical serialization](../../../chorais/scena/canonicalisation/serialisation.py), `_render_json`, `serialise`, `deserialise` | Concrete UTF-8 JSON codec, value rendering, Python reconstruction |
| E12 | [Canonical hashing](../../../chorais/scena/canonicalisation/hashing.py), `compute_hash`; [drift guard](../../../chorais/scena/canonicalisation/drift_guard.py), serialisation checks | Hash over exact hash-cleared canonical bytes; canonical top-level field checks |
| E13 | [Provenance builder](../../../chord/lowering/scena_provenance.py), `build_canonical_provenance` | Separate merge evidence and hashed projections for concurrency/replay metadata |
| E14 | [Governance golden tests](../../../tests/unit/test_governance_golden_examples_x577.py), `test_effective_ir_governance_envelope_golden_files`; [scena envelope fixture](../../../tests/fixtures/governance/golden/effective/scena_main.json) | Golden data is the governance envelope, not the whole executable EffectiveIR |
| E15 | [Governance fixture codec](../../../tests/fixtures/governance/canonical_fixtures.py), `_value_payload`, `envelope_payload`, lines 384 onward | Test-specific `type`/`value` discriminators; separate from diagnostic reflection |
| E16 | [Executable plan builder](../../../chorais/runtime/executable_plan.py), `build`, predicate normalization, policy binding | CanonicalScena plus persona context, governance resolver, and tool registry |
| E17 | [Runtime context builder](../../../chorais/runtime/context_builder.py), `RuntimeContext`, `build_runtime_context` | Context/state initialization and governance/provider/tool/memory extraction |
| E18 | [Runtime classes](../../../chorais/runtime/runtime_classes.py), `RuntimeState`, `build_runtime_step`, `to_canonical_dict`, `_canonicalise` | Runtime state shape, mapping-to-step construction, generic dataclass reflection |
| E19 | [Runtime loop](../../../chorais/runtime/runtime_loop.py), `RuntimeLoopProtocol` and `DefaultRuntimeLoop`; [source bootstrap](../../../chord/bootstrap/run_chord.py), context conversion and runtime construction | Execution consumes context, plan, state, steps, and adapters rather than an inspect document |
| E20 | [Runtime governance envelope](../../spec/runtime/governance-runtime-envelope.md); [Scena execution envelope](../../../chorais/scena/execution_envelope.py), build/seal/replay validation | Execution-time governance, identity, audit, binding, and sealing beyond compile-time EffectiveIR |
| E21 | [Replay contract](../../../chorais/runtime/replay_contract.py); [replay harness](../../../chorais/runtime/replay_harness.py) | Separate replay records, normalization, artefact lookup, and Python replay behavior |
| E22 | [Runtime contract suite](../../../ecosystem/runtime-contract-suite/README.md); [suite metadata schema](../../../ecosystem/runtime-contract-suite/metadata/entries/runtime-contract-suite.schema.json) | Scaffold and metadata schema; not an independently validated full EffectiveIR execution schema |
| E23 | [VS Code inspection command](../../../editors/vscode/chord/src/commands/inspect-effective-ir.ts) | TypeScript frontend invokes the Chord CLI; not an independent EffectiveIR executor |
| E24 | [Pass 1 assessment](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md) | Runtime boundary, historical reconciliation, predicate probes, source-execution validation boundary |
| E25 | [Pass 2 coupling audit](PYTHON-COUPLING-AUDIT.md), PC-06, PC-10 through PC-15, PC-16 through PC-22 | Concrete Python expression/filter/type/codec/binding behavior consumed as prior evidence |

## 4. Which EffectiveIR Is Being Exported or Consumed?

```text
Typed ChordFileIR / ScenaIR
  -> EffectiveIRBuilder
  -> typed ScenaEffectiveIR
       |
       +-> diagnostic reflection -> inspect payload -> CLI heading + JSON
       |
       +-> ScenaAST -> validation -> expansion -> CanonicalScena
                                                 |
                                                 +-> canonical JSON codec
                                                 |     -> Python deserialise
                                                 |
                                                 +-> context / plan / steps
                                                       -> Python runtime

Merged L1 ScenaIR -> CanonicalProvenance attached beside canonical semantics
                    (not included in canonical JSON)
```

The following forms are not interchangeable:

| Form | What is Supported | What is not established |
|---|---|---|
| Typed ScenaEffectiveIR | Semantic fields, ValueIR variants, resolved envelope, copied stage material, replay/concurrency metadata [E04-E05] | A foreign-language reconstruction/execution contract covering the entire object graph |
| EffectiveIR inspection document | Diagnostic envelope containing `command`, `target`, `file`, `scena_key`, and a reflected `artifact` [E08-E09] | A versioned executable request, runtime dispatch endpoint, or bare-JSON CLI stream without diagnostic framing |
| Governance golden envelope | Test-specific tagged values and resolved governance blocks [E14-E15, Q04] | Full stages, run target, resources, execution state, or whole-program serialization |
| CanonicalScena JSON | Explicit schema version, fixed top-level fields, concrete serializer/deserializer, simple round-trip and plan preservation [E10-E12, Q02-Q03] | Lossless reconstruction of all upstream EffectiveIR and its separate provenance |
| Canonical provenance export | Merge evidence and projection-record export through `CanonicalProvenance.to_dict()` [E10, E13] | Automatic carriage in canonical JSON, or reconstruction of a projected field from its hash |
| Runtime/replay envelopes | Separate structural contracts and implementations [E18-E21] | A complete self-contained execution/replay package supplied by EffectiveIR alone |

## 5. Portability Assessment Register

| Area | Supported evidence | Inferred portability | Unsupported stronger claim |
|---|---|---|---|
| Serialization | Diagnostic reflection and a concrete canonical UTF-8 JSON codec exist; exercised records serialize [E08-E11, Q01-Q04] | Other implementations can represent these exercised JSON structures | Every EffectiveIR value has one lossless, independently specified interchange encoding |
| Schema | Python semantic types, frozen construction rules, canonical schema version `2.0.0`, and canonical producer drift checks exist [E01, E04, E10-E12] | An independent model could reproduce the declared fields and rules | A full language-independent EffectiveIR schema and compatibility-validation path were identified and exercised |
| Execution semantics | Explicit stage/transition rules, binding separation, plan construction, and Python execution interfaces exist [E02, E05-E07, E16-E19] | Another executor could reproduce the supported semantic subset | JSON decoding alone yields equivalent execution without matching reference-language behavior |
| Runtime assumptions | Many fields are strings, booleans, numbers, collections, references, and structural records; mapping-to-runtime-step construction exists [E04, E18] | Such data need not inherit Python object identity | Current scalar, filter, predicate, loader, and lifecycle semantics are independent of Python [E25] |
| State model | RuntimeState names counters, logical time, outputs, memory deltas, locals, and termination; context initialization is explicit [E17-E18] | A substitute can represent the state fields and declared invariants | EffectiveIR exports complete mutable runtime state, state persistence, or portable continuation/restart behavior |
| Governance model | Compile-time envelope resolution, golden envelope evidence, execution-time envelopes, and separate provenance exist [E01-E02, E05, E13-E15, E20] | Policy relations and structural evidence can be represented elsewhere | Compile-time envelopes alone reproduce runtime policy evaluation, bindings, audit, sealing, and replay in another runtime |

### 5.1 Serialization and schema boundaries

The diagnostic exporter uses generic dataclass reflection, not the
CanonicalScena serializer. The inspected ScenaEffectiveIR has an entity
`version`, but no top-level `schema_version`; the probe's diagnostic value
records have no explicit class discriminator. They include the otherwise
internal ValueIR `provenance` field [E04, E08, E18, Q01, Q04].

That establishes a diagnostic shape, not an unapproved governance signal or a
failure of persona-exit provenance enforcement. Inspection is a different
surface. Likewise, absence of explicit tags does not prove that a decoder could
never infer variants from their field shapes.

CanonicalScena is stronger as a data boundary: it declares schema version
`2.0.0`, emits sorted, indented UTF-8 JSON, rejects non-finite floats in its
renderer, and reconstructs canonical models [E10-E11]. However:

- Its deserializer reconstructs canonical stages/configuration, not full
  ScenaEffectiveIR.
- The loader accepts a supplied `schema_version` of `99.0.0` in Q02. This helper
  is not itself evidence of version negotiation or rejection of unsupported
  versions. Other validation surfaces may impose additional checks.
- Canonical producer drift checks enforce the output field set [E12]. They
  are not equivalent to a complete foreign-runtime ingress validator.
- The suite metadata schema [E22] describes contract-suite metadata, not
  executable EffectiveIR. No independent full EffectiveIR interchange schema
  was identified in the reviewed compiler types, codecs, specification and
  schema surfaces. This is a bounded search result, not proof of repository-wide
  or architectural absence.

### 5.2 Value semantics survive some boundaries, not all in the same form

The AST bridge is **not** a universal primitive codec. `_to_python_value`
unwraps scalar payloads and some containers while leaving other objects intact.
Q01 observes a text scalar becoming `str`, but a reference and null remaining
`ReferenceIR` and `NullIR`. The hypothesis that this bridge flattens all
references into strings was falsified [E07].

Separately, the explicit `value_ir_to_primitive` codec converts a reference to a
dotted string. `StringIR("inputs.query")` and
`ReferenceIR(["inputs", "query"])` therefore yield the same primitive value in
Q01 [E04]. This codec has a documented Cognition boundary, not universal
whole-program round-trip semantics.

Canonical model conversion supplies intermediate `__ir_type` tags for
references, maps, lists, interpolation, and heredocs [E10]. The canonical
renderer subsequently omits `__ir*` mapping keys and renders interpolated
strings into text; the loader does not restore ValueIR variants from that text
[E11, Q02]. A canonical normal form can deliberately use such projections.
This is evidence against assuming *typed IR identity* survives every codec,
not automatic evidence of a semantic-contract violation.

### 5.3 Execution requires more than the representation

The retained source chain explicitly validates and expands an AST before
canonicalization [E06]. The AST maps invocations, source ordering, transition
payloads, and explicit stage type; it does not return a verbatim copy of every
EffectiveIR field [E07]. Advanced stage and replay metadata present upstream
cannot be presumed to have identical meaning merely because both forms have
stage names.

The plan builder requires a persona context, a governance resolver, and a tool
registry in addition to CanonicalScena [E16]. Source bootstrap derives bindings,
capability lists, limits, identifiers, and defaults, then constructs runtime
adapters [E19]. Q03 preserves a simple plan after serialization, but does not
execute a tool, provider, conditional predicate, parallel stage, or governance
failure.

Pass 2 already established concrete Python equality/truthiness, numeric
coercion, regex/filter behavior, schema type checks, and adapter loading [E25].
Those are semantic dependencies a representation alone does not discharge.
Reproducing behavior in another language is possible in principle; assuming
that its native defaults are identical is not evidenced.

### 5.4 State, governance, and evidence are separate inputs

Compile-time EffectiveIR describes orchestration and resolved governing
material. Mutable execution state lives in RuntimeState; runtime context
initialization and later state transitions are separate [E17-E19].

Governance-envelope golden fixtures are positive evidence of resolved policy
data. Q04 verifies one against the current builder. Their test codec emits
`{"type":"string","value":"medium"}`, whereas diagnostic reflection emits
`{"provenance":"derived","value":"medium"}` for the same risk-class value.
Neither should be mistaken for the other's whole-program schema [E14-E15].

Runtime governance, identity, admissibility, capability binding, sealing,
restart, and audit have separate surfaces [E20]. Their portability is not
established simply by exporting the compile-time envelope.

Merge evidence and hashed projection records are attached beside canonical
semantics by the bootstrap. Canonical serialization deliberately excludes them;
Q02 restores `provenance=None`. Hashes of concurrency/replay metadata establish
recorded projection evidence, not recovery of the underlying fields or replay
execution [E06, E10, E13]. The report neither silently erases this distinction
nor classifies the deliberate exclusion as an architectural defect.

## 6. Rust, Go, .NET, and WASM Assessment

Here, **consume** is separated into parsing data, reconstructing its semantic
model, and executing it. None of the four environments was implemented or
tested in this pass.

| Environment | Parse/represent the exercised JSON | Reconstruct full EffectiveIR semantics | Execute without inheriting Python semantics | Specific evidence boundary |
|---|---|---|---|---|
| Rust | Inferred: the exercised primitive/collection structures are representable | Inferred possibility; independently matched variant, projection, numeric, and version behavior is not demonstrated | Unsupported | No Rust decoder/executor or conformance run is established; a Rust model would not gain semantics merely from matching Python field names |
| Go | Inferred: the exercised structures are representable | Inferred possibility; numeric decoding and variant preservation remain material | Unsupported | Exact integer/float and predicate behavior cannot be inferred from ordinary JSON decoding; no Go execution comparison was performed |
| .NET | Inferred: the exercised structures are representable | Inferred possibility; object hydration, number distinctions, reference/interpolation behavior, and binding remain separate | Unsupported | Python dataclasses/Protocols are not a .NET execution ABI; no independent managed-runtime boundary was demonstrated |
| WASM | Inferred: a guest with a suitable parser can represent the data; WASM itself is not a JSON runtime or a language | Inferred possibility, subject to guest implementation and host environment | Unsupported | Provider I/O, memory services, execution hooks, and host interaction need an available boundary; no matching guest/host contract or execution was demonstrated |

These are not findings that Rust, Go, .NET, or WASM are intrinsically unable to
implement Chorais. They distinguish representational feasibility from
repository evidence of a working replacement.

## 7. Executed Falsification Probes

Interpreter: repository venv, Python 3.12.3 at `.venv/bin/python`.
Probes used imported helpers and bounded fixtures, not a fabricated foreign
runtime or a successful end-to-end Chord CLI execution.

### Q01 - Diagnostic reflection and value-boundary discrimination

Input: a constructed ScenaEffectiveIR with one stage and metadata containing
`StringIR("inputs.query")`, `ReferenceIR(["inputs", "query"])`,
`NumberIR(1.25)`, and `NullIR`.

Observed diagnostic metadata:

```json
{
  "null": {"provenance": "authored"},
  "number": {"provenance": "authored", "value": 1.25},
  "reference": {"path": ["inputs", "query"], "provenance": "authored"},
  "text": {"provenance": "authored", "value": "inputs.query"}
}
```

- No top-level schema version or explicit class tag was present.
- Ordinary JSON parsing returned a dictionary, not reconstructed IR objects.
- AST metadata types were `str`, `ReferenceIR`, and `NullIR` for text,
  reference, and null respectively.
- The separate primitive codec returned equal text/reference values.

The initial assertion that AST text and reference would both be strings failed.
Inspection and a corrected rerun confirmed typed-reference retention. The
failed hypothesis is preserved here rather than reported as a portability
defect. Corrected assertions passed.

### Q02 - Canonical round-trip, provenance, version, and interpolation

Input: a one-stage CanonicalScena, explicit entry and identity, simple metadata
`{"ratio": 1.25, "text": "hello"}`, plus provenance generated from a held
ScenaIR with origins, concurrency metadata, and replay metadata.

Observed:

| Check | Result |
|---|---|
| Wire schema version | `2.0.0` |
| Restored canonical dictionary equals original | `True` |
| Reserialized canonical bytes equal original | `True` |
| Provenance export fields | `conflicts`, `inheritance_traces`, `merge_report`, `origins`, `projection_records` |
| Provenance present in canonical JSON | `False` |
| Restored provenance | `None` |
| Projection-record fields | `concurrency_determinism`, `replay_metadata` |
| Loader supplied with schema version `99.0.0` | Returned an object retaining `99.0.0` |

A separate metadata interpolation input contained text `"hello "` and a
reference to `inputs.query`. The pre-wire canonical dictionary held a tagged
`InterpolatedStringIR` record; the post-wire canonical dictionary held
`"hello ${inputs.query}"`. This proves rendering/transformation, not runtime
evaluation of that string. Assertions passed.

### Q03 - Canonical JSON back into Python plan construction

Input: two `custom` canonical stages `s1`/`s2`, an `always` transition, declared
entry `s1`, a minimal persona context, empty tool registry, and a fixed
governance resolver returning empty stage policies.

The original canonical form and its serialized/deserialized counterpart each
produced a plan with entry `s1` and stages `["s1", "s2"]`. Their canonical plan
projections were equal. Assertion passed.

This is positive evidence of reusable canonical data and Python plan
reconstruction, not cross-language execution or full source/bootstrap coverage.

### Q04 - Current builder output versus governance golden encoding

Input: the committed `build_success_file_ir()` governance fixture and the
minimal registry stub shape used by its golden test [E14].

Observed:

- Builder-produced EffectiveIR name: `ScenaMain`.
- Fixture-codec governance envelope matched the committed golden JSON.
- Fixture risk-class record: `{"type":"string","value":"medium"}`.
- Diagnostic risk-class record:
  `{"provenance":"derived","value":"medium"}`.
- Full diagnostic artifact contained `stages` and `run`; the golden envelope
  contained neither.

Assertions passed. This exercised the current builder, not source parsing or an
external registry/provider.

## 8. Focused Validation

The editor test tool reported no tests found for the selected absolute paths.
The configured interpreter then ran the same four suites directly:

```text
.venv/bin/python -m pytest \
  tests/unit/test_effective_ir_to_scena_ast_x5410a1.py \
  tests/unit/test_effective_ir_governance_merge_x573.py \
  tests/unit/test_executable_plan_builder_x541b.py \
  tests/scena/canonicalisation/test_serialisation_format_x5350.py -q

68 passed in 0.55s
```

This supports the selected Python bridge, governance merge, plan, and canonical
serialization behavior. It is not an independent runtime conformance suite.

Pylance also resolved the canonical loader signature as
`deserialise(data: bytes | str) -> CanonicalScena`, consistent with E11.
Pass 1's ANTLR bootstrap collection failure remains a prior source-execution
validation boundary [E24]; this pass neither reran that failing integration
surface nor claims that it has been fixed. No dependencies or source were
changed to obtain these results.

## 9. Durable Portability Findings

All twelve findings are evidence observations, not newly established
architectural defects or programme dispositions.

| ID | Finding | Evidence and affected artefacts | Claim boundary | Confidence |
|---|---|---|---|---|
| B4-P3-01 | EffectiveIR contains structured semantic data, but the runtime chain includes additional transformations and inputs | E04-E07, E16-E19; typed IR, AST, canonical form, context, plan, loop | Supported chain; Unsupported direct inspect-document execution | High |
| B4-P3-02 | Diagnostic reflection is not the versioned canonical executable-data codec | E08-E11, E18, Q01; diagnostic exporter/reporter and canonical serializer | Supported distinct shapes; no impossibility claim about an independent decoder | High |
| B4-P3-03 | A real versioned canonical serialization and reconstruction boundary exists | E10-E12, Q02-Q03; CanonicalScena and codec | Supported simple canonical round-trip and plan preservation; not full EffectiveIR reconstruction | High |
| B4-P3-04 | The canonical loader alone does not establish schema compatibility validation | E11-E12, Q02; deserializer and producer drift guard | Supported acceptance of the probe's supplied version; no claim about every ingress path | High |
| B4-P3-05 | Value conversion is boundary-specific, including retained IR objects and deliberate textual projections | E04, E07, E10-E11, Q01-Q02; primitive codec, AST, canonical renderer | Supported different transformations; whole-program semantic equivalence remains unproved | High |
| B4-P3-06 | Governance golden data is positive envelope evidence, not a full EffectiveIR interchange specification | E14-E15, Q04; builder, fixture codec, golden JSON | Supported fixture equality and scope; Unsupported whole-program inference from the fixture | High |
| B4-P3-07 | Merge and projection evidence is carried beside canonical semantics and excluded from canonical bytes | E02, E06, E10, E13, Q02; provenance attachment/export | Supported deliberate separation; hash records cannot reconstruct projected content | High |
| B4-P3-08 | EffectiveIR is not a complete mutable execution-state or continuation package | E17-E21; runtime state/context and runtime/replay envelopes | Supported separate state surfaces; Unsupported portable restart/replay from EffectiveIR alone | High |
| B4-P3-09 | Equivalent representation does not discharge Python-supplied execution semantics | E16-E19, E25; plan/runtime and prior predicate/filter/type/loader evidence | Supported reference behavior; independent semantic reproduction remains Inferred | High |
| B4-P3-10 | Canonical digest portability depends on exact family and scope, not merely JSON validity | E11-E13, E25; canonical bytes/hash, provenance digests, separate runtime/replay families | Supported byte-scope definitions; cross-runtime digest/outcome equality not demonstrated | High |
| B4-P3-11 | Rust, Go, .NET, and WASM data consumption is plausible but independent execution is not evidenced | E04, E10-E11, E16-E23, section 6 | Inferred representability; Unsupported demonstrated foreign-runtime execution | Medium |
| B4-P3-12 | Positive Python codec/plan tests and a TypeScript CLI frontend are not foreign-runtime conformance evidence | E23, Q01-Q04, section 8 | Supported local tests/tooling; Unsupported cross-runtime extrapolation | High |

## 10. Evidence Boundary Register

| ID | Boundary | Interpretation preserved |
|---|---|---|
| EB-P3-01 | Construction contract versus interchange contract | Frozen rules and Python types do not themselves certify a complete foreign-runtime schema |
| EB-P3-02 | Inspection versus executable ingress | Diagnostic framing, first/default scena selection, and reflected fields are not a public runtime invocation contract |
| EB-P3-03 | Canonical normal form versus complete EffectiveIR | Canonical reconstruction does not automatically restore every upstream field or ValueIR identity |
| EB-P3-04 | Projection evidence versus recoverable content | Separate provenance exports and projection hashes preserve evidence, not the projected program material itself |
| EB-P3-05 | Compile-time policy versus runtime governance | Resolved envelopes do not prove portable runtime evaluation, capability binding, identity, sealing, or audit |
| EB-P3-06 | Local fixtures/tests versus independent runtime | All executions in this pass used Python helpers; Q03 constructed a plan, not a runtime execution |
| EB-P3-07 | Bounded schema/consumer inspection versus universal absence | No full independent EffectiveIR schema or foreign executor was identified in reviewed surfaces; this is not proof that neither can exist |
| EB-P3-08 | Pass 3 versus later determinism/mesh conclusions | Byte families and replay dependencies are identified here; final cross-runtime determinism and mesh assessments remain separate |

## 11. Open Evidence Questions

These are preserved uncertainties, not commissioned work or recommendations.

| ID | Question | Current boundary |
|---|---|---|
| OQ-P3-01 | Which complete interchange form, schema version, and ingress validation define EffectiveIR consumption for an independently implemented runtime? | Distinct diagnostic/canonical/envelope forms exist; a full independent boundary was not established |
| OQ-P3-02 | Which typed distinctions and upstream fields must be retained, projected, or interpreted from context at each runtime boundary? | Several concrete codecs differ; deliberate provenance and normal-form projections exist |
| OQ-P3-03 | What constitutes the complete portable execution package beyond EffectiveIR: bindings, policy inputs, state, evidence, and replay dependencies? | Those materials have separate current surfaces |
| OQ-P3-04 | Which current value/filter/predicate behaviors are contractual, and which are reference-implementation behavior? | Pass 2 establishes concrete Python behavior, not a complete independent semantic specification |
| OQ-P3-05 | Can a foreign-runtime round-trip and execution preserve the declared stage, governance, state, and digest semantics on the same corpus? | The local positive evidence stops at Python codec/plan behavior and selected tests |
| OQ-P3-06 | Which canonical/runtime/replay byte families and evidence-carriage rules govern comparison after runtime replacement? | Their distinct definitions are visible; cross-runtime agreement is not yet demonstrated |

## 12. Critical Questions and RN-3 Conclusion

| Critical question | Pass 3 answer |
|---|---|
| Is Python an implementation or the architecture? | Supported as the current implementation and a source of concrete semantics; its architectural exclusivity is not established |
| What breaks if Python disappears tomorrow? | The inspected compiler/bridge/loader/runtime implementations and local adapter resolution cease to run; contracts, schemas, fixtures, and structural evidence remain |
| What contracts survive replacement? | Declared semantic vocabularies, construction rules, canonical byte scope, structural state/envelope fields, and evidence obligations survive as records; executable conformance does not survive automatically |
| Can EffectiveIR execute without Python semantics? | Inferred implementation possibility; Unsupported demonstration of an independent executor with all required semantics |
| Can replay survive replacement? | Structural replay material exists; independent artefact resolution and replay execution are not established by this pass |
| Can determinism survive replacement? | Exact canonical byte/hash scope provides reusable evidence; identical foreign-runtime outcomes remain Unsupported and are a Pass 4 question |
| Can governance survive replacement? | Policy/evidence structures are representable; equivalent runtime policy evaluation, sealing, and audit are not demonstrated |
| Is mesh execution contract based or implementation based? | EffectiveIR's structural fields do not establish mesh participation; the federation determination remains Pass 5 |
| Is the architecture genuinely runtime neutral? | Partially supported at representation/contract level; not established at complete executable replacement level |
| Which files provide evidence? | E01-E25 distinguish law, current codecs/bridges, fixtures, runtime inputs, and prior demonstrated behavior |

**RN-3: Supported in part as structured semantic data and reusable canonical
serialization; Inferred as another implementation's representational and
semantic possibility; Unsupported as a demonstrated, complete,
Python-independent executable portability guarantee.**

EffectiveIR can plausibly survive replacement as architectural material.
The repository evidence does not yet establish that the full execution,
governance, state, replay, and evidence package survives replacement simply by
transferring an EffectiveIR JSON document.
