# Documentation Guide

How to navigate and use the reorganized Chorais project documentation.

## Quick Reference

| What You're Looking For | Where to Go |
|--------------------------|-------------|
| Project overview | [README.md](README.md) |
| Complete file structure | [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) |
| All documentation | [docs/INDEX.md](docs/INDEX.md) |
| Session logs & conversations | [conversation_history/INDEX.md](conversation_history/INDEX.md) |
| Debug & utility scripts | [scripts/README.md](scripts/README.md) |
| Test results | [tests/results/INDEX.md](tests/results/INDEX.md) |

---

## Documentation Sections

### 📋 docs/ — Project Documentation

**798 files** organized by category and phase.

#### By Purpose

- **Getting Started** → [docs/design/architecture/](docs/design/architecture/) or [docs/phases/PHASE-1/](docs/phases/PHASE-1/)
- **Architecture & Design** → [docs/design/](docs/design/)
- **Implementation Details** → [docs/phases/PHASE-8B/](docs/phases/PHASE-8B/)
- **Feature Completeness** → [docs/deliverables/](docs/deliverables/)
- **Quality Assurance** → [docs/audits/](docs/audits/)
- **API Reference** → [docs/references/cli/](docs/references/cli/)

#### By Phase

| Phase | Location | Content |
|-------|----------|---------|
| PHASE-1 | [docs/phases/PHASE-1/](docs/phases/PHASE-1/) | Initial setup |
| PHASE-4 | [docs/phases/PHASE-4/](docs/phases/PHASE-4/) | Core implementation |
| PHASE-4B | [docs/phases/PHASE-4B/](docs/phases/PHASE-4B/) | Extended features |
| PHASE-5 | [docs/phases/PHASE-5/](docs/phases/PHASE-5/) | Advanced work |
| PHASE-8B | [docs/phases/PHASE-8B/](docs/phases/PHASE-8B/) | Backend systems |

#### By Topic

| Topic | Location | Files |
|-------|----------|-------|
| Architecture | [docs/design/architecture/](docs/design/architecture/) | System design |
| Error Handling | [docs/design/error-handling/](docs/design/error-handling/) | Error strategies |
| HTTPS/TLS | [docs/design/https-implementation/](docs/design/https-implementation/) | Security |
| Providers | [docs/design/provider-integration/](docs/design/provider-integration/) | Provider design |
| Scena | [docs/design/scena-execution/](docs/design/scena-execution/) | Language execution |
| Versioning | [docs/design/semver-compatibility/](docs/design/semver-compatibility/) | Version strategy |

---

### 🗂️ conversation_history/ — Session Logs

**429 files** of conversation history and session documentation.

#### Active Series

**BRANCH-0 Core Runtime** (208 files)
- Where: [conversation_history/BRANCH-0_core-runtime/](conversation_history/BRANCH-0_core-runtime/)
- Contains: Core development tasks X.0 through X.13+
- Key phases: EBNF/IR, orchestration, ingestion, compatibility, canonicalization, ecosystem expansion

**CIET-2.9 Integration Tests** (55 files + 21 tranches)
- Where: [conversation_history/CIET-2.9_cognition-engine-integration-tests/](conversation_history/CIET-2.9_cognition-engine-integration-tests/)
- Contains: 21 tranche folders covering cognition engine testing phases
- Notable: Deep-dive audits, scenario testing, determinism validation

**CIET-2.10** (121 files)
- Where: [conversation_history/CIET-2.10/](conversation_history/CIET-2.10/)
- Contains: Latest CIET test suite execution logs

**HITL (Human-in-the-Loop)** (38 files)
- Where: [conversation_history/HITL/](conversation_history/HITL/)
- Contains: BATCH-F and BATCH-G sessions with phase implementations

#### How to Navigate

1. **By Series:** Start at [conversation_history/INDEX.md](conversation_history/INDEX.md)
2. **By Development Phase:** Go to [BRANCH-0 INDEX](conversation_history/BRANCH-0_core-runtime/INDEX.md)
3. **By Test Tranche:** Go to [CIET-2.9 INDEX](conversation_history/CIET-2.9_cognition-engine-integration-tests/INDEX.md)
4. **By Date:** Look within series folders (files include datestamps)

---

### 🔧 scripts/ — Utilities

**55 files** of debugging, testing, and analysis utilities.

| Category | Purpose | Location |
|----------|---------|----------|
| **Debug** | AST, parsing, context debugging | [scripts/debug/](scripts/debug/) |
| **Analysis** | Test result analysis, quality audit | [scripts/analysis/](scripts/analysis/) |
| **Testing** | Unit test infrastructure | [scripts/testing/](scripts/testing/) |
| **Audit** | CLI compliance verification | [scripts/audit/](scripts/audit/) |

**Usage:**
```bash
# Run a debug script
python scripts/debug/debug_ast.py

# Run analysis
python scripts/analysis/analyze_test_results.py
```

See [scripts/README.md](scripts/README.md) for full details.

---

### ✅ tests/results/ — Test Outputs

**7 files** of test execution results and metrics.

| Suite | Location | Content |
|-------|----------|---------|
| CEIT | [tests/results/CEIT/](tests/results/CEIT/) | Cognition Engine test results |
| CIET | [tests/results/CIET/](tests/results/CIET/) | Extended integration test results |
| Latest | [tests/results/latest/](tests/results/latest/) | Current test execution |
| Schema | [tests/results/schema-inventory/](tests/results/schema-inventory/) | Schema inventory |

---

## Finding Things

### "I want to understand Phase 8B (Backend Systems)"
1. Start: [docs/phases/PHASE-8B/](docs/phases/PHASE-8B/)
2. Read: Implementation guides, deliverables, completion reports
3. Deep dive: [docs/design/](docs/design/) for architecture decisions
4. See results: [conversation_history/BRANCH-0_core-runtime/X8_canonicalization-governance/](conversation_history/BRANCH-0_core-runtime/X8_canonicalization-governance/) for implementation sessions

### "I want to review CIET tranche 5 (Distributed Cognition)"
1. Start: [conversation_history/CIET-2.9_cognition-engine-integration-tests/2.9.5_distributed-cognition/](conversation_history/CIET-2.9_cognition-engine-integration-tests/2.9.5_distributed-cognition/)
2. Read: Session logs from the folder
3. Review: Deep-dive audit reports (`*DEEP-DIVE-AUDIT.md`)
4. Check: Tests and validation records

### "I need the CLI reference"
1. Go: [docs/references/cli/](docs/references/cli/)
2. Files: chorais-help.txt, chord-help.txt, sutarti-help.txt
3. Also: [docs/design/cli-integration/](docs/design/cli-integration/) for design

### "What changed between Phase 5 and Phase 6?"
1. Go: [docs/diffs/](docs/diffs/)
2. Look: PHASE-5/ and PHASE-6/ folders for unified diffs
3. Review: [docs/design/](docs/design/) for design rationale

### "I want to understand the provider integration"
1. Start: [docs/design/provider-integration/](docs/design/provider-integration/)
2. See: BATCH-G audits in [docs/audits/BATCH-G/](docs/audits/BATCH-G/)
3. Review: Distributed consistency in [docs/deliverables/distributed-consistency/](docs/deliverables/distributed-consistency/)
4. Follow: BRANCH-0 provider work in [conversation_history/BRANCH-0_core-runtime/](conversation_history/BRANCH-0_core-runtime/)

---

## Document Types

### Audit Reports
- **Pattern:** `*-AUDIT*.md`, `*-AUDIT-REPORT.md`
- **Purpose:** Quality assurance, validation, compliance verification
- **Location:** [docs/audits/](docs/audits/), individual phase folders

### Phase Reports
- **Pattern:** `*-COMPLETION-REPORT.md`, `*-SUMMARY.md`, `*-DELIVERY.md`
- **Purpose:** Phase deliverables, completion status, summaries
- **Location:** [docs/phases/](docs/phases/), conversation history series

### Design Documents
- **Pattern:** `*-SPECIFICATION.md`, `*-DESIGN.md`, `*-FRAMEWORK.md`
- **Purpose:** Architecture decisions, design rationale, frameworks
- **Location:** [docs/design/](docs/design/)

### Session Logs
- **Pattern:** `YYYY-MM-DD-*-session-log.md`
- **Purpose:** Conversation history, session records
- **Location:** [conversation_history/](conversation_history/)

---

## Organization Principles

1. **Hierarchical Structure:** Navigate from general → specific
2. **Multiple Access Paths:** Find info by phase, component, or topic
3. **INDEX Files:** Every major folder has an INDEX.md for navigation
4. **Cross-References:** Documents link to related materials
5. **Consistent Naming:** File patterns indicate document type and purpose

---

## Tips

- **Start with INDEX files** when exploring a new area
- **Use Ctrl+Shift+P** (VS Code) to search files by name
- **Search by content** using repository search for specific topics
- **Follow links** in INDEX.md files for guided navigation
- **Check dates** in filenames (session logs) to find recent work
- **Look for *-SUMMARY.md** files for quick overviews

---

## Reorganization Details

The project was reorganized in September 2026 to group related files by:
1. **Category** (documentation, tests, utilities)
2. **Series/Branch** (BRANCH-0, CIET-2.9, HITL, etc.)
3. **Phase/Component** (nested hierarchies)

See [PROJECT_CLEANUP_PLAN_REVISED.md](PROJECT_CLEANUP_PLAN_REVISED.md) for complete reorganization details.

---

## For Contributors

When adding new documentation:

1. **Determine the category:** docs/, conversation_history/, scripts/, or tests/results/
2. **Find the right folder:** Use INDEX files to locate similar content
3. **Follow naming conventions:** Use patterns like `*-COMPLETION-REPORT.md`, `*-DEEP-DIVE-AUDIT.md`
4. **Add to INDEX:** Update relevant INDEX.md files to include new content
5. **Link appropriately:** Cross-link to related documents

---

See [README.md](README.md) for project overview and [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for complete directory structure.
