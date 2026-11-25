# XM8 Re-Freeze Execution Record

```text
Execution:      XM8-REFREEZE-EXECUTION-01
Authority:      AD-XM8-REFREEZE-01 (Outcome A — REFREEZE NOW; EFFECTUAL UPON ISSUE)
Evidence basis: XM8-REFREEZE-REVIEW-01 (2026-11-25)
Concern:        FCQR DA-FC-17 (EX — XM8 re-freeze authority event; Priority 0)
Executor:       ZED (FM-M7 delegated execution)
Date:           2026-11-25
Method:         Ratified P7 precedent (Batch-P p7-refreeze-script.py pattern):
                re-pin in place, membership validated never expanded,
                version/status/locked_surfaces unchanged, no epoch
                advancement, loud before-copy + re-pin map + pruned-deleted
                ledger + post-freeze validation captures
Status:         EXECUTED — VALIDATED
Next event:     DA-FC-17 closure confirmation in FCQR; push per
                AD-FCQR-PUSH-01
```

---

## 1. Digest Record

| Property | Value |
|---|---|
| **Historical digest (preserved)** | `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6` |
| **New authoritative digest** | `c9561e0689b82006fadd70ec863b4a8bf1117c7158444e64d75690e9fead8893` |
| Manifest | `tests/fixtures/mvp/lockdown_manifest.json` |
| Membership | 403 → **398** (five deleted-pinned entries pruned with recorded reasons; no entry added) |
| Version / status | `X.M.8` / `locked` — asserted unchanged |
| Epochs / locked_surfaces | unchanged — no epoch advancement authorised |
| Rebaseline ledger | new key `rebaseline.ad_xm8_refreeze_01` appended in the manifest (loud freeze note, old digest, prune reasons) |

**Citation supersession direction (B5 discipline):** governance records
citing the historical digest `72586f2b…8c6` (ALPHA-01 DECOR and tranche
state, ECOS-A/B DECOR, closure records, programme inputs, tranche maps)
are **superseded by citation to this record** — never by historical
edits. All future DECOR/state records cite the new digest
`c9561e06…d893` as the authoritative frozen digest, alongside the
preserved historical digest via this record.

---

## 2. Drift Ledger — 92 Re-Pinned Files

Every drifted pinned file was re-pinned to the current accepted tree
state. Full `from → to` hash map preserved in
`tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/xm8-refreeze-summary.json`
(`re_pinned`); paths enumerated here in full per the authority
direction. Attribution (last-touching commit) per the review's §4.2.

**Wave 1 — post-HITL-3 (`994901bf`, 2026-10-15):**

```text
chord/ir/builder.py
```

**Wave 2 — ECOS-A..C: WU-3D convergence, scena family, goldens (`91636a6f`, 2026-10-21) — 69 of 92 here (2 RET-1 deleted-pinned entries from this commit are in §3):**

```text
chorais/execution/evaluators/__init__.py
chorais/execution/orchestrator/clock.py
chorais/execution/orchestrator/error_handler.py
chorais/execution/orchestrator/finalization_runtime.py
chorais/execution/orchestrator/runtime.py
chorais/execution/orchestrator/stage_coordinator.py
chorais/execution/runtime_evaluator_invocation.py
chorais/orchestrator/__init__.py
chorais/orchestrator/models.py
chorais/persona/__init__.py
chorais/runtime/__init__.py
chorais/runtime/admissibility.py
chorais/runtime/executable_plan.py
chorais/runtime/orchestration/__init__.py
chorais/runtime/orchestration/chorus_core.py
chorais/runtime/orchestration/chorus_metadata.py
chorais/runtime/orchestration/chorus_observability.py
chorais/runtime/orchestration/chorus_policy.py
chorais/runtime/orchestration/cluster.py
chorais/runtime/orchestration/persona.py
chorais/runtime/predicate_evaluator.py
chorais/runtime/provider_adapter.py
chorais/runtime/runtime_classes.py
chorais/runtime/tool_invoker.py
chorais/runtime/transition_router.py
chorais/scena/__init__.py
chorais/scena/ast.py
chorais/scena/canonical.py
chorais/scena/canonicalisation/drift_guard.py
chorais/scena/canonicalisation/engine.py
chorais/scena/canonicalisation/ordering.py
chorais/scena/canonicalisation/passes/hashing.py
chorais/scena/canonicalisation/passes/serialisation.py
chorais/scena/canonicalisation/passes/stage_normalisation.py
chorais/scena/canonicalisation/passes/transition_normalisation.py
chorais/scena/canonicalisation/serialisation.py
chorais/scena/expansion/context.py
chorais/scena/expansion/engine.py
chorais/scena/expansion/model.py
chorais/scena/expansion/passes/determinism.py
chorais/scena/expansion/passes/expansion_application.py
chorais/scena/expansion/passes/inheritance_resolution.py
chorais/scena/expansion/passes/metadata_resolution.py
chorais/scena/expansion/passes/overlay_application.py
chorais/scena/types.py
chorais/scena/validated.py
chorais/scena/validation/engine.py
chorais/scena/validation/passes/determinism_validation.py
chorais/scena/validation/passes/metadata_validation.py
chorais/scena/validation/passes/stage_validation.py
chorais/scena/validation/passes/transition_validation.py
chorais/scena/validation/utils.py
tests/golden/expansions/canonical_scena.json
tests/golden/expansions/runtime_context.json
tests/golden/expansions/runtime_result.json
tests/golden/governance/canonical_scena.json
tests/golden/governance/runtime_result.json
tests/golden/host_style/canonical_scena.json
tests/golden/host_style/runtime_result.json
tests/golden/invocations/canonical_scena.json
tests/golden/invocations/runtime_context.json
tests/golden/invocations/runtime_result.json
tests/golden/multi_stage/canonical_scena.json
tests/golden/multi_stage/runtime_context.json
tests/golden/multi_stage/runtime_result.json
tests/golden/simple/canonical_scena.json
tests/golden/simple/runtime_result.json
tests/golden/transitions/canonical_scena.json
tests/golden/transitions/runtime_result.json
```

**Wave 3 — ECOS-E/F memory & providers (`21f6ef05` 2026-11-06; `f0c99acb` 2026-11-18) — 7:**

```text
chorais/memory/memory_runtime.py
chorais/memory/registry.py
chorais/memory/runtime.py
chorais/providers/registry.py
chorais/registry/base_registry.py
chorais/registry_entry_boundary_adapter.py
chorais/runtime/context.py
```

**Wave 4 — ALPHA-DEMO / DEMO-ALIGNMENT (`415e85ce` 2026-11-23; `66e3d0cf` + `a212ec26` 2026-11-24) — 15 (3 X9 deleted-pinned entries from `a212ec26` are in §3):**

```text
chorais/discovery_security_gate.py
chorais/execution/__init__.py
chorais/execution/discovery.py
chorais/execution/hub.py
chorais/governance_metadata_family.py
chorais/runtime/cluster_executor.py
chorais/runtime/persona_executor.py
chorais/runtime/provider_runtime.py
chorais/runtime/runtime_loop.py
chorais/runtime/stage_executor.py
chorais/scena/execution_envelope.py
chord/bootstrap/chord_to_scena.py
chord/bootstrap/run_chord.py
chord/cli.py
tests/fixtures/mvp/golden_artifact_fingerprints.json
```

Count check: 1 + 69 + 7 + 15 = **92**. ✓

---

## 3. Deleted-Pinned Ledger — 5 Pruned Entries

Pruned because the pinned files no longer exist on disk, each removed by
an accepted commit of a closed programme; each carries a recorded reason
in the manifest's `rebaseline.ad_xm8_refreeze_01.pruned_deleted_pinned`
ledger. Removal is not membership expansion (historical `pruned` key
precedent).

| File | Removed by | Reason |
|---|---|---|
| `chorais/execution/x9_enforcement_conformance_report.py` | `a212ec26` (2026-11-24) | Accepted DEMO-ALIGNMENT X9 enforcement realignment |
| `chorais/execution/x9_enforcement_contract.py` | `a212ec26` (2026-11-24) | Accepted DEMO-ALIGNMENT X9 enforcement realignment |
| `chorais/execution/x9_enforcement_runtime.py` | `a212ec26` (2026-11-24) | Accepted DEMO-ALIGNMENT X9 enforcement realignment |
| `chorais/scena/compiled.py` | `91636a6f` (2026-10-21) | Accepted ECOS-A RET-1 retirement |
| `chorais/scena/expanded.py` | `91636a6f` (2026-10-21) | Accepted ECOS-A RET-1 retirement |

The re-pin script asserted the prune set exactly matched the five
recorded entries (no silent pruning; any other missing file would have
aborted).

---

## 4. Validation Receipt

Post-freeze validation executed 2026-11-25 (read-only pytest):

```text
python -B -m pytest tests/mvp/test_xm8_lockdown.py -p no:cacheprovider -q

3 passed, 404 subtests passed in 3.63s
```

```text
PRE-FREEZE CENSUS (2026-11-25):   97 failed · 3 passed · 312 subtests passed
POST-FREEZE (2026-11-25):          0 failed · 3 passed · 404 subtests passed
```

XM8 is green for the first time since the P7 freeze-day state
(2026-10-13). Version/status/locked_surfaces assertions, all 398 pinned
hashes, documentation-example determinism, and pipeline-artifact
determinism all pass. Capture preserved at
`tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/xm8-post-freeze-pytest.txt`.

No capability change occurred: the re-freeze corrects recorded drift
only; no source file, test file, or frozen surface was modified by this
event other than the manifest itself. AL3-P12 non-regression holds
trivially (net capability delta = 0).

---

## 5. Boundary Compliance

| Boundary (P7 precedent / B5 / commission §8) | Status |
|---|---|
| Membership never expanded | **HELD** — 403 → 398, removal only, recorded reasons |
| Version / status / locked_surfaces unchanged | **HELD** — asserted pre-write |
| No epoch advancement | **HELD** |
| Manifest updated, not replaced | **HELD** |
| Loud correction (before-copy, re-pin map, ledger, captures preserved) | **HELD** — `tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/` |
| Historical digest preserved | **HELD** — in this record and the manifest ledger |
| Historical records not retro-edited | **HELD** — supersession by citation only |
| Lockdown test file untouched | **HELD** — comparative hashes live in the manifest |
| Re-freeze performed only under authority act | **HELD** — AD-XM8-REFREEZE-01 |

---

## 6. Provenance

| Artefact | Path |
|---|---|
| Before-copy manifest | `tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/xm8-lockdown-manifest-before-refreeze.json` |
| Re-pin script (evidence artefact, read-then-executed once) | `tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/xm8-refreeze-script.py` |
| Re-pin summary (92-entry from→to map, prune ledger, digests) | `tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/xm8-refreeze-summary.json` |
| Post-freeze validation capture | `tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/xm8-post-freeze-pytest.txt` |
| Re-freeze manifest (now authoritative) | `tests/fixtures/mvp/lockdown_manifest.json` |
| Review deliverable | `.fugue/future/fcqr/XM8-REFREEZE-REVIEW.md` |
| Authority determination receipt | `.fugue/future/fcqr/AUTHORITY-AD-XM8-REFREEZE-01.md` |

---

*Filed: FCQR concern DA-FC-17 · XM8-REFREEZE-EXECUTION-01 · 2026-11-25.
Executed under AD-XM8-REFREEZE-01; validated green; historical digest
preserved; citation supersession directed.*

**FCQR DIRECTION:** DA-FC-17 → CLOSED upon this record's receipt;
DA-FC-14 becomes the highest-ranked active concern.

---
END OF EXECUTION RECORD
