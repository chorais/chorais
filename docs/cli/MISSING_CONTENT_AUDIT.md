# CLI Documentation Audit & Missing Content Report

**Date:** 2026-09-18  
**Status:** In Progress  
**Objective:** Complete comprehensive CLI documentation for all tools in Chorais

---

## Executive Summary

✅ **CLI Command Documentation:** ~90% complete
- 34 CLI documentation files exist
- All major commands documented
- Most subcommands documented
- Cross-linking in place

❌ **User Guides & Supporting Documentation:** ~5% complete
- 27 referenced guides do NOT exist
- User guides exist for some topics only
- Many operational workflows undocumented

---

## CLI Documentation Status

### ✅ Complete

#### chord (7 commands documented)
- ✅ `run` — Execute programs
- ✅ `test` — Run validation tests
- ✅ `visualise` — Generate diagrams
- ✅ `explain` — Show diagnostics
- ✅ `inspect` (4 subcommands) — Analyze artifacts
- ✅ `inheritance` (2 subcommands) — Check inheritance
- ✅ `config` (4 subcommands) — Manage configuration

#### chord-sanity
- ✅ Index and overview

#### chord-test-all
- ✅ Index and overview

#### chorais (21 documented)
- ✅ `run`
- ✅ `debug`
- ✅ `trace`
- ✅ `profile`
- ✅ `distributed`
- ✅ `replay`
- ✅ `determinism`
- ✅ `lineage`
- ✅ `registry`
- ✅ `governance`
- ✅ `abyss`
- ⚠️ Others: `workspace-list`, `workspace-validate`, `workspace-overlays`, `exec-scena`, `validate-chord`, `validate`, `sutarti`, `web`, `presence` (exist but may need expansion)

#### sutarti (8 commands documented)
- ✅ Index and overview
- ⚠️ Subcommands need detailed docs

#### ensemble
- ✅ Index and overview

#### chorais-web
- ✅ Documented as deprecated

---

## Missing User Guides (MUST CREATE)

### Critical (Referenced in multiple CLI docs)

1. **Testing & Validation**
   - ❌ `docs/guides/testing.md` — Testing best practices, golden files workflow
   - ❌ `docs/guides/golden-files.md` — Golden file strategy and management
   - ❌ `docs/guides/performance-testing.md` — Performance test guidelines

2. **Runtime & Execution**
   - ❌ `docs/guides/getting-started.md` — Quick start for all tools
   - ❌ `docs/guides/configuration.md` — Configuration management guide
   - ❌ `docs/guides/workspace.md` — Workspace configuration and organization

3. **Observability & Debugging**
   - ❌ `docs/guides/observability.md` — Overview of observability tools
   - ❌ `docs/guides/trace-analysis.md` — How to analyze execution traces
   - ❌ `docs/guides/debugging.md` — Debugging workflows
   - ❌ `docs/guides/distributed-debugging.md` — Debugging distributed systems
   - ❌ `docs/guides/profiling.md` — Profiling best practices
   - ❌ `docs/guides/monitoring.md` — Monitoring and alerting

4. **Determinism & Replay**
   - ❌ `docs/guides/determinism.md` — Deterministic execution concepts
   - ❌ `docs/guides/replay-determinism.md` — Replay and determinism analysis

5. **Data Flow & Lineage**
   - ❌ `docs/guides/data-lineage.md` — Data lineage analysis guide

6. **Distributed Execution**
   - ❌ `docs/guides/distributed-execution.md` — Distributed execution setup
   - ❌ `docs/guides/mesh-configuration.md` — Mesh node configuration

7. **Storage & Versioning**
   - ❌ `docs/guides/abyss-storage.md` — Abyss storage and versioning
   - ❌ `docs/guides/namespace-organization.md` — Namespace management
   - ❌ `docs/guides/versioning.md` — Versioning strategy

8. **Registry & Governance**
   - ❌ `docs/guides/registry.md` — Registry operations and management
   - ❌ `docs/guides/governance.md` — Governance framework guide
   - ❌ `docs/guides/compliance.md` — Compliance and security

9. **Visualization & UI**
   - ❌ `docs/guides/mermaid-visualization.md` — Mermaid diagram guide
   - ❌ `docs/guides/web-ui.md` — Web UI guide

10. **Deployment & Integration**
    - ❌ `docs/guides/ci-cd.md` — CI/CD integration
    - ❌ `docs/guides/security.md` — Security best practices
    - ❌ `docs/guides/publishing.md` — Publishing packages
    - ❌ `docs/guides/performance-optimization.md` — Performance optimization

---

## Existing User Documentation

### ✅ Available

- ✅ `docs/user/chord/01-getting-started.md`
- ✅ `docs/user/chord/02-minor-major-chords.md`
- ✅ `docs/user/chord/03-choruses-assemblies-clusters.md`
- ✅ `docs/user/chord/04-pipes-filters-variables.md`
- ✅ `docs/user/chord/05-memory-state.md`
- ✅ `docs/user/chord/06-query-requests.md`
- ✅ `docs/user/chord/cli-inheritance-help.md`
- ✅ `docs/user/chord/inheritance-diagnostics.md`
- ✅ `docs/user/debugging.md`
- ✅ `docs/user/runtime-debugger-cli-guide.md`
- ✅ `docs/user/runtime-debugger-v1-guide.md`
- ✅ `docs/user/sutarti/01-getting-started.md`
- ✅ `docs/user/sutarti/02-runtime-commands.md`
- ✅ `docs/user/sutarti/03-execution-commands.md`
- ✅ `docs/user/sutarti/04-registry-commands.md`
- ✅ `docs/user/sutarti/05-cluster-commands.md`
- ✅ `docs/user/sutarti/06-observability-commands.md`
- ✅ `docs/user/sutarti/observability-tools-guide.md`

### Summary
- 18 user guide files exist
- Focused on chord and sutarti
- Missing cross-functional guides

---

## Needed CLI Documentation Expansion

### Completeness Gaps

1. **chorais workspace commands** — Need detailed documentation
   - `workspace-list`
   - `workspace-validate`
   - `workspace-overlays`

2. **chorais exec commands** — Need detailed documentation
   - `exec-scena`
   - `validate-chord`

3. **chorais platform commands** — Need detailed documentation
   - `sutarti` (nested command)
   - `web` (nested command)
   - `presence`

4. **sutarti subcommands** — Need detailed documentation
   - Each subcommand needs full treatment: `start`, `stop`, `status`, `exec`, `registry`, `cluster`, `health`, `observe`

5. **ensemble subcommands** — Need detailed documentation
   - `onboard`
   - `examples`
   - `docs`
   - `bundle`
   - `publish`
   - `workspace`

---

## Action Items

### Phase 1: Create Critical User Guides (High Priority)

Create these 10 guides first (most referenced in CLI docs):

```
docs/guides/
├── 01-testing.md                 # Golden files, test workflow, best practices
├── 02-getting-started.md         # Quick start for all tools
├── 03-configuration.md           # Configuration management
├── 04-observability.md           # Overview of observability
├── 05-debugging.md               # Debugging workflows
├── 06-determinism.md             # Deterministic execution
├── 07-distributed-execution.md   # Distributed setup
├── 08-registry.md                # Registry management
├── 09-governance.md              # Governance framework
└── 10-ci-cd.md                   # CI/CD integration
```

### Phase 2: Expand CLI Documentation

Fill remaining subcommand docs:
- 9 chorais commands
- 8 sutarti subcommands
- 6 ensemble subcommands

### Phase 3: Create Specialized Guides

Fill remaining 17 guides:
- Advanced topics (profiling, tracing, performance)
- Infrastructure (mesh, clustering, networking)
- Data (lineage, replay, versioning)
- Deployment (publishing, packaging, distribution)

---

## Integration Points

### CLI docs should link to:
- `docs/guides/*` — How-to and best practices
- `docs/user/*` — Conceptual guides
- `docs/design/*` — Architecture and design
- Examples in `examples/`

### Guides should reference:
- Relevant CLI commands
- User documentation
- Architecture guides
- Example workflows

---

## Quality Standards

Each guide should include:

1. **Purpose** — What problem does this solve?
2. **Concepts** — Key ideas explained
3. **Prerequisites** — What you need to know first
4. **Step-by-Step** — Practical walkthrough
5. **Examples** — Real commands with output
6. **Best Practices** — Do's and don'ts
7. **Troubleshooting** — Common issues and fixes
8. **Next Steps** — Related topics and advanced usage
9. **Links** — Cross-references to CLI docs and other guides

---

## Implementation Strategy

**Recommended approach:**

1. ✅ **Week 1:** Phase 1 (create 10 critical guides)
   - Unblocks immediate CLI documentation use
   - Fixes most broken cross-links
   - Provides foundation for other guides

2. ⏳ **Week 2:** Phase 2 (expand CLI documentation)
   - Fill remaining subcommand documentation
   - Ensure all CLI commands have full coverage

3. ⏳ **Week 3:** Phase 3 (specialized guides)
   - Advanced topics for power users
   - Infrastructure deep dives
   - Deployment and distribution

---

## Verification Checklist

- [ ] All 27 missing guides created
- [ ] All CLI docs link to existing guides
- [ ] No dead links in documentation
- [ ] Examples verified to work
- [ ] Cross-references bidirectional
- [ ] Table of contents updated
- [ ] Search index updated (if applicable)

---

## See Also

- [CLI Documentation](./README.md)
- [User Documentation](../user/sutarti/README.md)
- [Contributing Guide](../for-contributors.md)
