# Full Codebase Cleanup Audit (Pre-X.14.4)

Date: 2026-05-30
Mode: Read-only analytical audit (no code changes)
Scope: Full repository scan using workspace tree + contract cross-reference

Contract baselines used:
- X.14.1 freeze manifest: chorais/runtime/api_freeze_manifest.json
- X.14.2 canonical examples: examples/chord/basic.chord, examples/chord/provider.chord, examples/chord/mcp.chord, examples/chord/replay_inspection.chord
- X.14.3 docs set under docs/runtime, docs/chord, docs/scena, docs/providers, docs/examples
- Dotted policy: docs/chord/dotted_identifier_policy.md
- IR/EffectiveIR semantics: chord/ir/validator.py, chord/ir/effective_builder.py
- Provider binding v1 and MCP mapping: chorais/runtime/provider_binding_v1.py, chorais/runtime/mcp/envelopes.py, chorais/runtime/mcp/errors.py

---

## 1. Executive Summary
Overall status:
- Core X.14.1/X.14.2/X.14.3 surfaces are present and test-backed.
- No hard freeze break was detected in frozen entrypoint/runtime export paths.
- Significant cleanup debt exists in legacy/duplicate surfaces and release-noise artifacts.

Primary cleanup themes:
- Legacy duplicate stacks: ensemble/*_legacy + ecosystem/ duplicate example/doc stacks.
- Stale operational artifacts at repo root and test_logs/.
- Documentation split-brain: docs/tools (older pack docs) vs new X.14.3 docs trees.
- Runtime non-frozen lane still contains older error namespace variants that can drift from freeze expectations if they leak into frozen pathways.

---

## 2. High-Risk Areas (require immediate archival)
1) Path: _backup
- Last modified: Apr 9 11:17 (folder), Apr 9 10:14 (_backup/orchestration_models.py)
- Reason: Backup code outside active package surface; imports legacy runtime surface.
- Recommended action: archive
- Freeze impact: medium
- Example impact: low
- Documentation impact: low

2) Path: docs copy
- Last modified: Apr 10 16:45
- Reason: Full duplicate docs tree with stale naming/spec content and space in folder name.
- Recommended action: archive
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

3) Path: ensemble/examples/providers/provider_selection_workflow/source.chord and ecosystem mirror
- Last modified: May 29 16:29 (source.chord)
- Reason: Uses provider_select/provider_invoke, which is not canonical X.14.2 tool mapping.
- Recommended action: archive
- Freeze impact: medium
- Example impact: high
- Documentation impact: high

4) Path: root pytest/manual/full log artifacts (see Sections 6 and 7)
- Last modified: May 28 to May 30
- Reason: Release-noise files not source-of-truth; high confusion risk pre-packaging.
- Recommended action: archive
- Freeze impact: none
- Example impact: low
- Documentation impact: medium

---

## 3. Medium-Risk Areas (require review)
1) Path: chorais/runtime/errors.py
- Last modified: May 30 22:23 (runtime subtree file match)
- Reason: Contains runtime.provider.failed/runtime.tool.failed and other non-frozen codes.
- Recommended action: keep (review and fence from frozen lanes)
- Freeze impact: medium
- Example impact: low
- Documentation impact: medium

2) Path: chorais/runtime/scena_invocation.py
- Last modified: May 30 16:43
- Reason: Defaults to runtime.provider.failed in some flows; may diverge from frozen runtime.* taxonomy if surfaced.
- Recommended action: keep (review and add guard tests)
- Freeze impact: medium
- Example impact: low
- Documentation impact: medium

3) Path: docs/tools/* (13 files)
- Last modified: May 30 22:03-22:39
- Reason: Overlaps with X.14.3 docs/runtime+providers+examples trees.
- Recommended action: move/consolidate + archive superseded pages
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

4) Path: README.md
- Last modified: May 30 22:43
- Reason: Still points to docs/tools/overview.md only; does not advertise X.14.3 canonical docs hierarchy.
- Recommended action: regenerate
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

---

## 4. Low-Risk Areas (cosmetic cleanup)
1) Path: current-codebase-files.txt
- Last modified: May 30 23:55
- Reason: Snapshot artifact; useful but release-noise unless explicitly shipped.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

2) Path: full_chorais_tree.txt
- Last modified: May 29 16:31
- Reason: Legacy tree snapshot artifact.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

3) Path: chord - Copy.ebnf:Zone.Identifier
- Last modified: Apr 8 15:23
- Reason: Windows ADS artifact.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

4) Path: chorais.code-workspace
- Last modified: May 18 10:41
- Reason: Editor workspace file; keep out release package if packaging source runtime only.
- Recommended action: keep (exclude from package)
- Freeze impact: none
- Example impact: none
- Documentation impact: low

---

## 5. Obsolete Folders
1) Path: _backup
- Last modified: Apr 9 11:17
- Reason: Backup-only content.
- Recommended action: archive
- Freeze impact: medium
- Example impact: low
- Documentation impact: low

2) Path: docs copy
- Last modified: Apr 10 16:45
- Reason: stale duplicate docs tree.
- Recommended action: archive
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

3) Path: test_logs
- Last modified: May 30 14:07
- Reason: run outputs and inferred slow chunk logs.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

4) Path: dist
- Last modified: May 30 22:42
- Reason: build outputs for packaging stage; should not be treated as source.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

5) Path: chorus_runtime.egg-info
- Last modified: May 30 22:42
- Reason: generated packaging metadata.
- Recommended action: archive/regenerate
- Freeze impact: none
- Example impact: none
- Documentation impact: low

6) Path: ensemble/*_legacy folders (cluster_legacy, governor_legacy, ingress_legacy, persona_legacy, pipes_legacy, providers_legacy)
- Last modified: Mar 31-Apr 14 (folder mtimes in snapshot)
- Reason: explicit legacy split retained alongside modern stacks.
- Recommended action: archive after dependency confirmation
- Freeze impact: medium
- Example impact: medium
- Documentation impact: high

---

## 6. Obsolete Files
1) Path: conv_copy.sh
- Last modified: Apr 17 09:25
- Reason: one-off copy utility with unclear release role.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

2) Path: non_slow_durations.txt
- Last modified: May 28 09:19
- Reason: timing output artifact.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

3) Path: post_g_pytest_out.txt
- Last modified: May 28 01:14
- Reason: transient test output.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

4) Path: post_g_full_pytest_out.txt
- Last modified: May 28 01:16
- Reason: transient test output.
- Recommended action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: low

5) Path: pytest-manual*.txt group
- Last modified: May 28-May 29
- Reason: manual test logs, superseded by CI traces.
- Recommended action: archive
- Freeze impact: none
- Example impact: low
- Documentation impact: low

6) Path: pytest-full-2026-05-30*.log and pytest-full-max*.log
- Last modified: May 30
- Reason: operational rerun logs.
- Recommended action: archive
- Freeze impact: none
- Example impact: low
- Documentation impact: low

7) Path: pytest-X13.5-T6.log, pytest-fast-lane-out.txt, test_output.txt, test_results.log
- Last modified: May 18-May 30
- Reason: release-noise run artifacts.
- Recommended action: archive
- Freeze impact: none
- Example impact: low
- Documentation impact: low

---

## 7. Files to Archive (NOT delete)
- _backup/orchestration_models.py (Apr 9 10:14) - backup module importing legacy surface
- docs copy/* (Apr 10 16:45) - stale duplicate docs
- dist/chorus_runtime-0.1.0-py3-none-any.whl (May 30 22:42) - build output
- dist/chorus_runtime-0.1.0.tar.gz (May 30 22:42) - build output
- chorus_runtime.egg-info/* (May 30 22:42) - generated metadata
- test_logs/inferred_slow_chunks* (May 30 14:01-14:07) - profiling artifacts
- root pytest/manual/full log files (May 28-May 30) - run artifacts
- current-codebase-files.txt (May 30 23:55) - point-in-time snapshot
- full_chorais_tree.txt (May 29 16:31) - point-in-time snapshot
- spec/chord - Copy.ebnf:Zone.Identifier (Apr 8 15:23) - ADS residue

Freeze impact: none to medium (backup/legacy code references)
Example impact: low to medium
Documentation impact: low to high (for docs copy)

---

## 8. Files to Regenerate
1) Path: README.md (May 30 22:43)
- Reason: navigation points to docs/tools only; does not reflect X.14.3 canonical docs map.
- Recommended action: regenerate
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

2) Path: current-codebase-files.txt (May 30 23:55)
- Reason: stale as soon as docs/code move; should be regenerated per release tag if retained.
- Recommended action: regenerate (if kept)
- Freeze impact: none
- Example impact: none
- Documentation impact: low

3) Path: full_chorais_tree.txt (May 29 16:31)
- Reason: stale inventory snapshot.
- Recommended action: regenerate (if kept)
- Freeze impact: none
- Example impact: none
- Documentation impact: low

4) Path: dist/* and chorus_runtime.egg-info/*
- Reason: regenerate from clean release build only.
- Recommended action: regenerate
- Freeze impact: none
- Example impact: none
- Documentation impact: low

---

## 9. Files to Move or Consolidate
1) Path group: docs/tools/* (May 30 22:03-22:39)
- Reason: overlaps with X.14.3 docs/runtime+providers+examples pages.
- Recommended action: move/consolidate
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

2) Path group: ensemble/examples/* and ecosystem/examples/*
- Last modified: May 29 16:29-16:57
- Reason: mirrored duplicate example sets with old provider tool surfaces.
- Recommended action: move/consolidate to one non-canonical archive namespace
- Freeze impact: low
- Example impact: high
- Documentation impact: high

3) Path group: ensemble/docs/* and docs/*
- Reason: two documentation systems with overlapping concerns.
- Recommended action: move/consolidate
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

---

## 10. Files that Violate Freeze Contracts
Confirmed hard violations:
- None confirmed in frozen root runtime/entrypoint surfaces from this audit.

Potential freeze-drift risks (non-frozen lane, medium risk):
1) Path: chorais/runtime/errors.py (May 30 22:23)
- Reason: includes error codes outside frozen list (runtime.provider.failed, runtime.tool.failed, etc.).
- Recommended action: keep + guard/fence
- Freeze impact: medium
- Example impact: low
- Documentation impact: medium

2) Path: chorais/runtime/scena_invocation.py (May 30 16:43)
- Reason: default_error_code runtime.provider.failed observed in path.
- Recommended action: keep + add non-leak tests
- Freeze impact: medium
- Example impact: low
- Documentation impact: medium

---

## 11. Files that Drift from X.14.2 Examples
1) Path: ensemble/examples/providers/provider_selection_workflow/source.chord (May 29 16:29)
2) Path: ecosystem/examples/providers/provider_selection_workflow/source.chord (May 29 16:29)
3) Path: ensemble/onboarding/examples/example2_provider_persona/input.chord (May 29 16:41)
4) Path: ecosystem/onboarding/examples/example2_provider_persona/input.chord (May 29 16:41)
- Reason: use provider_select/provider_invoke tool names not aligned with canonical X.14.2 tool set (llm_generate/http_fetch/embed etc).
- Recommended action: archive or clearly mark legacy
- Freeze impact: medium
- Example impact: high
- Documentation impact: high

---

## 12. Files that Drift from X.14.3 Documentation
1) Path: README.md (May 30 22:43)
- Reason: still references docs/tools/overview.md only.
- Recommended action: regenerate
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

2) Path group: docs/tools/* (May 30 22:03-22:39)
- Reason: parallel legacy docs track next to X.14.3 canonical docs tree.
- Recommended action: move/consolidate + archive superseded pages
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

---

## 13. Files that Drift from Dotted-Identifier Policy
1) Path: tests/unit/test_runtime_data_model_x5400.py
- Last modified: not directly extracted from tree snapshot lines in this audit index
- Reason: uses dotted tool_id values (web.search) in data-model tests, while policy prohibits dotted canonical tool IDs.
- Recommended action: review/clarify as non-canonical model-flex test or align to policy naming
- Freeze impact: low
- Example impact: medium
- Documentation impact: medium

2) Path group: legacy provider examples in ensemble/ecosystem using non-canonical tool names
- Reason: does not reflect policy-canonical tool ID mapping and capability separation.
- Recommended action: archive
- Freeze impact: medium
- Example impact: high
- Documentation impact: high

---

## 14. Files that Drift from IR/EffectiveIR Semantics
1) Path group: legacy provider examples (ensemble/ecosystem)
- Last modified: May 29
- Reason: semantics target older workflow tools not represented in current canonical IR->EffectiveIR runtime lane.
- Recommended action: archive
- Freeze impact: medium
- Example impact: high
- Documentation impact: high

2) Path: docs copy/*
- Last modified: Apr 10
- Reason: older language/runtime descriptions likely pre-dating current IR/EffectiveIR contracts.
- Recommended action: archive
- Freeze impact: low
- Example impact: medium
- Documentation impact: high

---

## 15. Files that Drift from Provider Binding v1
1) Path: ensemble/examples/providers/provider_selection_workflow/source.chord
2) Path: ecosystem/examples/providers/provider_selection_workflow/source.chord
- Last modified: May 29 16:29
- Reason: provider_select/provider_invoke are not in canonical _TOOL_CAPABILITY_IDS mapping.
- Recommended action: archive
- Freeze impact: medium
- Example impact: high
- Documentation impact: high

2) Path group: onboarding provider persona legacy examples (ensemble/ecosystem)
- Reason: same mismatch pattern.
- Recommended action: archive
- Freeze impact: medium
- Example impact: high
- Documentation impact: medium

---

## 16. Files that Drift from MCP Envelope Mapping
Confirmed drift in canonical lane:
- None detected.

Coverage evidence:
- tests/unit/test_mcp_envelope_mapping_x1360.py
- tests/fastlane/test_mcp_fastlane_x13.py
- tests/unit/test_runtime_api_freeze_x141.py

Recommendation:
- keep current MCP mapping pages under docs/providers and archive duplicated docs/tools MCP pages after consolidation.

---

## 17. Files that Drift from Runtime Entrypoint
1) Path group: modules importing chorais.runtime.errors directly for older typed runtime paths
- Example paths: chorais/runtime/scena_invocation.py, chorais/runtime/provider_runtime.py, chorais/memory/memory_runtime.py, chorais/providers/*
- Last modified: mixed (May 30 and earlier)
- Reason: parallel runtime lane not reflected in frozen entrypoint contract exports.
- Recommended action: keep + boundary documentation + tests to prevent cross-lane leakage
- Freeze impact: medium
- Example impact: low
- Documentation impact: medium

2) Path: chorais/runtime/orchestration_legacy_surface.py (May 30 12:05)
- Reason: large legacy surface still imported by orchestration submodules and tests.
- Recommended action: keep (short term), classify as legacy bridge candidate for archival plan
- Freeze impact: medium
- Example impact: low
- Documentation impact: medium

---

## 18. Naming Inconsistencies
1) Path: README.md title uses Chorus Runtime while repo/package naming is Chorais
- Last modified: May 30 22:43
- Action: regenerate
- Freeze impact: none
- Example impact: low
- Documentation impact: medium

2) Path: dist/chorus_runtime-0.1.0* and chorus_runtime.egg-info
- Last modified: May 30 22:42
- Reason: naming mismatch with current Chorais branding.
- Action: regenerate (from canonical package naming policy)
- Freeze impact: low
- Example impact: low
- Documentation impact: medium

3) Path: docs copy folder with space in name
- Last modified: Apr 10 16:45
- Action: archive
- Freeze impact: none
- Example impact: none
- Documentation impact: high

---

## 19. Dead Code Paths
High-probability dead/maintenance-only paths:
1) _backup/orchestration_models.py (Apr 9 10:14)
2) docs copy/* (Apr 10)
3) spec/chord - Copy.ebnf:Zone.Identifier (Apr 8)
4) large release/test logs under root and test_logs/

Potentially legacy-but-still-linked:
- chorais/runtime/orchestration_legacy_surface.py (imported by orchestration wrappers and tests)
- ensemble/*_legacy stacks (legacy namespaces still present)

Actions:
- archive obvious dead paths immediately
- mark legacy-linked paths as retained legacy bridge until post-X.14.4 cleanup tranche

---

## 20. Deprecated APIs
Candidates to classify as deprecated surface (not immediate delete):
1) provider_select/provider_invoke tool usage in ensemble/ecosystem examples
- Last modified: May 29
- Action: archive legacy examples or annotate as pre-X.14 canonical

2) non-frozen runtime error code variants in chorais/runtime/errors.py
- Last modified: May 30 22:23
- Action: keep with explicit lane boundary docs and regression tests

---

## 21. Redundant Tests
1) tests/unit/test_runtime_api_surface_freeze_x140.py vs tests/unit/test_runtime_api_freeze_x141.py
- Reason: overlapping freeze-surface checks (x141 is manifest-driven superset).
- Recommended action: keep both for now, mark x140 as compatibility sentinel or archive later
- Freeze impact: low
- Example impact: none
- Documentation impact: low

2) shim lifecycle matrix tests with x77/x87 variants (multiple similarly scoped files)
- Reason: heavy overlap likely from tranche carry-forward.
- Recommended action: review and consolidate post-release
- Freeze impact: low
- Example impact: none
- Documentation impact: low

---

## 22. Missing Tests
1) Missing test: guard that non-frozen error codes from legacy lanes never surface in frozen entrypoint envelopes.
- Suggested focus files: chorais/runtime/scena_invocation.py, chorais/runtime/errors.py

2) Missing test: README canonical docs navigation references X.14.3 docs roots.

3) Missing test: enforce only one canonical docs track (or explicit index) to prevent docs/tools vs docs/runtime divergence.

---

## 23. Missing Documentation
1) Missing top-level release cleanup policy document for archive/regenerate process.
2) Missing explicit docs page stating status of ensemble/ecosystem legacy examples vs canonical X.14.2 examples.
3) Missing explicit runtime lane boundary note between frozen entrypoint API and broader internal runtime modules.

---

## 24. Recommended Archival Plan
Phase A (immediate, low risk):
- archive _backup/
- archive docs copy/
- archive root test logs and test_logs/*
- archive stale snapshot files (full_chorais_tree.txt, current-codebase-files.txt) if not required in release bundle
- archive Zone.Identifier residue

Phase B (pre-X.14.4 review):
- archive or legacy-label ensemble/ecosystem provider examples using provider_select/provider_invoke
- archive superseded docs/tools pages after cross-link migration to X.14.3 tree

Phase C (post-release tranche):
- reduce *legacy folder footprint in ensemble/
- isolate orchestration_legacy_surface bridge into explicit legacy package boundary

---

## 25. Recommended Regeneration Plan
1) Regenerate README with canonical docs map (runtime/chord/scena/providers/examples).
2) Regenerate build artifacts from clean tree only (dist, egg-info).
3) If snapshots are retained, regenerate full_chorais_tree/current-codebase-files at release tag time.
4) Regenerate docs index page linking both canonical docs and legacy archive index.

---

## 26. Recommended Folder Restructure
Target release-oriented structure:
- Keep canonical docs in docs/runtime, docs/chord, docs/scena, docs/providers, docs/examples.
- Move docs/tools to docs/archive/tools-v1 (or equivalent) once links are updated.
- Move ensemble/ecosystem legacy examples to archive namespace with explicit legacy marker.
- Keep chorais/audit_reports as evidence registry, but split into current vs archived reports.

---

## 27. Final Cleanup Checklist (pre-X.14.4)
1) Archive backup and duplicate docs folders.
2) Archive all transient test/build output artifacts.
3) Regenerate README docs map to X.14.3 canonical pages.
4) Confirm freeze suite + x142 examples + x143 docs presence tests pass on clean tree.
5) Add guard test for legacy runtime error code leakage into frozen envelope lanes.
6) Mark legacy example sets as archived or explicitly non-canonical.
7) Consolidate docs/tools overlap into canonical docs hierarchy.
8) Validate dotted policy consistency for canonical tool IDs (underscore-only) and capability/provider/error dotted namespaces.
9) Produce final release inventory snapshot after archive/regenerate steps.
10) Re-run packaging from clean workspace and verify artifact naming policy.

---

## Notes on Confidence
- High confidence: stale artifacts, duplicate docs/legacy trees, canonical vs legacy example drift, docs navigation drift.
- Medium confidence: runtime/errors legacy code-path exposure risk (requires targeted runtime path tracing for full certainty).
- No file deletions proposed; all recommendations are archive/regenerate/move/keep.
