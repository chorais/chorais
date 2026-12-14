# WS3-A D2: Binding Producer Implementation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14 · XM8 row(s): Row 10 (`stage_executor.py`), Row 12 (`run_chord.py`)

## 1. Producer finding — disclosure

The design package (D1 audit) described an "effectively empty binding producer channel".
Implementation established the precise mechanism:

**`chord/bootstrap/assembly_lowering.py` was NOT edited and required no edit.**
V1 assembly lowering carries authored invocation arguments — including marker-bearing
strings such as `"${inputs.query}"` — through to runtime invocation arguments **verbatim,
as strings**. Verified end-to-end: a chord tool row `tool greet(value: "${inputs.query}", ...)`
lowers with the authored marker intact in the invocation argument payload.

Consequences:

- The "empty producer channel" finding is resolved by the fact that markers **survive
  lowering**; no producer wiring was needed. The producer of binding information is the
  authored marker itself, preserved through the existing lowering path.
- Resolution therefore correctly happens **at the consuming locus** (stage executor),
  per commission §4.2 ("reuse the existing runtime resolver").
- Literal-prompt refusal behaviour in v1 lowering is intact and untouched.

## 2. Producer-side runtime surfaces actually modified

### 2.1 `chorais/runtime/stage_executor.py` (Row 10, authorised drift)

- `WS3A_MARKER_RE`: single marker regex covering both ratified forms `${...}` and `{{...}}`.
- `WS3A_BINDING_ROOTS`: the five qualified AD-1 roots
  (`inputs`, `stages`, `joins`, `memory`, `error`).
- `WS3A_VOCABULARY_ONLY_ROOTS`: `joins` and `memory` are recognised but **refused at
  resolution** with an explicit diagnostic, because operational consumption belongs to
  WS3-B and WS3-D respectively (commission §2 AD-1 boundary).
- `WS3A_RESERVED_KEYS` (B-G-1): `_policy_state`, `__last_error__`, `__memory_ops__`,
  `__binding_error__`, `__tool_call_count__`, `__ws4_join_evidence__` — refused before
  governance and lookup.
- Resolution blocks wired at three dependent-operation boundaries:
  1. **Model invocation prompt** (line ~310): the prompt is the dependent operation;
     authored markers resolve or fail before the provider call.
  2. **Tool invocation arguments** (line ~479): authored container arguments resolve
     item-wise before the tool invocation.
  3. **Participant invocation arguments** (line ~878): same container resolution for
     parallel participants.

### 2.2 `chord/bootstrap/run_chord.py` (Row 12, authorised drift)

- **AD-16 hosted-input carriage**: caller-supplied `query` enters the canonical binding
  environment as `inputs.query` via `scena_metadata`, strictly additive — an authored
  `scena_metadata["query"]` key is never overridden; no other request parameter is
  reinterpreted.
- **MVP-GOV1-01 governance propagation**: `binding_root_permissions` declared in authored
  governance is copied into effective governance metadata consumed by the resolution
  locus. Additive only: absent for ungoverned contexts (default-open), never synthesised.

### 2.3 `chorais/runtime/hydration.py` (unpinned)

- Serialisation mirror of `chorais/scena/ast.py` rendering, so `ReferenceIR` /
  `InterpolatedStringIR` values render byte-identically to the WS-1 surface. Mirror
  equality verified by direct in-process comparison. No resolution occurs at hydration
  time; this surface exists to eliminate silent re-serialisation divergence (AD-2).

## 3. Surfaces deliberately NOT modified

| Surface | Reason |
|---|---|
| `chord/bootstrap/assembly_lowering.py` | v1 lowering already carries markers verbatim; producer wiring unnecessary (§1) |
| `chorais/scena/ast.py` | WS-1/AB-09 serialisation pins; untouched per commission §5 exclusions |
| Parser / grammar / AST / EffectiveIR | Excluded by commission; none required |
| System Probe plugin | Excluded; existing four operations sufficient |

## 4. Binding producers summary

| Producer | Mechanism | Status |
|---|---|---|
| `inputs.` | Hosted `query` → `scena_metadata` (AD-16) | Operational; C8A-01/09 verified |
| `stages.` | `accumulated_outputs` under `stage_<Name>` plan ids | Operational; verified in unit tests |
| `error.` | Last canonical error from runtime state | Operational; verified |
| `joins.` | Vocabulary-only; explicit refusal pending WS3-B | Refused loudly |
| `memory.` | Vocabulary-only; explicit refusal pending WS3-D | Refused loudly |

## 5. Gate evidence

- Unit: `tests/unit/test_ws3a_binding_realisation.py` — 27 passed.
- E2E: `tests/unit/test_ws3a_system_probe_sp_a.py` — SP-A1..A4, 4 passed.
- XM8 Row 10/12 resulting digests recorded in interim ledger; sanity 106/106.
