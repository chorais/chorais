DECOR Routing: Method B (Technical-First)
Justification: X.8.6 depends on evaluator outputs, evaluator metadata, compatibility surfaces, 
security/federation surfaces, and behavioural matrix signals. Precedence rules must be derived 
from technical evidence surfaced by Implementer ingress analysis. Product intent is insufficient 
to derive DECOR. Method B is required for correctness, determinism, and governance alignment.

## 2026-04-21 - Architect Fill Update (X.8.6.4)

Intake:
- Ticket: X.8.6.4 - Architect Formalisation: Precedence Ordering Rules
- Persona: Architect
- Requires Fill: true
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Produced canonical conceptual artefact defining deterministic ordering rules across evaluator, metadata, compatibility, security, federation, and behavioural matrix surfaces.
- Formalised evaluator category ordering, severity ordering, result-state ordering, metadata source/key ordering, compatibility ordering, security/federation ordering, and canonical tie-break ordering.
- Defined explicit escalation boundary conditions consistent with strict authoritative mode and X.8.6.3 propagation constraints.

Test Delta:
- Not applicable (architectural conceptual artefact only; no implementation or test-surface changes in this ticket).

## 2026-04-21 - Implementer Update (X.8.6.5)

Intake:
- Ticket: X.8.6.5 - Implement Precedence Engine (Core Arbitration Logic)
- Persona: Implementer
- Requires Fill: false
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Implemented a deterministic precedence arbitration engine consuming evaluator outputs and metadata/context surfaces.
- Enforced ordering across security/federation boundary, evaluator category, severity, result-state handling, metadata source/key ordering, compatibility ordering, and lineage tie-break ordering.
- Implemented escalation boundary handling with structured escalation metadata and behavioural-matrix input gating to authoritative-or-escalate only.
- Added package exports for precedence engine symbols and created focused unit coverage for X.8.6.5 paths.

Test Delta:
- Added: tests/unit/test_precedence_engine_x865.py
- Passed: /home/calum/dev/chorus/.venv/bin/python -m pytest tests/unit/test_precedence_engine_x865.py -q
- Passed: /home/calum/dev/chorus/.venv/bin/python -m pytest tests/unit/test_precedence_evaluator_x82e.py -q

## 2026-04-21 - Implementer Update (X.8.6.6)

Intake:
- Ticket: X.8.6.6 - Implement Metadata Normalisation Layer
- Persona: Implementer
- Requires Fill: false
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Implemented deterministic metadata normalisation in the precedence engine with source ordering `workspace > stdlib > plugin > remote`.
- Implemented metadata key ordering and deterministic conflict resolution, including suppression of non-winning conflicting metadata values.
- Implemented ambiguous metadata propagation handling for irreducible conflicts and escalation triggering when normalisation cannot resolve conflicts.
- Implemented provider/persona/node divergence normalisation on evaluator signals before arbitration, including deterministic deduplication, suppression tracking, and ambiguous divergence escalation.
- Integrated normalised metadata and normalised signal sets into the X.8.6.5 precedence arbitration flow.
- Added focused unit coverage for X.8.6.6 normalisation behaviors.

Test Delta:
- Updated: tests/unit/test_precedence_engine_x865.py
- Passed: /home/calum/dev/chorus/.venv/bin/python -m pytest tests/unit/test_precedence_engine_x865.py -q

## 2026-04-21 - Implementer Update (X.8.6.8)

Intake:
- Ticket: X.8.6.8 - Implement Precedence Engine Integration & Behavioural Matrix Binding
- Persona: Implementer
- Requires Fill: false
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Integrated precedence arbitration into runtime evaluator invocation after evaluator pipeline execution.
- Routed runtime evaluator outputs through precedence signal projection and precedence arbitration.
- Bound precedence authoritative/escalation outcomes into a behavioural matrix boundary payload.
- Implemented escalation propagation payload mapping (suppressed candidates, ambiguous candidates, conflicting metadata keys).
- Enforced deterministic boundary handling for suppressed/ambiguous state propagation.
- Added end-to-end runtime integration tests for authoritative and escalation behavioural matrix bindings.

Test Delta:
- Updated: tests/unit/test_runtime_evaluator_invocation_x831.py
- Updated: tests/unit/test_precedence_engine_x865.py
- Passed: /home/calum/dev/chorus/.venv/bin/python -m pytest tests/unit/test_runtime_evaluator_invocation_x831.py tests/unit/test_precedence_engine_x865.py -q

## 2026-04-21 - Implementer Update (X.8.6.9)

Intake:
- Ticket: X.8.6.9 - Consolidated Test Suite Generation for Tranche X.8.6
- Persona: Implementer
- Phase: Post-Implementation, Pre-Reconciliation
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Created tranche-scoped executable behavioural suite under fugue_docs/testing/tranche-X.8.6/.
- Added category-separated tests for regression, golden, dark, compatibility, metadata propagation, evaluator precedence, restartability, and behavioural boundary checks.
- Wired test fixtures to deterministic runtime invocation and precedence surfaces.
- Validated artifact references for X.8.6 ticket files, DECOR files, and conceptual artefacts.
- Executed complete tranche suite and confirmed fully passing results.

Test Delta:
- Added: fugue_docs/testing/tranche-X.8.6/conftest.py
- Added: fugue_docs/testing/tranche-X.8.6/test_regression_x86.py
- Added: fugue_docs/testing/tranche-X.8.6/test_golden_x86.py
- Added: fugue_docs/testing/tranche-X.8.6/test_dark_x86.py
- Added: fugue_docs/testing/tranche-X.8.6/test_compat_x86.py
- Added: fugue_docs/testing/tranche-X.8.6/test_metadata_x86.py
- Added: fugue_docs/testing/tranche-X.8.6/test_precedence_x86.py
- Added: fugue_docs/testing/tranche-X.8.6/test_restart_x86.py
- Added: fugue_docs/testing/tranche-X.8.6/test_behavioural_x86.py
- Passed: /home/calum/dev/chorus/.venv/bin/python -m pytest fugue_docs/testing/tranche-X.8.6 -q

## 2026-04-21 - Implementer Update (X.8.6.10)

Intake:
- Ticket: X.8.6.10 - Relocate Test Code and Construct Documentation Summaries
- Persona: Implementer
- Phase: Post-Test-Generation, Pre-Reconciliation
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Identified all 8 executable test files + conftest.py under fugue_docs/testing/tranche-X.8.6/.
- Created shared fixture helper: tests/fixtures/x86_precedence_fixtures.py.
- Created 6 new test domain folders: runtime_failure, runtime_metadata, routing, compatibility, runtime_restart, runtime_behaviour.
- Created domain-scoped conftest.py files for all domains requiring fixture injection.
- Copied all 8 test files to correct domain folders; verified 12 passed in new locations.
- Removed all executable test code (8 test files + conftest.py + pycache) from fugue_docs/.
- Created 4 documentation-only summary artefacts under fugue_docs/testing/tranche-X.8.6/.
- No executable code remains under fugue_docs/.

Test Delta:
- Added: tests/fixtures/x86_precedence_fixtures.py
- Added: tests/runtime/conftest.py
- Added: tests/runtime/test_regression_x86.py
- Added: tests/runtime_validation/conftest.py
- Added: tests/runtime_validation/test_golden_x86.py
- Added: tests/runtime_failure/conftest.py
- Added: tests/runtime_failure/test_dark_x86.py
- Added: tests/compatibility/conftest.py
- Added: tests/compatibility/test_compat_x86.py
- Added: tests/runtime_metadata/test_metadata_x86.py
- Added: tests/routing/test_precedence_x86.py
- Added: tests/runtime_restart/conftest.py
- Added: tests/runtime_restart/test_restart_x86.py
- Added: tests/runtime_behaviour/conftest.py
- Added: tests/runtime_behaviour/test_behavioural_x86.py
- Removed: fugue_docs/testing/tranche-X.8.6/conftest.py (executable)
- Removed: fugue_docs/testing/tranche-X.8.6/test_*.py (8 files, executable)
- Added (docs): fugue_docs/testing/tranche-X.8.6/test-file-index.md
- Added (docs): fugue_docs/testing/tranche-X.8.6/behavioural-coverage-summary.md
- Added (docs): fugue_docs/testing/tranche-X.8.6/anomalies-or-deviations.md
- Added (docs): fugue_docs/testing/tranche-X.8.6/execution-log.md
- Passed: /home/calum/dev/chorus/.venv/bin/python -m pytest tests/runtime/test_regression_x86.py tests/runtime_validation/test_golden_x86.py tests/runtime_failure/test_dark_x86.py tests/compatibility/test_compat_x86.py tests/runtime_metadata/test_metadata_x86.py tests/routing/test_precedence_x86.py tests/runtime_restart/test_restart_x86.py tests/runtime_behaviour/test_behavioural_x86.py -q

## 2026-04-21 - Implementer Update (X.8.6.7)

Intake:
- Ticket: X.8.6.7 - Implement Divergence Normalisation Layer
- Persona: Implementer
- Requires Fill: false
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Implemented deterministic provider/persona/node divergence normalisation in the precedence engine.
- Implemented deterministic duplicate and redundant signal collapse with stable signal identity handling.
- Implemented staged divergence collapse (provider -> persona -> node), severity-first winner selection, suppression tracking, and ambiguity propagation.
- Integrated divergence-normalised signals into arbitration ranking and dominant/fallback resolution.
- Integrated irreducible divergence escalation triggering with structured escalation payloads carrying divergence identities.
- Updated escalation lineage mapping to preserve provider/persona/node divergence detail.
- Added focused unit coverage for duplicate collapse, divergence ambiguity escalation, and node severity-preference collapse.

Test Delta:
- Updated: tests/unit/test_precedence_engine_x865.py
- Passed: /home/calum/dev/chorus/.venv/bin/python -m pytest tests/unit/test_precedence_engine_x865.py -q

## 2026-04-22 - Implementer Update (X.8.6-C.1)

Intake:
- Ticket: X.8.6-C.1 - Align DECOR Ordering With Implementation
- Persona: Implementer
- Phase: Correction Tranche — Material Defect Repair
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Identified evaluator category ordering drift between precedence_engine.py and DECOR conceptual artefact.
- Corrected _CATEGORY_RANK in precedence_engine.py to DECOR-authoritative ordering: governance, security, precedence, federation, performance, diagnostic.
- Updated X.8.6.4-fill.md to reflect authoritative ordering.
- Verified no test logic changes required (BLOCK-level boundary rank precedes category rank in sort vector).
- Executed full X.8.6 test suite and confirmed 22 passed with no drift.

Test Delta:
- No tests modified
- Passed: 22 tests across all X.8.6 domains (no regressions)

## 2026-04-22 - Implementer Update (X.8.6-C.2)

Intake:
- Ticket: X.8.6-C.2 - Create Missing Implementation Log for X.8.6.10
- Persona: Implementer
- Phase: Correction Tranche — Material Defect Repair
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Identified missing standalone implementation log for X.8.6.10.
- Created fugue_docs/tickets/tranche-X.8.6/implementation-log-X.8.6.10.md with complete artefact documentation.
- Log includes file-movement summary, fixture infrastructure details, directory creation record, verification evidence.
- No executable code added to fugue_docs/.
- No behavioural drift introduced.

Test Delta:
- No tests modified
- All X.8.6 tests remain passing

## 2026-04-22 - Implementer Update (X.8.6-C.3)

Intake:
- Ticket: X.8.6-C.3 - Expand Compatibility Test to Include X.8.6.9 and X.8.6.10
- Persona: Implementer
- Phase: Correction Tranche — Correctable Defect Repair
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Identified permissive compatibility test that enforced artefact presence only through X.8.6.8.
- Expanded test_compat_required_tranche_artifacts_exist to include X.8.6.9 and X.8.6.10 logs.
- Added assertions for 4 documentation-only artefacts from X.8.6.10 testing namespace.
- Preserved fill-phase constraint (no logs required for X.8.6.3/X.8.6.4).
- Executed full X.8.6 suite and confirmed 22 passed with no drift.

Test Delta:
- Updated: tests/compatibility/test_compat_x86.py (assertions only, no logic change)
- Passed: 22 tests across all X.8.6 domains

## 2026-04-22 - Implementer Update (X.8.6-C.4)

Intake:
- Ticket: X.8.6-C.4 - Strengthen Determinism Test
- Persona: Implementer
- Phase: Correction Tranche — Correctable Defect Repair
- Grounding: Method B, DECOR-aligned

Status:
- Completed

Progress:
- Identified permissive determinism test (dominant OR escalate) that weakened guarantees.
- Probed engine to derive authoritative outcome: deterministic dominant/governance/authoritative/no-escalation.
- Replaced permissive assertions with strict single-outcome assertions.
- Enforced: no OR-conditions, no ambiguity acceptance, strict deterministic winner.
- Executed full X.8.6 suite and confirmed 22 passed with no drift.

Test Delta:
- Updated: tests/unit/test_precedence_engine_x865.py (determinism test strengthened)
- Passed: 22 tests across all X.8.6 domains

