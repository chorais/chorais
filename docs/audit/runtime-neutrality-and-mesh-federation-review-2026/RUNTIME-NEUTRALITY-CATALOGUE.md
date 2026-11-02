# Runtime Neutrality Catalogue

## 1. Review identity and scope

| Field | Record |
|---|---|
| Programme | Chorais Strategic Review Programme |
| Review | Burn Batch 04 - Runtime Neutrality and Mesh Federation Reality Review |
| Pass | 6 - Synthesis |
| Date recorded | 2026-10-31 |
| Repository baseline | `bdf56e9`; source locations and observations refer to the reviewed working tree |
| Inputs | Completed Passes 1-5 and their referenced contracts, source locations, probes, tests and historical evidence |
| Activity | Evidence consolidation; no new runtime experiment or implementation change |
| Authority boundary | This catalogue is review evidence, not ratification, acceptance, designation, a disposition or an authority act |

This catalogue preserves the relationships between the five completed passes.
It does not repeat Burn Batches 01-03 or treat their acceptance as a certificate
of runtime interoperability. It creates no programme assignment, mandate,
roadmap, implementation proposal or recommendation package. Register identifiers
are document-local traceability aids, not new governance or evidence classes.

### Navigation

- [Input lineage and interpretation](#2-input-lineage-and-interpretation)
- [Overall determination](#3-overall-determination)
- [Runtime Neutrality Register](#4-runtime-neutrality-register)
- [Python Coupling Register](#5-python-coupling-register)
- [Portability Register](#6-portability-register)
- [Determinism Register](#7-determinism-register)
- [Mesh Federation Register](#8-mesh-federation-register)
- [Evidence Boundary Register](#9-evidence-boundary-register)
- [Open Questions Register](#10-open-questions-register)
- [Critical-question synthesis](#11-critical-question-synthesis)
- [Preservation and validation record](#12-preservation-and-validation-record)

## 2. Input lineage and interpretation

### Completed-pass sources

| Source | Preserved source namespaces / scope | Recorded local validation |
|---|---|---|
| [P1 - Runtime Substitutability Assessment](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md) | E01-E24; B4-P1-01 through B4-P1-10; seven surface ratings; B4-P1-OQ-01 through B4-P1-OQ-06 | Three probe groups; isolated run: 15 passed in 0.35 seconds. The combined API-freeze/bootstrap collection failed; that invocation contributes no passed tests. |
| [P2 - Python Coupling Audit](PYTHON-COUPLING-AUDIT.md) | PC-01 through PC-32; B4-P2-EB-01 through B4-P2-EB-08; repository-wide screening followed by selected concrete inspection | Five probe groups; 66 passed in 0.57 seconds. |
| [P3 - EffectiveIR Portability Review](EFFECTIVEIR-PORTABILITY-REVIEW.md) | E01-E25; B4-P3-01 through B4-P3-12; EB-P3-01 through EB-P3-08; OQ-P3-01 through OQ-P3-06 | Four probe groups; 68 passed in 0.55 seconds. The positive codec-to-plan probe constructed a Python plan, not an independent runtime execution. |
| [P4 - Cross-Runtime Determinism Assessment](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md) | CD-E01-CD-E25; CD-DR01-CD-DR16; CD-F01-CD-F18; CD-B01-CD-B10; CD-Q01-CD-Q08 | Eleven probe groups; 95 passed in 0.37 seconds. No foreign runtime participated. |
| [P5 - Mesh Federation Readiness](MESH-FEDERATION-READINESS.md) | MF-E01-MF-E28; MF-R01-MF-R07; MF-F01-MF-F16; MF-B01-MF-B10; MF-Q01-MF-Q08 | Eight probe groups; 77 passed in 1.34 seconds. The actual ASGI proxy handler used mocked outbound HTTP; no new remote execution was performed. |

These test results belong to their original passes. Suites overlap; this table
does not claim a combined number of unique tests, new Pass 6 test execution,
whole-suite health or cross-runtime conformance.

### Accepted contextual evidence

- [Burn Batch 01 authority findings](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md):
  architectural law, implementation, demonstration and operational proof are
  different evidence scopes.
- [Burn Batch 02 authority findings](../adoption-and-discoverability-review-2026/ADOPTION-AUTHORITY-FINDINGS.md):
  documentation breadth and technical relationships do not establish ecosystem
  readiness or the absence of capability.
- [Burn Batch 03 authority findings](../documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-AUTHORITY-FINDINGS.md):
  runtime-engineer explainability does not certify correctness, suite health or
  interoperability.

These accepted findings remain unchanged. Later passes refine earlier evidence
boundaries; they do not retroactively supply foreign-runtime proof or enact
authority over earlier reviews.

### Source precedence and status

Ratified ADRs take precedence, followed by ratified governance artefacts,
authority records, Shared Understanding Documents, technical documentation,
implementation and informal notes. Implementation is evidence of behavior,
not automatic authority to replace a ratified rule.

The source reports retain these material distinctions:

- [ADR-0078](../../adr/0078-effective-ir-v2.md) is ratified with conditions:
  effective fields or explicit hashed projections, merge evidence,
  predicate/priority carriage and authored ordering evidence.
- [The ADR-0094 normative annex](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU2-SEMANTIC-CONTRACT-DRAFT.md)
  supplies explicit authored-order, entry, graph-iteration and logical-time
  obligations.
- [ADR-0096](../../adr/ADR-0096-deterministic-selection-identity-freeze.md) and
  [ADR-0100](../../adr/ADR-0100-architectural-identity-model.md) preserve scoped
  selection/freeze/replay and layered identity rules, not one universal
  cross-runtime hash or identity format.
- [P5's authority-status reconciliation](MESH-FEDERATION-READINESS.md#4-authority-and-historical-interpretation)
  distinguishes ratified registry/resource/integrity boundaries from the
  Proposed contract-only federation ADR, its superseded archive, and federation
  documents whose headers say Accepted. None is upgraded into operational mesh
  certification here.
- [P1's historical path reconciliation](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#historical-path-reconciliation)
  records retired v2 paths beside surviving semantic obligations. Retired
  modules are not treated as the current execution spine, nor reinstated.

Contract presence below means an explicit constraint or representation exists.
It does not mean intent has been accepted as implementation proof.

### Claim vocabulary

| Label | Meaning in this catalogue |
|---|---|
| Supported | Directly grounded in the identified contract, inspected implementation, bounded local execution or scoped historical record. The kind of evidence is stated. |
| Inferred | A bounded interpretation supported by those facts, such as representability elsewhere; no corresponding independent execution has been demonstrated. |
| Unsupported | The stronger claim is not established by this corpus. This is not a finding of impossibility or universal absence. |

## 3. Overall determination

**Supported:** Chorais has substantive architecture beyond Python packaging:
semantic obligations, structural IR and canonical data, invariants, envelopes,
governance relations, selection/freeze rules, replay domains and identity
constraints exist.

**Supported:** The inspected retained source execution chain remains
Python-supplied:

```text
Chord source
  -> AST/file IR
  -> ScenaEffectiveIR
  -> ScenaAST
  -> validation / expansion / CanonicalScena
  -> runtime context / ExecutablePlan / RuntimeStep
  -> DefaultRuntimeLoop and Python adapters
  -> RuntimeResult / traces / digests
```

The [source bootstrap](../../../chord/bootstrap/run_chord.py),
[EffectiveIR-to-AST bridge](../../../chord/bootstrap/chord_to_scena.py),
[plan builder](../../../chorais/runtime/executable_plan.py:152) and
[runtime loop](../../../chorais/runtime/runtime_loop.py) provide concrete evidence.
The source path was inspected; the API-freeze collection boundary means this
review did not establish a successful complete source run in the environment.

**Supported counter-evidence to complete neutrality:** Python behavior enters
value comparisons, schema checks, filters, byte rendering, executable extension
loading, object-based interfaces, replay resolution and invocation identity
seeds. Later passes add local falsification witnesses, not just absence claims.

**Inferred:** Bounded semantic/data/message domains could be independently
implemented. Their representation does not intrinsically require Python object
identity in every case.

**Unsupported:** A complete, independently consumable execution contract
followed by replaceable runtime implementations, equivalent non-Python
execution/replay/governance, or a demonstrated heterogeneous mesh.

The evidence therefore supports neither "fully runtime neutral" nor "no
architecture beyond Python." It supports **substantive contract material with
partial portable seams and a currently Python-supplied executable chain**.
The commission requires all seven RN criteria together; that complete claim
remains unestablished. No percentage or aggregate readiness score is warranted.

## 4. Runtime Neutrality Register

The criteria retain the commission's identifiers. Supported bounded material
must not be mistaken for satisfaction of the complete criterion.

| ID | Supported evidence | Inferred boundary | Unsupported complete claim | Source lineage |
|---|---|---|---|---|
| RN-1 | Declared semantic obligations, plan/loop seams and replaceable local Python adapters exist. Current bootstrap constructs concrete Python components. | A second implementation could reproduce bounded semantics and translated inputs. | Replaceable execution of EffectiveIR without inheriting Python-supplied semantics is demonstrated. | [P1 B4-P1-01/03](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#7-durable-pass-1-findings); [P2 PC-02/03/16-20](PYTHON-COUPLING-AUDIT.md); [P3 B4-P3-09/11](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings). |
| RN-2 | Structural state/context/plan/envelope/error/trace descriptions and invariants exist. Actual interfaces include Python types, containers, callbacks and exception representations. | Another model can represent many stated fields and value-level invariants. | Complete independent types, value domains and lifecycle/error semantics have been defined and exercised for replacement. | [P1 surface assessment](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#4-substitutability-surface-assessment); [P2 PC-08/09/12/20/23](PYTHON-COUPLING-AUDIT.md); [P3 B4-P3-08](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings). |
| RN-3 | EffectiveIR has structured values; a real CanonicalScena codec reconstructs exercised data. Projection and extra execution inputs are concrete boundaries. | Rust/Go/.NET or a suitable WASM guest could represent the exercised JSON. | Full EffectiveIR execution is portable without Python execution/object/lifecycle assumptions. | [P3 B4-P3-01 through B4-P3-12](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings); [P2 PC-04-11](PYTHON-COUPLING-AUDIT.md). |
| RN-4 | Contractual ordering, scoped canonicalization, logical hashed time and deterministic selection/identity obligations exist. Local repeatability and implementation-sensitive witnesses exist. | Precisely matched bounded rules could produce equivalent results elsewhere. | Complete determinism derives independently of Python behavior and yields identical outcomes across runtimes. | [P4 CD-DR01-CD-DR16](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#6-six-area-determination-register); [P2 PC-10-14/25/29](PYTHON-COUPLING-AUDIT.md). |
| RN-5 | Replay records, normalization, re-derivation and approval policies exist. Actual lookup stores Python objects and an RGE address omits an evaluator-relevant input. | Some record/normalization domains are independently representable. | A non-Python runtime can resolve complete inputs, replay independently and satisfy the same outcome/equivalence scope. | [P1 B4-P1-07](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#7-durable-pass-1-findings); [P4 CD-F05-09/11/14](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); [P5 MF-F14](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| RN-6 | Capability/binding records, deterministic local selection, tool/MCP envelopes and actual provider-service transport exist. Included host discovery/invocation paths remain Python-specific. | Data-level provider interaction can cross an implementation boundary. | Capability binding and host integration are fully runtime-independent; provider-language diversity proves runtime replacement. | [P1 B4-P1-09](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#7-durable-pass-1-findings); [P2 PC-16-24](PYTHON-COUPLING-AUDIT.md); [P4 CD-F10](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); [P5 MF-F05](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| RN-7 | Signed message reconstruction, presence/capability records, local governance, topology validation, claim checks and HTTP routing exist. | Bounded data/control-plane participation need not identify a participant as Python. | Protocol adherence alone establishes compatible heterogeneous execution, governance/replay and joint outcomes in a mesh. | [P5 MF-R01-MF-R07 and MF-F01-MF-F16](MESH-FEDERATION-READINESS.md#6-required-seven-area-readiness-register); [P4 CD-F18](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings). |

P1's original surface ratings remain: **Contracts Partial; Interfaces Weak;
Invariants Good; Envelopes Partial; Replay Partial; Governance Partial; Provider
contracts Partial**. Good describes substantial invariant constraints, not
certified neutrality. Later witnesses refine those limits without inventing a
new rating or declaring all contract material absent.

## 5. Python Coupling Register

This is a condensed index of **all 32 original PC records**. Each source record
retains its concrete repository files, affected surface and execution caveats.
Severity is inherited, not reassessed: **17 High, 11 Medium, four Low, zero
Critical**. These are not 32 architectural defects.

All rows below are **Supported** within their source's stated inspection/probe
scope. Complete cross-runtime agreement remains **Unsupported**; independent
reproduction of some data-level behavior is **Inferred**, not executed.

| Source record | Severity | Coupling / retained neutrality impact |
|---|---|---|
| [PC-01](PYTHON-COUPLING-AUDIT.md:159) | Low | Python package, parser dependency and CLI entrypoints require the existing Python toolchain; packaging alone does not determine semantic neutrality. |
| [PC-02](PYTHON-COUPLING-AUDIT.md:160) | High | Bootstrap directly constructs Python runtime components; no independent runtime selection is demonstrated there. |
| [PC-03](PYTHON-COUPLING-AUDIT.md:161) | High | Execution API dispatch uses concrete IR classes and Python executors; an in-process object seam is not a portable request boundary. |
| [PC-04](PYTHON-COUPLING-AUDIT.md:162) | Medium | ValueIR dataclasses, integer/float domains, class-based reduction and fallback representation shape semantic values. |
| [PC-05](PYTHON-COUPLING-AUDIT.md:163) | Medium | Python literal/numeric/interpolation helpers determine upstream conversion and rejection behavior; already-resolved primitives need not parse Python literals. |
| [PC-06](PYTHON-COUPLING-AUDIT.md:164) | High | Callable filters and Python regex/string conversion expose executable behavior beyond filter names. |
| [PC-07](PYTHON-COUPLING-AUDIT.md:165) | Medium | EffectiveIR-to-AST traversal, sorting and projection precede execution; the bridge is not a no-op wire handoff. |
| [PC-08](PYTHON-COUPLING-AUDIT.md:166) | Medium | Frozen dataclasses, mapping proxies, tuple normalization and reflection implement context invariants through Python objects. |
| [PC-09](PYTHON-COUPLING-AUDIT.md:167) | High | Predicate annotation is string/None while the evaluator/tests exercise mappings; a string-only model misses that local boundary. |
| [PC-10](PYTHON-COUPLING-AUDIT.md:168) | High | Python truthiness/equality/path rules affect predicates; the local probe makes `eq(true, 1)` true. |
| [PC-11](PYTHON-COUPLING-AUDIT.md:169) | High | Float coercion loses exact large-integer comparison; the exercised greater-than result is false for the recorded adjacent integers. |
| [PC-12](PYTHON-COUPLING-AUDIT.md:170) | High | Python type-object schemas accept boolean `max_tokens` but reject boolean `temperature` in the probed validator; later tool acceptance is not established. |
| [PC-13](PYTHON-COUPLING-AUDIT.md:176) | High | Reflection, key conversion and Python JSON float/default behavior govern compact-runtime bytes; helper emission of NaN is not public-payload permission. |
| [PC-14](PYTHON-COUPLING-AUDIT.md:177) | High | Replay uses Python number/time/UUID/set/object normalization; an address-bearing fallback string was a helper probe, not a contract-valid artefact. |
| [PC-15](PYTHON-COUPLING-AUDIT.md:178) | High | In-memory replay lookup stores governance/RGE objects and imports Python simulation; serialization alone does not provide portable retrieval/execution. |
| [PC-16](PYTHON-COUPLING-AUDIT.md:179) | High | Package entry points load and construct Python registry-provider objects. |
| [PC-17](PYTHON-COUPLING-AUDIT.md:180) | High | The manifest pipe loader resolves Python module/factory references; this is not a universal claim about every plugin. |
| [PC-18](PYTHON-COUPLING-AUDIT.md:181) | High | Ensemble JSON adapter paths resolve imported Python factories; JSON encoding does not neutralize executable references. |
| [PC-19](PYTHON-COUPLING-AUDIT.md:182) | Medium | Presentation plugin classes, global registry and initialize/shutdown hooks implement a Python lifecycle, not a universal engine protocol. |
| [PC-20](PYTHON-COUPLING-AUDIT.md:183) | High | Provider/memory Protocols carry concrete context and callbacks; local substitution is not a foreign ABI or wire implementation. |
| [PC-21](PYTHON-COUPLING-AUDIT.md:184) | Medium | In-process memory dictionaries and contextual backend calls are not portable state transfer. |
| [PC-22](PYTHON-COUPLING-AUDIT.md:185) | High | Python `bool` metadata coercion interprets string `"false"` as true in the probe; the committed example uses proper JSON booleans. |
| [PC-23](PYTHON-COUPLING-AUDIT.md:186) | Medium | Stable error structures coexist with implementation-derived exception categories, class names and message text. |
| [PC-24](PYTHON-COUPLING-AUDIT.md:187) | Medium | Mapping-oriented MCP has a data seam; included callbacks and stream coercion remain local Python machinery. |
| [PC-25](PYTHON-COUPLING-AUDIT.md:188) | High | Sutarti canonicalization changes Unicode/newlines and nonintegral numbers into strings; it is a distinct family, not automatically a same-contract conflict. |
| [PC-26](PYTHON-COUPLING-AUDIT.md:189) | Medium | Sutarti integration extracts and loads subsystem objects through Python attributes and identity. |
| [PC-27](PYTHON-COUPLING-AUDIT.md:195) | Medium | Async scheduler lifecycle and explicitly simulated steps do not prove network execution or cross-runtime cancellation/retry equivalence. |
| [PC-28](PYTHON-COUPLING-AUDIT.md:196) | Low | Process-local cache fallback uses object identity; public/replay/mesh identity leakage is not established. |
| [PC-29](PYTHON-COUPLING-AUDIT.md:197) | High | Process-seeded Python hash changes a distributed metric surrogate; changed real mesh decisions or core SHA-256 execution digests are not established. |
| [PC-30](PYTHON-COUPLING-AUDIT.md:198) | Medium | Cognition uses Python dataclass models, subsystem instances and callable execution hooks. |
| [PC-31](PYTHON-COUPLING-AUDIT.md:199) | Low | Python test execution and symbol freezes certify the inspected implementation/API scope, not a second runtime. |
| [PC-32](PYTHON-COUPLING-AUDIT.md:200) | Low | Docker definitions run Python services; images were not built, and a container/HTTP boundary is not semantic portability. |

### Later cross-pass witnesses

These two indexed witnesses preserve later evidence beside the original PC
register. They do not change its 32-record population or severity totals.

| ID | Supported witness | Boundary preserved | Source lineage |
|---|---|---|---|
| CW-01 | Invocation UUIDv5 uses Python dictionary text after structural canonicalization. Reproducing that source formula and using JSON seed text give different UUIDs. | Portable UUIDv5 does not imply matching seed bytes. The comparison was formula reproduction, not full invocation or a foreign runtime. | [P4 CD-F13 / D11](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); [tool invocation seed](../../../chorais/runtime/tool_invoker.py:545); related PC-12/13. |
| CW-02 | The included remote communication adapter receives the same Python envelope object it queued; bytes are rejected by that adapter. | Signed JSON reconstruction is separately real. The object adapter is not socket-delivery proof or proof that all possible transports require Python. | [P5 MF-F03/04 / M03/M04](MESH-FEDERATION-READINESS.md#11-durable-findings); [RemoteTransport](../../../sutarti/engine/communication/transport.py:112); related PC-24/26. |

## 6. Portability Register

| ID | Area | Supported | Inferred | Unsupported | Source lineage |
|---|---|---|---|---|---|
| PR-01 | Inspection versus execution ingress | Diagnostic reflection, typed IR, AST projection and canonical codec are distinct. | Independent decoding of exercised diagnostic data is possible. | The inspect document is a complete public executable request or the canonical wire form. | [P3 B4-P3-01/02](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings). |
| PR-02 | Canonical data round-trip | Versioned CanonicalScena JSON serializes/reconstructs; a simple Python plan was preserved. | The exercised primitive/collection normal form is representable elsewhere. | Complete EffectiveIR reconstruction or independent execution follows from that probe. | [P3 B4-P3-03/12](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings). |
| PR-03 | Schema and compatibility | CanonicalScena producer rules and version `2.0.0` exist; the loader accepted the probe's supplied `99.0.0`. | Another consumer could represent declared fields. | That loader alone validates the complete independent schema/compatibility boundary; every ingress shares its permissiveness. | [P3 B4-P3-04](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings). |
| PR-04 | Values and execution semantics | References and nulls survive the AST bridge; other primitive/textual/canonical projections differ. Python predicates, filters and plan execution add behavior. | An independent executor could reproduce supported subsets. | JSON field agreement supplies all typed distinctions, numeric/filter/predicate semantics or runtime execution behavior. | [P3 B4-P3-05/09](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings); [P2 PC-04-12](PYTHON-COUPLING-AUDIT.md). |
| PR-05 | State and lifecycle | State counters, locals, outputs, memory deltas, context and termination have separate surfaces. | Stated fields/invariants can be represented independently. | EffectiveIR is a complete continuation, state-transfer or restart/replay package. | [P3 B4-P3-08](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings). |
| PR-06 | Governance | Resolved/golden envelopes, policy relations and runtime evaluation material exist separately. | Those relations and structural records can be represented elsewhere. | A golden envelope or compile-time resolution proves equivalent foreign runtime policy/context/backend evaluation. | [P3 B4-P3-06/08](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings); [P4 CD-F11/15](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings). |
| PR-07 | Provenance and projections | Merge/projection evidence is carried separately and deliberately excluded from canonical program bytes. | Separate evidence records can be represented elsewhere. | Hashes reconstruct dropped source content or canonical JSON alone restores all provenance. | [P3 B4-P3-07](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings). |
| PR-08 | Bytes and digests | CIR/runtime/replay/communication have concrete, distinct normalizations and scopes. | A precisely identified family can be reproduced independently. | Valid JSON is sufficient for universal byte/hash equivalence or semantics-preserving family translation. | [P3 B4-P3-10](EFFECTIVEIR-PORTABILITY-REVIEW.md#9-durable-portability-findings); [P4 CD-F04/05](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); [P5 MF-F16](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| PR-09 | Runtime-independent replay | Structural replay/provenance and local reconstruction/approval mechanisms exist. | Some artefact forms are independently consumable. | Complete lookup, policy input identity, state/context and execution equivalence survive replacement. | [P1 B4-P1-07](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#7-durable-pass-1-findings); [P4 CD-F06-08](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); [P5 MF-F14](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| PR-10 | Rust | Structured JSON and explicit constraints exist in the reviewed Python corpus. | A Rust implementation could represent exercised data; full semantic reproduction is a possibility only. | A Rust decoder/executor, Python-independent execution or joint conformance run was demonstrated. | [P3 environment assessment / B4-P3-11](EFFECTIVEIR-PORTABILITY-REVIEW.md#6-rust-go-net-and-wasm-assessment). |
| PR-11 | Go | The same structural data seams exist. | A Go model could represent them, with numeric distinctions remaining material. | Ordinary JSON decoding preserves exact predicate/numeric behavior; Go execution was demonstrated. | [P3 environment assessment / B4-P3-11](EFFECTIVEIR-PORTABILITY-REVIEW.md#6-rust-go-net-and-wasm-assessment). |
| PR-12 | .NET | The same structural data seams exist. | A managed model could represent them; hydration, references, numeric distinctions and binding remain separate. | Python dataclasses/Protocols define a .NET execution ABI or independent managed execution was demonstrated. | [P3 environment assessment / B4-P3-11](EFFECTIVEIR-PORTABILITY-REVIEW.md#6-rust-go-net-and-wasm-assessment). |
| PR-13 | WASM | Representable data and service/hook dependencies are identified. | A guest with a suitable parser and host environment could represent the data. WASM itself is not a JSON runtime or language. | A matching guest/host execution, provider/memory boundary or complete conformance run was demonstrated. | [P3 environment assessment / B4-P3-11](EFFECTIVEIR-PORTABILITY-REVIEW.md#6-rust-go-net-and-wasm-assessment). |

## 7. Determinism Register

The sixteen identifiers and **Contract Determined / Implementation Determined**
distinction are inherited from [P4's determination register](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#6-six-area-determination-register).
Every row is **Supported** for its stated rule or local mechanism, not for a
cross-runtime outcome comparison. Independent reproduction is **Inferred** for
bounded precisely matched domains; complete outcome equality is **Unsupported**.

| Source ID | Area / behavior | Determination | Preserved scope and limit |
|---|---|---|---|
| CD-DR01 | Authored derivation, entry and graph ordering | Contract Determined | Source-order indices, entry fallback and graph iteration are explicit obligations. |
| CD-DR02 | Comparators and internal navigation | Implementation Determined | Python ordering and local navigation are executable facts; bootstrap priority/arbitration is not generic default routing. |
| CD-DR03 | Scoped canonical forms and hashes | Contract Determined | Equality applies to the identified codec and projection, not every domain called canonical. |
| CD-DR04 | Scalar conversion and exact bytes | Implementation Determined | Python float/Decimal/JSON and dictionary/object text affect bytes; independent conformance is unestablished. |
| CD-DR05 | Replay normalization, comparison and re-derivation | Contract Determined | Recorded provenance/selection are compared under scoped normalization/equality rules. |
| CD-DR06 | Replay addressing and reconstruction | Implementation Determined | Concrete objects, distinct encodings and omitted policy inputs affect resolved material; portable complete carriage is unestablished. |
| CD-DR07 | Selection/freeze/tie-break baseline | Contract Determined | Named-phase rules and recorded freeze evidence do not become a universal policy for every provider API. |
| CD-DR08 | Binding comparator and provider invocation | Implementation Determined | Local binding sorts name/version-string/id and validates hints; external response determinism is unestablished. |
| CD-DR09 | Governance requirements, ceilings and constrained selection | Contract Determined | Complete governance inputs include RGE and context, not only EffectiveIR. |
| CD-DR10 | Backend, policy inputs and engine history | Implementation Determined | Local evaluator state/counters affect raw audits; fixed fresh-input equality has a stated lifetime boundary. |
| CD-DR11 | Stable semantic identity and layered freeze | Contract Determined | Deterministic layered derivation is explicit; no universal ID/hash format is inferred. |
| CD-DR12 | Concrete seeds and timestamp carriage | Implementation Determined | Tool seeds use Python dictionary text; stable UUIDs do not entail equal raw identity records. |
| CD-DR13 | Logical semantic hashed time | Contract Determined | Logical time is the stated semantic hashing boundary; raw timestamp presence is not proof of violation. |
| CD-DR14 | Time normalization and state projection | Implementation Determined | Replay normalizes to seconds; transition digests cover identified projections, not all mutable execution. |
| CD-DR15 | Replay confidence/concurrency approval | Contract Determined | Bounded approval is not identical to exact provenance or outcome equivalence. |
| CD-DR16 | Executable determinism validation | Implementation Determined | Auditing the same trace twice with one Python auditor is not independently implemented runtime certification. |

### Concrete falsification witnesses and nonclaims

| Witness | Supported observation | What it does not establish | Source |
|---|---|---|---|
| Incomplete replay RGE address | Valid RGEs differing only in `allow_unsafe_operations` share the replay key but differ in admissibility hashing. Registering the second replaces the resolved object; the local strict-posture evaluator changes from allowed to rejected. | SHA-256 collision, full harness replay failure, distributed persistence behavior or foreign-runtime divergence. | [CD-F06/07; D06](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); [replay registry](../../../chorais/runtime/replay_harness.py:61); [admissibility hash helpers](../../../chorais/runtime/admissibility.py:2240). |
| Python-text invocation seed | Source-formula UUID: `9766da39-7045-58fc-94cc-6e55efee923b`; JSON-text counterfactual: `8e620de2-a423-516c-b0ab-030723e176fd`. | Full tool execution, an executed foreign runtime or a newly selected encoding. | [CD-F13; D11](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); CW-01. |
| Predicate/type behavior | Boolean/integer equality, float-coerced large integers and asymmetric boolean schema checks have recorded local witnesses. | Every case is reachable from compiled source, all accepted public inputs permit these values, or all foreign runtimes must differ. | [PC-10/11/12; P01/P02](PYTHON-COUPLING-AUDIT.md#4-local-falsification-probes); [CD-F17](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings). |
| Comparator difference | Actual Python code-point ordering differs from a constructed UTF-16 comparator on the recorded input. | An actual .NET/Rust/Go run or grammar-valid Unicode source identifiers. | [CD-F03; D02; CD-B05](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register). |
| Engine-history difference | Reused admissibility engine yields unequal raw audit timestamps while both policy outcomes remain allowed. | Different replay hashes: the recorded subsecond difference normalizes away. Nor does raw wall-clock carriage prove semantic provenance hash drift. | [CD-F11/12/16; D07/D10](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings). |

These witnesses falsify shortcuts such as "matching field names is enough,"
"same replay key means complete policy-input identity" and "UUIDv5 alone ensures
portable identity." They do not prove that a carefully specified independent
implementation is impossible.

## 8. Mesh Federation Register

These seven identifiers retain [P5's required-area register](MESH-FEDERATION-READINESS.md#6-required-seven-area-readiness-register).
Registry, resource, message, cluster-actor, provider and execution federation
remain distinct scopes.

| Source ID | Area | Supported | Inferred | Unsupported | Finding lineage |
|---|---|---|---|---|---|
| MF-R01 | Envelopes | Signed canonical message reconstruction and scoped mapping records. | An independent implementation could reproduce that specific message family. | One complete shared EffectiveIR execution/response protocol, or semantics-preserving transport through every codec. | MF-F03/04/16; [P5 findings](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| MF-R02 | Execution identity | Execution-ID matching and identity/hash/provenance records. Distinct payloads can share a fallback message ID while signed content hashes differ. | Matching derivations could carry scoped identities independently. | Cross-runtime identity/lifecycle equality or globally unique fallback message IDs. | MF-F10/13; [P5 findings](MESH-FEDERATION-READINESS.md#11-durable-findings); CD-F12/13. |
| MF-R03 | Governance | Local policy/non-bypass checks; observations, freshness, trust and integrity remain separate. | Complete agreed rules/inputs could be independently evaluated. | Presence, signature or advertised state certifies admission or equivalent foreign evaluation. | MF-F01/02; [P5 findings](MESH-FEDERATION-READINESS.md#11-durable-findings); CD-F11/15. |
| MF-R04 | Replay artefacts | Local snapshots, provenance, logical counters and scoped replay mechanisms. | Some records are independently representable. | Complete distributed state transfer, recovery or equal replay outcomes. | MF-F14; [P5 findings](MESH-FEDERATION-READINESS.md#11-durable-findings); B4-P3-08; CD-F06-09. |
| MF-R05 | Capability declarations | Presence/node capability strings and explicit IR-capability rejection. | Data-level declarations need not encode Python class identity. | Advertised IR capability certifies implemented semantics, compatible policy or node execution. | MF-F06/07; [P5 findings](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| MF-R06 | Routing contracts | Graph/role/hash selection, HTTP forwarding implementation and substantive request/claim routing. Recorded real provider transport is retained separately. | Bounded routing/control rules could be independently implemented. | Context construction or claim acceptance proves foreign dispatch/completion/failover, or a remote service is a Chorais runtime. | MF-F05/08/09/10; [P5 findings](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| MF-R07 | Runtime identity | Node/instance/mode/endpoint/version fields and scoped compatibility checks. | Implementation identity can be distinct from participant identity. | Local joins verify peers, dotted version strings negotiate complete semantics, or Python/Rust/Go labels prove independent runtimes. | MF-F06/11/12/15; [P5 findings](MESH-FEDERATION-READINESS.md#11-durable-findings). |

### Composition boundary

The three language labels in P5's reachable topology probe were records inside
one Python process. Removing the selected worker's IR capability caused the
recorded explicit compatibility rejection. That is real local validation, not
joint Python/Rust/Go program execution.

The included remote queue, local peer join, orchestration context and
remote-claim acceptance each stop at different boundaries. The separate
distributed scheduler and cluster bridge contain explicit simulation. Neither
simulation signatures nor acceptance-shaped responses bridge those boundaries.

Conversely, [P5's recorded real-provider and cluster-actor evidence](MESH-FEDERATION-READINESS.md#74-http-control-and-recorded-real-crossings)
must not be erased. Actual HTTP machinery and a historical governed live
provider crossing exist; the P5 proxy probe exercised the real ASGI handler with
mocked outbound HTTP. **Supported** networking-related evidence is not
**Supported** heterogeneous EffectiveIR execution.

## 9. Evidence Boundary Register

The twelve synthesis rows group related prior boundaries; they neither close
the original records nor replace their finer scope.

| ID | Boundary | Supported evidence retained | Unsupported extrapolation excluded | Source lineage |
|---|---|---|---|---|
| RN-EB01 | Authority versus conformance | Accepted contextual findings and separately recorded contract statuses. | This catalogue accepts/ratifies a review, reinterprets authority, upgrades Proposed/Accepted status or certifies neutrality. | [P1 historical reconciliation](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#historical-path-reconciliation); [CD-B02](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register); [MF-B01](MESH-FEDERATION-READINESS.md#12-evidence-boundary-register). |
| RN-EB02 | Population and inspection scope | Selected source inspection, recorded Python tests and bounded extension search. | Exhaustive semantic coverage, universal absence of other implementations or an independently runnable runtime population. | [B4-P2-EB-01/02](PYTHON-COUPLING-AUDIT.md#7-validation-and-evidence-boundaries); [EB-P3-07](EFFECTIVEIR-PORTABILITY-REVIEW.md#10-evidence-boundary-register); [CD-B01](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register); [MF-B10](MESH-FEDERATION-READINESS.md#12-evidence-boundary-register). |
| RN-EB03 | Environment/test scope | P1's isolated 15 passing tests and later focused suites. API-freeze/bootstrap collection failure is retained. | Passing combined P1 invocation, current full-suite health, end-to-end source run or an ANTLR failure classified here as an architectural defect. | [P1 focused tests](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#focused-tests); [B4-P2-EB-08](PYTHON-COUPLING-AUDIT.md#7-validation-and-evidence-boundaries); [EB-P3-06](EFFECTIVEIR-PORTABILITY-REVIEW.md#10-evidence-boundary-register). |
| RN-EB04 | Construction versus interchange | Python invariants, inspection forms, canonical reconstruction and separate projections. | Frozen object/API descriptions define complete ingress; canonical JSON restores full EffectiveIR, dropped source content and all provenance. | [EB-P3-01-04](EFFECTIVEIR-PORTABILITY-REVIEW.md#10-evidence-boundary-register); B4-P1-03/04. |
| RN-EB05 | Helper inputs versus contract-valid domains | Recorded numeric/type/regex/coercion and unknown-object fallback behavior. | Arbitrary objects, NaN or every loose metadata/probe value are valid public/replay/source inputs; every local evaluator case is compiler-reachable. | [B4-P2-EB-04/06](PYTHON-COUPLING-AUDIT.md#7-validation-and-evidence-boundaries); PC-09-14/22; [CD-B05](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register). |
| RN-EB06 | Codec and hash scopes | Distinct scalar/Unicode/byte normalizations, deliberate projections and the replay policy-address witness. | One universal JSON/hash family, SHA-256 collision, or complete replay failure proven by a local replacement/evaluator probe. | [CD-B03/04](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register); [MF-F13/16](MESH-FEDERATION-READINESS.md#11-durable-findings). |
| RN-EB07 | Identity, time and state scopes | Logical semantic time, raw audit time, normalized provenance, state projections and source-formula identity witnesses. | Stable UUID implies equal raw records; carried wall-clock fields prove semantic hash drift; transition projection binds every mutable output. | [CD-B07/10](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register); CD-F09/12/13/16. |
| RN-EB08 | Complete governance/replay inputs | Separate compile-time envelopes, runtime RGE/context/backend and Python replay material. | Envelope data alone establishes evaluator equivalence, independent artefact retrieval or full replay; confidence approval implies exact equivalence. | [EB-P3-05](EFFECTIVEIR-PORTABILITY-REVIEW.md#10-evidence-boundary-register); [CD-B08/09](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register); [MF-B09](MESH-FEDERATION-READINESS.md#12-evidence-boundary-register). |
| RN-EB09 | Provider/actor versus runtime | Deterministic selection, provider wire records and historical governed provider/cluster-actor outcomes. | Deterministic external response, a remote provider is a foreign Chorais runtime, or actor execution proves a machine mesh. | [CD-B06](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#11-evidence-boundary-register); [MF-B06](MESH-FEDERATION-READINESS.md#12-evidence-boundary-register). |
| RN-EB10 | Presence/claim versus execution | Local joins, graph/capability checks, signed reconstruction and scoped identity/version/claim verification. | Contacted compatible peers, universal semantic negotiation, independent cryptographic interoperability or execution of received EffectiveIR. | [MF-B02/03/07](MESH-FEDERATION-READINESS.md#12-evidence-boundary-register); MF-F06/07/10/11/15. |
| RN-EB11 | Network/plans/simulation scope | Object queues, descriptive service bindings, mocked proxy execution, routing context and explicit simulation. | Listeners/socket delivery, new remote execution, real dispatch/failover/recovery or independent node outcomes. | [MF-B04/05/08](MESH-FEDERATION-READINESS.md#12-evidence-boundary-register); [B4-P2-EB-05/06](PYTHON-COUPLING-AUDIT.md#7-validation-and-evidence-boundaries). |
| RN-EB12 | Possibility versus demonstration | Real data/contract seams support bounded implementation possibilities. | Rust/Go/.NET/WASM execution, matching complete semantics or homogeneous/heterogeneous operational readiness follows from that possibility. | [EB-P3-06/07](EFFECTIVEIR-PORTABILITY-REVIEW.md#10-evidence-boundary-register); [CD-F18](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#10-durable-findings); [MF-B10](MESH-FEDERATION-READINESS.md#12-evidence-boundary-register). |

## 10. Open Questions Register

These twelve rows consolidate existing questions, not new commissions. Source
question IDs remain intact. Grouping does not imply that the original questions
were closed, that all have the same uncertainty, or that their recorded positive
answers are absent.

| ID | Preserved question | Current evidence boundary | Original question lineage |
|---|---|---|---|
| RN-OQ01 | Which complete interchange/ingress form closes the semantic value and execution-input domains? | Distinct diagnostic, canonical and envelope forms exist; no complete independently exercised boundary was established. | [P1 OQ-01](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#8-critical-questions-and-open-evidence-boundaries); [P3 OQ-P3-01/02](EFFECTIVEIR-PORTABILITY-REVIEW.md#11-open-evidence-questions). |
| RN-OQ02 | Which current value/filter/predicate behaviors are normative rather than reference-implementation behavior? | Local Python witnesses and semantic obligations exist; complete independent value-domain closure is unestablished. | [P1 OQ-02](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#8-critical-questions-and-open-evidence-boundaries); [P3 OQ-P3-04](EFFECTIVEIR-PORTABILITY-REVIEW.md#11-open-evidence-questions). |
| RN-OQ03 | Which exact byte/numeric/comparator rules and translations apply to each canonical, communication and replay family? | Different codecs and projection scopes are identified; no complete cross-runtime agreement or full semantics-preserving translation was demonstrated. | [P1 OQ-03](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#8-critical-questions-and-open-evidence-boundaries); [P3 OQ-P3-06](EFFECTIVEIR-PORTABILITY-REVIEW.md#11-open-evidence-questions); [CD-Q01](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#12-open-questions-preserved); [MF-Q08](MESH-FEDERATION-READINESS.md#13-open-evidence-questions). |
| RN-OQ04 | What complete execution/replay package and addressing scope identifies every evaluator-relevant input? | IR, bindings, RGE/context/state and evidence are separate; a concrete replay key omission changes a local decision. | [P1 OQ-04](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#8-critical-questions-and-open-evidence-boundaries); [P3 OQ-P3-03](EFFECTIVEIR-PORTABILITY-REVIEW.md#11-open-evidence-questions); [CD-Q02](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#12-open-questions-preserved); [MF-Q04](MESH-FEDERATION-READINESS.md#13-open-evidence-questions). |
| RN-OQ05 | What independent execution evidence matches authored-order, graph and governed-arbitration obligations on the same corpus? | Rules and local implementation exist; no independently implemented comparison was performed. | [P3 OQ-P3-05](EFFECTIVEIR-PORTABILITY-REVIEW.md#11-open-evidence-questions); [CD-Q03](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#12-open-questions-preserved). |
| RN-OQ06 | What independent evaluator/backend/provider agreement is evidenced beyond fixed fixtures and supplied simulations? | Fresh-input policy equality and scoped provider records are real; complete external/evaluator agreement is unestablished. | [CD-Q06](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#12-open-questions-preserved). |
| RN-OQ07 | How do participant/execution/invocation/message identities agree on seed bytes and lifecycle/equality scope? | Layered rules exist; Python-text UUID seeds and message-ID aliasing have bounded witnesses. | [CD-Q04](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#12-open-questions-preserved); [MF-Q05](MESH-FEDERATION-READINESS.md#13-open-evidence-questions). |
| RN-OQ08 | What equality target is meant by deterministic outcome? | Selected identity, normalized provenance, raw audit, complete outputs and approval threshold are distinct. | [CD-Q05](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#12-open-questions-preserved). |
| RN-OQ09 | Which initial logical/lifecycle state and retained fields establish reproducible history and logical-only semantic hashing? | Logical-time rules and normalization exist; state-history/raw-time witnesses have bounded projections. | [CD-Q07/08](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#12-open-questions-preserved). |
| RN-OQ10 | Which existing participation protocol binds capability, identity, trust/freshness/integrity and admission to compatible executable semantics? | Messages, local policy and claim checks exist separately; full independent participation/semantic negotiation is unestablished. | [P1 OQ-05](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#8-critical-questions-and-open-evidence-boundaries); [MF-Q01/02/06](MESH-FEDERATION-READINESS.md#13-open-evidence-questions). |
| RN-OQ11 | Where are foreign dispatch, returned execution, comparable governance/replay and actual heterogeneous recovery evidenced? | Routing context, claim acceptance, historical provider/actor results and simulation stop short of that joint claim. | [P3 OQ-P3-05](EFFECTIVEIR-PORTABILITY-REVIEW.md#11-open-evidence-questions); [MF-Q03/07](MESH-FEDERATION-READINESS.md#13-open-evidence-questions). |
| RN-OQ12 | How do later recorded retirement acts and acceptance relate to ADRs retaining original v2 spine names? | P1 already records later path retirement beside surviving obligations. This preserves historical interpretation, not a new authority determination or a claim that retirement evidence is missing. | [P1 OQ-06 and reconciliation](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md#historical-path-reconciliation). |

## 11. Critical-question synthesis

| Commissioned question | Catalogue determination |
|---|---|
| Is Python an implementation or the architecture? | **Supported:** explicit architecture exists beyond Python, while current execution and some material semantics are Python-supplied. **Unsupported:** either complete neutrality or reduction of all architecture to Python packaging. |
| What breaks if Python disappears tomorrow? | **Supported:** the inspected installed compiler/bootstrap, context/plan/loop objects, loaders/adapters/evaluators and replay implementation cannot run as supplied. Contracts and recorded structural data remain. **Unsupported:** a demonstrated runnable replacement exists. |
| What contracts survive implementation replacement? | **Supported:** semantic ordering/entry/graph constraints, invariants, trace/envelope rules, governance relations, scoped selection/freeze/replay and identity rules remain written obligations. **Unsupported:** those obligations alone close the complete executable interface. |
| Can EffectiveIR execute without Python semantics? | **Inferred:** bounded independent implementation is possible. **Unsupported:** complete execution without matching Python-supplied value/projection/lifecycle behavior was demonstrated. |
| Can replay survive runtime replacement? | **Supported:** scoped records/normalizations exist. **Inferred:** some independent consumption is possible. **Unsupported:** complete independent lookup, policy-input identity, execution and comparison. |
| Can determinism survive runtime replacement? | **Supported:** contracts and local deterministic mechanisms exist. **Inferred:** precisely reproduced bounded domains can agree. **Unsupported:** complete identical cross-runtime outcomes, especially from generic JSON/UUID/hash assertions alone. |
| Can governance survive runtime replacement? | **Supported:** policy relations, precedence, constraints and evidence structures survive as contracts. **Inferred:** independent implementation is possible. **Unsupported:** complete evaluator/context/backend equivalence. |
| Is mesh execution contract based or implementation based? | **Supported:** bounded protocol/control contracts and Python mechanisms coexist. **Unsupported:** they compose into heterogeneous program execution, replay and governance conformance. |
| Is the architecture genuinely runtime neutral? | **Supported:** partial portable seams and substantive contract material. **Unsupported:** all RN-1 through RN-7 together are established. This is not an impossibility judgment. |
| Which repository files provide evidence? | Source-pass catalogues retain concrete locations; this catalogue directly identifies bootstrap, bridge, plan/loop, identity, admissibility, replay and transport witnesses. Each consolidated row preserves source IDs rather than inventing execution proof. |

## 12. Preservation and validation record

### Catalogue population

| Register / index | Population |
|---|---|
| Runtime Neutrality Register | Seven original RN criteria |
| Python Coupling Register | All 32 original PC records; original severity distribution retained |
| Later cross-pass witnesses | Two additional witness index rows; not additions to the original PC severity population |
| Portability Register | 13 synthesis rows, including four candidate implementation environments |
| Determinism Register | All 16 original CD-DR rows; eight Contract Determined and eight Implementation Determined |
| Mesh Federation Register | All seven original MF-R areas |
| Evidence Boundary Register | 12 grouped synthesis rows |
| Open Questions Register | 12 grouped synthesis rows tracing the original P1/P3/P4/P5 question records |

The populations are overlapping indexes, not independent defect counts.
Source findings, questions and validation records remain the detailed evidence.
No new probe/test result is claimed by Pass 6; earlier suites are not rerun as
substitutes for synthesis validation.

### Synthesis validation

All 172 local links, including heading anchors and PC source-line references,
were validated. Register counts and identifier uniqueness, all 32 inherited
severity values, the eight/eight determination split, Markdown table widths,
code fences, ASCII text, whitespace and final newline passed. Editor diagnostics
reported no errors. All five input reports matched their pre-synthesis SHA-256
fingerprints. Language review found no new authority act, programme assignment
or mandate; the existing tracked changes were left untouched.

The historical interpretation preserves:

- positive contracts, real canonical reconstruction, signed data seams and
  scoped HTTP/provider/actor evidence;
- concrete Python coupling and falsification witnesses with their actual
  input/path/comparison limits;
- the distinction between Contract Determined and Implementation Determined;
- data consumption versus executable substitution, and participation/routing
  versus program execution;
- all stronger unestablished claims without recasting them as impossibility,
  automatic architectural defects or future programme obligations.

**Closing statement:** Burn Batch 04 Passes 1-5 establish substantive
contract-based architecture and bounded portable data/control seams, alongside
a currently Python-supplied execution chain and concrete implementation-sensitive
semantics. Complete runtime replacement, independent replay/determinism/governance
and heterogeneous execution federation remain unestablished. This catalogue
preserves those facts and uncertainties; it does not settle authority or
commission their resolution.
