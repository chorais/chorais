# Project Structure Guide

Complete guide to the reorganized Chorais project structure after cleanup.

## Overview

The Chorais project is now organized into five main areas:

1. **docs/** — Documentation (798 files)
2. **conversation_history/** — Session logs (429 files)
3. **scripts/** — Utilities (55 files)
4. **tests/results/** — Test outputs (7 files)
5. **Root** — Configuration and primary docs (README, CHANGELOG, config files)

**Total Organized Files:** ~1,300 documentation, test, and utility files

---

## Root Directory

**Configuration and Primary Documentation**

```
chorais/
├── README.md                          # Project overview
├── CONTRIBUTING.md                    # Contribution guidelines
├── CHANGELOG.md                       # Version history
├── requirements.txt                   # Python dependencies
├── chorais.yaml                       # Project configuration
├── docker-compose.yml                 # Docker setup
├── Caddyfile                          # Caddyfile configuration
├── chorais.code-workspace             # VS Code workspace
└── PROJECT_CLEANUP_PLAN_REVISED.md   # Reorganization plan (temporary)
```

**Note:** Primary documentation and configuration remain at root for easy access.

---

## docs/ — Project Documentation

**Purpose:** All structured documentation for architecture, design, phases, and deliverables.

**Structure:**

```
docs/
├── INDEX.md                  # Master documentation index
├── audits/                   # Audit reports and validation
│   ├── BATCH-G/             # BATCH-G audit phases (G.1, G.2, G.4, G.5, G.6)
│   └── CEIT/                # CEIT test audits (2.7.1, 2.8.5.4, 2.8.10)
├── phases/                  # Phase deliverables and completion reports
│   ├── PHASE-1/
│   ├── PHASE-4/
│   ├── PHASE-4B/
│   ├── PHASE-5/
│   ├── PHASE-6/
│   ├── PHASE-7/
│   └── PHASE-8B/            # Backend systems implementation (8B.2-8B.10)
├── deliverables/            # Feature deliverables
│   ├── cli-integration/     # CLI wrapper and integration
│   ├── distributed-consistency/  # Distributed state management
│   ├── release-management/  # Release planning and manifests
│   ├── slo-stability/       # Service level objectives
│   └── misc-features/       # Other feature deliverables
├── design/                  # Architecture and design documentation
│   ├── architecture/        # System architecture
│   ├── error-handling/      # Error handling frameworks
│   ├── https-implementation/  # HTTPS/TLS support
│   ├── provider-integration/  # Provider integration design
│   ├── scena-execution/     # Scena language execution
│   ├── semver-compatibility/  # Version compatibility
│   ├── phase-4/             # Phase 4 design
│   ├── blockers/            # Known blockers
│   ├── drift-detection/     # Drift detection framework
│   └── observability/       # Observability and monitoring
├── diffs/                   # Unified diffs and specifications
│   ├── PHASE-4/
│   ├── PHASE-5/
│   ├── PHASE-5B/
│   ├── PHASE-6/
│   ├── PHASE-8B/
│   └── specs/               # Language and protocol specifications
└── references/              # Reference materials
    ├── cli/                 # CLI help files (chorais, chord, sutarti)
    ├── outputs/             # Example outputs and regression baselines
    ├── trees/               # Project structure snapshots
    └── audit/               # Audit run logs and trails
```

**Key Files by Category:**

| Category | Key Files | Purpose |
|----------|-----------|---------|
| Audits | BATCH-G validation reports | Quality assurance |
| Phases | Completion reports, deliverables | Phase tracking |
| Deliverables | Implementation summaries | Feature delivery |
| Design | Architecture docs, design decisions | Design rationale |
| Diffs | Unified diffs, EBNF changes | Change tracking |
| References | CLI help, examples, snapshots | Quick reference |

See [docs/INDEX.md](docs/INDEX.md) for detailed documentation index.

---

## conversation_history/ — Session Logs

**Purpose:** Organized conversation history and session logs grouped by series, branch, and component.

**Structure:**

```
conversation_history/
├── INDEX.md                              # Master session index
├── BRANCH-0_core-runtime/                # Core runtime development (208 files)
│   ├── INDEX.md
│   ├── X0-initial-tasks/                 # X.0-X.2 EBNF/IR work
│   ├── X5.5_orchestration-layer/         # Orchestration tasks
│   ├── X6_ingestion-discovery/           # Ingestion and discovery
│   ├── X7_compatibility-layer/           # Compatibility work
│   ├── X8_canonicalization-governance/   # Canonicalization phases
│   ├── X10_ecosystem-expansion/          # Ecosystem features
│   ├── XM_meta-phases/                   # MVP validation, readiness
│   ├── X11-X13_misc/                     # Later tasks
│   └── [Feature folders]                 # agent-publishing, blueprints, etc.
├── CIET-2.10/                            # CIET 2.10 (121 files)
├── CIET-2.9_cognition-engine-integration-tests/  # CIET 2.9 (55 files)
│   ├── INDEX.md
│   ├── 2.9.1_persona-cognition-runtime-pipeline/
│   ├── 2.9.2_multi-persona-orchestration/
│   ├── ... (through 2.9.21)
│   └── 2.9.21_freeze-violation-detection/
├── HITL-2_initial-integration/           # HITL initial (2 files)
├── HITL/                                 # HITL batches (38 files)
│   ├── BATCH-F/                          # Phase implementations
│   └── BATCH-G/                          # Extended validation
├── RC-Journey/                           # Release candidate (1 file)
├── REGRESSION_concerns/                  # Regression tracking (2 files)
├── RELEASE-V1.0_path/                    # Release planning (1 file)
├── general-misc/                         # Miscellaneous (1 file)
├── B3_observability-milestone/           # [Placeholder] B3 milestones
├── COMPILER_regeneration/                # [Placeholder] Compiler work
├── PERSONA_capability-routing/           # [Placeholder] Persona routing
├── SUTARTI_distributed-runtime/          # [Placeholder] Distributed runtime
└── VERIFICATION_safety-compliance/       # [Placeholder] Safety verification
```

**Status Legend:**
- ✅ **Active:** Contains session logs
- 📋 **Planned:** Placeholder for future sessions

**Active Series Summary:**

| Series | Files | Purpose |
|--------|-------|---------|
| BRANCH-0_core-runtime | 208 | Core development X.0-X.13+ |
| CIET-2.10 | 121 | Latest CIET test suite |
| CIET-2.9 | 55 | CIET 2.9 with 21 tranches |
| HITL | 38 | Human-in-loop sessions |
| Others | 8 | RC, regression, release planning |

See [conversation_history/INDEX.md](conversation_history/INDEX.md) for detailed series index.

---

## scripts/ — Utility Scripts

**Purpose:** Debug, analysis, test, and audit utilities.

**Structure:**

```
scripts/
├── README.md          # Scripts index and usage guide
├── debug/             # AST, context, parsing debug utilities (8 files)
├── analysis/          # Test analysis, quality audit tools (6 files)
├── testing/           # Unit test infrastructure (7 files)
└── audit/             # CLI compliance verification (2 files)
```

**File Types:**
- Python utilities (.py): 21 files
- Shell scripts (.sh): 2 files

See [scripts/README.md](scripts/README.md) for detailed scripts index.

---

## tests/results/ — Test Outputs

**Purpose:** Test execution results and metrics.

**Structure:**

```
tests/results/
├── INDEX.md           # Test results index
├── CEIT/              # Cognition Engine Integration Tests results
│   ├── 2.9.23/
│   └── 2.9.25/
├── CIET/              # Extended integration test results
│   └── 2.10.1/
├── latest/            # Current test run results
└── schema-inventory/  # Schema specification inventory
```

**Result Files:**
- JSON test outputs and metrics
- Determinism reports
- Schema inventories

See [tests/results/INDEX.md](tests/results/INDEX.md) for test results details.

---

## Source Code Directories (Unchanged)

The following source code directories remain untouched and organized as before:

```
chorais/              # Main Chorais runtime
chord/                # Chord protocol implementation
cognition/            # Cognition engine
sutarti/              # Distributed runtime system
```

These directories contain the active application code and are NOT reorganized.

---

## Navigation Guide

### Quick Links

1. **Documentation Overview** → [docs/INDEX.md](docs/INDEX.md)
2. **Session Logs Overview** → [conversation_history/INDEX.md](conversation_history/INDEX.md)
3. **Scripts Guide** → [scripts/README.md](scripts/README.md)
4. **Test Results** → [tests/results/INDEX.md](tests/results/INDEX.md)
5. **Project Plan** → [PROJECT_CLEANUP_PLAN_REVISED.md](PROJECT_CLEANUP_PLAN_REVISED.md)

### Finding Things

**Looking for Phase 8B documentation?**
→ [docs/phases/PHASE-8B/](docs/phases/PHASE-8B/)

**Looking for CIET 2.9 tranche 5 sessions?**
→ [conversation_history/CIET-2.9_cognition-engine-integration-tests/2.9.5_distributed-cognition/](conversation_history/CIET-2.9_cognition-engine-integration-tests/2.9.5_distributed-cognition/)

**Looking for BRANCH-0 X.5.5 orchestration logs?**
→ [conversation_history/BRANCH-0_core-runtime/X5.5_orchestration-layer/](conversation_history/BRANCH-0_core-runtime/X5.5_orchestration-layer/)

**Looking for distributed consistency deliverables?**
→ [docs/deliverables/distributed-consistency/](docs/deliverables/distributed-consistency/)

---

## File Statistics

| Area | Files | Type |
|------|-------|------|
| docs/ | 798 | Documentation |
| conversation_history/ | 429 | Session logs |
| scripts/ | 55 | Utilities |
| tests/results/ | 7 | Test outputs |
| Root | 8 | Config & primary docs |
| **Total** | **1,297** | Mixed |

---

## Organization Principles

1. **By Series/Branch:** Files grouped into logical series (BRANCH-0, CIET-2.9, etc.)
2. **By Phase/Component:** Further organized by development phase or component
3. **By Type:** Similar documents grouped (audits together, phases together, etc.)
4. **Hierarchical:** Allows both broad browsing and specific file location
5. **Index Files:** INDEX.md at each level for navigation

---

## Git Tracking

- All folders (including empty placeholders) tracked via `.gitkeep` files
- Enables clean directory structure committed to git
- Future content can be added to placeholder folders

---

## Next Steps

1. Review documentation in [docs/INDEX.md](docs/INDEX.md)
2. Explore session logs in [conversation_history/INDEX.md](conversation_history/INDEX.md)
3. Check out scripts in [scripts/README.md](scripts/README.md)
4. Refer to detailed phase/deliverable docs as needed

See [README.md](README.md) for project overview.
