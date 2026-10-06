# M.5.4.A-1 Materialisation Architecture Assessment

| Field | Value |
|---|---|
| Authority | Calum (figurativelycthulhu) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | M.5.4.A-1 (sub-tranche of M.5.4.A) |
| Status | ANALYSIS COMPLETE — **PAUSED** for tech-lead review |
| Mutation rule | Analysis only. No code, test, grammar, chord, or ADR mutations performed. |

---

## 1. Scope Executed

The directive posed two assessment questions based on the accepted M.5.4.A findings:

1. **Are persona cognition and persona expression currently being projected rather
   than realised?**
2. **Can `io_schema` serve as Admission Contract, Materialisation Contract, and
   Output Contract without language changes?**

This report records evidence gathered from the current codebase and the accepted
M.5.4.A artefacts, produces findings, and presents an option set. It does not
recommend an option, does not propose implementation, and does not authorise
M.5.4.B (which remains paused).

Out of scope (unchanged from M.5.4.A): provider execution, OLLAMA usage, grammar
changes, prompt architecture redesign, persona redesign, consensus, governance
activation, ECOS, ROE-P, §16.25.2 deferred surfaces.

---

## 2. Evidence Basis

### 2.1 M.5.4.A accepted findings (baseline + Q6–Q10 extension)

- 160/160 prompt captures deterministic; differentiation carried entirely by the
  `persona` JSON section; the persona surface is **question-invariant** (only
  `behaviour_state.intent` = query echo varies).
- Effective weights, memory snapshot contents, hook execution state: declared in the
  prompt body but their **computed** forms are not projected
  (`m5s4a-implementation-report.md` §5.4).
- Governance travels as request metadata, not prompt body (CR-08 carriage model).
- The renderer projects **4 of the builder's 11 keys** (`persona`,
  `behaviour_state`, `context`, `query`).
- Weak-differentiation cluster: `researcher` / `linguist` / `engineer`; strongest:
  `ethicist` / `safety_officer` / `red_team_operator`.
- 5/16 personas exhibit identity naming drift (PascalCase chord declarations →
  unseparated `persona_id`).

### 2.2 Code surfaces examined this session

| Surface | Relevance |
|---|---|
| `chord/grammar/Chord.g4` (`ioSchemaField : IO_SCHEMA (COLON)? mapValue`; `io_schema` valid in personaCognitionField, personaConfigField, clusterField) | Grammar status of io_schema |
| `chord/ir/validator.py` (lines 194/217) and `chord/validation/minor_validator.py` (line 235) | io_schema is a **known field name** at IR/minor validation; no shape validation of its contents |
| `chorais/execution/canonical_registry_contract.py` (INV-1..INV-25) | Host registry admission validates canonical invariants; **io_schema-blind** |
| `cognition/registry/chord_adapter.py` (`_persona_model_payload`, `_persona_model_payload_from_ir`, `_cluster_model_payload_from_ir`) | Where declared config lands in `PersonaModel`/`ClusterModel` |
| `cognition/registry/resolve.py` (`resolve_reference`, `_coerce_runtime_model`) | The delegated-path resolution chain |
| `cognition/io/validator.py` (`IOValidator` — implemented despite stale "MVP rules" docstring) | The only io_schema consumer |
| `cognition/engine/runtime.py` (`execute_delegation`, `_delegation_ingress`, `_resolve_delegation_actor`, `_delegation_execution_context`, `_assemble_provider_request_artefact`, `_interpret_provider_response`) | Delegated-path wiring |
| `cognition/engine/orchestrator.py` (`prepare_persona_prompt`, `_execute_personas`, `_validate_input`) | Realisation prelude + in-process validation wiring |
| `cognition/prompt_builder/persona.py`, `cognition/provider/render.py` | Builder keys and renderer projection |
| `cognition/behaviour/engine.py`, `cognition/weights/engine.py` | Realisation engines' actual behaviour |
| `cognition/delegation/contracts.py` (`DelegationRequest`) | The delegated input contract |
| `standard_library/personas/core/analyst/1.0.0/analyst.chord` (lines 221–249), `standard_library/clusters/arbiter/1.0.0/arbiter.chord` (lines 208–265) | Authored io_schema shapes |

### 2.3 Empirical verification

Resolved `stdlib:analyst@1.0.0` through the production resolver and inspected the
resulting `PersonaModel`:

```text
type: PersonaModel
config keys: ['io_multiplicity', 'io_schema', 'metadata_requirements', 'required_output_fields']
```

`io_schema` **lands in `PersonaModel.config`** on the delegated resolution path
(IR materialisation), in the authored nested shape.

---

## 3. Assessment Question 1 — Projection vs Realisation

### Finding A-1: The engine realises cognition internally; the prompt projects the declaration

These are not the same failure. The evidence splits the answer:

**Realised internally (computed, then discarded by the renderer):**

- `CognitionOrchestrator.prepare_persona_prompt` runs the full realisation prelude:
  memory scope allocation → before hooks →
  `behaviour.evaluate_pre_execution_behaviour` → `weights.compose_persona_weights`
  → builder.
- The builder emits **11 keys**, including the computed surfaces:
  `weights` (effective), `behaviour_state` (active/triggered modes),
  `memory_snapshot`, `cognition` (effective_weights / behaviour_state /
  memory_snapshot / governance).
- `render_text_prompt` projects only **4 keys** (`persona`, `behaviour_state`,
  `context`, `query`). The computed `weights`, `memory_snapshot`, and
  `cognition.effective_weights` are computed and then **not projected**.

**Projected as declaration (verbatim, inert):**

- The `persona` JSON section (the differentiation carrier per M.5.4.A) is the
  **declared** chord cognition/config dumped verbatim — including `config.io_schema`,
  `config.io_multiplicity`, `config.metadata_requirements` as prompt text that no
  code path reads back.
- `behaviour_state.active_modes` carries the **declared** modes; `triggered_modes`
  is effectively always `[]` (see Finding A-2).

**Answer:** persona cognition is **realised for engine state but projected as
declaration**. The prompt a provider receives is the persona's *specification*, not
its *materialised effective state*. Whether that is the intended semantics is a
prompt-architecture question outside this sub-tranche; this report records the
state only.

### Finding A-2: Behaviour trigger matching is near-inert; declared modes project as if active

`cognition/behaviour/engine.py` evaluates triggers as:

```python
matches_intent = expected_intent is None or expected_intent == context.user_intent
```

On the delegated path, `context.user_intent = request.query` (the full canonical
query). A trigger can therefore fire only if its declared `user_intent` matcher
equals the **entire query string verbatim** — no trigger in the stdlib corpus does
this. Consequently `triggered_modes` is `[]` in practice, while
`behaviour_state.active_modes` carries the **declared** modes verbatim into the
prompt. The prompt presents declared behaviour as execution state.

### Finding A-3: io_schema is an advertised-but-unenforced contract in the prompt body

Because `_persona_model_payload_from_ir` passes the declared config verbatim into
`PersonaModel.config`, and the builder projects `persona.config` (and `cognition`)
into the prompt body, **every persona prompt advertises its io_schema, io_multiplicity
and metadata_requirements to the provider as inert JSON text**. No code path
consumes those surfaces on the delegated path (see Assessment Question 2). The
contract text is presentation, not enforcement.

---

## 4. Assessment Question 2 — io_schema as Three Contracts

### 4.1 Current state of io_schema (evidence)

**Four representations of io_schema exist; they do not agree.**

| # | Representation | Where | Shape |
|---|---|---|---|
| R1 | Authored (chord grammar) | `persona > config` / `cluster > config` blocks | Nested: `io_schema { inputs { type, multiplicity, required_fields, optional_fields }, outputs { type, multiplicity, fields {name: type}, metadata } }` |
| R2 | Materialised | `PersonaModel.config` / `ClusterModel.config` (IR path) | R1 verbatim |
| R3 | Validator-consumed | `IOValidator._validate_io_schema` / `_validate_multiplicity` | **Flat**: `{field_name: {type, required}}`; multiplicity `{field, min, max}` |
| R4 | Cluster-input-consumed | `IOValidator.validate_input_payload` | `config.input_schema` + `config.required_input_fields` — **keys no chord declares** |

**Consequences, each verified in code:**

1. **Shape mismatch (R1/R2 vs R3).** Fed the authored nested io_schema,
   `_validate_io_schema` treats `inputs`/`outputs` as *payload field names*; since
   those keys are absent from any output payload and `rule.get("required", False)`
   is falsy for the nested blocks, validation **silently no-ops**. Similarly
   `_validate_multiplicity` looks for `multiplicity["field"]` (default `"items"`)
   and `min`/`max` — keys the authored `io_multiplicity` block does not use
   (`inputs: "single"`, `constraints { max_inputs: 1 }`). Silent no-op again.
   A validation engine fed the declared shape **loudly declares nothing** — the
   opposite of the M-S9 loud-validation principle, but at the schema-consumption
   layer rather than the ingress layer.

2. **Cluster input validation is inert for chord-authored clusters (R4).**
   `validate_input_payload` reads `config.get("input_schema")` and
   `config.get("required_input_fields")`. Chords declare
   `io_schema { inputs { required_fields: [...] } }`. The keys never match; both
   lookups return `None`; both validators return without checking. The arbiter
   cluster's declared `inputs.required_fields: ["argument"]` is never enforced.

3. **Wiring: IOValidator is not on the delegated path at all.** `IOValidator` is
   constructed in `CognitionEngineRuntime.__init__` and used only by the
   in-process orchestrator (`_validate_input` for clusters;
   `validate_persona_output` after in-process persona execution). The delegated
   provider-backed path (`execute_delegation` with `provider_transport`) performs:
   - ingress = envelope/contract **shape** validation only (`_delegation_ingress`);
   - egress = provider response **shape** validation only
     (`_interpret_provider_response`: provider_name / output_text / model_name /
     metadata).
   
   **No persona io_schema validation occurs anywhere on the delegated path** —
   neither input nor output.

4. **The delegated path has no structured input payload.** `DelegationRequest`
   carries `query: str` + free-form `context: Mapping`; the engine translation
   fixes `ExecutionContext.input_payload = {"query": ..., "memory_references": [...]}`.
   A persona declaring `io_schema.inputs.required_fields: ["argument"]`
   (analyst) presumes a structured payload the delegated contract **cannot carry**.

5. **Output-shape divergence between paths.** In-process persona execution
   constructs `output_payload = {persona_id, prompt, input_payload}` (matching the
   default `required_output_fields`). The provider-backed delegated path interprets
   outputs as `{output, provider}`. The two shapes share no field except neither
   carrying persona-schema fields. Any output contract has two different payload
   regimes to govern.

6. **Adapter path divergence.** `compile_chord_file` (chord-effective path)
   **hardcodes** persona `config` to
   `{required_output_fields, source}` — io_schema/io_multiplicity/
   metadata_requirements do **not** land in `config` on that path (they ride inside
   `cognition`). The IR path (`materialize_persona_ir`) passes the declared config
   through. Two materialisation paths disagree about where the declared IO
   contract lives. The delegated path uses the IR path.

7. **Declaration duplication.** `metadata_requirements` and
   `io_schema.outputs.metadata` carry the same flags (include_confidence,
   include_dissent, ...) in both analyst.chord and arbiter.chord — two declared
   surfaces for one concern.

8. **No host-admission awareness.** Host registry admission
   (`canonical_registry_contract.py`) validates the seven-pillar canonical
   invariants; io_schema is not among them. Chord-level validation treats io_schema
   as a known field name (persona allow-list; disallowed for *minor* clusters) —
   presence, not shape.

### 4.2 Option set (analysis only — no implementation, no recommendation)

The three contract roles are evaluated as **options**, each mapped to its EBA-P
owner. They are not mutually exclusive; together they form a lifecycle
(admission → materialisation → output). Evidence, feasibility, and risks are
recorded per option.

---

#### Option A — io_schema as Admission Contract (Host-owned)

**What it would mean:** a persona/cluster whose *declared* io_schema is malformed
(shape, unknown type tokens, inputs without required_fields structure, outputs
without fields) is rejected loudly at admission, not silently carried.

**Where it lives today (evidence):**
- Chord IR validation: io_schema is a known field name only — no shape check
  (`chord/ir/validator.py` allow-lists).
- Host registry admission: canonical invariants are io_schema-blind
  (`chorais/execution/canonical_registry_contract.py`).

**EBA-P mapping:** Host owns authority; the ADR-0093 registry amendment places
capability admission in Registry ownership (Host). Admission-time declaration
validation is a Host concern. No Boundary or Engine authority is touched.

**Feasibility without language change:** Yes. The authored shape (R1) is
grammatically expressive and stable; validating its declared shape requires no new
grammar. Personas declaring no io_schema would continue to admit (validation
applies only when declared).

**Risks / evidence notes:**
- The stdlib corpus would need to pass whatever shape rules are defined; the
  duplication finding (metadata_requirements vs io_schema.outputs.metadata) and the
  `type` token vocabulary (`cluster_input`, `persona_output`, `persona_output_list`,
  `adjudication`) are undeclared vocabularies today — admission validation would
  force that vocabulary to be pinned or left open, which is a decision, not a
  technical barrier.
- Admission validation does not by itself make io_schema *mean* anything at
  materialisation or output time.

---

#### Option B — io_schema as Materialisation Contract (Engine-local ingress validation)

**What it would mean:** before prompt construction, the delegated request's input
is validated against the persona's `io_schema.inputs` (required fields present,
types honoured) with loud failure (M-S9).

**Where it lives today (evidence):**
- Nothing on the delegated path validates persona input against io_schema.
- The delegated contract carries **no structured payload** — `query` only
  (`DelegationRequest`, `ExecutionContext.input_payload = {query,
  memory_references}`).
- The one implemented input validator (`validate_input_payload`) is
  cluster-shaped (ClusterModel only) and reads config keys (`input_schema`,
  `required_input_fields`) that chords never declare.
- `validate_persona_input` in `cognition/engine/__init__.py`
  (`IOConstraintValidator`) raises `NotImplementedError` — a stub distinct from
  `IOValidator`.

**EBA-P mapping:** the engine owns capability construction (request assembly);
ingress validation of the actor's own contract is engine-local loud validation.
The DelegationRequest contract itself is host-owned; validating its *contents*
against the resolved persona's declared input contract does not move authority
across the boundary — the host decides *what it delegates*, the engine decides
*whether the delegation is executable by this persona*. This mapping is
consistent with ADR-0092/0093 as ratified; it is stated as a mapping, not a new
ruling.

**Feasibility without language change:** Two sub-shapes exist, and the evidence
forces a decision between them:

- **B1 — validate against the query-only reality.** The delegated input payload
  is `{query, memory_references}` by construction. io_schema.inputs would be
  evaluated against *that* fixed shape. Personas declaring `required_fields` the
  delegated path cannot carry would fail loudly — today that would be **every
  stdlib persona that declares an inputs block** (e.g. analyst requires
  `argument`). Feasible, but it makes the declared inputs contract a *rejection*
  surface rather than a *satisfaction* surface.
- **B2 — promote a validated payload carrier.** `request.context` (free-form
  mapping) becomes the structured input payload validated against
  io_schema.inputs. This makes io_schema genuinely meaningful at materialisation,
  but it is **contract evolution**: it assigns semantic meaning to a currently
  opaque metadata field and changes what hosts must supply. That is an
  authorisation question above this sub-tranche, not an implementation detail.

**Risks / evidence notes:**
- B1 as-is would reject the entire current stdlib delegated corpus; B2 changes
  host obligations. Neither is executable without a ruling (see Conflict C-1).
- The R1-vs-R3 shape mismatch must be resolved *inside* the engine (translate the
  authored nested shape to consumable rules) before any validation can be honest;
  today's silent no-op behaviour is the failure mode to replace, per M-S9.

---

#### Option C — io_schema as Output Contract (Engine-local response interpretation validation)

**What it would mean:** after provider execution, the interpreted response outputs
are validated against the persona's `io_schema.outputs` (declared fields, types,
multiplicity) before dematerialisation and return.

**Where it lives today (evidence):**
- `validate_persona_output` **is implemented** and checks persona_id match,
  required_output_fields, `config.io_schema`, `config.io_multiplicity` — but is
  wired only to the in-process path, and is inert for chord personas due to the
  R1/R3 shape mismatch.
- The delegated provider path's `_interpret_provider_response` shape-checks only
  `{provider_name, output_text, model_name, metadata}` and returns
  `{output, provider}` — no persona schema check.
- The provider-path output shape (`{output, provider}`) does not contain
  `persona_id`/`prompt`/`input_payload`, so wiring today's
  `validate_persona_output` onto it unchanged would fail loudly on **every**
  response (required_output_fields mismatch) — evidence that the output contract
  question is entangled with the output *shape* question.

**EBA-P mapping:** response interpretation is engine-owned capability
(AC-4 separation: engine interprets; host executes). Output validation sits
inside interpretation — engine-local, no boundary crossing, DP-1/DP-5 respected.

**Feasibility without language change:** Partially, with two evidence-forced
caveats:

- **C1 — shape translation is internal to the engine.** `io_schema.outputs.fields`
  (e.g. `argument: string, confidence: float, dissent: list`) is directly
  translatable to the validator's flat `{field: {type, required}}` form. This is a
  representation fix inside the engine, not a language change. Until then,
  io_schema-as-output-contract is not implementable *honestly*: feeding the
  declared shape to the current validator silently validates nothing.
- **C2 — probabilistic content vs structural schema.** Model output is free text;
  a structural schema over `{output: string}` is either trivially satisfied or
  meaningless. Making `io_schema.outputs.fields` bite means the provider response
  must *carry* structured fields (argument/confidence/dissent) — which raises
  structured-output (e.g. JSON-mode) capability questions that are provider
  runtime concerns, not grammar concerns. Whether model-mediated responses are
  *required* to be schema-conformant, and what happens on non-conformance (reject
  vs annotate), is an authorisation decision. Note the tension with the
  deterministic-infrastructure/probabilistic-output separation (R-2): schema
  enforcement over model output must be framed as governance over *acceptance*,
  not as a determinism guarantee.

**Risks / evidence notes:**
- `memory_outputs` remains `()` on both delegated branches (DP-3 reserved surface
  untouched — confirmed). No output-contract option touches it.
- Output validation on the delegated path would introduce a failure mode after
  paid provider execution (reject-after-spend); the cost/latency implication is a
  risk to record, not to resolve here.

---

### 4.3 Cross-cutting observations

- **The three options form a lifecycle, not alternatives.** A malformed io_schema
  admitted (A absent) cannot be meaningfully enforced later (B/C); enforcement
  without admission validation invites loud failures on materially valid
  personas.
- **All options require the R1→R3 representation reconciliation first.** Today the
  only io_schema consumer consumes a shape the grammar cannot produce. This is the
  single most load-bearing finding of this assessment.
- **No option requires a grammar change.** R1 is expressively sufficient for all
  three roles; the gaps are all in validation shape, wiring, and contract
  semantics.

---

## 5. Findings Register (record-only)

| ID | Finding | Evidence |
|---|---|---|
| F-1 | Engine realises cognition (weights, behaviour, memory prelude) but the prompt projects the *declaration*; computed effective state is discarded by the renderer | `orchestrator.prepare_persona_prompt`; `prompt_builder/persona.py` (11 keys); `provider/render.py` (4 keys) |
| F-2 | Behaviour trigger matching is near-inert (`expected_intent == full query`); declared modes project as if active; `triggered_modes` effectively always `[]` | `cognition/behaviour/engine.py`; `runtime._delegation_execution_context` (`user_intent=request.query`) |
| F-3 | io_schema is advertised in every persona prompt body as inert text; nothing consumes it on the delegated path | Empirical resolution check; `execute_delegation`; `_interpret_provider_response` |
| F-4 | Four io_schema representations exist (authored nested / materialised config / validator flat / cluster-input keys) and do not agree; declared shape silently no-ops in the only implemented validator | `analyst.chord`; `chord_adapter.py`; `io/validator.py` |
| F-5 | Cluster input validation reads `config.input_schema`/`required_input_fields` — keys no chord declares; cluster IO enforcement is inert for chord-authored clusters | `validate_input_payload`; `arbiter.chord` |
| F-6 | Adapter materialisation paths diverge: chord-effective path hardcodes persona config (drops io_schema); IR path passes it through. Delegated path uses the IR path | `_persona_model_payload` vs `_persona_model_payload_from_ir` |
| F-7 | Output payload shapes diverge between in-process (`persona_id/prompt/input_payload`) and provider-backed (`output/provider`) delegated paths; no shared output contract regime | `orchestrator._execute_personas`; `_interpret_provider_response` |
| F-8 | `metadata_requirements` and `io_schema.outputs.metadata` duplicate the same declaration flags | `analyst.chord` lines 223–229 vs 245–248 |
| F-9 | Host registry admission and chord IR validation check io_schema presence/name only — never shape | `canonical_registry_contract.py` INV-1..25; `chord/ir/validator.py` |
| F-10 | Stale "MVP rules / NotImplementedError" docstrings on implemented classes (`IOValidator`, `PersonaDefinition`, `ClusterDefinition`, `IOConstraintValidator` stub, plus builder/behaviour/weights engines) — lexical hygiene, record-only | File headers as cited |

Identity naming drift (§5.5 of the M.5.4.A report) and the weak-differentiation
cluster remain as previously recorded; no new evidence alters them.

---

## 6. Conflicts Requiring Tech-Lead Decision (pause items)

| ID | Conflict | Why it blocks |
|---|---|---|
| C-1 | **What is the delegated input payload?** io_schema.inputs presumes structured input; the delegated contract is query-only (`{query, memory_references}`). B1 (validate query-only shape → stdlib corpus fails loudly today) and B2 (promote `request.context` to a validated payload carrier → host contract evolution) are materially different architectures. | io_schema cannot become a Materialisation Contract without a ruling on what it constrains. |
| C-2 | **What governs provider-mediated output?** io_schema.outputs declares structured fields (argument/confidence/dissent); provider responses are free text `{output, provider}`. Enforcing the declared shape requires either structured-output capability (provider runtime concern) or annotation-not-enforcement semantics — and must be framed as governance over acceptance, not determinism (R-2 tension). | io_schema cannot become an Output Contract without an acceptance-semantics ruling. |
| C-3 | **Which output shape is canonical?** In-process and provider-backed delegated paths emit different output payload shapes (F-7). Any output contract must first resolve the shape regime it governs. | Blocks wiring of any output validation onto the delegated path. |
| C-4 | **Adapter path divergence (F-6).** Two materialisation paths disagree on where declared config lands. Evidence supports consolidation direction but consolidation is retirement activity requiring its own authority (not this sub-tranche). | Flagged for tranche planning; no action taken. |

No contradiction with ratified rulings (ADR-0092, ADR-0093 + registry amendment,
DP-1/3/5/7, CR-08, D-7/D-8, R-2) was found. The conflicts above are *underspecified
areas*, not violations.

---

## 7. EBA-P Conformance Review (mandatory)

Re-confirmed:

- **Host owns authority** — registry admission, identity, replay storage, provider
  execution authority (`invoke_provider`), transport, policy. Nothing in this
  assessment changes or proposes changing any of these.
- **Boundary owns translation** — NATOS envelope ↔ DelegationRequest/Response
  translation; io_schema is *not* a boundary contract today (it rides inside
  engine-native forms). All three options map roles *within* existing ownership:
  admission → Host/Registry; materialisation ingress validation → engine-local
  capability construction; output validation → engine-local response
  interpretation. None requires a new layer, a fourth architecture tier, or a new
  authority.
- **Engine owns capability** — persona materialisation, prompt build, projection,
  response interpretation. Findings F-1..F-3 describe *gaps inside* engine
  capability, not authority drift.

This sub-tranche introduced no mutations; no ownership drift was possible.

---

## 8. Validation Statement

No tests were executed; no code was mutated. Validation artefacts are not
applicable to this sub-tranche. All evidence is direct code inspection plus one
empirical resolver invocation (read-only).

---

## 9. Pause Statement

M.5.4.A-1 is **COMPLETE**. The option set is presented for tech-lead review; no
option is recommended and no option is authorised. Per the directive:

- M.5.4.B remains paused.
- No provider execution occurred; no OLLAMA usage occurred.
- No implementation, grammar, prompt-architecture, or retirement activity
  occurred.

Awaiting tech-lead rulings on C-1..C-4 and on which io_schema contract roles (if
any) M.5.4.A-amendments should pursue.

---

**Prepared By:** Zed (GC)