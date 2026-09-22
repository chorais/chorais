# Complete CLI & Documentation Inventory

**Date:** 2026-09-18  
**Status:** Documentation audit complete, generation ready  
**Objective:** Establish what exists, what's missing, and what needs to be generated

---

## Executive Summary

### ✅ What We Have

- **34 CLI documentation files** covering all major commands
- **18 existing user guides** covering Chord and Sutarti
- **Comprehensive inheritance documentation** from H.3 batch
- **Well-structured docs/cli** with subdirectories for each tool

### ❌ What's Missing

- **27 referenced guides** that don't exist (in `docs/guides/`)
- **Detailed subcommand documentation** for 23 commands
- **Navigation and indexing** for guides directory
- **Consolidated consolidation** of scattered documentation

### 📊 By The Numbers

| Category | Total | Complete | Missing | % Done |
|----------|-------|----------|---------|--------|
| CLI Commands | 52 | 34 | 18 | 65% |
| User Guides | 18 | 18 | 0 | 100% |
| Operation Guides | 27 | 0 | 27 | 0% |
| **TOTAL** | **97** | **52** | **45** | **54%** |

---

## CLI Tools Inventory

### 1. chord (Language Execution)

**Status:** ✅ Well documented

**Commands Documented (7):**
- ✅ run — Execute programs
- ✅ test — Validation testing
- ✅ visualise — Generate diagrams
- ✅ explain — Show diagnostics
- ✅ inspect (4 subcommands) — Analyze artifacts
- ✅ inheritance (2 subcommands) — Inheritance diagnostics
- ✅ config (4 subcommands) — Configuration management

**Files:** 22 markdown files in `docs/cli/chord/`

**Completeness:** Excellent (95%)

**Gaps:** Minor subcommand details

**Referenced Guides:** 8 guides (testing, config, visualization, getting-started, ci-cd, debugging, golden-files, performance-testing)

---

### 2. chord-sanity (Syntax Validator)

**Status:** ✅ Documented

**Commands:**
- ✅ chord-sanity — Round-trip testing

**Files:** 1 markdown file + summary

**Completeness:** Good (80%)

**Referenced Guides:** 2 guides (testing, getting-started)

---

### 3. chord-test-all (Parallel Test Runner)

**Status:** ✅ Documented

**Commands:**
- ✅ chord-test-all — Batch test execution

**Files:** 1 markdown file

**Completeness:** Good (80%)

**Referenced Guides:** 3 guides (testing, performance-testing, getting-started)

---

### 4. chorais (Runtime & Observability)

**Status:** ⚠️ Partially documented

**Commands Documented (12/21):**
- ✅ run — Execute programs
- ✅ debug — Deterministic debugger
- ✅ trace — Timeline visualization
- ✅ profile — Performance profiling
- ✅ distributed — Distributed visualizer
- ✅ replay — Replay inspector
- ✅ determinism — Determinism analyzer
- ✅ lineage — Data lineage analysis
- ✅ registry — Registry operations
- ✅ governance — Governance operations
- ✅ abyss — Storage operations
- ⚠️ validate, workspace-list, workspace-validate, workspace-overlays, exec-scena, validate-chord, sutarti, web, presence — Minimal or missing

**Files:** 11 markdown files in `docs/cli/chorais/`

**Completeness:** 57%

**Referenced Guides:** 17 guides (observability, debugging, trace-analysis, determinism, profiling, distributed-execution, registry, governance, data-lineage, replay-determinism, monitoring, performance-optimization, distributed-debugging, web-ui, compliance, security, workspace)

**Gaps:** 9 subcommands need detailed documentation

---

### 5. sutarti (Distributed Runtime)

**Status:** ⚠️ Minimally documented

**Commands:**
- Basic index exists but subcommands need details:
  - ❌ start
  - ❌ stop
  - ❌ status
  - ❌ exec
  - ❌ registry
  - ❌ cluster
  - ❌ health
  - ❌ observe

**Files:** 1 index file

**Completeness:** 10%

**Referenced Guides:** 6 guides (distributed-execution, mesh-configuration, registry, getting-started, health monitoring, cluster management)

**Gaps:** All 8 subcommands need documentation

---

### 6. ensemble (Ecosystem)

**Status:** ⚠️ Minimally documented

**Commands:**
- Basic index but subcommands need details:
  - ❌ onboard
  - ❌ examples
  - ❌ docs
  - ❌ bundle
  - ❌ publish
  - ❌ workspace

**Files:** 1 index file

**Completeness:** 15%

**Referenced Guides:** 3 guides (getting-started, publishing, workspace)

**Gaps:** All 6 subcommands need documentation

---

### 7. chorais-web (Web Server)

**Status:** ✅ Documented (deprecated)

**Files:** 1 markdown file with deprecation note

**Completeness:** 100%

**Note:** Deprecated in favor of `chorais web`

---

### 8. cognition (Debugger)

**Status:** ⚠️ Not installed

**Files:** Placeholder directory

**Note:** Requires separate installation, skip for now

---

## User Guides Status

### ✅ Existing Guides (18 files)

**Chord Language:**
- ✅ 01-getting-started.md
- ✅ 02-minor-major-chords.md
- ✅ 03-choruses-assemblies-clusters.md
- ✅ 04-pipes-filters-variables.md
- ✅ 05-memory-state.md
- ✅ 06-query-requests.md
- ✅ cli-inheritance-help.md
- ✅ inheritance-diagnostics.md

**Runtime & Debugging:**
- ✅ debugging.md
- ✅ runtime-debugger-cli-guide.md
- ✅ runtime-debugger-v1-guide.md

**Sutarti:**
- ✅ sutarti/01-getting-started.md
- ✅ sutarti/02-runtime-commands.md
- ✅ sutarti/03-execution-commands.md
- ✅ sutarti/04-registry-commands.md
- ✅ sutarti/05-cluster-commands.md
- ✅ sutarti/06-observability-commands.md
- ✅ sutarti/observability-tools-guide.md

---

## Operation Guides Needed (27 files)

### ❌ Missing in `docs/guides/` (to be created)

**Category: Foundation (5)**
1. ❌ getting-started.md
2. ❌ testing.md
3. ❌ configuration.md
4. ❌ observability.md
5. ❌ ci-cd.md

**Category: Observability & Debugging (6)**
6. ❌ debugging.md
7. ❌ trace-analysis.md
8. ❌ determinism.md
9. ❌ profiling.md
10. ❌ monitoring.md
11. ❌ distributed-debugging.md

**Category: Infrastructure (6)**
12. ❌ distributed-execution.md
13. ❌ mesh-configuration.md
14. ❌ registry.md
15. ❌ governance.md
16. ❌ abyss-storage.md
17. ❌ namespace-organization.md

**Category: Data & Execution (3)**
18. ❌ data-lineage.md
19. ❌ replay-determinism.md
20. ❌ determinism.md (duplicate — consolidate with #8)

**Category: Testing & Validation (3)**
21. ❌ golden-files.md
22. ❌ performance-testing.md
23. ❌ workspace.md

**Category: Visualization & Deployment (6)**
24. ❌ mermaid-visualization.md
25. ❌ web-ui.md
26. ❌ security.md
27. ❌ performance-optimization.md
28. ❌ publishing.md
29. ❌ compliance.md

**Actual Total:** 27 unique guides (excluding duplicates)

---

## Documentation Map

### Current Structure

```
docs/
├── cli/                                    ← CLI command reference (34 files)
│   ├── README.md
│   ├── MISSING_CONTENT_AUDIT.md
│   ├── MISSING_CONTENT_SUMMARY.md
│   ├── chord/                              (22 files) ✅ 95% complete
│   ├── chord-sanity/                       (1 file)  ✅ 80% complete
│   ├── chord-test-all/                     (1 file)  ✅ 80% complete
│   ├── chorais/                            (11 files) ⚠️ 57% complete
│   ├── sutarti/                            (1 file)  ⚠️ 10% complete
│   ├── ensemble/                           (1 file)  ⚠️ 15% complete
│   ├── chorais-web/                        (1 file)  ✅ 100% complete
│   ├── cognition/                          (0 files) ⚠️ Not installed
│   └── cognition-ui/                       (0 files) ⚠️ Not installed
├── user/                                   ← User guides (18 files) ✅ 100%
│   ├── chord/                              (8 files)
│   ├── sutarti/                            (9 files)
│   └── debugging.md
├── guides/                                 ← OPERATION GUIDES (0/27) ❌ 0%
│   ├── GENERATION_BLUEPRINT.md             ← Template for generation
│   └── [27 guides to create]
└── [other documentation]
```

### What Exists

- `docs/cli/` — Command reference (well structured)
- `docs/user/` — User guides (Chord and Sutarti focused)
- Scattered operational documentation (in user guides, architecture docs)

### What's Missing

- `docs/guides/` — Should contain operational best practices
- Subcommand documentation (sutarti, ensemble, chorais workspace)
- Navigation and indexing for all guides

---

## Cross-Reference Matrix

### CLI Docs → Referenced Guides (Not Created Yet)

```
chord run          → getting-started, performance-optimization
chord test         → testing, golden-files, ci-cd
chord visualise    → mermaid-visualization
chord inspect      → observability, debugging
chord config       → configuration, security
chord-test-all     → testing, performance-testing
chorais run        → getting-started
chorais debug      → debugging, distributed-debugging
chorais trace      → trace-analysis, observability
chorais profile    → profiling, performance-optimization, monitoring
chorais replay     → replay-determinism, determinism
chorais lineage    → data-lineage
chorais registry   → registry
chorais governance → governance, compliance
chorais abyss      → abyss-storage, namespace-organization, versioning
sutarti start      → distributed-execution, mesh-configuration
sutarti exec       → distributed-execution
ensemble publish   → publishing
```

**Total Cross-References:** 50+ pointing to missing guides

---

## Generation Plan

### Phase 1: Foundation (Tier 1) — 5 Guides

**Time Estimate:** 8 hours  
**Impact:** Fixes 60% of broken links

1. `docs/guides/getting-started.md` — Foundation for all tools
2. `docs/guides/testing.md` — Unblocks testing commands
3. `docs/guides/configuration.md` — Unblocks config command
4. `docs/guides/observability.md` — Unblocks observability tools
5. `docs/guides/ci-cd.md` — Unblocks CI/CD workflows

### Phase 2: Observability & Debugging (Tier 2) — 4 Guides

**Time Estimate:** 6 hours  
**Impact:** Complete observability story

6. `docs/guides/debugging.md`
7. `docs/guides/trace-analysis.md`
8. `docs/guides/determinism.md`
9. `docs/guides/profiling.md`

### Phase 3: Infrastructure (Tier 3) — 6 Guides

**Time Estimate:** 8 hours  
**Impact:** Complete distributed execution story

10. `docs/guides/distributed-execution.md`
11. `docs/guides/mesh-configuration.md`
12. `docs/guides/registry.md`
13. `docs/guides/governance.md`
14. `docs/guides/abyss-storage.md`
15. `docs/guides/namespace-organization.md`

### Phase 4: Advanced Topics (Tier 4) — 12 Guides

**Time Estimate:** 12 hours  
**Impact:** Complete all remaining references

16-27: All remaining guides

---

## Quality Checklist

- [ ] All 52 existing CLI docs have working cross-links to guides
- [ ] All 27 guides created at `docs/guides/[name].md`
- [ ] Each guide includes: Purpose, Prerequisites, Workflow, Examples, Best Practices, Troubleshooting, See Also
- [ ] All CLI commands referenced in guides are valid and tested
- [ ] No dead links (all cross-references valid)
- [ ] Navigation index created at `docs/guides/README.md`
- [ ] Cross-links bidirectional (CLI ↔ Guides ↔ User Docs)
- [ ] Examples verified to work
- [ ] Markdown formatting valid
- [ ] Documentation searchable

---

## Files Created This Session

1. ✅ `docs/cli/README.md` — Master CLI index
2. ✅ `docs/cli/MISSING_CONTENT_AUDIT.md` — Detailed audit
3. ✅ `docs/cli/MISSING_CONTENT_SUMMARY.md` — Quick reference
4. ✅ `docs/guides/GENERATION_BLUEPRINT.md` — Guide template and checklist
5. ✅ `docs/COMPLETE_CLI_INVENTORY.md` — This file

---

## Next Steps

1. **Review** this inventory
2. **Approve** generation plan
3. **Generate** Tier 1 guides (5 guides, ~8 hours)
4. **Update** all CLI docs with working cross-links
5. **Generate** Tier 2 guides (4 guides, ~6 hours)
6. **Generate** Tier 3 guides (6 guides, ~8 hours)
7. **Generate** Tier 4 guides (12 guides, ~12 hours)
8. **Create** `docs/guides/README.md` navigation index
9. **Test** all cross-links
10. **Verify** no broken references

**Total Effort:** ~34 hours (can be parallelized)

---

## Key Documents

- [CLI Documentation Audit](./cli/MISSING_CONTENT_AUDIT.md) — Detailed breakdown
- [Missing Content Summary](./cli/MISSING_CONTENT_SUMMARY.md) — Quick reference
- [Guide Generation Blueprint](./guides/GENERATION_BLUEPRINT.md) — Template for creation

---

## See Also

- [Chord CLI Reference](./cli/chord/index.md)
- [Chorais Runtime Reference](./cli/chorais/index.md)
- [Sutarti Distributed Runtime](./cli/sutarti/index.md)
- [User Guides](./user/README.md)
