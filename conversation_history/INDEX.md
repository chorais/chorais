# Conversation History Index

Master index of all session logs and conversation records organized by series, branch, and tranche.

## Quick Navigation

| Series | Files | Status | Purpose |
|--------|-------|--------|---------|
| [BRANCH-0_core-runtime](#branch-0_core-runtime) | 208 | ✅ Active | Core runtime development tasks X.0-X.13 |
| [CIET-2.10](#ciet-210) | 121 | ✅ Active | CIET integration test suite version 2.10 |
| [CIET-2.9](#ciet-29) | 55 | ✅ Active | CIET integration test suite version 2.9 with 21 tranches |
| [HITL](#hitl) | 38 | ✅ Active | Human-in-the-loop session logs (Batch F & G) |
| [HITL-2](#hitl-2) | 2 | ✅ Active | HITL initial integration series |
| [RC-Journey](#rc-journey) | 1 | ✅ Active | Release candidate journey documentation |
| [REGRESSION_concerns](#regression_concerns) | 2 | ✅ Active | Regression and forward-compatibility concerns |
| [RELEASE-V1.0_path](#release-v10_path) | 1 | ✅ Active | V1.0 release planning and path |
| [general-misc](#general-misc) | 1 | ✅ Active | Miscellaneous documentation and runtime audits |
| [B3_observability-milestone](#b3_observability-milestone) | — | 📋 Planned | B3 observability milestone structure (M1-M5) |
| [COMPILER_regeneration](#compiler_regeneration) | — | 📋 Planned | Language definition and compiler regeneration |
| [PERSONA_capability-routing](#persona_capability-routing) | — | 📋 Planned | Persona capability resolution and routing |
| [SUTARTI_distributed-runtime](#sutarti_distributed-runtime) | — | 📋 Planned | Distributed runtime implementation |
| [VERIFICATION_safety-compliance](#verification_safety-compliance) | — | 📋 Planned | Safety and compliance verification |

---

## BRANCH-0_core-runtime

**Status:** ✅ **208 files - ACTIVE**

Core runtime development branch with major task series from X.0 through X.13, plus feature-specific work.

### Structure

- **X0-initial-tasks/** — Early foundational work (EBNF, IR, basic runtime)
  - X.1-x2-ebnf-ir/
  - X.3-x5-runtime-foundations/
  - X.6-x8-runtime-integration/

- **X5.5_orchestration-layer/** — Orchestration implementation
  - BASE/ — Base orchestration layer
  - C20-C29/ — Tranche-specific orchestration variants

- **X6_ingestion-discovery/** — Data ingestion and discovery
  - X6.0-X6.9/ — X.6 task variants

- **X7_compatibility-layer/** — Compatibility and interop
  - X7-X7.2/ — X.7 variants

- **X8_canonicalization-governance/** — Canonicalization and governance
  - X8.8-5/ — Early canonicalization work
  - X8.9-X8.18/ — Extended canonicalization
  - second-pass-audit/ — Secondary audit pass

- **X10_ecosystem-expansion/** — Ecosystem features
  - X10-X10.8/ — Core X.10 tasks
  - X10n-advanced/, provider-registry/, persona-bundles/, scena-library/, cli-extensions/, lsp-server/, docs-site/, example-gallery/, onboarding/

- **XM_meta-phases/** — Meta-level phases
  - mvp-validation/, readiness-lockdown/

- **X11-X13_misc/** — Miscellaneous later tasks

- **Feature-specific folders** — agent-publishing, context-bundles, blueprints, developer-experience, ecosystem-expansion, provider-gateway, runtime-systems, scena-framework, agent-bundle-publishing

[View BRANCH-0 sessions →](BRANCH-0_core-runtime/)

---

## CIET-2.10

**Status:** ✅ **121 files - ACTIVE**

CIET (Cognition Engine Integration Tests) version 2.10 session logs.

[View CIET-2.10 sessions →](CIET-2.10/)

---

## CIET-2.9

**Status:** ✅ **55 files - ACTIVE**

CIET version 2.9 with 21 tranches covering cognition engine integration testing phases.

### 21 Tranches

1. 2.9.1 — Persona cognition runtime pipeline
2. 2.9.2 — Multi-persona orchestration
3. 2.9.3 — Memory & multi-turn reasoning
4. 2.9.4 — Persona memory fusion
5. 2.9.5 — Distributed cognition
6. 2.9.6 — Decision synthesis
7. 2.9.7 — Cross-persona collaboration
8. 2.9.8 — Error recovery
9. 2.9.9 — Timeout handling
10. 2.9.10 — Rollback semantics
11. 2.9.11 — Determinism validation
12. 2.9.12 — Branching state management
13. 2.9.13 — Action semantics
14. 2.9.14 — Transition semantics
15. 2.9.15 — Scena execution
16. 2.9.16 — Implicit transitions
17. 2.9.17 — Goto elision
18. 2.9.18 — Aggregate semantics
19. 2.9.19 — Timeout modes
20. 2.9.20 — Aggregate union semantics
21. 2.9.21 — Freeze violation detection

[View CIET-2.9 sessions →](CIET-2.9_cognition-engine-integration-tests/)

---

## HITL

**Status:** ✅ **38 files - ACTIVE**

Human-in-the-loop session logs organized by batch.

### Batches

- **BATCH-F/** — Phase implementations and CLI integration
  - 21 session logs covering phases 2-8, implementation details, and CLI surface enumeration

- **BATCH-G/** — Extended audit and validation phases
  - Session logs for batch G phases 2-6, validation, and completion tracking

[View HITL sessions →](HITL/)

---

## HITL-2

**Status:** ✅ **2 files - ACTIVE**

HITL initial integration series documentation.

[View HITL-2 sessions →](HITL-2_initial-integration/)

---

## RC-Journey

**Status:** ✅ **1 file - ACTIVE**

Release candidate journey documentation and planning.

[View RC-Journey sessions →](RC-Journey/)

---

## REGRESSION_concerns

**Status:** ✅ **2 files - ACTIVE**

Regression and forward-compatibility concerns tracking.

- ci-forward-concerns/ — Forward-looking regression concerns
- detected-concerns-todo/ — Detected issues and TODOs

[View regression concerns →](REGRESSION_concerns/)

---

## RELEASE-V1.0_path

**Status:** ✅ **1 file - ACTIVE**

V1.0 release planning and post-X branch planning.

[View release path →](RELEASE-V1.0_path/)

---

## general-misc

**Status:** ✅ **1 file - ACTIVE**

Miscellaneous one-off documentation.

- documentation-needs/ — Documentation requirements and gaps
- runtime-system-audit/ — Runtime system audit records

[View miscellaneous →](general-misc/)

---

## B3_observability-milestone

**Status:** 📋 **Planned (empty placeholder)**

B3 observability milestone structure for future sessions.

### Milestones

- M1_unified-design/ — Milestone 1: Unified design
- M2_unified-implementation/ — Milestone 2: Implementation
- M3_unified-implementation/ — Milestone 3: Extended implementation
- M4_tests-docs/ — Milestone 4: Tests and documentation
- M5_trace-viewer-fixes/ — Milestone 5: Trace viewer fixes

[Placeholder for B3 sessions →](B3_observability-milestone/)

---

## COMPILER_regeneration

**Status:** 📋 **Planned (empty placeholder)**

Language definition and compiler regeneration work.

### Components

- ca-language-definition/ — Language definition work
- cb-compiler-regeneration/ — Compiler regeneration

[Placeholder for compiler work →](COMPILER_regeneration/)

---

## PERSONA_capability-routing

**Status:** 📋 **Planned (empty placeholder)**

Persona capability resolution and routing contracts.

### Components

- capability-resolution-engine/ — Engine for capability resolution
- routing-contract/ — Routing contract specification
- safety-semantic-enforcement/ — Safety and semantic enforcement
- verification-golden-dark-fastlane/ — Golden path and dark fastlane verification

[Placeholder for persona routing →](PERSONA_capability-routing/)

---

## SUTARTI_distributed-runtime

**Status:** 📋 **Planned (empty placeholder)**

Distributed runtime implementation with multiple subsystems.

### Components

- engine/ — Runtime engine with subsystems:
  - communication/ — Inter-node communication
  - execution/ — Distributed execution
  - distributed-service/ — Distributed service layer
  - registry/ — Service registry
  - safety/ — Safety mechanisms
  - verification/ — Runtime verification

- cluster/ — Cluster management
- ir/ — Intermediate representation
- scena/ — Scena language support
- persona/ — Persona support
- security/ — Security implementation
- registry/ — Registry components
- tool-and-memory/ — Tools and memory management
- final-regression/ — Final regression testing
- governance-elevation/ — Governance elevation

[Placeholder for distributed runtime →](SUTARTI_distributed-runtime/)

---

## VERIFICATION_safety-compliance

**Status:** 📋 **Planned (empty placeholder)**

Safety and compliance verification work.

### Components

- c-refactor-semantic-renaming/ — Semantic refactoring and renaming
- c-safety-semantic-enforcement/ — Safety semantic enforcement
- c-verification-golden-dark-fastlane/ — Verification golden paths and fastlanes

[Placeholder for verification work →](VERIFICATION_safety-compliance/)

---

## File Organization Summary

**Total Files:** 429 active + 33 empty (placeholders)

**Organization Principles:**
- **By Series/Branch:** BRANCH-0, CIET-2.x, HITL, etc.
- **By Tranche/Variant:** Sub-tasks within each series (e.g., CIET-2.9.1-2.9.21)
- **By Phase/Component:** Logical grouping within larger series
- **Planned vs. Active:** Empty folders show where future work will be organized

**Note:** Empty placeholder folders contain `.gitkeep` files to enable git tracking while maintaining folder structure for future content.

See [PROJECT_CLEANUP_PLAN_REVISED.md](../PROJECT_CLEANUP_PLAN_REVISED.md) for complete reorganization details.
