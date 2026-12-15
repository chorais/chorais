# WS3-B D2 — Binding Implementation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Summary

WS3-B implemented the `joins.` root of the ratified AD-1 five-root vocabulary by
connecting existing runtime join evidence to the existing WS3-A reference resolver.
No second resolver, no new binding namespace, no coordinator or join-strategy
change, no grammar/parser/AST/EffectiveIR change, no System Probe modification.

## 2. Modified surfaces

### 2.1 `chorais/runtime/stage_executor.py` (XM8-pinned, ledger Row 10 extension)

Additive WS3-B machinery inside the existing parallel-execution path:

1. `WS3B_JOIN_RESULTS_KEY` (`__ws3b_join_results__`) — reserved accumulated-outputs
   key carrying the eligible join-result population, keyed by authored join
   identity. Reserved under B-G-1: author-facing bindings cannot address it; only
   the `joins.` root consumes it.
2. `WS3B_JOIN_CATEGORIES` — the four author-facing join categories ratified by
   commission §3 (`winner`, `selected`, `participants`, `evidence`). The raw join
   record is never exposed as a whole.
3. `WS3B_PLAN_STAGE_PREFIX` — plan-stage identity mapping (RC-WS3A-1): authored
   node identity `X` lowers to plan stage id `stage_X`; the prefix is stripped to
   recover the authored join identity for the `joins.` key.
4. Author-facing participant identity map (`pid_by_participant_key`): internal
   coordinator participant key `tool:<target>#<index>` → ratified D5 §3 bare
   identity `<target>#<index>` (bare target when unique). Internal keys remain
   implementation details (B-3).
5. `_ws3b_record_join_results(...)` — records the eligible population after the
   join completes. **Eligibility derives exclusively from coordinator join
   evidence** (`join_evidence.merge_order` and `decision.winner`), never from
   scanning accumulated outputs (B-2). Failed, refused, abandoned and post-join
   drained participants stay evidence-only and never enter `selected`.
6. `joins.` reference resolution in the existing `_ws3a_resolve_reference` locus:
   unknown join id → `binding.reference.unknown_join`; unknown participant →
   `binding.reference.unknown_participant`; unknown category / bare join
   reference → explicit refusal (`binding.reference.unresolved_path`); winner
   present → winner pid; `evidence` traversal governed and attributed.
   Reserved-key protection (B-G-1) applies unchanged through the `joins.` root.
7. During implementation, the WS3-A `inputs` resolution branch, which had been
   unintentionally removed by an `edit_file` fuzzy-match during earlier editing,
   was restored byte-for-byte to its accepted WS3-A behaviour. **Disclosure
   (a)**: this restoration is within the already-ledgered Row 10 surface; the
   WS3-A suite (including C8A-01) re-verified green after restoration.

### 2.2 `chorais/runtime/context_builder.py` (XM8-pinned, ledger Row 13 — NEW)

**Disclosure (c) — defect narrative.** SP-B (the first mixed parallel+sequential
tool composition executed end-to-end) exposed a latent Chorais defect: the §7
tool-registry scan read only `stage.config["invocations"]`, so parallel-block
tool rows (carried in `parallel_invocations`, same row shape) never registered.
`run_chord` derives `capability_profile.tools` and the governance
`tool_allowlist` from `tool_registry`, so any composition mixing a `> parallel`
tool block with any sequential tool stage produced a non-empty allowlist that
omitted the parallel targets — spurious `runtime.tool.schema_error: Unknown tool`
and `runtime.policy.tool_disallowed` refusals. WS-4's parallel-only compositions
passed only vacuously (empty profile ⇒ both gates skipped).

**Fix (strictly additive):** the §7 registry scan also considers
`parallel_invocations` rows of `kind == "tool"`. No coordinator change, no new
registration mechanism — the existing single registry is completed. Ledger Row 13
was appended BEFORE modification per commission §12 (pre-edit
`90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` →
functional-edit `9136411de5a6457a038be62e0b42462dc6e941d6043b7a07fd80e899e595f435`).
A subsequent comment-only correction (in-code ledger cross-reference `row 11` →
`row 13`; no behavioural change) produced the current resulting digest
`ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068`, recorded
additively in Row 13 and re-verified at the fixture gate (D9).

### 2.3 Test and fixture surfaces (unpinned, additive)

- `tests/unit/test_ws3b_join_result_binding.py` (new) — C8B-01..12, NB-01..10,
  governance, replay, stage-identity and provenance conformance.
- `tests/unit/test_ws3b_system_probe_sp_b.py` (new) — SP-B1..B5 end-to-end.
- `tests/fixtures/runtime/ws3b/fb01..fb04*.chord` (new) — commission §10 fixtures.
- `tests/unit/test_ws3b_fixture_corpus_fb.py` (new) — FB-AC-01..10 conformance.
- `tests/unit/test_ws3a_binding_realisation.py` — **Disclosure (b)**: one WS3-A
  test renamed `test_vocabulary_only_roots_deferred_to_ws3b_ws3d` →
  `test_vocabulary_only_roots_deferred_to_ws3d` and updated: `joins.` is now
  operational (unknown join fails loudly via `binding.reference.unknown_join`);
  `memory.` remains vocabulary-only pending WS3-D (`WS3A_VOCABULARY_ONLY_ROOTS`
  narrowed accordingly). No WS3-A acceptance requirement weakened — the test's
  failure expectations are preserved and made more specific.

## 3. Commission exclusions — compliance check

§13 exclusions each verified: no grammar/parser/AST/EffectiveIR change (FB-AC-08
parser-digest assertion green); no second resolver (the `joins.` root resolves
through `_ws3a_resolve_reference`); no join-strategy or coordinator change
(`parallel_coordinator.py` untouched — evidence consumed as read-only); no raw
runtime-state dict exposure (only the four ratified categories, from the
evidence-derived record); no new interpolation syntax; no System Probe
modification (four existing operations only); no aggregate-body tool invocation
introduced; no XM8 manifest change; no remote push.

## 4. Not done / deferred

- `memory.` root remains vocabulary-only (WS3-D).
- Declared-binding ergonomics, escape syntax, optional absence: deferred per
  AD-3/AD-17.
- RC-WS3A-2 authoring contract for `binding_root_permissions`: routed to
  MVP-GOV1-01 (D10).
