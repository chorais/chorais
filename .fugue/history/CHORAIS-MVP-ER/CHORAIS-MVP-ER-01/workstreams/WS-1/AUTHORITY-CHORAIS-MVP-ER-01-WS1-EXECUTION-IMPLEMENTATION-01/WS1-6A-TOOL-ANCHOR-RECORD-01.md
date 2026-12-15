# WS1-6A-TOOL-ANCHOR-RECORD-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Area: D6/6a — `> tool` anchor end-to-end conformance (golden fixture)
Status: COMPLETE — fixture landed and green; one recorded authoring limitation (ST-1 referral material)
Date: 2026-12-12

## 1. Deliverable

New additive golden fixture `tests/golden/tool_anchor/` (input.chord,
canonical_scena.json, runtime_context.json, executable_plan.json,
runtime_result.json), registered in `_RUNTIME_FIXTURES`
(`tests/test_golden_runtime.py`) and `_INGESTION_FIXTURES`
(`tests/test_golden_ingestion.py`).

Validation: `python -m pytest tests/test_golden_runtime.py tests/test_golden_ingestion.py -q`
→ the new fixture passes all five subtests (canonical scena, scena
reproducibility, runtime context, executable plan, runtime result,
result reproducibility). The 6 remaining subtest failures
(simple/multi_stage/transitions/invocations/governance/expansions
`runtime_result.json`) are the pre-existing recorded rewrite batch
(D9 batch, pending; ST-11 discipline: not regenerated here).

Fixture source exercises: `> tool` anchored stage (EBC-1F anchor),
provider-backed intrinsic-family tool `LlmGenerate` → `llm_generate`
(`_PROVIDER_BACKED_TOOL_SPECS`), authored provider selection
`provider_id: "provider.default"` (4a extraction), goto transition.

## 2. Deterministic runtime outcome (recorded, loud)

The fixture's `runtime_result.json` records a **loud deterministic
refusal** at the binding leg:

- error: `runtime.binding.provider_not_found`
  — "Provider hint not found: provider.default"
- origin: `provider_binding_v1`; `error_type: binding_error`;
  `recoverability_class: FAIL_STOP`
- surfaced metadata carries the authored selection intact:
  `provider_hint: "provider.default"`, `provider_id: "provider.default"`,
  `capability: "llm.generate"`, `tool_id: "llm_generate"`
- stage `stage_Generate` ends `error`; `__last_error__` populated;
  `stage_Generate.llm_generate` output = `{}` (tool never invoked)
- `termination_reason: "unhandled_error"`, status `error`,
  `total_tool_invocations: 1` (attempt counted; no execution)

The refusal originates in the binding leg (`provider_binding_v1`) **before**
the workspace adapter (`ProviderBackedToolExecutor`) is reached — earlier
analysis had located the adapter-level refusal
(`runtime.tool.provider_not_found`); the canonical bootstrap fails earlier
and louder. Both postures are fail-closed; the recorded fixture captures the
actual canonical behaviour.

## 3. Recorded authoring limitation (read-only diagnosis; no code change)

**Finding:** the exact provider-registry key required for successful
provider-backed tool execution through the canonical bootstrap
(`provider.default`; adapter registry `run_chord.py:672–740` exposes exactly
`provider.default`, `provider.disabled`, `provider.embedding-only`) **cannot
be authored in Chord source** by any grammar route:

| Route | Verdict | Evidence |
|---|---|---|
| Quoted key `"provider.default"` in a map | Not in grammar | `mapKey` (Chord.g4:943–1012) admits `IDENTIFIER` + keyword tokens only; no `STRING_LITERAL` alternative |
| Scena top-level `providers {}` block | Dotted names unparseable | `scenaProviderEntry: mapKey COLON mapValue` (Chord.g4:573–575) — single non-dotted key; prior-session probe: parse error near `.`. `providers { default: … }` yields key `default`, not `provider.default` |
| Nested `providers { provider: { default: … } }` | Key is `provider` | `context_builder.py:195–197` copies the metadata `providers` mapping key-for-key into `provider_registry` — no flattening |
| Metadata dotted key `provider.default: {…}` | Parses but mangles | `ASTBuilder.visitMapEntry` (`chord/parser/ast.py:1972–1999`) has **no branch for the dotted `mapEntry` alternative** (`mapKey (DOT mapKey)+ (COLON)? value`, Chord.g4:1020): 5 children, no `reference()`, 2 `mapKey()`s → falls to the recovery fallback at `:1998–1999` returning `{'key': ctx.getText(), 'value': None}` → key becomes the whole source text, value `None` |
| Chorus-level `providers {}` block | Unconsumed | Feeds `ChorusEffectiveIR` only (`effective_builder.py:2467–2477` note); scena bootstrap does not consume it |
| Any single-segment key | Adapter wall | `discover_provider` returns `None` for anything but the three dotted keys (prior-session verification) |

Consequence: **authored provider selection can never bind through the
canonical Chord bootstrap in the current tree** — an EBC-1C/EBC-1D
fidelity gap. The runtime fails loud (Section 2), so the gap is honest, not
silent; but successful end-to-end execution of an authored provider-backed
tool through Chord source is currently impossible.

**Mangling site located (record-only):** `chord/parser/ast.py:1998–1999`
(recovery fallback reached by the unhandled dotted-key alternative).

**Why not fixed:** `chord/parser/ast.py`, `chord/grammar/*`,
`chord/ir/builder.py`, and `provider_backed_tools.py`/adapter surfaces are
all outside the Class-A/A2/B permitted-surface schedules (Addendum B §B.4;
`builder.py` explicitly do-not-modify). Any fix is **ST-1 territory** and is
referred to the Authority with this record as evidence.

## 4. Scope and authority

- No production file modified for 6a. `chord/ir/builder.py` digest I-8
  unchanged (not modified). Parser, grammar, adapter untouched.
- New files are additive: `tests/golden/tool_anchor/*` (new fixture),
  two fixture-tuple lines in `tests/test_golden_runtime.py` and
  `tests/test_golden_ingestion.py` (additive test registration).
- Work-dir probes updated: `probe_6a_tool_anchor.py` (end-to-end probe),
  `gen_fixture_6a_tool_anchor.py` (serialisation per golden-test
  conventions: `to_dict()` / `to_canonical_dict`, sort_keys, indent=2).
- Doc-example determinism guard (`tests/mvp/test_xm8_lockdown.py:74–96`)
  unaffected: no docs/ or examples/ content changed.

## 5. Successful-execution evidence route

The refusal fixture records current canonical behaviour honestly. The
positive anchor evidence (tool actually executing through a governed
pathway) is delivered by:

1. 8c executor-level conformance tests (recording-invoker harness, as in
   `probe_mixed_rows.py` case C) — R4 component-level.
2. Phase 3 A-2 plugin-invocation bridge + Phase 4 System Probe — R4/R5
   through the canonical runtime (bridge bypasses the binding gap by
   wiring admitted plugin capabilities at the workspace-adapter seam,
   which is the A-2 authorisation boundary).
3. If the Authority later authorises a parser/grammar fix for dotted
   provider keys (ST-1 referral), Chord-authored provider selection
   becomes end-to-end authorable; until then the limitation stands.

## 6. Authority items arising

- **ST-1 referral (informational):** dotted-key authoring limitation
  (Section 3). Not blocking WS-1 (System Probe pathway does not require
  it), but it blocks any future "author a provider in Chord source and
  execute through canonical bootstrap" scenario, including certain
  SP-15 parity demonstrations that rely on authored provider selection
  in source. SP-15 parity can still be demonstrated via the
  System Probe capability contract through the bridge.
