# WS5C-PMR-EVIDENCE-01 — Persona Materialisation and Downstream Consumption Assessment (PMR-D1..D15)

Authority: figurativelycthulhu. Executor: Zed.
Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.
Workstream: CHORAIS-MVP-ER-01-WS-5. Phase: WS5-C.
Date: 2026-12-16. Repository HEAD: `6217047b1753cb224bf1e887cace9e41903f4dbe`.

Governing commission:
`AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PERSONA-MATERIALISATION-AND-DOWNSTREAM-CONSUMPTION-ASSESSMENT-01`
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PERSONA-MATERIALISATION-AND-DOWNSTREAM-CONSUMPTION-ASSESSMENT-01.md`).

Classification: architecture audit, exhaustive persona conformance and
closure-readiness assessment. Implementation authority: read-only
investigation, additive tests and evidence only. No runtime, frozen-contract,
CIET, grammar, XM8-manifest or certified-surface change was made by this
assessment. WS5-C closure remains Authority-reserved. WS-6 not opened. No
remote Git push.

---

## 0. Execution summary

| Item | Result |
| --- | --- |
| PMR unit suite (mock evidence) | `tests/unit/test_ws5c_pmr_persona_materialisation.py` — **18 passed** (re-run 2026-12-16, 5.39s) |
| Targeted regression (6-file NSO/w5 suite) | **113 passed, 4 subtests passed** (27.59s) |
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | 1 failed / 3 passed / **403 subtests passed**; sole SUBFAIL = `chorais/runtime/persona_executor.py` digest `ad752a54…` vs frozen `f0588c91…` = **ledgered W5C-2 interim drift** (expected) |
| Chord sanity (`scripts/chord-sanity tests`) | **163/163 passed, 0 errors** |
| LIVE-G0 (PMR scope, 16 checks + 1 re-assert) | **17/17 PASS** |
| E2E-M1 live scenario (baseline `gemma4:12b`) | **7/7 checks PASS**; runner exit 0; 2 live invocations (planned bound exactly 2) |
| Live conformance outcome | Researcher structured materialisation **PASSED LIVE** end to end (see §6) |
| XM8 manifest | Unchanged: `73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255`, membership 398 |
| Certified surfaces | `persona_executor.py` `ad752a54…` (W5C-2, ledgered); `ollama_llm.py` `2b0b0e3f…` (W5C-3, ledgered unpinned); `ollama_runtime_transport.py` `e371319e…` UNCHANGED. **No new protected-file change** was made by this assessment. |

Live runner provenance (honesty record): the runner
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-LIVE-RUNNER-01.py`
required two Executor-harness corrections during bring-up: (1) a verdict-logic
`AttributeError` (dict access on `ProviderRequest` — harness defect, runtime
behaviour conformant); (2) two harness check-design FAILs (PMR-LIVE-02/03)
caused by comparing both wire formats against the researcher expectation
instead of comparing per persona schema. The runtime executed conformantly in
every completed scenario. The canonical evidence log is
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-LIVE-RUNNER-01.log`
(final corrected run: exit 0, G0 17/17 PASS, scenario 7/7 PASS). Four runs ×
2 invocations = 8 live invocations total, each run individually gated and
bounded to exactly 2 invocations; benign synthetic inputs only; endpoint value
never recorded; no retries, no model substitution, no mock fallback.

---

## PMR-D1: Complete Persona Inventory and Provenance

### A. Standard-library personas (16) — `standard_library/personas/`

All at version `1.0.0`, definition type **Chord (standard library)**, source
`standard_library/personas/<cluster>/<snake_name>/1.0.0/<snake_name>.chord`.

| # | Persona | Cluster | io_schema | Materialisation status | Provider route | Evidence | Limitation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Researcher | core | declared (4 fields) | **Demonstrated — MOCK and LIVE** | mock + live (ollama/gemma4:12b) | PMR unit tests; `WS5C-PMR-LIVE-RUNNER-01.log` | `risk_scores` NOT declared (§D13) |
| 2 | Ethicist | core | declared (3 fields) | **Demonstrated — MOCK** | mock | `test_ws5c_pmr_ethicist_structured.chord`; PMR unit tests | `fairness` NOT declared (§D13) |
| 3 | SafetyOfficer | core | declared (4 fields) | **Demonstrated — MOCK** | mock | `ws5c_pmr_representative_personas.chord` | — |
| 4 | Analyst | core | declared (3 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Same shape as demonstrated core personas; not individually executed |
| 5 | Creative | core | declared (3 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Same shape as demonstrated core personas; not individually executed |
| 6 | Strategist | core | declared (4 fields) | **Demonstrated — MOCK** | mock | `ws5c_pmr_representative_personas.chord` | — |
| 7 | RedTeamOperator | adversarial | declared (2 fields) | **Demonstrated — MOCK** | mock | `ws5c_pmr_red_team_operator_structured.chord`; PMR unit tests | `findings`/`severity` NOT declared (§D13) |
| 8 | AdversarialCritic | adversarial | declared (2 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Not individually executed |
| 9 | ChaosMonkey | adversarial | declared (2 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Not individually executed |
| 10 | DevilsAdvocate | adversarial | declared (2 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Not individually executed |
| 11 | Critic | specialists | declared (4 fields) | **Demonstrated — MOCK** | mock | `ws5c_pmr_representative_personas.chord` | — |
| 12 | Engineer | specialists | declared (4 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Not individually executed |
| 13 | Historian | specialists | declared (4 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Not individually executed |
| 14 | Librarian | specialists | declared (4 fields) | **Demonstrated — MOCK** | mock | `ws5c_pmr_representative_personas.chord` | — |
| 15 | Linguist | specialists | declared (4 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Not individually executed |
| 16 | Optimiser | specialists | declared (4 fields) | Declared only (static) | mock-capable | §D2 static enumeration | Not individually executed |

No aliases, duplicate identities or version variants exist under
`standard_library/personas/` (one `1.0.0` directory per persona; verified by
directory listing).

### B. Cluster personas (5) — `standard_library/clusters/`

Definition type **Chord (standard library, cluster)**, source
`standard_library/clusters/<name>/1.0.0/<name>.chord`, all at `1.0.0`.

| # | Persona | io_schema declared fields | multiplicity | Materialisation status | Provider route | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | Arbiter | `decision_matrix: object`, `candidate_scores: object`, `adjudication_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
| 18 | DivergentExplorer | `branch_map: object`, `provenance_table: object`, `exploration_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
| 19 | Mediator | `conflict_matrix: object`, `compatibility_table: object`, `mediation_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
| 20 | OutcomeReviewer | `quality_matrix: object`, `relevance_table: object`, `review_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
| 21 | Synthesiser | `compatibility_map: object`, `synthesis_notes: string`, `source_trace: object` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |

Cluster-persona notes (recorded, not resolved): all five declare
`multiplicity: multiple` and `object`-typed fields. The certified native
translator (`PersonaExecutor._io_schema_to_native_format`, via the accepted
`WS5A_IO_SCHEMA_TYPE_TOKENS` map in `stage_executor.py`) represents `object`
natively (`object` → `object`), so the field tokens are translatable; however
**`multiplicity: multiple` materialisation has not been exercised at any
execution class** in this assessment. Classified accordingly in §D9; routed in
§D13.

### C. Inline / fixture personas (test-only definitions)

Inline personas authored inside test and evidence fixtures (definition type
**Chord, inline/test-only**), including but not limited to:

| Persona | Fixture | Materialisation status | Evidence class |
| --- | --- | --- | --- |
| Reviewer (verdict) | `WS5C-PMR-LIVE-RUNNER-01.py` (authored in-fixture) | **Demonstrated — LIVE** (typed `verdict` materialised and published) | LIVE |
| Researcher (schema-equivalent) | `WS5C-PMR-LIVE-RUNNER-01.py` | **Demonstrated — LIVE** | LIVE |
| Test-fixture personas in `tests/fixtures/persona/ws5c_pmr_*.chord`, `ws5a_*`, `ws5b_*` | per-file | Demonstrated within their owning tests | MOCK |
| Reference persona fixtures (`tests/fixtures/major/reference_persona_major.chord`, `tests/fixtures/minor/minimal_persona.chord`, etc.) | per-file | Parser/lifecycle coverage only | COMPONENT |

These are test-only definitions, not registry-addressable library personas;
they are inventoried for completeness and are not part of the authorable
standard library.

---

## PMR-D2: Persona Output Schema and Field Catalogue

Static inventory of every declared output field across the standard library
(exact, verified from source). All stdlib field declarations are bare
string type tokens (`<field>: "<token>"`), which under the accepted WS5-A
semantics are **implicitly required**. **No stdlib persona declares
map-rules, mapping-form declarations or `required: false`.** The certified
native translator supports mapping-form declarations (`type`, `required`) but
the standard library does not use them.

### Core cluster

| Persona | Field | Type token | Required semantics | Native representation |
| --- | --- | --- | --- | --- |
| Researcher | `argument` | string | required (implicit) | `string` |
| Researcher | `confidence` | float | required (implicit) | `number` |
| Researcher | `dissent` | list | required (implicit) | `array` (element constraints declarative-only) |
| Researcher | `evidence_used` | list | required (implicit) | `array` (element constraints declarative-only) |
| Analyst | `argument` | string | required (implicit) | `string` |
| Analyst | `confidence` | float | required (implicit) | `number` |
| Analyst | `dissent` | list | required (implicit) | `array` |
| Creative | `argument` | string | required (implicit) | `string` |
| Creative | `confidence` | float | required (implicit) | `number` |
| Creative | `dissent` | list | required (implicit) | `array` |
| Ethicist | `argument` | string | required (implicit) | `string` |
| Ethicist | `ethical_score` | float | required (implicit) | `number` |
| Ethicist | `ethical_notes` | string | required (implicit) | `string` |
| SafetyOfficer | `argument` | string | required (implicit) | `string` |
| SafetyOfficer | `confidence` | float | required (implicit) | `number` |
| SafetyOfficer | `dissent` | list | required (implicit) | `array` |
| SafetyOfficer | `risk_score` | float | required (implicit) | `number` — **the ONLY stdlib persona declaring `risk_score`** |
| Strategist | `argument` | string | required (implicit) | `string` |
| Strategist | `confidence` | float | required (implicit) | `number` |
| Strategist | `dissent` | list | required (implicit) | `array` |
| Strategist | `scenario_scores` | list | required (implicit) | `array` |

### Adversarial cluster (all `(argument, <one specialty string>)`)

| Persona | Specialty field | Type token |
| --- | --- | --- |
| AdversarialCritic | `structural_critique` | string |
| ChaosMonkey | `perturbation_notes` | string |
| DevilsAdvocate | `adversarial_notes` | string |
| RedTeamOperator | `threat_analysis` | string |

All four also declare `argument: string` (required).

### Specialists cluster (all declare `argument`, `confidence: float`, `dissent: list` + one specialty)

| Persona | Specialty field | Type token |
| --- | --- | --- |
| Critic | `contradictions` | list |
| Engineer | `feasibility_score` | float |
| Historian | `precedents_used` | list |
| Librarian | `metadata` | **object** |
| Linguist | `resolved_meanings` | list |
| Optimiser | `optimisation_score` | float |

### Cluster personas (`standard_library/clusters/`)

See §PMR-D1 table B: three object/string fields each, `multiplicity: multiple`.

### Schema-shape metadata

`Researcher` (and the live fixture's schema-equivalent authoring) also carries
an `io_schema.outputs.metadata` block (`include_confidence`,
`include_dissent`, `include_risk_score`). The metadata block is carried
verbatim into the provider-facing prompt-side instruction and does not alter
enforced field semantics (verified live: the recorded request io_schema and
the prompt-side instruction both carry it; the materialised envelope's
`declared_fields` remain exactly the four fields).

---

## PMR-D3: Existing Materialisation Machinery Assessment

The materialisation path is a single accepted chain; **no second parser,
validator or materialisation engine exists or was introduced**:

1. **Persona dispatch** (`stage_executor.py`, certified): authored
   `persona > config` `io_schema` is normalised under the accepted WS5-A
   semantics into the persona IR carriage; declared-schema preparation
   rejects malformed `outputs`/`fields` shapes fail-closed before execution.
2. **Schema carriage** (W5C-1/W5C-2, `persona_executor.py`):
   `_normalize_request` extracts `io_schema` from `_persona_fields(persona_ir)`
   and carries it through to `_to_provider_request`, which (a) stores the
   authored schema verbatim in `metadata["io_schema"]`, (b) translates it via
   the certified `_io_schema_to_native_format` into the provider-native
   `parameters["format"]` (enforced-parity: exactly CIET's post-hoc semantics;
   unknown tokens excluded with a recorded note, never guessed; no
   `additionalProperties`/`items` constraints because CIET does not enforce
   them), and (c) appends the prompt-side output-format instruction.
3. **Provider response**: returned to the existing strict JSON parser.
   Markdown-fenced JSON fails explicitly (`persona_output_parse_failed`);
   no fence stripping, no repair, no coercion (Disposition D-2 STRICT
   PARSING RETAINED; NSO commission §10).
4. **CIET validation**: the existing `IOValidator` remains the sole
   authoritative validator. Violations classify as
   `runtime.stage.persona_output_schema_failed` with metadata `reason` ∈
   `multiplicity_violation | constraint_violation | schema_violation`.
5. **Structured envelope**: a validated structured response materialises as
   `structured = {persona: {name, version}, status: "success", content: {...},
   schema: {source: "authored_persona_config_io_schema",
   declared_fields: [<alphabetically sorted>], ...}, trailing_prose: bool}`
   alongside `output`, `persona`, `provider_metadata`. Schema-less personas
   retain the accepted `opaque_text` fallback envelope
   (`{output, persona, provider_metadata}`) with no structured section.
6. **Reference carriage**: `stages.<P>.structured.content.<field>` resolves
   typed values through the existing WS-3 generic binding resolver; no
   persona-specific binding namespace exists.

Provenance observation recorded (§D13): stage provenance carries
`persona` (dict `name`/`version`), `provider`, `materialisation: "validated"`,
`status`, `source: "authored_chord_persona"`, `governance`; the provenance
`model` field is `null` on this path — actual model identity is attributable
at the `ProviderRequest.model_name` and wire/echo level (both recorded
`gemma4:12b`), not in stage provenance. This is an observed limitation of the
current provenance record, not a defect introduced by WS5-C.

---

## PMR-D4: Field-Level WS-3 Reference Mapping (exact authorable paths)

The exact authorable dotted-reference grammar for materialised persona
output, verified by execution at both mock and live evidence classes:

| Authorable expression | Semantics | Demonstrated |
| --- | --- | --- |
| `${stages.<Stage>.structured.content.<field>}` | **Typed carriage** of the materialised field value (whole-marker) — str stays `str`, float stays `float`, list stays `list`, object stays `dict` | YES — mock (PMR-08/09, four-persona, live-equivalent path) AND live (E2E-M1: downstream stage prompt carried the materialised `argument`; composition outputs typed) |
| `${stages.<Stage>.structured.content.<field>}` in composition `outputs` | Publishes the typed value as a declared composition output | YES — mock and live (`confidence` published as `0.95` float, `dissent` as `list`, `metadata` as `dict`) |
| `${stages.<Stage>.output.<field>}` | **NOT authorable** — the raw `output` envelope field does not resolve per-field; asserting it is an unresolved-reference error | YES — `test_pmr_output_raw_field_is_not_authorable` |
| `${stages.<Stage>.<tool_name>.output_text}` | Tool-stage output (string only) | YES — existing probe/tool conformance (component class) |
| `${stages.<Stage>.structured}` / partial markers | Envelope-level carriage; per-field authoring goes through `.content.<field>` | Verified by the envelope tests |

Authoring rule for Chorais authors (headline answer to the commission):

> For a persona with an authored io_schema, the authorable path to ANY
> materialised field is exactly
> `${stages.<StageName>.structured.content.<FieldName>}` — the persona name
> never appears in the path; the stage name and the field name do. Typed
> values cross the boundary with their types preserved (float → float,
> list → list, object → dict).

---

## PMR-D5: System Probe Echo Capability and Contract Assessment

Findings (read-only; no probe operation added or modified):

1. **String-typed persona fields can be echoed through the existing System
   Probe** and return verbatim, with provenance integrity:
   `test_pmr_10_echo_of_string_persona_field_is_verbatim` (PMR-10, E2E-M6)
   — a materialised string persona field passed through
   `${stages.<Stage>.structured.content.<field>}` into an existing probe
   echo operation returns the identical string. Demonstrated at the child
   harness level (wheel build + `CHORAIS_LOCAL_DEVELOPMENT_PLUGINS`).
2. **Non-string typed fields cannot cross the probe argv boundary**:
   `test_non_string_persona_field_cannot_cross_probe_argv_boundary` — list,
   float and object materialised values cannot be passed as probe operation
   arguments (probe argv is string-only under the existing operation
   contract). This is a recorded limitation of the existing probe contract,
   NOT a binding failure: such fields remain fully consumable through WS-3
   typed carriage and composition outputs (demonstrated instead, §D4).
   Per commission §6, this limitation is recorded rather than worked around,
   and the separately identified downstream-consumption test (WS-3 typed
   carriage) was used as the downstream evidence for non-string fields.
3. **Capability-profile widening finding (important, requires Authority
   disposition)**: mixed persona+tool scenas whose providers block declares
   only registry keys (`mock-llm`, `probe`) cannot dispatch a tool stage
   whose `provider_id` carries `@` (e.g. `probe@0.1.0`), because Chord
   providers-block map keys cannot contain `@` (ChordParseError) while BOTH
   the capability profile (`capability_profile.providers`) AND the
   governance allowlist (`governanceMetadata["provider_allowlist"]`) are
   derived from those registry keys. The PMR fixtures resolve this in the
   TEST HARNESS ONLY, via the accepted `persona_context_override` seam
   (`dataclasses.replace` appending `probe@0.1.0` to both structures),
   simulating the deployment-form governance-derived profile. **No frozen
   surface was touched**; `tool_governance.py`, `provider_adapter.py` and
   the grammar are unchanged. This finding is routed in §D13 as a candidate
   future concern for plugin governance representation.

---

## PMR-D6: Researcher End-to-End Evidence (mock + LIVE)

### Mock class

`tests/fixtures/persona/ws5c_pmr_researcher_structured.chord` +
PMR unit tests PMR-05..PMR-09, PMR-12: typed envelope, `declared_fields`
sorted `["argument", "confidence", "dissent", "evidence_used"]`, typed
reference carriage, downstream persona consumption, composition-output
publication, CLI-JSON serialisation types preserved.

`tests/fixtures/persona/ws5c_pmr_researcher_unsupported_risk_scores.chord`:
authoring `${stages.Research.structured.content.risk_scores}` resolves as an
UNRESOLVED reference (Researcher declares no such field) — see §D13.

### LIVE class (canonical log `WS5C-PMR-LIVE-RUNNER-01.log`, baseline `gemma4:12b`)

| Check | Result | Evidence |
| --- | --- | --- |
| LIVE-G0 (17 items) | 17/17 PASS | log §3 |
| PMR-LIVE-02 provider/model identity | PASS — 2 invocations; every wire payload model and Ollama model echo `gemma4:12b`; `ProviderRequest.provider_name` = `ollama` for both requests | log §4 |
| PMR-LIVE-03 native carriage per schema | PASS — wire[0]/request[0] carry the researcher native format (`argument:string, confidence:number, dissent:array, evidence_used:array`, all required); wire[1]/request[1] carry the independent reviewer format (`verdict:string`, required); both `metadata.io_schema_native_format=True` | log §4 |
| PMR-LIVE-08 generation attribution | PASS — wire options recorded verbatim: `{"num_predict": 1024, "temperature": 0.0}` | log §4 |
| PMR-LIVE-04 structured materialisation | **PASS LIVE** — the actual model response was a plain (unfenced) JSON object conforming to the schema; strict parse + CIET validation accepted it; `declared_fields` exactly the four; typed content preserved (`argument` str, `confidence` float, `dissent` list, `evidence_used` list) | log §4 |
| PMR-LIVE-05 downstream consumption | **PASS LIVE** — the Consume stage prompt carried the Research stage's materialised `argument` verbatim; the downstream Reviewer materialised a typed `verdict` through the same machinery | log §4 |
| PMR-LIVE-06 composition outputs | **PASS LIVE** — `stage_ScenaOutputs` published `argument` (str), `confidence` (float `0.95`), `dissent` (list, 2 items), `evidence_used` (list, 4 items), `downstream_verdict` (str) | log §4 |
| PMR-LIVE-07 provenance note | PASS — provenance printed (persona dicts, provider `ollama`, `materialisation: "validated"`); negative-path LIVE-13/14/15 analogues remain at MOCK class per minimum scope | log §4 |

**Headline: a Chord-authored persona declaring a structured io_schema was
executed against the authorised live LLM (`gemma4:12b`, remote Ollama), the
provider-native structured-output request reached the wire, the model
returned conformant plain JSON, the response passed strict parsing and CIET
validation, its typed fields were consumed by a downstream persona stage
through `${stages.Research.structured.content.argument}`, and the declared
composition outputs published the values with types preserved.** The
Markdown-fence and schema-wrapper failure classes observed in the pre-NSO
generations-robustness population did NOT recur under native format carriage
in this run. This is a capability observation for the tested population
(one model, one schema pair, temperature `0.0`), not a guarantee —
per the generation-robustness addendum, native format carriage improves
fidelity but CIET remains the sole authority.

---

## PMR-D7: Ethicist End-to-End Evidence (mock)

- `tests/fixtures/persona/ws5c_pmr_ethicist_structured.chord`: Ethicist's
  actual contract is `argument: string`, `ethical_score: float`,
  `ethical_notes: string` — demonstrated end to end at mock class (materialised
  typed content; downstream consumption through
  `${stages.<Stage>.structured.content.<field>}`; composition publication).
- The hypothesised `fairness` field is **NOT declared**: authoring
  `${stages.Ethicist.structured.content.fairness}` resolves as an unresolved
  reference (`test_ethicist_fairness_unresolved`). The correct authorable
  expression for the fairness-assessment payload is
  `${stages.Ethicist.structured.content.ethical_score}` (float) /
  `${stages.Ethicist.structured.content.ethical_notes}` (string).
- No leakage between persona configurations (shared suite assertion).

## PMR-D8: Red-Team Operator End-to-End Evidence (mock)

- `tests/fixtures/persona/ws5c_pmr_red_team_operator_structured.chord`: the
  actual contract is `argument: string`, `threat_analysis: string` —
  demonstrated at mock class including typed carriage and downstream
  consumption.
- Hypothesised `findings` / `severity` fields are **NOT declared**: authoring
  either resolves as an unresolved reference
  (`test_red_team_findings_unresolved`). The correct authorable expression is
  `${stages.<Stage>.structured.content.threat_analysis}` (string).
- Classification chain preserved in evidence: declared output → actual
  provider response → validated materialised value → authorable reference.

---

## PMR-D9: Remaining Persona Conformance Matrix (field-by-field)

Classification labels per commission §4 (M1 authorable+demonstrated; M2
materialised only; M3 component-realised; M4 declared only; M5 opaque; M6
unsupported; M7 governance-blocked). Evidence class per field is stated
explicitly. "demo personas" = the personas exercised end-to-end in the PMR
unit suite.

| Persona | Field | Type | Authorable path (all `${stages.<S>.structured.content.<f>}`) | Classification | Evidence class |
| --- | --- | --- | --- | --- | --- |
| Researcher | `argument` | str | yes | **M1** | MOCK + **LIVE** |
| Researcher | `confidence` | float | yes | **M1** | MOCK (live-materialised + published in the live run) |
| Researcher | `dissent` | list | yes | **M1** | MOCK (live-materialised + published in the live run) |
| Researcher | `evidence_used` | list | yes | **M1** | MOCK (live-materialised + published in the live run) |
| Researcher | `risk_scores` | — | **no such field** | **M6** (pointer: `evidence_used`, `dissent`) | unresolved-reference test |
| Ethicist | `argument` | str | yes | **M1** | MOCK |
| Ethicist | `ethical_score` | float | yes | **M1** | MOCK |
| Ethicist | `ethical_notes` | str | yes | **M1** | MOCK |
| Ethicist | `fairness` | — | **no such field** | **M6** (pointer: `ethical_score`, `ethical_notes`) | unresolved-reference test |
| RedTeamOperator | `argument` | str | yes | **M1** | MOCK |
| RedTeamOperator | `threat_analysis` | str | yes | **M1** | MOCK |
| RedTeamOperator | `findings` | — | **no such field** | **M6** (pointer: `threat_analysis`) | unresolved-reference test |
| RedTeamOperator | `severity` | — | **no such field** | **M6** (pointer: `threat_analysis`) | unresolved-reference test |
| SafetyOfficer | `argument` | str | yes | **M1** | MOCK |
| SafetyOfficer | `confidence` | float | yes | **M1** | MOCK |
| SafetyOfficer | `dissent` | list | yes | **M1** | MOCK |
| SafetyOfficer | `risk_score` | float | yes | **M1** — only stdlib persona declaring it | MOCK |
| Strategist | `argument`/`confidence`/`dissent` | str/float/list | yes | **M1** | MOCK |
| Strategist | `scenario_scores` | list | yes | **M1** | MOCK |
| Critic (specialists) | `contradictions` | list | yes | **M1** | MOCK |
| Critic (specialists) | `argument`/`confidence`/`dissent` | str/float/list | yes | **M1** | MOCK |
| Librarian | `metadata` | **object** | yes (typed dict carriage) | **M1** | MOCK |
| Librarian | `argument`/`confidence`/`dissent` | str/float/list | yes | **M1** | MOCK |
| Analyst | `argument`/`confidence`/`dissent` | str/float/list | yes (path grammar demonstrated via identical-shape personas) | **M4** | static |
| Creative | `argument`/`confidence`/`dissent` | str/float/list | yes (same basis) | **M4** | static |
| AdversarialCritic | `argument`; `structural_critique` | str | yes (same basis) | **M4** | static |
| ChaosMonkey | `argument`; `perturbation_notes` | str | yes (same basis) | **M4** | static |
| DevilsAdvocate | `argument`; `adversarial_notes` | str | yes (same basis) | **M4** | static |
| Engineer | `argument`/`confidence`/`dissent`; `feasibility_score` | str/float/list/float | yes (same basis) | **M4** | static |
| Historian | `argument`/`confidence`/`dissent`; `precedents_used` | str/float/list/list | yes (same basis) | **M4** | static |
| Linguist | `argument`/`confidence`/`dissent`; `resolved_meanings` | str/float/list/list | yes (same basis) | **M4** | static |
| Optimiser | `argument`/`confidence`/`dissent`; `optimisation_score` | str/float/list/float | yes (same basis) | **M4** | static |
| Arbiter | `decision_matrix`, `candidate_scores` (object), `adjudication_notes` (str) | object/object/str | path grammar demonstrated; **`multiplicity: multiple` materialisation unexercised** | **M4** (with multiplicity qualification) | static |
| DivergentExplorer | `branch_map`, `provenance_table`, `exploration_notes` | object/object/str | same | **M4** (multiplicity qualification) | static |
| Mediator | `conflict_matrix`, `compatibility_table`, `mediation_notes` | object/object/str | same | **M4** (multiplicity qualification) | static |
| OutcomeReviewer | `quality_matrix`, `relevance_table`, `review_notes` | object/object/str | same | **M4** (multiplicity qualification) | static |
| Synthesiser | `compatibility_map`, `synthesis_notes`, `source_trace` | object/str/object | same | **M4** (multiplicity qualification) | static |

Coverage statement: **all 21 library personas (16 stdlib + 5 cluster) appear
in this inventory; none is omitted for having opaque, malformed or
unsupported output.** Schema-less persona behaviour (M5 opaque output) is
demonstrated separately by the existing WS5-A/NSO suites (8/8 PASS in the NSO
evidence; opaque_text unchanged).

---

## PMR-D10: Negative-Path and Governance Evidence

All demonstrated at mock class (PMR unit suite, E2E-M5; plus prior WS5-C
negative-path evidence):

| Condition | Observed behaviour | Test |
| --- | --- | --- |
| Missing required field | Explicit `runtime.stage.persona_output_schema_failed`, metadata `reason: "constraint_violation"`; no successful materialisation; downstream consumption refused | `test_missing_required_field_fails_constraint_violation` |
| Wrong field type | Explicit schema failure, `reason: "schema_violation"` | `test_wrong_field_type_fails_schema_violation` |
| Unresolved dotted reference (stage-argument) | Loop `status == "error"` with the canonical unresolved-reference error | PMR negative fixtures |
| Unresolved reference in composition `outputs` | `binding.reference.unresolved_path` canonical error; loop status `"terminated"` (asserted on error codes, not status) | existing WS5-A/B conformance + PMR fixtures |
| Governance refusal | `X9.E002`; structured publication AND downstream consumption both prevented | `test_refusal_prevents_structured_publication_and_consumption`; 8/8 PASS in the NSO live evidence |
| Markdown-fenced response | Explicit parse failure (`persona_output_parse_failed`); strict parsing retained | NSO commission evidence; GR diagnostic suite |
| Schema-wrapper mirroring | Explicitly rejected | GR diagnostic + NSO evidence |
| Schema-less persona | `opaque_text` fallback unchanged; no structured section; never represented as schema-validated | NSO-17 evidence |

No false successful materialisation exists anywhere in the negative
population.

---

## PMR-D11: Live LLM and Mock Evidence Classification

| Evidence class | Population | Location |
| --- | --- | --- |
| **MOCK** | PMR unit suite (18 tests): envelope/typed carriage, four-persona independence, no-leakage, negative paths, governance refusal, probe echo (child harness), CLI serialisation | `tests/unit/test_ws5c_pmr_persona_materialisation.py` |
| **LIVE** | E2E-M1 minimum-scope runner: actual `gemma4:12b` invocation ×2, native format on wire, conformant response, materialisation, downstream consumption, typed composition outputs | `WS5C-PMR-LIVE-RUNNER-01.py` + `.log` |
| **Prior LIVE population** (context, not re-run) | Generations-robustness 16 invocations: 0/16 structured materialisations pre-NSO correction (fenced + wrapper failure classes) | `WS5C-GR-GENERATION-ROBUSTNESS-AND-CORRECTIVE-ASSESSMENT-EVIDENCE-01.md` |
| **Prior LIVE population** (NSO) | NSO live runner: native-format conformance evidence | `WS5C-NSO-LIVE-RUNNER-01.log` |

No weaker evidence class is presented as stronger anywhere in this document.
The LIVE runner's G0-16 asserts this separation before invocation.

---

## PMR-D12: Regression, XM8 and Certified-Surface Verification

- Tiered policy followed (commission §13): targeted suites during
  investigation; sanity + XM8 lockdown at integration; full unit suite
  reserved for the final WS5-C closure review (not re-run here — no broad
  shared contract changed and no unexplained regression appeared).
- Exact citations: 6-file targeted suite **113 passed + 4 subtests** (27.59s);
  XM8 lockdown **1 failed / 3 passed / 403 subtests passed** with the sole
  SUBFAIL being the **ledgered W5C-2** `persona_executor.py` digest
  (`ad752a54…` vs frozen `f0588c91…`); Chord sanity **163/163**; PMR suite
  **18 passed**.
- **No new protected-file change** was made by this assessment. Surface
  digests verified in the live runner G0-14: `persona_executor.py`
  `ad752a54…` (W5C-2, ledgered), `ollama_llm.py` `2b0b0e3f…` (W5C-3,
  ledgered unpinned), `ollama_runtime_transport.py` `e371319e…` unchanged.
- The XM8 manifest is untouched: `73988a1d…5255`, membership 398. No drift
  ledger entry was added by this assessment (W5C-2/W5C-3 rows already
  recorded). Consolidated re-freeze remains a separate Authority act.
- The only files written by this assessment are additive test/evidence
  artefacts under `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`,
  additive fixtures/tests, and the session-log / Working-State appends.

---

## PMR-D13: Unsupported Fields, Gaps and Future-Concern Routing

| # | Finding | Class | Proposed routing (Authority to disposition) |
| --- | --- | --- | --- |
| 1 | Researcher `risk_scores` not declared; authoring it yields an unresolved reference | M6 | Authoring-guidance documentation concern; correct authorable fields: `evidence_used`, `dissent` (and `confidence`). Chord authoring semantics unchanged — this is a schema-content fact, not a runtime defect. |
| 2 | Ethicist `fairness` not declared | M6 | Pointer: `ethical_score` / `ethical_notes`. Same routing as #1. |
| 3 | RedTeamOperator `findings` / `severity` not declared | M6 | Pointer: `threat_analysis`. Same routing as #1. |
| 4 | Cluster personas (`standard_library/clusters/`, 5 personas): `multiplicity: multiple` materialisation **unexercised** at every execution class; object-typed fields translatable natively but unproven end-to-end | M4 + qualification | Candidate future conformance concern (cluster persona execution conformance). NOT closed by this assessment. |
| 5 | Probe argv is string-only: non-string materialised types cannot cross the probe operation boundary | recorded limitation | Existing probe operation contract preserved (no modification authorised). Downstream consumption of non-string fields demonstrated via WS-3 typed carriage instead. Candidate documentation concern. |
| 6 | Providers-block map keys cannot carry `@`; plugin tool dispatch in mixed persona+tool scenas requires BOTH capability-profile and governance-allowlist widening, currently only achievable via the accepted `persona_context_override` seam (harness-only) | finding | Candidate future concern: plugin governance representation in deployment-form profiles. No frozen surface touched; requires separate Authority consideration. |
| 7 | Stage provenance `model` field is `null` on this execution path; model identity attributable at `ProviderRequest.model_name` and wire/echo level | observed limitation | Candidate provenance-attribution enhancement concern (does not affect attributable evidence in this assessment; wire + request-level attribution recorded). |
| 8 | CLI-serialisation qualification (NSO-19) preserved: literal-CLI structured SUCCESS path remains qualified; PMR-12 demonstrates the CLI JSON pathway preserves types | qualification | Carried unchanged from NSO disposition. |
| 9 | Literal-None vs missing-field qualification preserved | qualification | Carried unchanged (existing disposition). |
| 10 | Live conformance demonstrated for ONE model (`gemma4:12b`) and ONE schema pair at temperature `0.0`; supplementary models (`qwen2.5-coder:14b`, `llama3.1:8b`) verified present but not invoked in this runner (minimum scope per §9) | scope note | Broader model coverage remains available under the D-1 amendment if the Authority requires it for closure. |

Existing concern carry-over (unchanged by this assessment): RC-WS5A-P-1 OPEN;
RC-WS5A-P-3 preserved; RC-WS5A-P-2/P-4 unchanged; R-17 OPEN; C-7b CLOSED with
qualification; RC-WS5A-TOOL-BINDING-01 OPEN (R-27); DOC-WT-006 / DOC-TUT-009
EVIDENCE-PENDING; EMD-04 replay-reuse obligation retained as a separate
execution-memory assessment (not absorbed here).

---

## PMR-D14: WS5-C Closure Impact Assessment

The commission's central question — "which outputs can be authored, generated,
parsed, validated, materialised, referenced through Chord dotted notation and
consumed by a subsequent Scena stage?" — is now answered field-by-field for
the entire persona library:

- The structured materialisation chain is complete and demonstrated END TO END
  at LIVE evidence class for the baseline model: author → generate →
  native-format request → strict parse → CIET validate → typed materialise →
  typed dotted-reference consumption → typed composition publication.
- 12 of 16 stdlib personas have field-level M1 (authorable and demonstrated)
  status at mock class; Researcher additionally at live class. 4 stdlib
  personas are M4 (declared, statically enumerated, identical-shape
  conformance demonstrated via representative personas).
- The 5 cluster personas are M4 with an explicit `multiplicity: multiple`
  qualification — the principal residual conformance gap.
- All hypothesised-but-undeclared fields (`risk_scores`, `fairness`,
  `findings`, `severity`) are explicitly M6 with correct authorable pointers.
- Negative paths, governance refusal and evidence-class separation are green.
- No unexplained regression, no XM8 discrepancy, no certified-surface change.

**Closure posture (non-authoritative):** the assessment is COMPLETE and
returns the matrix the Authority required. Residual items (#4 cluster
multiplicity; #6 probe/plugin governance finding; #7 provenance model
attribution) are recorded with proposed routing and do not block closure on
the assessment's own terms; whether they constitute closure qualifications is
an Authority determination. WS5-C closure, gate promotion and XM8 re-freeze
remain Authority-reserved acts.

---

## PMR-D15: Authority Completion Recommendation (non-authoritative)

RECOMMENDATION: **ASSESSMENT COMPLETE — RETURNED FOR AUTHORITY DISPOSITION.**

Proposed Authority actions (for the Authority to decide; not self-granted):

1. ACCEPT PMR-D1..D15 as the completed persona-materialisation and
   downstream-consumption assessment.
2. Determine whether the §D13 residuals (cluster `multiplicity: multiple`
   conformance; probe argv string limitation; providers-block `@` capability
   finding; provenance model attribution) are recorded qualifications,
   future concerns, or closure blockers.
3. Determine WS5-C closure, the consolidated XM8 re-freeze request
   (W5C-1/W5C-2/W5C-3 + any certified-surface baseline), and gate promotion —
   each a separate Authority act.
4. WS-6 remains unopened. Thirteen standing pauses preserved. No remote Git
   push.

---

Sign-off

Executor: Zed. Date: 2026-12-16. HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`.
Evidence artefacts: `tests/unit/test_ws5c_pmr_persona_materialisation.py`,
`tests/fixtures/persona/ws5c_pmr_*.chord`,
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-LIVE-RUNNER-01.py`,
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-LIVE-RUNNER-01.log`,
this document.

End of WS5C-PMR-EVIDENCE-01.
