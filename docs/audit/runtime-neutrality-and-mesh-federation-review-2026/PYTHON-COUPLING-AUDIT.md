# Python Coupling Audit

## Review Identity

| Field | Value |
|---|---|
| Programme | Chorais Strategic Review Programme |
| Burn batch | 04 - Runtime Neutrality and Mesh Federation Reality Review |
| Pass | 2 - Python Coupling Audit |
| Question | Where does Python leak into architectural reality? |
| Date | 2026-10-31 |
| Snapshot | HEAD `bdf56e9` plus the existing working tree; not a clean-checkout certification |
| Status | Pass 2 evidence report complete; no acceptance or authority act |
| Prior evidence | [Runtime Substitutability Assessment](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md), consumed without amendment |
| Deliverable boundary | Concrete implementation evidence and bounded neutrality impacts; no remediation, roadmap, programme assignment, or implementation proposal |

The supplied read-only Pass 1 snapshot was not edited. No source, dependency,
deployment, accepted review, or authority record was changed.

## 1. Executive Finding

**Python is both the implementation medium and a source of observable behavior
in the inspected repository.** Its contribution extends beyond object layout:
predicate equality and numeric coercion, schema validation, regex semantics,
canonical serialization, extension resolution, and some distributed metrics
are implemented using Python-specific mechanisms.

This does not establish that Chorais can never support another runtime.
Explicit primitive reductions, JSON envelopes, sorted bindings, error codes,
and transport interfaces also exist. The finding is narrower: a replacement
cannot assume that reproducing field names and architectural prose reproduces
the current behavior.

The most consequential observed coupling is:

1. The source bootstrap constructs Python runtime components directly.
2. Several public/local extension seams require Python classes, functions,
   installed-package entry points, or `module:attribute` references.
3. Predicates and request schemas inherit Python value/type behavior.
4. Serialization families have concrete, differing normalization rules.
5. Replay resolution stores Python objects behind hashes.
6. One distributed metric calculation uses Python's process-dependent string
   hash, rather than a stable cross-runtime digest.

The register contains **32 coupling records**. They are not 32 architectural
defects: severity measures impact on runtime neutrality within each record's
stated scope. Presence in a secondary surface is not proof that the authoritative
bootstrap executes that surface.

## 2. Method, Scope, and Evidence Discipline

### Repository-wide screening

Tracked Python inventory, obtained with `git ls-files '*.py'`:

| Root | Python files |
|---|---:|
| `chorais` | 624 |
| `chord` | 74 |
| `sutarti` | 178 |
| `cognition` | 222 |
| `ensemble` | 38 |
| `archive` | 86 |
| `tests` | 1,362 |
| `scripts` | 46 |
| `examples` | 10 |
| `.fugue` | 7 |
| **Total** | **2,647** |

The five implementation-package roots contain 1,136 tracked Python files.
These numbers describe file distribution, not semantic coverage or defect
counts.

Repository-root searches screened Python reflection/object models,
serialization, dynamic loading, callbacks, literal interpretation, numeric
coercion, exception handling, asynchronous execution, process dependencies,
and deployment manifests. Tracked-file `git grep` supplemented working-tree
searches so hidden tracked and archived Python sources were not silently
excluded. Targeted reads and local probes then investigated material hits.

Patterns included `isinstance`, dataclass reflection, `MappingProxyType`,
`importlib`, `entry_points`, `literal_eval`, `eval`, `exec`, `pickle`,
`cloudpickle`, `dill`, `asyncio`, locks, subprocesses, `sys.executable`,
Python `hash`, `repr`, and Python type objects in schemas. JSON/YAML bundle
references, the package manifest, and Dockerfiles were also inspected.

**Limit:** this was repository-wide screening followed by evidence-selected
inspection, not a line-by-line audit of all 2,647 files or every documentation
claim. Generated sources, tests, historical records, and auxiliary tooling
were not treated as live runtime paths merely because a pattern matched.
Virtual environments and external implementations are not repository source.

### Claim labels

- **Supported:** cited source, schema/bundle content, type resolution, or
  explicitly recorded execution directly supports the claim.
- **Inferred:** the stated replacement/equivalence impact follows plausibly
  from that implementation; another runtime has not been tested.
- **Unsupported:** current evidence does not establish the stronger claim.
  This is not proof of universal absence or impossibility.

All register rows are **Supported implementation observations**, with High
confidence in the bounded observation. Their runtime-neutrality impacts are
**Inferred**, except where a local probe directly demonstrates the described
Python behavior. Cross-language incompatibility and full-path reachability
remain **Unsupported** unless specifically evidenced.

### Severity rubric

| Severity | Runtime-neutrality meaning |
|---|---|
| Critical | An evidenced material boundary inseparable from Python semantics, with no independently representable boundary established in the inspected path |
| High | A material execution, wire/value, replay, or extension boundary depends on Python behavior that a substitute must explicitly match or translate |
| Medium | Material implementation/object/lifecycle coupling, but an identifiable data or adapter seam exists, or the surface is secondary |
| Low | Python packaging, testing, presentation, or process-local machinery without demonstrated cross-runtime semantic dependence |

No Critical rating is assigned. The evidence demonstrates dependencies and
semantic matching burdens, not an irreducible Python-only architecture.
These are audit-local severity descriptions, not new governance or evidence
categories.

### Historical and accepted-evidence boundaries

The [RET-1 map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md)
records the source bootstrap and `DefaultRuntimeLoop` path; it also identifies
the retained-closed ScenaExecutor transport surface. The
[retirement implementation](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-RETIREMENT-IMPLEMENTATION.md)
records archive retirement of pipeline/runtime-v2 modules and retains an
awaiting-authority-acceptance status. Neither absence of retired modules nor
historical v2 imports is counted as a new live coupling defect.

Current [orchestration source](../../../chorais/runtime/orchestration_surface.py),
lines 1-22, additionally records WU-9 migration and retained fallbacks.
The older RET-1 map is not used to overwrite that newer source description.
This pass does not reconcile or ratify the authority succession.

Accepted Batches 01-03 remain contextual evidence:

- [Batch 01 findings](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md):
  semantic authority, implementation, demonstration, and operational proof differ.
- [Batch 02 findings](../adoption-and-discoverability-review-2026/ADOPTION-AUTHORITY-FINDINGS.md):
  discoverability and catalogue breadth do not establish presence, absence,
  readiness, or adoption.
- [Batch 03 findings](../documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-AUTHORITY-FINDINGS.md):
  explainable runtime mechanisms are not proof of runtime correctness or
  interoperability.

No accepted finding is reinterpreted as proof of neutrality or failure.

## 3. Python Coupling Register

Line locations refer to the inspected source tree. Each row preserves its
actual boundary; source presence is not a claim of universal execution.

### 3.1 Bootstrap, compiler, and semantic values

| ID | Repository file and location | Coupling type / concrete observation | Severity | Current surface | Impact on runtime neutrality |
|---|---|---|---|---|---|
| PC-01 | [pyproject.toml](../../../pyproject.toml), lines 1-40 | Python requirement, ANTLR Python dependency, setuptools packaging, and Python module CLI entrypoints | Low | Installed toolchain definition | The existing package cannot execute without Python. Packaging alone does not make EffectiveIR or architecture inherently Python-specific. |
| PC-02 | [run_chord.py](../../../chord/bootstrap/run_chord.py), lines 584-597, 665-749 | Bootstrap directly constructs provider/tool/memory/predicate components, concrete `DefaultRuntimeLoop`, context/state/step objects | High | Source bootstrap path | No language-independent runtime implementation selection is demonstrated at this entry. A replacement cannot simply substitute a binary for a Python object. |
| PC-03 | [execution_engine.py](../../../chorais/runtime/execution_engine.py), lines 1-160 | Imports concrete Chord IR classes; persona/cluster dispatch checks concrete IR classes and builds Python executors | High | Present execution API; not asserted to be the bootstrap's only dispatch path | Direct callers inherit an in-process IR-object boundary. This is distinct from consuming a portable EffectiveIR execution request. |
| PC-04 | [types.py](../../../chord/ir/types.py), lines 77-153 | ValueIR dataclass family, `NumberIR.value` accepts float or int, class-based primitive reduction, unknown-kind `repr` fallback | Medium | Semantic model and codec | Known scalar/map/list reductions expose useful data values, but integer/float domains and fallback representations are implementation-shaped. Internal provenance is not automatically a wire field. |
| PC-05 | [parser/ast.py](../../../chord/parser/ast.py), lines 238-254; [effective_builder.py](../../../chord/ir/effective_builder.py), lines 1822-1857; [node_executor.py](../../../chorais/execution/node_executor.py), lines 333-343 | Quoted literals use Python `ast.literal_eval`; numbers use Python `int`/`float`; interpolation parsing has Python exceptions/fallbacks | Medium | Compiler/interpolation and additional node-execution surface | String escaping, numeric range/precision, and rejection behavior derive from Python helpers. This is an upstream translation burden, not proof that a runtime receiving already-resolved primitives must parse Python literals. |
| PC-06 | [filter_registry.py](../../../chord/ir/filter_registry.py), lines 96-136, 232-260, 335-389 | Custom filters are Python callables; regex filters use Python `re`, string conversion, Python group/replacement syntax and flags | High | Chord interpolation filter implementation | A substitute must match callable dispatch and supported regex/value conversion behavior, not merely a filter name. Probe P05 accepts Python named-group backreferences and converts true to `"True"`. |
| PC-07 | [chord_to_scena.py](../../../chord/bootstrap/chord_to_scena.py), lines 1-48; [scena/ast.py](../../../chorais/scena/ast.py), lines 218-295 | EffectiveIR-to-AST bridge traverses Python objects; unwraps values, sorts records, maps stage IDs/names, converts non-string predicates with `json.dumps` | Medium | Upstream source bootstrap translation | EffectiveIR-to-plan execution is not a no-op wire handoff. A replacement at EffectiveIR must account for intermediate transformations; the source language does not prove those transformations are impossible elsewhere. |
| PC-08 | [runtime_classes.py](../../../chorais/runtime/runtime_classes.py), lines 198-281, 819-853 | Frozen dataclass context; mapping proxies and tuple normalization; nested dataclass values pass through unchanged; serialization uses field reflection | Medium | Runtime context/object boundary | Equivalent immutability and value rules need definition independently of Python containers. Constructor acceptance is not proof that arbitrary dataclasses are valid portable payloads. |
| PC-09 | [executable_plan.py](../../../chorais/runtime/executable_plan.py), lines 21-34; [predicate_evaluator.py](../../../chorais/runtime/predicate_evaluator.py), lines 43-79; [predicate tests](../../../tests/unit/test_predicate_evaluator_x543b.py), lines 59-69 | Predicate expression annotated string/None, but evaluator and tests exercise mapping nodes | High | Local executable model/evaluator boundary | A strictly typed string-only substitute would not represent the exercised mapping expression. Compiler-generated reachability of every mapping case is not established. |
| PC-10 | [predicate_evaluator.py](../../../chorais/runtime/predicate_evaluator.py), lines 180-254 | Python `bool`, `all`/`any`, equality, attribute resolution, and tuple indexing determine conditional behavior | High | Default predicate evaluator | P01 confirms `eq(true, 1)` is true. Python truthiness/equality/path rules contribute observable behavior beyond a neutral node vocabulary. |
| PC-11 | [predicate_evaluator.py](../../../chorais/runtime/predicate_evaluator.py), lines 250-276 | Ordered numeric comparisons convert Python integers/floats to `float`; booleans explicitly rejected for these comparisons | High | Default predicate evaluator | P01 returns false for `9007199254740993 > 9007199254740992` after conversion. A runtime preserving exact integer comparison would differ on this exercised input. |
| PC-12 | [tool_invoker.py](../../../chorais/runtime/tool_invoker.py), lines 62-71, 478-546 | Request schemas contain Python `str`, `int`, `(int, float)` type objects; tuple-type branch excludes booleans, single-type branch uses ordinary `isinstance` | High | Tool-invoker validation | P02 finds `max_tokens: true` accepted by this validator while `temperature: true` is rejected. Schema field names alone do not preserve Python subtype behavior. Later tool execution acceptance is not asserted. |

### 3.2 Serialization, replay, discovery, and integration

| ID | Repository file and location | Coupling type / concrete observation | Severity | Current surface | Impact on runtime neutrality |
|---|---|---|---|---|---|
| PC-13 | [canonical.py](../../../chorais/runtime/canonical.py), lines 1-72; [runtime_classes.py](../../../chorais/runtime/runtime_classes.py), lines 771-776, 841-853 | Dataclass reflection, key stringification/sorting, Python JSON float formatting and default non-finite handling; separate compact/pretty forms | High | Canonical digest and runtime-object families | Exact bytes require matching this family, not generic JSON. P03 emits `{"number":NaN}` through the compact helper; valid-public-payload permission for NaN is not established. |
| PC-14 | [replay_contract.py](../../../chorais/runtime/replay_contract.py), lines 330-412, 525-579 | Six-decimal Python float formatting, Python datetime/UUID normalization, dataclass expansion, set sorting, and unknown-object `str` fallback | High | Replay/provenance serialization helpers | Python representations can enter helper output; P03 observes an address-bearing object string. This is not proof that the object is a contract-valid replay artefact. |
| PC-15 | [replay_harness.py](../../../chorais/runtime/replay_harness.py), lines 1-124 | Imports Python governance/provider/operational simulation; in-memory hash registry stores concrete governance/RGE objects | High | Replay implementation | Portable serialized records do not supply independent artefact lookup or replay execution. Stored EffectiveIR material here is a governance envelope, not necessarily the complete executable program. |
| PC-16 | [discovery.py](../../../chorais/execution/discovery.py), lines 263-300, 426-449, 725-738 | Python installed-package entry-point groups, `ep.load()`, zero-argument class construction, and `RegistryProvider` instance checks | High | Plugin and registry-provider discovery implementation | Current discovery resolves Python objects, not implementation-neutral execution endpoints. Distribution metadata and object conformance are separate from declarative capability data. |
| PC-17 | [discovery.py](../../../chorais/execution/discovery.py), lines 1586-1645 | Pipe manifests require `name/module/factory`; `import_module` and `getattr` resolve factories | High | Manifest-based pipe integration | This concrete manifest route binds capability loading to Python module resolution. The finding is about this loader, not a claim that every plugin contract requires Python. |
| PC-18 | [ensemble schema](../../../ensemble/providers/schema.py), lines 98-116; [provider loader](../../../ensemble/providers/loader.py), lines 123-160; [provider bundle](../../../ensemble/providers/bundles/echo_basic/provider.json), lines 26-30; [persona loader](../../../ensemble/personas/loader.py), around line 121 | Bundle adapter field requires `module:attribute`; loader imports and constructs factory; committed provider/persona bundles contain Python adapter paths | High | Ensemble bundle integration | Declarative JSON embeds an executable Python reference. A language-neutral file encoding does not make this implementation reference language-neutral. |
| PC-19 | [user-runtime plugin registry](../../../chorais/runtime/user_runtime/plugins/registry.py), lines 23-51, 78-103, 159-184 | `inspect.getmembers/isclass`, subclass identity, no-argument construction, initialize/shutdown hooks, process-global registry | Medium | User-facing runtime plugin subsystem | Existing presentation extensions require Python lifecycle/classes. This does not prove engine execution or mesh protocols require the same presentation plugin model. |
| PC-20 | [provider_adapter.py](../../../chorais/runtime/provider_adapter.py), lines 44-81, 289-300; [memory_adapter.py](../../../chorais/runtime/memory_adapter.py), lines 37-61 | Provider/memory Protocol methods take concrete runtime context and return Python objects; host callbacks are invoked directly | High | Runtime provider/memory extension seams | Local implementation substitution is supported. Foreign-runtime ABI or wire substitution is not established by Python structural Protocols. |
| PC-21 | [memory_adapter.py](../../../chorais/runtime/memory_adapter.py), lines 64-113; [execution/registry.py](../../../chorais/execution/registry.py), lines 89-119 | In-process dictionary memory scopes and object backend calls carrying execution context | Medium | Default in-memory backend and additional provider API | Runtime-local state/backend behavior is concrete. Persisted or remote implementations may be possible, but this implementation is not portable state exchange or independent provider invocation. |
| PC-22 | [provider_adapter.py](../../../chorais/runtime/provider_adapter.py), around lines 271-278; [ensemble schema](../../../ensemble/providers/schema.py), lines 23-49 | Capability/enable fields are coerced with Python `bool` rather than strictly typed booleans in these methods | High | Provider metadata interpretation | P03 reads string `"false"` as true for streaming. Python truthiness contributes an acceptance/interpretation rule; the committed example bundle itself uses valid JSON booleans. |
| PC-23 | [tool_invoker.py](../../../chorais/runtime/tool_invoker.py), lines 149-163; [mcp/client.py](../../../chorais/runtime/mcp/client.py), lines 59-92 | Python exceptions mapped using exception categories, `str(exc)`, and class-name fallback into structured error messages | Medium | Runtime/tool/MCP error boundary | Stable codes/envelopes exist, but message/exception details can be implementation-derived. Exact error-byte equivalence cannot be presumed solely from matching error codes. |
| PC-24 | [mcp/client.py](../../../chorais/runtime/mcp/client.py), lines 11-49, 99-120 | Transport Protocol is mapping-oriented, but included in-memory transport stores Python handlers; stream buffering applies Python `int`/`str` conversion | Medium | Inspected MCP transport implementation | MCP envelopes expose a data seam; the inspected transport is a local callback implementation, not demonstrated network or cross-runtime transport. |
| PC-25 | [Sutarti serializer](../../../sutarti/engine/communication/serializer.py), lines 16-41, 76-146 | Python Decimal-from-float-string normalization, NFKC/newline conversion, dataclass/set reduction, strict unsupported-value rejection | High | Sutarti communication canonicalization | P03 turns numeric 1.5 into string `"1.5"` and fullwidth A into `"A"`, unlike core canonical output. This is a distinct domain to reproduce/translate, not proof of a same-contract contradiction. |
| PC-26 | [Sutarti bridge](../../../chorais/execution/sutarti_bridge.py), lines 127-161; [Sutarti engine](../../../sutarti/engine/runtime/engine.py), lines 98-121 | Bridge extracts subsystem objects from `engine.state` using Python attributes; engine loads concrete subsystem objects | Medium | Present Sutarti integration implementation | Dictionary result/envelope projections exist, but initialization crosses Python object identity/attribute boundaries. An external contract is not equivalent to this local integration mechanism. |

### 3.3 Lifecycle, distributed observations, and supporting tooling

| ID | Repository file and location | Coupling type / concrete observation | Severity | Current surface | Impact on runtime neutrality |
|---|---|---|---|---|---|
| PC-27 | [distributed_scheduler.py](../../../chorais/runtime/distributed_scheduler.py), lines 168-185, 191-283 | `asyncio.gather`, Python exceptions, coroutine retry sleeps, wall-clock trace timestamps; `_execute_step` explicitly simulates network latency/success | Medium | Present scheduler; simulated step execution | Python asynchronous lifecycle is implemented, not a heterogeneous execution protocol. No cancellation/real-network equivalence or authoritative-bootstrap reachability is claimed. |
| PC-28 | [orchestration_surface.py](../../../chorais/runtime/orchestration_surface.py), lines 73-110 | Process-global memo dictionary, `RLock`, Python `id(registries)` fallback when canonical signature fails | Low | Live orchestration infrastructure; local cache machinery | Process identity affects the cache key in the fallback branch. No evidence establishes that this ID becomes public identity, a replay hash, or a mesh field. |
| PC-29 | [stability_envelope_propagation.py](../../../chorais/distributed/stability_envelope_propagation.py), lines 292-336; [Cognition drift analyzer](../../../cognition/stress_tests/dst_drift_analyzer.py), lines 141-153 | Distributed metric surrogate uses `hash(subsystem_hash) % 1000`; stress reporting uses Python hash surrogates too | High | Distributed drift observation and stress-analysis surfaces | P04 shows 31 versus 371 for the same input under different hash seeds. Metric values are implementation/process-dependent; changed real mesh decisions or core execution digests are not demonstrated. |
| PC-30 | [Cognition contracts](../../../cognition/engine/contracts.py), lines 19-92; [orchestrator](../../../cognition/engine/orchestrator.py), lines 105-145 | Dataclass context/models plus subsystem instances and a Python callable persona-execution hook | Medium | Cognition execution API | Primitive/mapping content is representable elsewhere; the inspected orchestration invocation is an in-process Python model/callback boundary, not independently tested runtime replacement. |
| PC-31 | [test runner](../../../chord/tools/chord_test_runner.py), lines 201-225; [API-freeze manifest](../../../chorais/runtime/api_freeze_manifest.json); [API-freeze tests](../../../tests/unit/test_runtime_api_freeze_x141.py) | Runner invokes Python pytest through `sys.executable`; freeze checks Python modules/symbols alongside data fields | Low | Validation tooling and API compatibility | Existing evidence validates Python implementation/API behavior. Python test execution is not intrinsically a neutrality failure, but does not certify a second runtime. |
| PC-32 | [base Dockerfile](../../../docker/base/Dockerfile), lines 1-39; [web Dockerfile](../../../docker/web/Dockerfile), lines 4, 28-29, 61-65 | Python base images, pip/uv dependency installation, Python/uvicorn process commands | Low | Deployment definitions; images not built or launched here | Current deployment packaging requires Python. Portable containers and HTTP endpoints do not prove runtime-semantic portability. |

## 4. Local Falsification Probes

Environment: configured repository venv, Python 3.12.3. Probes imported actual
repository implementations. No source-derived functions were reconstructed
from text, no provider/network execution was requested, and no services were
launched.

### P01 - Predicate equality and integer precision

Constructed mapping expressions using the same `PredicateIR` pattern as the
existing tests, with explicit context/state and an in-memory memory adapter.
Called the public `DefaultPredicateEvaluator.evaluate` method.

| Expression | Observed result |
|---|---|
| `eq(true, 1)` | `value: true` |
| `gt(9007199254740993, 9007199254740992)` | `value: false` |

The ordered comparison converts both integers to Python floats. These are
direct local behavior observations for PC-10/11, not proof that every authored
Chord condition permits these values or reaches this evaluator.

### P02 - Python schema type objects

Called `DefaultToolInvoker._validate_request_schema` on concrete requests.
The explicit context allowed `llm_generate`; no invocation took place.

| Arguments | Validator result |
|---|---|
| `{"prompt": "audit", "max_tokens": true}` | `None`: no schema error |
| `{"prompt": "audit", "temperature": true}` | `runtime.tool.invalid_arguments`, `temperature must be number` |

The single `int` type check and the tuple numeric check have different boolean
handling. This probes PC-12's validator only; subsequent provider-backed tool
checks or provider acceptance are not established by it.

### P03 - Canonicalization and capability coercion

For input `{"number": 1.5, "label": "\uff21"}`:

```text
core compact canonical: {"label":"\uff21","number":1.5}
Sutarti communication:  {"label":"A","number":"1.5"}
```

Additional actual helper results:

| Input / method | Observed result |
|---|---|
| Core compact helper with `float("nan")` | `{"number":NaN}` |
| Sutarti communication serializer with `float("nan")` | `E-SUT-SAFE-COMM-SERIALIZATION` |
| `CapabilityDeclaration.from_dict({"supports_streaming": "false"})` | `supports_streaming == True` |
| Replay `canonical_json(object())` | JSON string containing Python object representation and a process-local address |

PC-13/14/22/25 are supported at these specific boundaries. NaN and arbitrary
objects are not thereby declared legal public payloads. A foreign runtime
could reproduce these conversions; no foreign-runtime comparison was run.

### P04 - Process-dependent metric surrogate

Two short-lived Python subprocesses used the same configured executable and
the exact surrogate calculation present in PC-29:

```python
hash("same-subsystem-hash") % 1000
```

| Explicit environment | Observed result |
|---|---:|
| `PYTHONHASHSEED=1` | 31 |
| `PYTHONHASHSEED=2` | 371 |

This proves process-seed dependence of the calculation. It does not prove that
a complete distributed mismatch decision changed, that all node values differ,
or that canonical execution hashes use Python `hash`.

### P05 - Filter semantics

Called the actual `FilterRegistry.execute`:

| Call | Observed result |
|---|---|
| `regex_match("aa", "(?P<letter>a)(?P=letter)")` | true |
| `regex_match(true, "^True$")` | true |

The first exercises Python named-group/backreference syntax. The second
exercises Python boolean string conversion before regex matching. The observed
filter API admits these primitive inputs; full compiled-program reachability
and equivalence with another regex engine were not tested.

## 5. Coupling That Must Not Be Overstated

### Explicit data boundaries are real counter-evidence

The following implementation evidence resists the stronger assertion that all
boundaries are inseparable Python objects:

- [ValueIR primitive codec](../../../chord/ir/types.py), lines 123-153, converts known
  scalar/list/map/reference forms and explicitly documents that the Cognition
  boundary receives primitive mappings, not ValueIR instances.
- [Runtime trace JSON schema](../../spec/runtime/runtime_trace_schema.json)
  specifies required fields, closed enum values, and nonnegative logical time.
- [Provider binding](../../../chorais/runtime/provider_binding_v1.py), lines 1-58,
  128-180, uses named/versioned capability records and sorted selection.
- [MCP envelopes](../../../chorais/runtime/mcp/client.py), lines 68-81, construct
  mapping requests with explicit tool/input/capability fields.
- [Sutarti serializer](../../../sutarti/engine/communication/serializer.py),
  lines 121-146, rejects unsupported values rather than universally stringifying
  them.
- [Canonical digest helpers](../../../chorais/runtime/canonical.py), lines 49-72,
  use SHA-256 over encoded JSON, not Python's built-in hash.

These are **Supported** structural mechanisms. Cross-language execution,
complete numeric/regex equivalence, governance replay, and mesh admission remain
**Unsupported** as demonstrations. Primitive or JSON representation is not
sufficient proof of behavioral portability.

### No automatic defect from implementation language

Dataclasses, dictionaries, Protocols, locks, exceptions, and Python testing
are ordinary implementation techniques. A neutral architecture may have
Python implementations. They become material to this review where the
observable boundary depends on constructor/reflection rules, Python type or
value semantics, local object identity, or executable module references.

The process-local cache ID in PC-28 is therefore Low, while Python hash-derived
metric output in PC-29 is High within that observation surface. Neither is
classified as a canonical replay identity without evidence.

### No Python-evaluation or pickle claim from pattern counts

Tracked-file screening found `ast.literal_eval` in compiler/node processing
and `exec(source, {})` in two retirement/provider-authority dark test files.
Those test operations are not evidence of live runtime source evaluation.
No matches for `pickle`, `cloudpickle`, or the word `dill` were found in the
tracked Python scan. This is a search result, not proof about every untracked
file, dependency, dynamic mechanism, or external implementation.

`ast.literal_eval` interprets literal syntax; this review does not characterize
it as unrestricted Python `eval` or arbitrary execution.

### No mesh proof from scheduler simulation

PC-27's `_execute_step` explicitly sleeps to simulate network latency and
returns a success-shaped response. This is concrete simulation evidence.
It neither proves a real mesh absent nor proves mixed-runtime execution
present. Other network and distributed components exist in the repository;
Pass 5 remains the federation review.

### Different canonicalization families are not automatically contradictory

[canonical.py](../../../chorais/runtime/canonical.py), lines 19-22, explicitly
distinguishes the compact digest family from runtime pretty serialization and
replay/provenance serialization. This pass adds the inspected Sutarti
communication behavior; it does not assume all these helpers represent the
same wire domain or must hash identical payloads.

The evidence boundary is the missing demonstration of an exact cross-domain
and cross-runtime mapping, not an invented requirement that all serializers
produce identical output.

## 6. RN Criteria and Critical-Question Interpretation

| Criterion | Supported Python coupling | What remains unsupported |
|---|---|---|
| RN-1 Replacement | PC-02/03: concrete construction and IR-object dispatch; PC-16/17/18: Python executable extension references | Seamless replacement at the existing entrypoints without an adapter or semantic translation |
| RN-2 Python-independent contracts | PC-08/09/12/20: object constructors, shape/type checks, context-bearing callback signatures | Complete independent state/context/plan/error semantics from field sets alone |
| RN-3 EffectiveIR portability | PC-04/05/06/07: numeric/literal/filter behavior and intermediate projection | Independent execution of every effective value/condition without matching Python-influenced translations |
| RN-4 Contract-based determinism | PC-10/11/13/25/29: value comparisons, encoded bytes, distinct normalization, hash-seeded observations | Universal identical outcomes across runtimes; changed canonical core hashes from PC-29 |
| RN-5 Independent replay | PC-14/15: Python normalization, concrete artefact objects, imported simulation/governance | Independent replay artefact resolution and execution equivalence |
| RN-6 Independent providers | PC-16/18/20/22/24: loading, callback, metadata conversion, local MCP handlers | Provider-language diversity as proof of runtime-language neutrality |
| RN-7 Contract-based mesh | PC-25/26/27/29: serializer domain, object bridge, simulated scheduling, metric dependence | Heterogeneous participant execution/admission compatibility or real-network equivalence from these observations |

**Is Python an implementation or the architecture?** The implementation has
explicitly separated data contracts, but some execution and integration
semantics currently derive from Python. Neither extreme is established.

**What breaks if Python disappears?** The inspected packaging, parser,
bootstrap, model constructors, callbacks, plugin factories, replay engine,
local bridges, and deployment processes cannot run as implemented. Their
schemas and many value-level rules remain identifiable; no replacement was
demonstrated.

**What survives replacement?** Primitive reductions, declarative fields,
trace schema, capability names/versions, error codes, ordering rules, and
cryptographic digest obligations survive as evidence. Their sufficient
semantic closure is not established by survival of the documentation.

**Can EffectiveIR, replay, determinism, and governance survive?** Structurally
plausible in parts (**Inferred**), but complete behavioral replacement remains
**Unsupported**. Pass 2 identifies concrete matching burdens; it does not
complete Passes 3 or 4.

**Is mesh execution contract-based or implementation-based?** Local Python
integration and communication data are **Supported**; independent participation
and execution compatibility remain **Unsupported** by this pass.

## 7. Validation and Evidence Boundaries

VS Code's test tool reported no discovered tests for the four requested files.
The configured repository runner then executed:

```text
.venv/bin/python -m pytest \
  tests/unit/test_predicate_evaluator_x543b.py \
  tests/unit/test_sutarti_communication_dark.py \
  tests/unit/test_user_runtime_plugins_x27.py \
  tests/unit/test_provider_layer_lock_x10_1_4.py -q
```

**Result: 66 passed in 0.57 seconds.**

This validates the selected existing Python test surfaces. It does not
validate Rust, Go, .NET, WASM, complete source-to-runtime execution, production
deployment, or real mesh participation. No full suite was run.

Pylance resolved `DefaultToolInvoker.provider_adapter` to
`ProviderAdapterProtocol`; source inspection then established that Protocol's
concrete context/target/result types. The import scan reported several
resolved dependencies, including ANTLR, JSON-schema-adjacent framework libraries,
and HTTP libraries, but also unresolved workspace names. Import resolution was
not treated as a complete installed-dependency or architecture census.

Pass 1's API-freeze collection error is preserved in
[its validation record](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md). That suite was
not rerun here, and this pass's successful subset does not supersede that
boundary or establish current API-freeze/full-bootstrap health.

| Boundary ID | What was established | What was not established |
|---|---|---|
| B4-P2-EB-01 | Repository-wide pattern screening and concrete selected-source inspection | Exhaustive semantic audit of every file or every possible dynamic path |
| B4-P2-EB-02 | Five local probe groups exercised actual implementations/calculations | Cross-language behavior, all compiled-program inputs, or end-to-end execution |
| B4-P2-EB-03 | Python factories and module paths are used by named loaders/bundles | That all plugins or all provider implementations must be Python |
| B4-P2-EB-04 | Serialization helpers accept/reject the probed values as recorded | That arbitrary objects, non-finite numbers, or loose metadata are contract-valid public inputs |
| B4-P2-EB-05 | Python hash changes a metric surrogate with process seed | Changed complete mesh decisions or Python hash use in the inspected SHA-256 core |
| B4-P2-EB-06 | Secondary callbacks, scheduler simulation, presentation plugins, and tooling exist | Their universal reachability from the authoritative source bootstrap |
| B4-P2-EB-07 | Retired v2 sources are historically accounted for | A fresh authority acceptance, reinstatement, or governance interpretation |
| B4-P2-EB-08 | 66 focused existing tests pass in the configured environment | Full suite, API freeze, parser/bootstrap, real network, or replacement-runtime certification |

## 8. Durable Conclusion

Pass 1's inference that substantial semantic matching remains necessary is now
supported by concrete additional implementation evidence. **Python coupling
is not confined to packaging or dataclass layout.** It affects some tested
value interpretations, validation outcomes, regex behavior, serialized forms,
extension references, replay dependencies, and observation metrics.

At the same time, this audit found explicit non-object data projections and
contract-shaped boundaries. It does not establish that Python is an
irremovable architectural requirement or that heterogeneous runtimes are
impossible.

The durable result is a traceable coupling register and bounded falsification
evidence. EffectiveIR portability, complete cross-runtime determinism, and
federation remain questions for Passes 3-5. No new authority, programme
obligation, recommendation, or remediation package is created.
