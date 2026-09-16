# Project Cleanup & Organization Plan (REVISED)

## Executive Summary
Your project has accumulated ~140 files in the root directory. This plan reorganizes them into a clean folder structure suitable for GitHub publication, leveraging existing directory infrastructure and grouping files by branch/tranche/phase name for better discoverability.

**Key Principles:**
- ✅ **NO FILES DELETED** - only moved or archived
- ✅ **Preserve existing structure** - `docs/`, `fugue_docs/`, `archive/`, `conversation_history/` already exist
- ✅ **Group by series** - Files with CIET-2.9, BATCH-G.2, PHASE-8B prefixes grouped into subfolders
- ✅ **Extend conversation_history** - Add subdirectories for each series/branch for better organization

---

## 📊 Current Directory Landscape

**Existing directories in root:**
- ✅ `docs/` - Well-organized documentation (26 subdirectories including audit, design, governance, conversation_history, spec)
- ✅ `conversation_history/` - Session logs organized by series (CIET-2.10/, HITL/, RC-Journey/)
- ✅ `fugue_docs/` - Fugue-specific docs with session_logs subdirectory
- ✅ `archive/` - Legacy/old content archive
- ✅ `scripts/` - Optional, not yet created
- ✅ `tests/` - Source code tests exist but no results folder yet

**Root-level files to organize:** ~140 files including markdown, Python, test output, text references

### Group 1: BATCH-G Series (17 files)
**Purpose**: BATCH-G phase reports, audits, specifications (versions G.1-G.6)
**Target**: `docs/audits/BATCH-G/` (organized by version)

**Files by version:**
- **BATCH-G.1/** → BATCH-G.1-LOWERING-VALIDATION-REPORT.md, BATCH-G.1-ROUNDTRIP-BASELINE.md, BATCH-G.1-TESTFILE-MANIFEST.md
- **BATCH-G.2/** → BATCH-G.2-AUDIT-SPECIFICATION-PHASE-COMPLETE.md, BATCH-G.2-ENHANCED-AUDIT-HARNESS-REPORT.md, BATCH-G.2-IMPLEMENTATION-ROADMAP.md, BATCH-G.2-STAGE-VISIBILITY-ROOT-CAUSE-ANALYSIS.md
  - **BATCH-G.2.1/** → BATCH-G.2.1-STAGE-SEMANTICS-AUDIT-REVISED.md, BATCH-G.2.1-STAGE-SEMANTICS-AUDIT.md
  - **BATCH-G.2.2/** → BATCH-G.2.2-ACTION-SEMANTICS-AUDIT.md
  - **BATCH-G.2.3/** → BATCH-G.2.3-TRANSITION-SEMANTICS-AUDIT.md
  - **BATCH-G.2.4/** → BATCH-G.2.4-GOTO-ELISION-SPECIFICATION.md
  - **BATCH-G.2.5/** → BATCH-G.2.5-IMPLICIT-TRANSITIONS-SPECIFICATION.md
  - **BATCH-G.2.6/** → BATCH-G.2.6-ROUND-TRIP-CONSISTENCY.md
- **BATCH-G.4/** → BATCH-G.4-AGGREGATE-WITH-SEMANTICS.md, BATCH-G.4-CHORD-EBNF-DELTA.md
- **BATCH-G.5/** → BATCH-G.5-CHORD-EBNF-DELTA.md, BATCH-G.5-TIMEOUT-MODES-SEMANTICS.md
- **BATCH-G.6/** → BATCH-G.6-SANITY-UTILITY.md, BATCH-G.6-TEST-RUNNER.md

**Action**: Create `docs/audits/BATCH-G/` and organize files into version subfolders

---

### Group 2: CIET Series (9 files)
**Purpose**: CEIT execution/implementation testing reports (CEIT-2.7, CEIT-2.8, CEIT-2.9)
**Current Location**: Partial files in docs/conversation_history/ and root
**Target**: `docs/audits/CEIT/` or `conversation_history/CIET-2.9/`

**Files:**
- CEIT-2.7.1-DISTRIBUTED-MODULES-AUDIT.md → `docs/audits/CEIT/2.7.1/`
- CEIT-2.8.10-INSPECTION-REPORT.md → `docs/audits/CEIT/2.8.10/`
- CEIT-2.8.5.4-COMPLETION-REPORT.md → `docs/audits/CEIT/2.8.5.4/`
- CEIT_TEST_0_1_DIAGNOSTIC_REPORT.md → `docs/audits/CEIT/2.0.1/`
- CEIT-2.9-COMPLETE-FINAL-SUMMARY.md → `conversation_history/CIET-2.9/` (primary reference)
- CIET-2.9-COMPLETE-FINAL-SUMMARY.md → `conversation_history/CIET-2.9/`
- CIET-2.9-SUMMARY.md → `conversation_history/CIET-2.9/`
- CIET-2.9.22-* files (4 files) → `conversation_history/CIET-2.9/2.9.22/`
- CIET-2.9.23-* files (3 files) → `conversation_history/CIET-2.9/2.9.23/`
- CIET-2.9.24-* → `conversation_history/CIET-2.9/2.9.24/`
- CIET-2.9.25-* files (3 files) → `conversation_history/CIET-2.9/2.9.25/`

**Action**: Create `conversation_history/CIET-2.9/` with version subfolders

---

### Group 3: PHASE-8B Series (20 files)
**Purpose**: Phase 8B implementation, delivery, compliance reports (8B.2 - 8B.10)
**Target**: `docs/phases/PHASE-8B/` or `conversation_history/PHASE-8B/`

**Files organized by subversion:**
- **8B.2/** → PHASE-8B.2-DELIVERY-SUMMARY.md
- **8B.3/** → PHASE-8B.3-DELIVERY-SUMMARY.md
- **8B.5/** → PHASE-8B.5-CLI-NATOS-COMPLIANCE-REPORT.md, PHASE-8B.5-TEST-SUMMARY.md
- **8B.6/** → PHASE-8B.6-CLI-GAP-ANALYSIS.md, PHASE-8B.6-CLI-NATOS-COMPLIANCE-REPORT.md, PHASE-8B.6-COMPLETION-SUMMARY.md, PHASE-8B.6-PRODUCTION-READINESS.md
- **8B.7/** → PHASE-8B.7-COMPLETION-REPORT.md
- **8B.8/** → PHASE-8B.8-CLI-VALIDATION-RESULTS.md, PHASE-8B.8-COMPLETION-SUMMARY.md, PHASE-8B.8-COMPLIANCE-REPORT.md, PHASE-8B.8-PRODUCTION-READINESS.md
- **8B.9/** → PHASE-8B.9-IMPLEMENTATION-GUIDE.md, PHASE-8B.9-QUICK-REFERENCE.md
- **8B.10/** → PHASE-8B.10-IMPLEMENTATION-MANIFEST.md, PHASE-8B.10-PRODUCTION-READINESS.md
- **General/** → PHASE-8B-DELIVERY-SUMMARY.md, PHASE-8B-IMPLEMENTATION-STRATEGY.md, PHASE-8B-INTEGRATION-GUIDE.md

**Action**: Create `docs/phases/PHASE-8B/` with subversion folders

---

### Group 4: HITL Series (21 files)
**Purpose**: Human-in-the-loop phase reports and session logs (HITL-2, HITL-3, Batch F/G)
**Current Location**: Some files in `conversation_history/HITL/`, rest in root
**Target**: Extend `conversation_history/HITL/` with subfolders for Batch F and G

**Files organized by batch:**
- **BATCH-F/** → HITL-3-BATCH-F-* files (25 files from root) → `conversation_history/HITL/BATCH-F/`
  - Includes: audit reports, session logs, deliverables, phase reports
  - Creates: `conversation_history/HITL/BATCH-F/PHASE-2/`, PHASE-6, PHASE-7, PHASE-7B, PHASE-8, etc.
- **BATCH-G/** → New folder → `conversation_history/HITL/BATCH-G/`
  - Sub-batches: G.2-B, G.2-C, G.2-D, G.3, G.4, G.5, G.6
  - Files: HITL-3-BATCH-G* files (15 files from root)

**Action**: Extend `conversation_history/HITL/` with BATCH-F/ and BATCH-G/ subfolders

---

## 📋 File Inventory Summary by Destination

| Series | Files | Target Location |
|--------|-------|-----------------|
| BATCH-G (G.1-G.6) | 17 | `docs/audits/BATCH-G/` |
| PHASE-8B (8B.2-8B.10) | 20 | `docs/phases/PHASE-8B/` |
| CEIT/CIET | 9 | `docs/audits/CEIT/` + `conversation_history/CIET-2.9/` |
| HITL-3 (Batch F/G) | 21 | `docs/` + `conversation_history/HITL/` |
| Distributed Consistency | 6 | `docs/deliverables/distributed-consistency/` |
| SLO & Stability | 4 | `docs/deliverables/slo-stability/` |
| Release Management | 3 | `docs/deliverables/release-management/` |
| Other Deliverables | 7 | `docs/deliverables/misc/` |
| Design & Architecture | 8 | `docs/design/` (by topic) |
| Phase Docs (1,4,4B,7) | 5 | `docs/phases/` (by phase) |
| Diffs & Specs | 5 | `docs/diffs/` + `docs/specs/` |
| Test Results | 7 | `tests/results/` (by suite) |
| Debug Scripts | 8 | `scripts/debug/` |
| Analysis Scripts | 6 | `scripts/analysis/` |
| Test Utility Scripts | 7 | `scripts/testing/` |
| Shell/Audit Scripts | 2 | `scripts/audit/` |
| CLI References | 9 | `docs/references/` (by type) |
| Config Files | 5 | Keep in root ✅ |
| Primary Docs | 3 | Keep in root ✅ |
| **conversation_history loose files** | **255+** | **Organized by series** |

---

## 📝 Conversation History Series Map

| Series Name | Pattern | Files | Target Folder |
|-------------|---------|-------|----------------|
| BRANCH-0 Core Runtime | `2026-*branch-0-task-*` | 120+ | `BRANCH-0_core-runtime/` |
| CIET 2.9 Integration Tests | `CIET-2.9.*` | 25+ | `CIET-2.9_cognition-engine-integration-tests/` |
| SUTARTI Distributed Runtime | `sutarti.*` | 20+ | `SUTARTI_distributed-runtime/` |
| PERSONA Capability/Routing | `persona.*` | 3 | `PERSONA_capability-routing/` |
| B3 Observability Milestone | `b3-m*` | 5 | `B3_observability-milestone/` |
| Verification & Safety | `c.* / c[a-c]*` | 5+ | `VERIFICATION_safety-compliance/` |
| Compiler & Regression | `ca/cb/ci_*` | 5+ | `COMPILER_regeneration/` + `REGRESSION_concerns/` |
| Release v1.0 Path | `release-v1.0-*` | 2 | `RELEASE-V1.0_path/` |
| General Misc | Other .md files | 10+ | `general-misc/` |
| **CIET-2.10** | Already organized | Existing | `CIET-2.10/` (preserve) |
| **HITL** | Already organized | Existing | `HITL/` (extend with F, G) |
| **RC-Journey** | Already organized | Existing | `RC-Journey/` (preserve) |

---

### Group 5: Distributed Consistency Series (6 files)
**Purpose**: Distributed consistency feature delivery and reports
**Target**: `docs/deliverables/distributed-consistency/`

**Files:**
- DISTRIBUTED_CONSISTENCY_CHECKLIST.md
- DISTRIBUTED_CONSISTENCY_DELIVERY_REPORT.md
- DISTRIBUTED_CONSISTENCY_FINAL_SUMMARY.md
- DISTRIBUTED_CONSISTENCY_IMPLEMENTATION_SUMMARY.md
- DISTRIBUTED_CONSISTENCY_QUICK_REFERENCE.md
- DISTRIBUTED_CONSISTENCY_STATUS.md

**Action**: Move to `docs/deliverables/distributed-consistency/`

---

### Group 6: SLO & Stability Series (4 files)
**Purpose**: Service level objective and stability implementation
**Target**: `docs/deliverables/slo-stability/`

**Files:**
- SLO_ENFORCEMENT_COMPLETION.md
- SLO_FINAL_DELIVERY.md
- SLO_QUICK_REFERENCE.md
- STABILITY_ENVELOPE_IMPLEMENTATION_SUMMARY.md

**Action**: Move to `docs/deliverables/slo-stability/`

---

### Group 7: Release & Versioning Series (3 files)
**Purpose**: Release manifest and semver compatibility
**Target**: `docs/deliverables/release-management/`

**Files:**
- RELEASE_MANIFEST_COMPLETION.md
- RELEASE_MANIFEST_FINAL_SUMMARY.md
- SEMVER_COMPATIBILITY_IMPLEMENTATION.md

**Action**: Move to `docs/deliverables/release-management/`

---

### Group 8: Other Delivery Reports (7 files)
**Purpose**: Miscellaneous implementation and completion reports
**Target**: `docs/deliverables/misc/`

**Files:**
- CLI_OUTPUT_WRAPPER_EXAMPLES.md
- FRAMEWORK_INTEGRATION_OVERVIEW.md
- HTTPS_IMPLEMENTATION.md
- HTTPS_QUICK_START.md
- PROVIDER_INTEGRATION_ANALYSIS.md
- SCENA-EXECUTION-PIPELINE-ANALYSIS.md
- STABILITY_ENVELOPE_IMPLEMENTATION_SUMMARY.md

**Action**: Move to `docs/deliverables/misc/` or create subdirectories by feature

---

### Group 9: Design & Architecture Docs (8 files)
**Purpose**: Architecture, design, error handling, pipeline analysis
**Target**: `docs/design/` (already exists with subdirectories)

**Files:**
- CRITICAL-BLOCKERS-FOUND.md → `docs/design/blockers/`
- MCP_ERROR_HANDLING_AUDIT.md → `docs/design/error-handling/`
- MCP_ERROR_HANDLING_REFERENCE.md → `docs/design/error-handling/`
- DRIFT_DETECTION_FRAMEWORK_CHECKLIST.md → `docs/design/drift-detection/`
- DRIFT_DETECTION_FRAMEWORK_STATUS.md → `docs/design/drift-detection/`
- PHASE5B_ABYSS_MESH_DIAGRAM.md → `docs/design/architecture/`
- PHASE_4_CHANGES_SUMMARY.md → `docs/design/phase-4/`
- PHASE_4_COMPLETION_REPORT.md → `docs/design/phase-4/`

**Action**: Move to appropriate subdirectories in existing `docs/design/`

---

### Group 10: Other Phase Docs (4 files)
**Purpose**: Phase 1, 4, 4B completion and summary reports
**Target**: `docs/phases/` (organize by phase)

**Files:**
- PHASE-1-FIX-COMPLETION.md → `docs/phases/PHASE-1/`
- PHASE_4_COMPLETION_REPORT.md → `docs/phases/PHASE-4/`
- PHASE_4B_COMPLETION_REPORT.md → `docs/phases/PHASE-4B/`
- PHASE_4B_SUMMARY.md → `docs/phases/PHASE-4B/`
- CODEBASE_INVENTORY_PHASE_7.md → `docs/phases/PHASE-7/`

**Action**: Move to `docs/phases/` organized by phase number

---

### Group 11: Diff & Changelog Artifacts (5 files)
**Purpose**: Git diffs, change tracking, version history
**Target**: `docs/diffs/` or `docs/changelog/`

**Files:**
- CHANGELOG.md (✓ KEEP in root, also copy to docs)
- PHASE5_UNIFIED_DIFFS.md → `docs/diffs/PHASE-5/`
- PHASE5B_UNIFIED_DIFFS.md → `docs/diffs/PHASE-5B/`
- PHASE6_UNIFIED_DIFFS.md → `docs/diffs/PHASE-6/`
- PHASE_8B_4_UNIFIED_DIFF.md → `docs/diffs/PHASE-8B/`
- PHASE_4_PHASE_E_CLI_INTEGRATION_SPEC.md → `docs/specs/cli-integration/`
- macro-tranche-plan.md → `docs/planning/`

**Action**: Move to `docs/diffs/` and `docs/specs/` preserving organization

---

### Group 12: Test Result Files (7 files)
**Purpose**: Test output JSON files, determinism results, reports
**Current Location**: Root
**Target**: `tests/results/`

**Files organized by test suite:**
- **CEIT/** → CEIT_TEST_0_1_SUMMARY.json, ceit_test_report.json
- **CIET/** → ciet_2_10_1_3_determinism_results.json
- **Latest/** → test-all-output.json, test-normal.json, test-verbose.json
- **Other/** → SCHEMA_INVENTORY.json

**Action**: Create `tests/results/` with test-suite subfolders

---

### Group 13: Debug & Utility Scripts (21 files)
**Purpose**: Development utilities, debug helpers, test analyzers
**Target**: `scripts/debug/` and `scripts/analysis/`

**Debug scripts:** debug_ast.py, debug_ast_qualifier.py, debug_context.py, debug_extraction.py, debug_invocation_location.py, debug_parse_tree.py, debug_scena_keys.py, debug_text.py → `scripts/debug/`

**Analysis scripts:** analyze_test_results.py, compare_grammars.py, ciet_2_9_23_test_quality_auditor.py, phase2_analysis.py, drift-locator.py, freeze_violation_detection_harness.py → `scripts/analysis/`

**Test utility scripts:** test_ciet_2_10_*.py (6 files) → `scripts/testing/` or `tests/utilities/`

**Action**: Create `scripts/` directory with debug/, analysis/, testing/ subdirectories

---

### Group 14: Shell Scripts & Automation (2 files)
**Purpose**: CLI automation, audit runners
**Target**: `scripts/audit/`

**Files:**
- run_cli_natos.sh
- run_cli_natos_audit.sh

**Action**: Create `scripts/audit/` with supporting README.md

---

### Group 15: Help & Reference Text (9 files)
**Purpose**: CLI help output, command references, tree structures
**Target**: `docs/references/`

**Files organized by tool/section:**
- **CLI References/** → chorais-help.txt, chord-help.txt, sutarti-help.txt → `docs/references/cli/`
- **Output Examples/** → sutarti.final.regression.txt, sutarti.final.regression-30s.txt → `docs/references/outputs/`
- **Tree Structures/** → chorais-current-tree.txt, chorais-docs-tree.txt, current-tree.txt → `docs/references/trees/`
- **Audit Output/** → phase-8B.6-audit-run.txt → `docs/references/audit/`

**Action**: Move to `docs/references/` with organized subfolders

---

### Group 16: Configuration Files (5 files)
**Purpose**: Project configuration, dependencies, environment
**Current Location**: Root
**Target**: KEEP in root (critical for project setup)

**Files:**
- chorais.yaml
- docker-compose.yml
- requirements.txt
- Caddyfile
- chorais.code-workspace

**Action**: ✅ KEEP in root - do not move

---

### Group 17: Primary Documentation (3 files)
**Purpose**: Entry points, contribution guidelines
**Current Location**: Root
**Target**: KEEP in root

**Files:**
- README.md
- CONTRIBUTING.md
- (CHANGELOG.md - keep in root, also copy to docs)

**Action**: ✅ KEEP in root - do not move

---

### 2. **SESSION LOGS & COMPLETION REPORTS** (21 files)
**Purpose**: Development session tracking, phase completion summaries
**Current Location**: Root
**Target**: `docs/session-logs/`

**Files:**
- HITL-2.0-architectural-clarification.md
- HITL-3-BATCH-F-SESSION-LOG.md
- HITL-3-BATCH-G-SESSION-LOG-OPENING.md
- HITL-3-BATCH-G.2-B-SESSION-LOG.md
- HITL-3-BATCH-G.2-B-COMPLETION-SUMMARY.md
- HITL-3-BATCH-G.2-B-BLAST-RADIUS.md
- HITL-3-BATCH-G.2-C-SESSION-LOG.md
- HITL-3-BATCH-G.2-C-COMPLETION-SUMMARY.md
- HITL-3-BATCH-G.2-C-BLAST-RADIUS.md
- HITL-3-BATCH-G.2-D-SESSION-LOG.md
- HITL-3-BATCH-G.2-D-COMPLETION-SUMMARY.md
- HITL-3-BATCH-G.2-D-BLAST-RADIUS.md
- HITL-3-BATCH-G.3-SESSION-LOG.md
- HITL-3-BATCH-G.4-SESSION-LOG.md
- HITL-3-BATCH-G.5-SESSION-LOG.md
- HITL-3-BATCH-G.6-SESSION-LOG.md
- HITL-3-BATCH-F-PHASE-8B10-SESSION-ENTRY.md
- HITL-3-BATCH-F-PHASE2-README.md
- HITL-3-BATCH-F-PHASE6-SESSION-LOG.md
- HITL-2-BATCH-G-SUMMARY.txt

**Action**: Move to `docs/session-logs/<batch>/` organized chronologically

---

### 3. **PHASE DELIVERY & IMPLEMENTATION REPORTS** (25 files)
**Purpose**: Phase planning, implementation details, completion summaries
**Current Location**: Root
**Target**: `docs/phases/`

**Files:**
- HITL-3-BATCH-F-AUDIT-REPORT.md
- HITL-3-BATCH-F-CLI-SURFACE-ENUMERATION.md
- HITL-3-BATCH-F-CLI-SURFACE-ENUMERATION.txt
- HITL-3-BATCH-F-D21-CLI-ASSESSMENT.md
- HITL-3-BATCH-F-D22-ENVELOPE-EXTENSIONS.md
- HITL-3-BATCH-F-D23-CONVERTER-EXTENSIONS.md
- HITL-3-BATCH-F-D24-CLI-INTEGRATION.md
- HITL-3-BATCH-F-D25-FORMAT-INTEGRATION.md
- HITL-3-BATCH-F-D26-COMPLIANCE-ROADMAP.md
- HITL-3-BATCH-F-D27-SESSION-LOG-UPDATE.md
- HITL-3-BATCH-F-PHASE2-DELIVERY-SUMMARY.md
- HITL-3-BATCH-F-PHASE7-COMPLIANCE-REPORT.md
- HITL-3-BATCH-F-PHASE7B-COMPLETION-REPORT.md
- HITL-3-BATCH-F-PHASE8-COMPLETION-REPORT.md
- HITL-3-BATCH-F-PHASE8-IMPLEMENTATION-SUMMARY.md
- HITL3_BATCH_F_PHASE4_SUMMARY.md
- PHASE-8B-DELIVERY-SUMMARY.md
- PHASE-8B-IMPLEMENTATION-STRATEGY.md
- PHASE-8B-INTEGRATION-GUIDE.md
- PHASE-8B.10-IMPLEMENTATION-MANIFEST.md
- PHASE-8B.10-PRODUCTION-READINESS.md
- PHASE-8B.2-DELIVERY-SUMMARY.md
- PHASE-8B.3-DELIVERY-SUMMARY.md
- PHASE-8B.5-CLI-NATOS-COMPLIANCE-REPORT.md
- PHASE-8B.5-TEST-SUMMARY.md

**Action**: Move to `docs/phases/<phase-number>/` with README.md linking to deliverables

---

### 4. **COMPLETION & DELIVERY REPORTS** (19 files)
**Purpose**: Final summaries, readiness reports, implementation guides
**Current Location**: Root
**Target**: `docs/deliverables/`

**Files:**
- PHASE-8B.6-CLI-GAP-ANALYSIS.md
- PHASE-8B.6-CLI-NATOS-COMPLIANCE-REPORT.md
- PHASE-8B.6-COMPLETION-SUMMARY.md
- PHASE-8B.6-PRODUCTION-READINESS.md
- PHASE-8B.7-COMPLETION-REPORT.md
- PHASE-8B.8-CLI-VALIDATION-RESULTS.md
- PHASE-8B.8-COMPLETION-SUMMARY.md
- PHASE-8B.8-COMPLIANCE-REPORT.md
- PHASE-8B.8-PRODUCTION-READINESS.md
- PHASE-8B.9-IMPLEMENTATION-GUIDE.md
- PHASE-8B.9-QUICK-REFERENCE.md
- DISTRIBUTED_CONSISTENCY_DELIVERY_REPORT.md
- DISTRIBUTED_CONSISTENCY_FINAL_SUMMARY.md
- DISTRIBUTED_CONSISTENCY_IMPLEMENTATION_SUMMARY.md
- DISTRIBUTED_CONSISTENCY_QUICK_REFERENCE.md
- DISTRIBUTED_CONSISTENCY_STATUS.md
- RELEASE_MANIFEST_COMPLETION.md
- RELEASE_MANIFEST_FINAL_SUMMARY.md
- SLO_FINAL_DELIVERY.md

**Action**: Move to `docs/deliverables/<feature>/` with consistent indexing

---

### 5. **DESIGN & ANALYSIS DOCUMENTS** (18 files)
**Purpose**: Architecture, analysis, frameworks, specifications
**Current Location**: Root
**Target**: `docs/design/`

**Files:**
- CLI_OUTPUT_WRAPPER_EXAMPLES.md
- CRITICAL-BLOCKERS-FOUND.md
- DISTRIBUTED_CONSISTENCY_CHECKLIST.md
- FRAMEWORK_INTEGRATION_OVERVIEW.md
- HTTPS_IMPLEMENTATION.md
- HTTPS_QUICK_START.md
- MCP_ERROR_HANDLING_REFERENCE.md
- PROVIDER_INTEGRATION_ANALYSIS.md
- SCENA-EXECUTION-PIPELINE-ANALYSIS.md
- SEMVER_COMPATIBILITY_IMPLEMENTATION.md
- SLO_ENFORCEMENT_COMPLETION.md
- SLO_QUICK_REFERENCE.md
- STABILITY_ENVELOPE_IMPLEMENTATION_SUMMARY.md
- PHASE5B_ABYSS_MESH_DIAGRAM.md
- PHASE_4B_COMPLETION_REPORT.md
- PHASE_4B_SUMMARY.md
- PHASE_4_CHANGES_SUMMARY.md
- PHASE_4_COMPLETION_REPORT.md

**Action**: Move to `docs/design/<topic>/` with cross-reference index

---

### 6. **DIFF & CHANGELOG ARTIFACTS** (9 files)
**Purpose**: Git diffs, change tracking, version history
**Current Location**: Root
**Target**: `docs/diffs/`

**Files:**
- PHASE5_UNIFIED_DIFFS.md
- PHASE5B_UNIFIED_DIFFS.md
- PHASE6_UNIFIED_DIFFS.md
- PHASE_8B_4_UNIFIED_DIFF.md
- PHASE_4_PHASE_E_CLI_INTEGRATION_SPEC.md
- macro-tranche-plan.md
- CHANGELOG.md (✓ keep in root, move copy to docs)

**Action**: Move to `docs/diffs/<phase>/` with timeline metadata

---

### 7. **TEST RESULT FILES** (7 files)
**Purpose**: Test output, diagnostics, determinism validation
**Current Location**: Root
**Target**: `tests/results/`

**Files:**
- CEIT_TEST_0_1_SUMMARY.json
- ceit_test_report.json
- ciet_2_10_1_3_determinism_results.json
- SCHEMA_INVENTORY.json
- test-all-output.json
- test-normal.json
- test-verbose.json

**Action**: Move to `tests/results/<test-run-date>/` with manifest.json

---

### 8. **DEBUG & ANALYSIS SCRIPTS** (21 files)
**Purpose**: Development utilities, debug helpers, test analyzers
**Current Location**: Root
**Target**: `scripts/debug/` or `tools/`

**Files:**
- debug_ast.py
- debug_ast_qualifier.py
- debug_context.py
- debug_extraction.py
- debug_invocation_location.py
- debug_parse_tree.py
- debug_scena_keys.py
- debug_text.py
- analyze_test_results.py
- compare_grammars.py
- ciet_2_9_23_test_quality_auditor.py
- phase2_analysis.py
- drift-locator.py
- freeze_violation_detection_harness.py
- test_ciet_2_10_1_3_determinism.py
- test_ciet_2_10_3_execution.py
- test_ciet_2_10_4_execution.py
- test_ciet_2_10_5_execution.py
- test_ciet_2_10_6_execution.py
- test_ciet_2_10_7_execution.py
- test_parser_debug.py

**Action**: Move to `scripts/debug/` or `tests/debug/` if test-related

---

### 9. **SHELL SCRIPTS** (2 files)
**Purpose**: CLI automation, audit runners
**Current Location**: Root
**Target**: `scripts/`

**Files:**
- run_cli_natos.sh
- run_cli_natos_audit.sh

**Action**: Move to `scripts/` with README explaining purpose

---

### 10. **HELP & REFERENCE TEXT FILES** (7 files)
**Purpose**: CLI help output, command references
**Current Location**: Root
**Target**: `docs/references/`

**Files:**
- chorais-current-tree.txt
- chorais-docs-tree.txt
- chorais-help.txt
- chord-help.txt
- chord.txt
- sutari.final.regression-30s.txt
- sutarti-help.txt
- sutarti.final.regression.txt
- phase-8B.6-audit-run.txt

**Action**: Move to `docs/references/cli/` with index

---

### 11. **CONFIGURATION FILES** (5 files)
**Purpose**: Project configuration, dependencies, environment
**Current Location**: Root
**Target**: Keep in root (but organize)

**Files:**
- chorais.yaml (✓ keep in root)
- docker-compose.yml (✓ keep in root)
- requirements.txt (✓ keep in root)
- Caddyfile (✓ keep in root)
- chorais.code-workspace (✓ keep in root)

**Action**: No move needed, but create `config/` for any environment-specific overrides

---

### 12. **PRIMARY DOCUMENTATION** (3 files)
**Purpose**: Entry points, contribution guidelines
**Current Location**: Root
**Target**: Keep in root

**Files:**
- README.md (✓ MUST keep in root)
- CONTRIBUTING.md (✓ MUST keep in root)
- current-tree.txt (optional, move to docs/references/)

**Action**: No move required

---

## 📁 Proposed Folder Structure (Revised)

```
chorais/
├── README.md (primary entry point)
├── CONTRIBUTING.md
├── CHANGELOG.md (also copy to docs)
├── chorais.yaml
├── docker-compose.yml
├── requirements.txt
├── Caddyfile
├── chorais.code-workspace
│
├── docs/
│   ├── INDEX.md (master index of all documentation)
│   ├── audits/
│   │   ├── INDEX.md
│   │   ├── BATCH-G/
│   │   │   ├── G.1/
│   │   │   ├── G.2/
│   │   │   ├── G.4/
│   │   │   ├── G.5/
│   │   │   └── G.6/
│   │   ├── CEIT/
│   │   │   ├── 2.7.1/
│   │   │   ├── 2.8.5.4/
│   │   │   └── 2.8.10/
│   │   └── misc/
│   │
│   ├── phases/
│   │   ├── INDEX.md
│   │   ├── PHASE-1/
│   │   ├── PHASE-4/
│   │   ├── PHASE-4B/
│   │   ├── PHASE-5/
│   │   ├── PHASE-6/
│   │   ├── PHASE-7/
│   │   └── PHASE-8B/
│   │       ├── 8B.2/
│   │       ├── 8B.5/
│   │       ├── 8B.6/
│   │       ├── 8B.7/
│   │       ├── 8B.8/
│   │       ├── 8B.9/
│   │       └── 8B.10/
│   │
│   ├── deliverables/
│   │   ├── INDEX.md
│   │   ├── cli-integration/
│   │   ├── distributed-consistency/
│   │   ├── release-management/
│   │   ├── slo-stability/
│   │   └── misc-features/
│   │
│   ├── design/
│   │   ├── INDEX.md
│   │   ├── architecture/
│   │   ├── error-handling/
│   │   ├── https-implementation/
│   │   ├── provider-integration/
│   │   ├── scena-execution/
│   │   ├── semver-compatibility/
│   │   ├── phase-4/
│   │   ├── blockers/
│   │   └── drift-detection/
│   │
│   ├── diffs/
│   │   ├── INDEX.md
│   │   ├── PHASE-4/
│   │   ├── PHASE-5/
│   │   ├── PHASE-5B/
│   │   ├── PHASE-6/
│   │   ├── PHASE-8B/
│   │   └── specs/
│   │
│   └── references/
│       ├── cli/
│       │   ├── INDEX.md
│       │   ├── chorais-help.txt
│       │   ├── chord-help.txt
│       │   └── sutarti-help.txt
│       ├── outputs/
│       │   └── regression-outputs/
│       ├── trees/
│       │   ├── current-tree.txt
│       │   ├── chorais-current-tree.txt
│       │   └── chorais-docs-tree.txt
│       └── audit/
│           └── phase-8B.6-audit-run.txt
│
├── conversation_history/
│   ├── INDEX.md (master index of all sessions)
│   │
│   ├── BRANCH-0_core-runtime/
│   │   ├── INDEX.md
│   │   ├── X0-initial-tasks/
│   │   │   ├── X.1-x2-ebnf-ir/
│   │   │   ├── X.3-x5-runtime-foundations/
│   │   │   ├── X.6-x8-runtime-integration/
│   │   │   └── X.9-x10-ecosystem/
│   │   │
│   │   ├── X5.5_orchestration-layer/
│   │   │   ├── BASE/
│   │   │   ├── C20-C29/ (tranche collections)
│   │   │   └── X5.5-INDEX.md
│   │   │
│   │   ├── X6_ingestion-discovery/
│   │   │   ├── X6.0-X6.9/
│   │   │   ├── preamble/
│   │   │   └── X6-INDEX.md
│   │   │
│   │   ├── X7_compatibility-layer/
│   │   │   ├── X7-X7.2/
│   │   │   └── X7-INDEX.md
│   │   │
│   │   ├── X8_canonicalization-governance/
│   │   │   ├── X8.8-5-X8.18/
│   │   │   ├── second-pass-audit/
│   │   │   └── X8-INDEX.md
│   │   │
│   │   ├── XM_meta-phases/
│   │   │   ├── XM1-XM8-documentation/
│   │   │   ├── mvp-validation/
│   │   │   └── readiness-lockdown/
│   │   │
│   │   ├── X10_ecosystem-expansion/
│   │   │   ├── X10-X10.8/
│   │   │   ├── X10n-advanced/
│   │   │   ├── provider-registry/
│   │   │   ├── persona-bundles/
│   │   │   ├── scena-library/
│   │   │   ├── cli-extensions/
│   │   │   ├── lsp-server/
│   │   │   ├── docs-site/
│   │   │   ├── example-gallery/
│   │   │   └── onboarding/
│   │   │
│   │   ├── X11-X13_misc/
│   │   │
│   │   ├── agent-publishing/
│   │   ├── context-bundles/
│   │   ├── blueprints/
│   │   ├── developer-experience/
│   │   ├── ecosystem-expansion/
│   │   ├── provider-gateway/
│   │   ├── runtime-systems/
│   │   ├── scena-framework/
│   │   └── agent-bundle-publishing/
│   │
│   ├── CIET-2.9_cognition-engine-integration-tests/
│   │   ├── INDEX.md
│   │   ├── README.md (links to TRANCHE-INDEX.md and Final-Report.md)
│   │   ├── CIET-2.9-Final-Report.md
│   │   ├── CIET-2.9-TRANCHE-INDEX.md
│   │   ├── 2.9.1_persona-cognition-runtime-pipeline/
│   │   ├── 2.9.2_multi-persona-orchestration/
│   │   ├── 2.9.3_memory-multi-turn-reasoning/
│   │   ├── 2.9.4_persona-certification/
│   │   ├── 2.9.5_persona-trait-execution-and-modelling/
│   │   ├── 2.9.6_cognition-engine-persona-modelling/
│   │   ├── 2.9.7_chorais-cli-validation/
│   │   ├── 2.9.8_chord-language-validators/
│   │   ├── 2.9.9_semantic-integrity-audit/
│   │   ├── 2.9.10_sutarti-startup-and-mesh/
│   │   ├── 2.9.11_monitoring-commands/
│   │   ├── 2.9.12_presence-ui-dashboards/
│   │   ├── 2.9.13_documentation-completeness/
│   │   ├── 2.9.14_documentation-consistency/
│   │   ├── 2.9.15_analyst-persona-scenario/
│   │   ├── 2.9.16_multi-persona-debate-scenario/
│   │   ├── 2.9.17_philosophical-scenario-god-existence/
│   │   ├── 2.9.18_meaning-of-life-scenario/
│   │   ├── 2.9.19_freeze-boundary-construction/
│   │   ├── 2.9.20_freeze-enforcement-simulation/
│   │   └── 2.9.21_freeze-violation-detection/
│   │
│   ├── CIET-2.10_system-test-flight/ (already exists)
│   │   └── (existing structure preserved)
│   │
│   ├── SUTARTI_distributed-runtime/
│   │   ├── INDEX.md
│   │   ├── engine/
│   │   │   ├── communication/
│   │   │   ├── execution/
│   │   │   ├── distributed-service/
│   │   │   ├── registry/
│   │   │   ├── safety/
│   │   │   └── verification/
│   │   ├── cluster/
│   │   │   ├── implementation-bootstrap/
│   │   │   └── implementation-execution/
│   │   ├── ir/
│   │   │   ├── implementation-bootstrap/
│   │   │   └── transforms/
│   │   ├── scena/
│   │   │   ├── implementation-bootstrap/
│   │   │   ├── execution-graph/
│   │   │   └── scena-ir-integration/
│   │   ├── persona/
│   │   │   ├── implementation-bootstrap/
│   │   │   ├── memory/
│   │   │   └── persona-scena-integration/
│   │   ├── security/
│   │   │   ├── boundary-audit/
│   │   │   └── cryptography/
│   │   ├── registry/
│   │   │   └── projection/
│   │   ├── tool-and-memory/
│   │   ├── final-regression/
│   │   └── governance-elevation/
│   │
│   ├── PERSONA_capability-routing/
│   │   ├── capability-resolution-engine/
│   │   ├── routing-contract/
│   │   ├── safety-semantic-enforcement/
│   │   └── verification-golden-dark-fastlane/
│   │
│   ├── B3_observability-milestone/
│   │   ├── M1_unified-design/
│   │   ├── M2_unified-implementation/
│   │   ├── M3_unified-implementation/
│   │   ├── M4_tests-docs/
│   │   ├── M5_trace-viewer-fixes/
│   │   └── INDEX.md
│   │
│   ├── VERIFICATION_safety-compliance/
│   │   ├── c-refactor-semantic-renaming/
│   │   ├── c-safety-semantic-enforcement/
│   │   ├── c-verification-golden-dark-fastlane/
│   │   └── INDEX.md
│   │
│   ├── COMPILER_regeneration/
│   │   ├── ca-language-definition/
│   │   └── cb-compiler-regeneration/
│   │
│   ├── REGRESSION_concerns/
│   │   ├── ci-forward-concerns/
│   │   └── detected-concerns-todo/
│   │
│   ├── RELEASE-V1.0_path/
│   │   └── remaining-post-x/
│   │
│   ├── HITL/ (already exists)
│   │   ├── BATCH-F/
│   │   └── BATCH-G/
│   │
│   ├── CIET-2.10/ (already exists)
│   │   └── (preserved)
│   │
│   ├── RC-Journey/ (already exists)
│   │   └── (preserved)
│   │
│   ├── general-misc/ (one-off files, utilities, audits)
│   │   ├── runtime-system-audit/
│   │   ├── detected-concerns/
│   │   ├── documentation-needs/
│   │   └── (other miscellaneous docs)
│   │
│   └── README.md (link to INDEX.md and navigation guide)
│
├── scripts/
│   ├── debug/
│   │   ├── debug_ast.py
│   │   ├── debug_ast_qualifier.py
│   │   ├── debug_context.py
│   │   ├── debug_extraction.py
│   │   ├── debug_invocation_location.py
│   │   ├── debug_parse_tree.py
│   │   ├── debug_scena_keys.py
│   │   ├── debug_text.py
│   │   └── README.md
│   │
│   ├── analysis/
│   │   ├── analyze_test_results.py
│   │   ├── compare_grammars.py
│   │   ├── drift-locator.py
│   │   ├── freeze_violation_detection_harness.py
│   │   ├── ciet_2_9_23_test_quality_auditor.py
│   │   ├── phase2_analysis.py
│   │   └── README.md
│   │
│   ├── testing/
│   │   ├── test_ciet_2_10_1_3_determinism.py
│   │   ├── test_ciet_2_10_3_execution.py
│   │   ├── test_ciet_2_10_4_execution.py
│   │   ├── test_ciet_2_10_5_execution.py
│   │   ├── test_ciet_2_10_6_execution.py
│   │   ├── test_ciet_2_10_7_execution.py
│   │   ├── test_parser_debug.py
│   │   └── README.md
│   │
│   ├── audit/
│   │   ├── run_cli_natos.sh
│   │   ├── run_cli_natos_audit.sh
│   │   └── README.md
│   │
│   └── README.md (script index)
│
└── tests/
    ├── results/
    │   ├── INDEX.md
    │   ├── CEIT/
    │   │   ├── 2.9.23/
    │   │   └── 2.9.25/
    │   ├── CIET/
    │   │   └── 2.10.1/
    │   ├── latest/
    │   │   ├── test-all-output.json
    │   │   ├── test-normal.json
    │   │   ├── test-verbose.json
    │   │   └── manifest.json
    │   └── schema-inventory/
    │       └── SCHEMA_INVENTORY.json
    │
    └── debug/
        └── (test utility scripts if needed)
```

---

---

## 📂 Conversation History Organization Detail

### Overview
- **Current state**: 255+ markdown files scattered in `conversation_history/` root
- **Goal**: Organize by branch/tranche/series using standardized naming: `SERIES_descriptive-name/`
- **Existing subdirectories**: CIET-2.10/, HITL/, RC-Journey/ (PRESERVED)

### Series & Organization

#### 1. BRANCH-0: Core Runtime Development (120+ files)
**Pattern**: `2026-MM-DD-branch-0-task-*` → Organized by task series (x, x2-x9, x5-5, x6, x7, x8, x10, x11, x13, xm, x10n)

**Folder Structure**:
```
BRANCH-0_core-runtime/
├── X0-initial-tasks/
│   ├── X.1-x2-ebnf-ir/          (EBNF-to-IR, IR-Builder tasks 1-6)
│   ├── X.3-x5-runtime-foundations/  (Tasks 7-10, x, x2, x3, x4, x5)
│   ├── X.6-x8-runtime-integration/  (Tasks x5, x5-2 through x5-9)
│   └── X.9-x10-ecosystem/       (Tasks x10.0 through x10.8)
├── X5.5_orchestration-layer/
│   ├── BASE/                    (Core orchestration)
│   └── C20-C29/                 (Tranche collections C20-C29)
├── X6_ingestion-discovery/
│   └── X6.0-X6.9/              (All X6 versions and ingestion tasks)
├── X7_compatibility-layer/
│   └── X7-X7.2/                (Compatibility gate sessions)
├── X8_canonicalization-governance/
│   ├── X8.8-5/                 (Metadata normalization)
│   ├── X8.9-X8.18/             (Later canonicalization tasks)
│   └── second-pass-audit/      (Audit delta reports)
├── XM_meta-phases/
│   ├── XM1-XM8/                (Documentation, publication, validation)
│   ├── mvp-validation/         (MVP readiness)
│   └── readiness-lockdown/     (Final lockdown)
├── X10_ecosystem-expansion/
│   ├── X10-X10.8/              (Base ecosystem tasks)
│   ├── X10n-advanced/          (X10n, X10n2, X10n3 advanced features)
│   ├── provider-registry/
│   ├── persona-bundles/
│   ├── scena-library/
│   ├── cli-extensions/
│   ├── lsp-server/
│   ├── docs-site/
│   ├── example-gallery/
│   └── onboarding/
├── X11-X13_misc/               (X11, X13 tasks)
├── agent-publishing/
├── context-bundles/
├── blueprints/
├── developer-experience/
├── ecosystem-expansion/
├── provider-gateway/
├── runtime-systems/
├── scena-framework/
└── INDEX.md (links to all series)
```

#### 2. CIET-2.9: Cognition Engine Integration Tests (21 tranches + audits)
**Pattern**: `CIET-2.9.N-*` → One folder per tranche (2.9.1 - 2.9.21)

**Folder Structure**:
```
CIET-2.9_cognition-engine-integration-tests/
├── README.md (overview, links to index and final report)
├── CIET-2.9-Final-Report.md
├── CIET-2.9-TRANCHE-INDEX.md
├── 2.9.1_persona-cognition-runtime-pipeline/
├── 2.9.2_multi-persona-orchestration/
├── 2.9.3_memory-multi-turn-reasoning/
├── 2.9.4_persona-certification/
├── 2.9.5_persona-trait-execution-and-modelling/
├── 2.9.6_cognition-engine-persona-modelling/
├── 2.9.7_chorais-cli-validation/
├── 2.9.8_chord-language-validators/
├── 2.9.9_semantic-integrity-audit/
├── 2.9.10_sutarti-startup-and-mesh/
├── 2.9.11_monitoring-commands/
├── 2.9.12_presence-ui-dashboards/
├── 2.9.13_documentation-completeness/
├── 2.9.14_documentation-consistency/
├── 2.9.15_analyst-persona-scenario/
├── 2.9.16_multi-persona-debate-scenario/
├── 2.9.17_philosophical-scenario-god-existence/
├── 2.9.18_meaning-of-life-scenario/
├── 2.9.19_freeze-boundary-construction/
├── 2.9.20_freeze-enforcement-simulation/
├── 2.9.21_freeze-violation-detection/
└── INDEX.md
```

#### 3. SUTARTI: Distributed Runtime System (20+ files)
**Pattern**: `sutarti.*` → Organized by subsystem (engine, cluster, ir, scena, persona, security, registry)

**Folder Structure**:
```
SUTARTI_distributed-runtime/
├── engine/
│   ├── communication/
│   ├── execution/
│   ├── distributed-service/
│   ├── registry/
│   ├── safety/
│   └── verification/
├── cluster/
├── ir/
├── scena/
├── persona/
├── security/
├── registry/
├── tool-and-memory/
├── final-regression/
├── governance-elevation/
└── INDEX.md
```

#### 4. PERSONA: Capability & Routing (3 files)
```
PERSONA_capability-routing/
├── capability-resolution-engine/
├── routing-contract/
├── safety-semantic-enforcement/
└── verification-golden-dark-fastlane/
```

#### 5. B3: Observability Milestone (5 files)
```
B3_observability-milestone/
├── M1_unified-design/
├── M2_unified-implementation/
├── M3_unified-implementation/
├── M4_tests-docs/
├── M5_trace-viewer-fixes/
└── INDEX.md
```

#### 6. VERIFICATION & COMPLIANCE (3+ files)
```
VERIFICATION_safety-compliance/
├── c-refactor-semantic-renaming/
├── c-safety-semantic-enforcement/
└── c-verification-golden-dark-fastlane/
```

#### 7. COMPILER & REGRESSION (4 files)
```
COMPILER_regeneration/
├── ca-language-definition/
└── cb-compiler-regeneration/

REGRESSION_concerns/
├── ci-forward-concerns/
└── detected-concerns-todo/
```

#### 8. RELEASE & MISC
```
RELEASE-V1.0_path/
└── remaining-post-x/

general-misc/
├── runtime-system-audit/
├── documentation-needs/
└── (other one-off items)
```

### Action Plan for conversation_history

1. **Create root-level INDEX.md** - Master guide with links to all series
2. **Create BRANCH-0_core-runtime/** folder with 12 subfolders for each task series
3. **Create CIET-2.9_cognition-engine-integration-tests/** with 21 tranche subfolders
4. **Create SUTARTI_distributed-runtime/** with 8 subsystem folders
5. **Create 5 more series folders** (PERSONA, B3, VERIFICATION, COMPILER, RELEASE)
6. **Create general-misc/** for one-off files
7. **Move all 255 files** to appropriate series/tranche folder
8. **Update .gitignore** to ignore any stray files in conversation_history root

---

## 🚀 Implementation Steps (Complete)

### Phase 1A: Create Root-Level Folder Structure
```bash
# Create docs organization
mkdir -p docs/{audits,phases,deliverables,design,diffs}/BATCH-G/{G.1,G.2,G.4,G.5,G.6}
mkdir -p docs/{audits,phases,deliverables,design,diffs}/CEIT/{2.7.1,2.8.5.4,2.8.10}
mkdir -p docs/phases/PHASE-{1,4,4B,5,6,7,8B}/{8B.2,8B.5,8B.6,8B.7,8B.8,8B.9,8B.10}
mkdir -p docs/{deliverables,design}/distributed-consistency
mkdir -p docs/{deliverables,design}/slo-stability
mkdir -p docs/{deliverables,design}/release-management
mkdir -p docs/references/{cli,outputs/regression-outputs,trees,audit}
mkdir -p docs/diffs/{PHASE-4,PHASE-5,PHASE-5B,PHASE-6,PHASE-8B,specs}

# Create scripts organization
mkdir -p scripts/{debug,analysis,testing,audit}

# Create tests organization
mkdir -p tests/results/{CEIT/{2.9.23,2.9.25},CIET/2.10.1,latest,schema-inventory}
```

### Phase 1B: Create conversation_history Folder Structure
```bash
# Create main series folders
mkdir -p conversation_history/{BRANCH-0_core-runtime,CIET-2.9_cognition-engine-integration-tests,SUTARTI_distributed-runtime}
mkdir -p conversation_history/{PERSONA_capability-routing,B3_observability-milestone,VERIFICATION_safety-compliance}
mkdir -p conversation_history/{COMPILER_regeneration,RELEASE-V1.0_path,general-misc}

# Create BRANCH-0 subfolders
mkdir -p conversation_history/BRANCH-0_core-runtime/{X0-initial-tasks,X5.5_orchestration-layer/{BASE,C20-C29}}
mkdir -p conversation_history/BRANCH-0_core-runtime/{X6_ingestion-discovery/X6.0-X6.9,X7_compatibility-layer/X7-X7.2}
mkdir -p conversation_history/BRANCH-0_core-runtime/{X8_canonicalization-governance/{X8.8-5,X8.9-X8.18,second-pass-audit}}
mkdir -p conversation_history/BRANCH-0_core-runtime/{XM_meta-phases/{mvp-validation,readiness-lockdown}}
mkdir -p conversation_history/BRANCH-0_core-runtime/{X10_ecosystem-expansion/{X10-X10.8,X10n-advanced,provider-registry,persona-bundles}}
mkdir -p conversation_history/BRANCH-0_core-runtime/{X10_ecosystem-expansion/{scena-library,cli-extensions,lsp-server,docs-site,example-gallery,onboarding}}
mkdir -p conversation_history/BRANCH-0_core-runtime/{X11-X13_misc,agent-publishing,context-bundles,blueprints,developer-experience}
mkdir -p conversation_history/BRANCH-0_core-runtime/{ecosystem-expansion,provider-gateway,runtime-systems,scena-framework,agent-bundle-publishing}

# Create CIET-2.9 subfolders
mkdir -p conversation_history/CIET-2.9_cognition-engine-integration-tests/{2.9.{1..21}_*}

# Create SUTARTI subfolders
mkdir -p conversation_history/SUTARTI_distributed-runtime/{engine/{communication,execution,distributed-service,registry,safety,verification},cluster,ir,scena,persona,security,registry}

# Create other series folders
mkdir -p conversation_history/PERSONA_capability-routing/{capability-resolution-engine,routing-contract,safety-semantic-enforcement,verification-golden-dark-fastlane}
mkdir -p conversation_history/B3_observability-milestone/{M1_unified-design,M2_unified-implementation,M3_unified-implementation,M4_tests-docs,M5_trace-viewer-fixes}
mkdir -p conversation_history/VERIFICATION_safety-compliance/{c-refactor-semantic-renaming,c-safety-semantic-enforcement,c-verification-golden-dark-fastlane}
mkdir -p conversation_history/COMPILER_regeneration/{ca-language-definition,cb-compiler-regeneration}
mkdir -p conversation_history/REGRESSION_concerns/{ci-forward-concerns,detected-concerns-todo}
mkdir -p conversation_history/RELEASE-V1.0_path/remaining-post-x
mkdir -p conversation_history/general-misc/{runtime-system-audit,documentation-needs}
```

### Phase 2: Move Root-Level .md Files to docs/
(Moving all non-conversation files from root)

1. Move BATCH-G.* files to `docs/audits/BATCH-G/` subdirectories
2. Move CEIT/CIET.* files to `docs/audits/CEIT/` or keep CIET-2.9 in conversation_history
3. Move PHASE-8B.* files to `docs/phases/PHASE-8B/` subdirectories
4. Move other PHASE-* files to respective `docs/phases/PHASE-N/`
5. Move HITL-3-BATCH-F-* files to `docs/phases/HITL-3-BATCH-F/` or `conversation_history/HITL/BATCH-F/`
6. Move HITL-3-BATCH-G-* files to `conversation_history/HITL/BATCH-G/`
7. Move DISTRIBUTED_CONSISTENCY_* to `docs/deliverables/distributed-consistency/`
8. Move SLO_* to `docs/deliverables/slo-stability/`
9. Move RELEASE_MANIFEST_* to `docs/deliverables/release-management/`
10. Move other delivery/design docs to appropriate `docs/` folders
11. Move all .py scripts to `scripts/debug/`, `scripts/analysis/`, `scripts/testing/`
12. Move .sh scripts to `scripts/audit/`
13. Move test result .json files to `tests/results/` subdirectories
14. Move .txt help/reference files to `docs/references/` subdirectories

### Phase 3: Reorganize conversation_history (255+ files)
Moving from root into organized series folders (PRESERVE ALL FILES):

1. **BRANCH-0 files**: Move all `2026-03-*` through `2026-05-*` branch-0 files into appropriate X0, X5.5, X6, X7, X8, XM, X10, X11-X13, and feature-specific folders
2. **CIET-2.9 files**: Move all CIET-2.9.* files into `CIET-2.9_cognition-engine-integration-tests/` with tranche-specific subfolders
3. **SUTARTI files**: Move all `sutarti.*` files into `SUTARTI_distributed-runtime/` with subsystem-specific folders
4. **PERSONA files**: Move all `persona.*` files to `PERSONA_capability-routing/`
5. **B3 files**: Move all `b3-*` files to `B3_observability-milestone/`
6. **VERIFICATION files**: Move all `c.*` verification files to `VERIFICATION_safety-compliance/`
7. **COMPILER files**: Move all `ca-*` and `cb-*` files to `COMPILER_regeneration/`
8. **REGRESSION files**: Move all `ci_*` files to `REGRESSION_concerns/`
9. **RELEASE files**: Move `release-v1.0-*` to `RELEASE-V1.0_path/`
10. **MISC files**: Move remaining one-off files (runtime-system-audit.md, documentation needs.md, etc.) to `general-misc/`

### Phase 4: Create Index Files & Navigation
- `docs/INDEX.md` - Master documentation index with links to all sections
- `docs/audits/INDEX.md` - Audit overview by batch/series
- `docs/phases/INDEX.md` - Phase overview with links
- `docs/design/INDEX.md` - Design documentation index
- `docs/deliverables/INDEX.md` - Feature deliverables index
- `docs/references/INDEX.md` - Reference materials index
- `conversation_history/INDEX.md` - Master conversation history index (255+ files by series)
- `conversation_history/BRANCH-0_core-runtime/INDEX.md` - Branch-0 sessions by task series
- `conversation_history/CIET-2.9_cognition-engine-integration-tests/INDEX.md` - Tranche directory
- Similar INDEX.md files for other series
- `scripts/README.md` - Script descriptions and usage
- `tests/results/INDEX.md` - Test result metadata and archive instructions

### Phase 5: Update .gitignore
Add patterns for organized structure:
```
# Temporary test artifacts
tests/results/archive/
conversation_history/.DS_Store
docs/.DS_Store

# Keep all .md and .json files (no deletions)
```

### Phase 6: Create Summary/Navigation Files
- Update root `README.md` with link to `docs/INDEX.md` and `conversation_history/INDEX.md`
- Create `PROJECT_STRUCTURE.md` in root (explaining the new layout)
- Create `ROADMAP.md` linking to all phase deliverables
- Create `DOCUMENTATION_GUIDE.md` (how to navigate the documentation)

---

## ⚠️ Files Requiring Attention

**Keep in Root (Don't Move):**
- README.md
- CONTRIBUTING.md
- CHANGELOG.md (also copy to docs/)
- All config files (*.yaml, *.yml, Caddyfile, requirements.txt, docker-compose.yml)
- .code-workspace file

**Move to docs/:**
- All batch/audit reports (BATCH-G.*, CEIT.*, etc.)
- All phase completion reports
- All design/architecture docs
- All diffs and specifications

**Move to conversation_history series folders:**
- All 255 loose .md files organized by branch/tranche/series
- PRESERVE ALL FILES - NO DELETIONS

**Move to scripts/:**
- All debug_*.py files
- All analysis scripts
- All test utility scripts
- Shell scripts

**Move to tests/results/:**
- All .json test output files (test-all-output.json, test-verbose.json, etc.)
- Organized by test suite and date

**⚠️ NO DELETIONS:** Every file is preserved and organized for better navigation

---

## 📋 Approval Checklist

- [ ] Review folder structure for docs/
- [ ] Review folder structure for conversation_history/
- [ ] Review folder structure for scripts/ and tests/
- [ ] Confirm all file categorizations (NO deletions)
- [ ] Approve branch/tranche/series naming scheme
- [ ] Ready for implementation

---

**Next Steps**: 
1. Confirm you approve this revised structure
2. I'll execute the moves and create index files  
3. Update README and create navigation documents
4. Final verification before commit
