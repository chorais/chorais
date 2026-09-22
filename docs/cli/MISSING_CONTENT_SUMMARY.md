# Documentation Gap Analysis - Quick Reference

## Guides Missing vs. Referenced

**27 guides are referenced in CLI documentation but do NOT exist.**

### By Category

#### Testing & Validation (3)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/testing.md` | chord-test-all, chord-sanity, chorais/determinism | ❌ Missing |
| `docs/guides/golden-files.md` | chord test | ❌ Missing |
| `docs/guides/performance-testing.md` | chord-test-all | ❌ Missing |

#### Setup & Configuration (3)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/getting-started.md` | Multiple | ❌ Missing |
| `docs/guides/configuration.md` | chord config | ❌ Missing |
| `docs/guides/workspace.md` | chorais workspace-* | ❌ Missing |

#### Observability & Debugging (6)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/observability.md` | chorais trace, debug | ❌ Missing |
| `docs/guides/trace-analysis.md` | chorais trace | ❌ Missing |
| `docs/guides/debugging.md` | chorais debug | ❌ Missing |
| `docs/guides/distributed-debugging.md` | chorais debug | ❌ Missing |
| `docs/guides/profiling.md` | chorais profile | ❌ Missing |
| `docs/guides/monitoring.md` | chorais profile | ❌ Missing |

#### Determinism & Replay (2)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/determinism.md` | chorais determinism | ❌ Missing |
| `docs/guides/replay-determinism.md` | chorais replay | ❌ Missing |

#### Data & Infrastructure (4)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/data-lineage.md` | chorais lineage | ❌ Missing |
| `docs/guides/distributed-execution.md` | sutarti | ❌ Missing |
| `docs/guides/mesh-configuration.md` | sutarti | ❌ Missing |
| `docs/guides/abyss-storage.md` | chorais abyss | ❌ Missing |

#### Registry & Governance (3)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/registry.md` | chorais registry | ❌ Missing |
| `docs/guides/governance.md` | chorais governance | ❌ Missing |
| `docs/guides/compliance.md` | chorais governance | ❌ Missing |

#### Organization & Versioning (2)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/namespace-organization.md` | chorais abyss | ❌ Missing |
| `docs/guides/versioning.md` | chorais abyss | ❌ Missing |

#### Visualization & UI (2)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/mermaid-visualization.md` | chord visualise | ❌ Missing |
| `docs/guides/web-ui.md` | chorais-web | ❌ Missing |

#### Deployment & Best Practices (6)
| Guide | Referenced In | Status |
|-------|---------------|--------|
| `docs/guides/ci-cd.md` | chord test | ❌ Missing |
| `docs/guides/security.md` | chord config | ❌ Missing |
| `docs/guides/publishing.md` | ensemble publish | ❌ Missing |
| `docs/guides/performance-optimization.md` | sutarti | ❌ Missing |

---

## CLI Subcommands Missing Detailed Documentation

### chorais (21 documented, 9 need expansion)

| Subcommand | File Status | Depth |
|------------|------------|-------|
| workspace-list | ⚠️ Exists but minimal | Basic |
| workspace-validate | ⚠️ Exists but minimal | Basic |
| workspace-overlays | ⚠️ Exists but minimal | Basic |
| exec-scena | ❌ Missing detailed doc | None |
| validate-chord | ❌ Missing detailed doc | None |
| validate | ⚠️ Exists but minimal | Basic |
| sutarti | ⚠️ Exists but minimal | Basic |
| web | ⚠️ Exists but minimal | Basic |
| presence | ❌ Missing detailed doc | None |

### sutarti (1 index, 0 of 8 subcommands detailed)

| Subcommand | Status | Depth |
|-----------|--------|-------|
| start | ❌ No detailed doc | None |
| stop | ❌ No detailed doc | None |
| status | ❌ No detailed doc | None |
| exec | ❌ No detailed doc | None |
| registry | ❌ No detailed doc | None |
| cluster | ❌ No detailed doc | None |
| health | ❌ No detailed doc | None |
| observe | ❌ No detailed doc | None |

### ensemble (1 index, 0 of 6 subcommands detailed)

| Subcommand | Status | Depth |
|-----------|--------|-------|
| onboard | ❌ No detailed doc | None |
| examples | ❌ No detailed doc | None |
| docs | ❌ No detailed doc | None |
| bundle | ❌ No detailed doc | None |
| publish | ❌ No detailed doc | None |
| workspace | ❌ No detailed doc | None |

---

## Existing Documentation That Bridges Gaps

**Some content exists in other forms:**

- ✅ `docs/user/sutarti/02-runtime-commands.md` — Covers sutarti runtime commands
- ✅ `docs/user/sutarti/03-execution-commands.md` — Covers sutarti execution
- ✅ `docs/user/sutarti/04-registry-commands.md` — Covers registry operations
- ✅ `docs/user/sutarti/05-cluster-commands.md` — Covers cluster operations
- ✅ `docs/user/sutarti/06-observability-commands.md` — Covers observability
- ✅ `docs/user/sutarti/observability-tools-guide.md` — Observability deep dive
- ✅ `docs/user/debugging.md` — Debugging workflows
- ✅ `docs/user/runtime-debugger-cli-guide.md` — Debugger guide
- ✅ `docs/user/runtime-debugger-v1-guide.md` — Debugger v1 reference

**Note:** These are scattered across different structures. Should consolidate into `docs/guides/` for discoverability.

---

## Recommended Priority Sequence

### Tier 1: Unblock Most Cross-Links (5 guides, ~8 hours)

```
1. docs/guides/testing.md                    # Fixes: chord-test-all, chord-sanity
2. docs/guides/getting-started.md            # Foundation for all tools
3. docs/guides/configuration.md              # Fixes: chord config
4. docs/guides/observability.md              # Fixes: chorais trace/debug
5. docs/guides/ci-cd.md                      # Fixes: chord test workflow
```

### Tier 2: Complete Observability (4 guides, ~6 hours)

```
6. docs/guides/debugging.md                  # Detailed debug workflows
7. docs/guides/trace-analysis.md             # Trace interpretation
8. docs/guides/determinism.md                # Determinism concepts
9. docs/guides/profiling.md                  # Profiling best practices
```

### Tier 3: Infrastructure & Operations (6 guides, ~8 hours)

```
10. docs/guides/distributed-execution.md     # Distributed setup
11. docs/guides/registry.md                  # Registry operations
12. docs/guides/governance.md                # Governance framework
13. docs/guides/abyss-storage.md             # Storage and versioning
14. docs/guides/namespace-organization.md    # Namespace patterns
15. docs/guides/mesh-configuration.md        # Mesh node setup
```

### Tier 4: Advanced & Specialized (12 guides, ~12 hours)

```
16. docs/guides/data-lineage.md
17. docs/guides/replay-determinism.md
18. docs/guides/golden-files.md
19. docs/guides/performance-testing.md
20. docs/guides/mermaid-visualization.md
21. docs/guides/web-ui.md
22. docs/guides/security.md
23. docs/guides/performance-optimization.md
24. docs/guides/publishing.md
25. docs/guides/compliance.md
26. docs/guides/workspace.md
27. docs/guides/distributed-debugging.md
```

---

## Create Mapping Document

For each guide, document:
- Purpose
- Related CLI commands
- Related user guides
- Key topics to cover
- Example sections
- Cross-links needed

This becomes a template for generation.

---

See: [Missing Content Audit](./MISSING_CONTENT_AUDIT.md)
