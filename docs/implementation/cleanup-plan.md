# Project Cleanup & Organization Plan (REVISED - WITH CONVERSATION_HISTORY)

## Executive Summary
Your project has accumulated ~140 files in the root directory plus 255+ loose files in `conversation_history/`. This revised plan organizes **documentation, test files, and session logs only** into a clean folder structure suitable for GitHub publication, leveraging existing directory infrastructure and grouping files by branch/tranche/series name for better discoverability.

**Key Principles:**
- ✅ **NO FILES DELETED** - only moved or organized
- ✅ **SAFETY FIRST** - Only touches documentation, markdown, test files, and conversation logs
- ✅ **NO RUNTIME CODE REORGANIZED** - All Python/core application files in `chorais/`, `chord/`, `cognition/`, `sutarti/` remain untouched
- ✅ **Preserve existing structure** - `docs/`, `fugue_docs/`, `archive/`, `conversation_history/`, source directories all preserved
- ✅ **Group by series** - Documentation files grouped into logical series folders
- ✅ **Extend conversation_history** - Add subdirectories for each session series/branch/tranche
- ✅ **Standardized naming** - Folder pattern: `SERIES_descriptive-name/` for easy recognition

---

## 📊 Current Directory Landscape

**Existing directories in root:**
- ✅ `docs/` - Well-organized documentation (26 subdirectories)
- ✅ `conversation_history/` - Session logs already has CIET-2.10/, HITL/, RC-Journey/ (WILL EXTEND)
- ✅ `fugue_docs/` - Fugue-specific docs
- ✅ `archive/` - Legacy/old content archive
- ✅ `chorais/`, `chord/`, `cognition/`, `sutarti/` - **Source code directories (UNTOUCHED)**

**Root-level files to organize:** ~140 files
- ✅ Documentation files (markdown, text references)
- ✅ Test output JSON files
- ✅ Shell scripts for testing/auditing
- ✅ Debug/analysis Python utilities (NOT core runtime code)

**Conversation_history loose files:** 255+ session log files

**❌ NEVER TOUCHED (Source Code):**
- `chorais/` - Core runtime application
- `chord/` - Chord components
- `cognition/` - Cognition engine
- `sutarti/` - Distributed runtime
- Any Python files that are part of active application code

---

## 📁 Proposed Complete Folder Structure

### Root Level (KEEP - 8 files)
- README.md
- CONTRIBUTING.md
- CHANGELOG.md (copy to docs too)
- chorais.yaml
- docker-compose.yml
- requirements.txt
- Caddyfile
- chorais.code-workspace

### docs/ (REORGANIZE - Expand existing)
```
docs/
├── INDEX.md (master documentation index)
├── audits/
│   ├── INDEX.md
│   ├── BATCH-G/
│   │   ├── G.1/
│   │   ├── G.2/
│   │   ├── G.4/
│   │   ├── G.5/
│   │   └── G.6/
│   └── CEIT/
│       ├── 2.7.1/
│       ├── 2.8.5.4/
│       └── 2.8.10/
├── phases/
│   ├── INDEX.md
│   ├── PHASE-1/
│   ├── PHASE-4/
│   ├── PHASE-4B/
│   ├── PHASE-5/
│   ├── PHASE-6/
│   ├── PHASE-7/
│   └── PHASE-8B/
│       ├── 8B.2/
│       ├── 8B.5/
│       ├── 8B.6/
│       ├── 8B.7/
│       ├── 8B.8/
│       ├── 8B.9/
│       └── 8B.10/
├── deliverables/
│   ├── INDEX.md
│   ├── cli-integration/
│   ├── distributed-consistency/
│   ├── release-management/
│   ├── slo-stability/
│   └── misc-features/
├── design/
│   ├── INDEX.md
│   ├── architecture/
│   ├── error-handling/
│   ├── https-implementation/
│   ├── provider-integration/
│   ├── scena-execution/
│   ├── semver-compatibility/
│   ├── phase-4/
│   ├── blockers/
│   └── drift-detection/
├── diffs/
│   ├── INDEX.md
│   ├── PHASE-4/
│   ├── PHASE-5/
│   ├── PHASE-5B/
│   ├── PHASE-6/
│   ├── PHASE-8B/
│   └── specs/
└── references/
    ├── cli/
    │   ├── INDEX.md
    │   ├── chorais-help.txt
    │   ├── chord-help.txt
    │   └── sutarti-help.txt
    ├── outputs/
    │   └── regression-outputs/
    ├── trees/
    │   ├── current-tree.txt
    │   ├── chorais-current-tree.txt
    │   └── chorais-docs-tree.txt
    └── audit/
        └── phase-8B.6-audit-run.txt
```

### conversation_history/ (MAJOR EXPANSION - 255+ files organized by series)
```
conversation_history/
├── INDEX.md (master index of all 255+ sessions)
├── BRANCH-0_core-runtime/
│   ├── INDEX.md
│   ├── X0-initial-tasks/
│   │   ├── X.1-x2-ebnf-ir/
│   │   ├── X.3-x5-runtime-foundations/
│   │   └── X.6-x8-runtime-integration/
│   ├── X5.5_orchestration-layer/
│   │   ├── BASE/
│   │   └── C20-C29/
│   ├── X6_ingestion-discovery/
│   │   └── X6.0-X6.9/
│   ├── X7_compatibility-layer/
│   │   └── X7-X7.2/
│   ├── X8_canonicalization-governance/
│   │   ├── X8.8-5/
│   │   ├── X8.9-X8.18/
│   │   └── second-pass-audit/
│   ├── XM_meta-phases/
│   ├── X10_ecosystem-expansion/
│   ├── X11-X13_misc/
│   ├── agent-publishing/
│   ├── context-bundles/
│   ├── blueprints/
│   ├── developer-experience/
│   ├── ecosystem-expansion/
│   ├── provider-gateway/
│   ├── runtime-systems/
│   ├── scena-framework/
│   └── agent-bundle-publishing/
├── CIET-2.9_cognition-engine-integration-tests/
│   ├── INDEX.md
│   ├── README.md
│   ├── CIET-2.9-Final-Report.md
│   ├── CIET-2.9-TRANCHE-INDEX.md
│   ├── 2.9.1_persona-cognition-runtime-pipeline/
│   ├── 2.9.2_multi-persona-orchestration/
│   ├── 2.9.3_memory-multi-turn-reasoning/
│   ├── ... (2.9.4 through 2.9.21)
│   └── 2.9.21_freeze-violation-detection/
├── SUTARTI_distributed-runtime/
│   ├── INDEX.md
│   ├── engine/
│   │   ├── communication/
│   │   ├── execution/
│   │   ├── distributed-service/
│   │   ├── registry/
│   │   ├── safety/
│   │   └── verification/
│   ├── cluster/
│   ├── ir/
│   ├── scena/
│   ├── persona/
│   ├── security/
│   ├── registry/
│   ├── tool-and-memory/
│   ├── final-regression/
│   └── governance-elevation/
├── PERSONA_capability-routing/
│   ├── capability-resolution-engine/
│   ├── routing-contract/
│   ├── safety-semantic-enforcement/
│   └── verification-golden-dark-fastlane/
├── B3_observability-milestone/
│   ├── M1_unified-design/
│   ├── M2_unified-implementation/
│   ├── M3_unified-implementation/
│   ├── M4_tests-docs/
│   ├── M5_trace-viewer-fixes/
│   └── INDEX.md
├── VERIFICATION_safety-compliance/
│   ├── c-refactor-semantic-renaming/
│   ├── c-safety-semantic-enforcement/
│   └── c-verification-golden-dark-fastlane/
├── COMPILER_regeneration/
│   ├── ca-language-definition/
│   └── cb-compiler-regeneration/
├── REGRESSION_concerns/
│   ├── ci-forward-concerns/
│   └── detected-concerns-todo/
├── RELEASE-V1.0_path/
│   └── remaining-post-x/
├── general-misc/
│   ├── runtime-system-audit/
│   ├── documentation-needs/
│   └── (other one-off docs)
├── CIET-2.10/ (already exists - PRESERVE)
├── HITL/ (already exists - EXTEND with BATCH-F, BATCH-G)
│   ├── BATCH-F/
│   ├── BATCH-G/
│   └── (existing files)
└── RC-Journey/ (already exists - PRESERVE)
```

### scripts/ (NEW - Test/Debug Utilities Only)
```
scripts/
├── README.md (index of test/debug utilities - NOT runtime code)
├── debug/ (Debug utilities for testing)
│   ├── debug_ast.py
│   ├── debug_ast_qualifier.py
│   ├── debug_context.py
│   ├── debug_extraction.py
│   ├── debug_invocation_location.py
│   ├── debug_parse_tree.py
│   ├── debug_scena_keys.py
│   ├── debug_text.py
│   └── README.md
├── analysis/ (Analysis tools for test results)
│   ├── analyze_test_results.py
│   ├── compare_grammars.py
│   ├── ciet_2_9_23_test_quality_auditor.py
│   ├── drift-locator.py
│   ├── freeze_violation_detection_harness.py
│   ├── phase2_analysis.py
│   └── README.md
├── testing/ (Unit test files)
│   ├── test_ciet_2_10_1_3_determinism.py
│   ├── test_ciet_2_10_3_execution.py
│   ├── test_ciet_2_10_4_execution.py
│   ├── test_ciet_2_10_5_execution.py
│   ├── test_ciet_2_10_6_execution.py
│   ├── test_ciet_2_10_7_execution.py
│   ├── test_parser_debug.py
│   └── README.md
└── audit/ (Test/audit scripts)
    ├── run_cli_natos.sh
    ├── run_cli_natos_audit.sh
    └── README.md
```
**NOTE:** All files in `scripts/` are test/debug utilities, NOT part of the runtime application.

### tests/results/ (NEW)
```
tests/
└── results/
    ├── INDEX.md
    ├── CEIT/
    │   ├── 2.9.23/
    │   └── 2.9.25/
    ├── CIET/
    │   └── 2.10.1/
    ├── latest/
    │   ├── test-all-output.json
    │   ├── test-normal.json
    │   ├── test-verbose.json
    │   └── manifest.json
    └── schema-inventory/
        └── SCHEMA_INVENTORY.json
```

---

## 📋 File Inventory Summary by Destination

| Category | Files | Target Location | Type |
|----------|-------|-----------------|------|
| BATCH-G (G.1-G.6) | 17 | `docs/audits/BATCH-G/` | Markdown docs |
| PHASE-8B (8B.2-8B.10) | 20 | `docs/phases/PHASE-8B/` | Markdown docs |
| CEIT/CIET | 9 | `docs/audits/CEIT/` | Markdown docs |
| HITL-3 (Batch F/G) | 21 | `conversation_history/HITL/` | Session logs |
| Distributed Consistency | 6 | `docs/deliverables/distributed-consistency/` | Markdown docs |
| SLO & Stability | 4 | `docs/deliverables/slo-stability/` | Markdown docs |
| Release Management | 3 | `docs/deliverables/release-management/` | Markdown docs |
| Other Deliverables | 7 | `docs/deliverables/misc/` | Markdown docs |
| Design & Architecture | 8 | `docs/design/` (by topic) | Markdown docs |
| Phase Docs (1,4,4B,7) | 5 | `docs/phases/` (by phase) | Markdown docs |
| Diffs & Specs | 5 | `docs/diffs/` + `docs/specs/` | Markdown docs |
| Test Results | 7 | `tests/results/` (by suite) | JSON files |
| Debug Scripts | 8 | `scripts/debug/` | Test utilities |
| Analysis Scripts | 6 | `scripts/analysis/` | Test utilities |
| Test Utility Scripts | 7 | `scripts/testing/` | Unit test files |
| Shell/Audit Scripts | 2 | `scripts/audit/` | Shell scripts |
| CLI References | 9 | `docs/references/` (by type) | Text files |
| Config Files | 5 | Keep in root | Configuration |
| Primary Docs | 3 | Keep in root | Markdown docs |
| **conversation_history loose files** | **255+** | **Organized by series** | **Session logs** |
| **✅ SOURCE CODE** | **All** | **Unchanged** | **Untouched** |

---

## 📝 Conversation History Series Detail Map

| Series Name | Pattern | Files | Target Folder | Notes |
|-------------|---------|-------|----------------|-------|
| BRANCH-0 Core Runtime | `2026-*branch-0-task-*` | 120+ | `BRANCH-0_core-runtime/` | Main development path through X.0-X.10 |
| CIET 2.9 Integration Tests | `CIET-2.9.*` | 25+ | `CIET-2.9_cognition-engine-integration-tests/` | 21 tranches + audits |
| SUTARTI Distributed Runtime | `sutarti.*` | 20+ | `SUTARTI_distributed-runtime/` | Engine, cluster, IR, scena, persona subsystems |
| PERSONA Capability/Routing | `persona.*` | 3 | `PERSONA_capability-routing/` | Capability resolution, routing contracts |
| B3 Observability Milestone | `b3-m*` | 5 | `B3_observability-milestone/` | M1-M5 milestones |
| Verification & Safety | `c.* / c[a-c]*` | 5+ | `VERIFICATION_safety-compliance/` | Semantic enforcement, verification contracts |
| Compiler & Regression | `ca/cb/ci_*` | 5+ | `COMPILER_regeneration/` + `REGRESSION_concerns/` | Language definition, compiler, forward concerns |
| Release v1.0 Path | `release-v1.0-*` | 2 | `RELEASE-V1.0_path/` | Release planning |
| General Misc | Other .md files | 10+ | `general-misc/` | One-off items, audits, documentation needs |
| **CIET-2.10** | Organized | Existing | `CIET-2.10/` | PRESERVE |
| **HITL** | Organized | Existing | `HITL/` | EXTEND with BATCH-F, BATCH-G folders |
| **RC-Journey** | Organized | Existing | `RC-Journey/` | PRESERVE |

---

## � SAFETY CONSTRAINTS (CRITICAL)

**This cleanup touches ONLY:**
- ✅ Markdown documentation files (*.md)
- ✅ Text reference files (*.txt) that are documentation
- ✅ Test output JSON files in root
- ✅ Test utility Python files (test_*.py, debug_*.py, analyze_*.py, harness files)
- ✅ Shell scripts for testing/auditing (*.sh)
- ✅ Conversation history session log files (from conversation_history/)

**This cleanup does NOT touch:**
- ❌ `chorais/` source directory
- ❌ `chord/` source directory
- ❌ `cognition/` source directory
- ❌ `sutarti/` source directory
- ❌ Any Python files that are part of active application code
- ❌ Any runtime/engine/core application modules
- ❌ Configuration of tests themselves (test files stay organized but not relocated if they're part of source)

**Verification:** Before executing any moves, we will scan and validate that no active source code is being reorganized.

---

## �🚀 Implementation Steps (MASTER PLAN)

### Phase 1A: Create docs/ Folder Structure
```bash
# Audit folders
mkdir -p docs/audits/BATCH-G/{G.1,G.2,G.4,G.5,G.6}
mkdir -p docs/audits/CEIT/{2.7.1,2.8.5.4,2.8.10}

# Phase folders
mkdir -p docs/phases/PHASE-{1,4,4B,5,6,7}
mkdir -p docs/phases/PHASE-8B/{8B.2,8B.5,8B.6,8B.7,8B.8,8B.9,8B.10}

# Deliverable folders
mkdir -p docs/deliverables/{cli-integration,distributed-consistency,release-management,slo-stability,misc-features}

# Design folders
mkdir -p docs/design/{architecture,error-handling,https-implementation,provider-integration,scena-execution,semver-compatibility,phase-4,blockers,drift-detection}

# Diff folders
mkdir -p docs/diffs/{PHASE-4,PHASE-5,PHASE-5B,PHASE-6,PHASE-8B,specs}

# Reference folders
mkdir -p docs/references/{cli,outputs/regression-outputs,trees,audit}
```

### Phase 1B: Create conversation_history/ Series Folders
```bash
# BRANCH-0 structure
mkdir -p conversation_history/BRANCH-0_core-runtime/{X0-initial-tasks/{X.1-x2-ebnf-ir,X.3-x5-runtime-foundations,X.6-x8-runtime-integration},X5.5_orchestration-layer/{BASE,C20-C29},X6_ingestion-discovery/X6.0-X6.9,X7_compatibility-layer/X7-X7.2,X8_canonicalization-governance/{X8.8-5,X8.9-X8.18,second-pass-audit},XM_meta-phases/{mvp-validation,readiness-lockdown},X10_ecosystem-expansion/{X10-X10.8,X10n-advanced,provider-registry,persona-bundles,scena-library,cli-extensions,lsp-server,docs-site,example-gallery,onboarding},X11-X13_misc,agent-publishing,context-bundles,blueprints,developer-experience,ecosystem-expansion,provider-gateway,runtime-systems,scena-framework,agent-bundle-publishing}

# CIET-2.9 structure (21 tranches)
for i in {1..21}; do mkdir -p "conversation_history/CIET-2.9_cognition-engine-integration-tests/2.9.${i}"_*; done

# SUTARTI structure
mkdir -p conversation_history/SUTARTI_distributed-runtime/{engine/{communication,execution,distributed-service,registry,safety,verification},cluster,ir,scena,persona,security,registry,tool-and-memory,final-regression,governance-elevation}

# Other series
mkdir -p conversation_history/PERSONA_capability-routing/{capability-resolution-engine,routing-contract,safety-semantic-enforcement,verification-golden-dark-fastlane}
mkdir -p conversation_history/B3_observability-milestone/{M1_unified-design,M2_unified-implementation,M3_unified-implementation,M4_tests-docs,M5_trace-viewer-fixes}
mkdir -p conversation_history/VERIFICATION_safety-compliance/{c-refactor-semantic-renaming,c-safety-semantic-enforcement,c-verification-golden-dark-fastlane}
mkdir -p conversation_history/COMPILER_regeneration/{ca-language-definition,cb-compiler-regeneration}
mkdir -p conversation_history/REGRESSION_concerns/{ci-forward-concerns,detected-concerns-todo}
mkdir -p conversation_history/RELEASE-V1.0_path/remaining-post-x
mkdir -p conversation_history/general-misc/{runtime-system-audit,documentation-needs}

# Extend HITL
mkdir -p conversation_history/HITL/{BATCH-F,BATCH-G}
```

### Phase 1C: Create scripts/ & tests/results/ Folders
```bash
mkdir -p scripts/{debug,analysis,testing,audit}
mkdir -p tests/results/{CEIT/{2.9.23,2.9.25},CIET/2.10.1,latest,schema-inventory}
```

### Phase 2: Move Root-Level .md Files to docs/
- Move BATCH-G.* files to `docs/audits/BATCH-G/` subdirectories
- Move PHASE-8B.* files to `docs/phases/PHASE-8B/` subdirectories
- Move other PHASE-* files to respective `docs/phases/PHASE-N/`
- Move DISTRIBUTED_CONSISTENCY_* to `docs/deliverables/distributed-consistency/`
- Move SLO_* to `docs/deliverables/slo-stability/`
- Move RELEASE_MANIFEST_* to `docs/deliverables/release-management/`
- Move other design/deliverable docs to appropriate `docs/` folders
- Move all .txt help/reference files to `docs/references/` subdirectories

### Phase 3: Move Root-Level Scripts & Tests
- Move all debug_*.py files to `scripts/debug/`
- Move analysis scripts to `scripts/analysis/`
- Move test utility scripts to `scripts/testing/`
- Move .sh scripts to `scripts/audit/`
- Move test result .json files to `tests/results/` subdirectories

### Phase 4: Reorganize conversation_history/ (255+ files)
Move from root into organized series folders (PRESERVE ALL FILES):

1. **BRANCH-0 files**: Move all `2026-03-*` through `2026-05-*` branch-0 files into appropriate X0, X5.5, X6, X7, X8, XM, X10, X11-X13, and feature-specific folders
2. **CIET-2.9 files**: Move all CIET-2.9.* files into `CIET-2.9_cognition-engine-integration-tests/` with tranche-specific subfolders
3. **SUTARTI files**: Move all `sutarti.*` files into `SUTARTI_distributed-runtime/` with subsystem-specific folders
4. **PERSONA files**: Move all `persona.*` files to `PERSONA_capability-routing/`
5. **B3 files**: Move all `b3-*` files to `B3_observability-milestone/`
6. **VERIFICATION files**: Move all `c.*` verification files to `VERIFICATION_safety-compliance/`
7. **COMPILER files**: Move all `ca-*` and `cb-*` files to `COMPILER_regeneration/`
8. **REGRESSION files**: Move all `ci_*` files to `REGRESSION_concerns/`
9. **RELEASE files**: Move `release-v1.0-*` to `RELEASE-V1.0_path/`
10. **MISC files**: Move remaining one-off files to `general-misc/`

### Phase 5: Create Index & Navigation Files
- `docs/INDEX.md` - Master documentation index
- `docs/audits/INDEX.md` - Audit overview
- `docs/phases/INDEX.md` - Phase overview
- `docs/design/INDEX.md` - Design documentation index
- `docs/deliverables/INDEX.md` - Feature deliverables index
- `docs/references/INDEX.md` - Reference materials index
- `conversation_history/INDEX.md` - Master conversation history index
- `conversation_history/BRANCH-0_core-runtime/INDEX.md` - Branch-0 sessions by task series
- `conversation_history/CIET-2.9_cognition-engine-integration-tests/INDEX.md` - Tranche directory
- Similar INDEX.md files for other series
- `scripts/README.md` - Script descriptions and usage
- `tests/results/INDEX.md` - Test result metadata

### Phase 6: Create Navigation & Summary Docs
- Update root `README.md` with links to `docs/INDEX.md` and `conversation_history/INDEX.md`
- Create `PROJECT_STRUCTURE.md` explaining the new layout
- Create `DOCUMENTATION_GUIDE.md` (how to navigate documentation)

### Phase 7: Update .gitignore
```bash
# Add patterns for organized structure
echo "# Temporary test artifacts
tests/results/archive/
conversation_history/.DS_Store
docs/.DS_Store" >> .gitignore
```

---

## ⚠️ Critical Notes

**Keep in Root (DO NOT MOVE):**
- README.md
- CONTRIBUTING.md
- CHANGELOG.md (also copy to docs/)
- All config files (*.yaml, *.yml, Caddyfile, requirements.txt, docker-compose.yml, .code-workspace)

**Existing Directories (PRESERVE):**
- `archive/` - Keep as-is
- `fugue_docs/` - Keep as-is
- `CIET-2.10/` - Keep existing structure
- `HITL/` - Extend with BATCH-F, BATCH-G only
- `RC-Journey/` - Keep as-is
- `chorais/` - **NEVER TOUCH** (runtime source code)
- `chord/` - **NEVER TOUCH** (runtime source code)
- `cognition/` - **NEVER TOUCH** (runtime source code)
- `sutarti/` - **NEVER TOUCH** (runtime source code)

**NO DELETIONS:** Every file is preserved and organized for better navigation and discoverability.

**NO RUNTIME CODE REORGANIZED:** Only documentation, test files, session logs, and debug utilities are moved. Active application code remains untouched.

---

## ✅ Approval & Next Steps

**Checklist:**
- [ ] Review folder structure for docs/, conversation_history/, scripts/, tests/results/
- [ ] Confirm all file categorizations
- [ ] Approve branch/tranche/series naming scheme
- [ ] Ready for Phase 1A (folder creation)
- [ ] Ready for Phase 2-7 (file moves)

**Ready to proceed?** Confirm and I'll execute the complete reorganization!
