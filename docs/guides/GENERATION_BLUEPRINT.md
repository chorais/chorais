# Guide Generation Blueprint

**Purpose:** Template and checklist for generating all 27 missing guides

---

## Guide Template Structure

Each guide should follow this structure:

```markdown
# [Guide Title]

One-sentence purpose statement.

## Quick Start

Copy-paste ready command to get started immediately.

## Concepts

Key ideas and terminology (300-500 words)

## Prerequisites

What you need to know first

## Step-by-Step Workflow

Main content with numbered steps

### Example: [Scenario Name]

Copy-paste commands with actual output

## Best Practices

Do's and don'ts

## Common Issues & Troubleshooting

Problem → Solution

## Performance Considerations

Optimization tips

## Advanced Topics

Links to deeper topics

## See Also

- Related CLI commands: `chord ...`
- Related guides: [Link]
- Reference: [Link]
- Examples: [Link]
```

---

## Tier 1: Foundation Guides (High Priority)

### 1. docs/guides/getting-started.md

**Purpose:** Quick start for ALL tools in one place

**CLI Commands Referenced:**
- chord run
- chord test
- chorais run
- sutarti start

**Sections:**
- Installation & setup
- First program in 5 minutes (chord run)
- First test (chord test)
- First runtime execution (chorais run)
- Next steps by role (developer, operator, debugger)

**Length:** ~2000 words

---

### 2. docs/guides/testing.md

**Purpose:** Comprehensive testing workflow and best practices

**CLI Commands:**
- chord test
- chord-test-all
- chord-sanity

**Related Existing Content:**
- docs/user/chord/01-getting-started.md

**Sections:**
- Testing philosophy (determinism, regression)
- Unit testing (single .chord files)
- Integration testing (multiple files)
- Golden file workflow
- Batch testing with chord-test-all
- CI/CD integration patterns
- Performance testing
- Edge cases and error handling

**Include Examples:**
- Creating first golden file
- Running test suite
- Fixing test failures
- Updating golden files safely

**Length:** ~2500 words

---

### 3. docs/guides/configuration.md

**Purpose:** Managing Chord defaults and workspace configuration

**CLI Commands:**
- chord config list
- chord config validate
- chord config edit
- chord config reset

**Related Existing Content:**
- docs/chord/ (defaults system)
- chord/defaults.py

**Sections:**
- Configuration overview
- Built-in defaults
- User configuration file location
- Workspace configuration
- Environment variables
- Config validation
- Common configuration patterns

**Examples:**
- Viewing current config
- Setting defaults
- Validating config
- Resetting to defaults

**Length:** ~1500 words

---

### 4. docs/guides/observability.md

**Purpose:** High-level overview of observability tools

**CLI Commands:**
- chorais trace
- chorais debug
- chorais profile
- chorais determinism
- chorais lineage

**Sections:**
- What is observability?
- Available tools and their use cases
- Choosing the right tool
- Common workflows
- Integration with CI/CD
- Monitoring and alerting

**Length:** ~1500 words

---

### 5. docs/guides/ci-cd.md

**Purpose:** Integrating Chord/Chorais into CI/CD pipelines

**CLI Commands:**
- chord test
- chord run
- chord-test-all
- chord-sanity
- chorais run
- chorais validate-chord

**Sections:**
- Pre-deployment validation
- Running tests in CI
- Golden file management in CI
- Performance benchmarking
- Artifact collection
- Failure reporting
- Examples for popular platforms

**Platforms to Cover:**
- GitHub Actions
- GitLab CI
- Jenkins
- CircleCI

**Length:** ~2000 words

---

## Tier 2: Observability & Debugging (Important)

### 6. docs/guides/debugging.md

**Purpose:** Debugging Chord programs and runtime issues

**CLI Commands:**
- chorais debug
- chorais trace

**Related Existing Content:**
- docs/user/runtime-debugger-cli-guide.md
- docs/user/debugging.md

**Sections:**
- Debugging strategies
- Using deterministic debugger
- Breakpoints and watchpoints
- Timeline visualization
- Common issues and fixes
- Debugging distributed systems

**Length:** ~2500 words

---

### 7. docs/guides/trace-analysis.md

**Purpose:** Understanding and analyzing execution traces

**CLI Commands:**
- chorais trace
- chorais trace --filter
- chorais trace --stream

**Sections:**
- Trace structure and format
- Timeline view
- Filtering traces
- Performance bottlenecks in traces
- Identifying failure points
- Example analysis scenarios

**Length:** ~2000 words

---

### 8. docs/guides/determinism.md

**Purpose:** Understanding deterministic execution

**CLI Commands:**
- chorais determinism
- chorais replay

**Sections:**
- What is determinism?
- Sources of non-determinism
- Checking determinism
- Making programs deterministic
- Replay workflows
- Debugging non-deterministic bugs

**Length:** ~2000 words

---

### 9. docs/guides/profiling.md

**Purpose:** Performance profiling and optimization

**CLI Commands:**
- chorais profile
- chorais profile --cpu
- chorais profile --memory
- chorais profile --io

**Sections:**
- Profiling overview
- CPU profiling
- Memory profiling
- I/O profiling
- Interpreting profiles
- Optimization strategies
- Performance testing integration

**Length:** ~2000 words

---

## Tier 3: Infrastructure & Operations (Important)

### 10. docs/guides/distributed-execution.md

**Purpose:** Setting up and running distributed Chord execution

**CLI Commands:**
- sutarti start
- sutarti status
- sutarti exec
- sutarti cluster

**Related Existing Content:**
- docs/user/sutarti/02-runtime-commands.md
- docs/user/sutarti/03-execution-commands.md

**Sections:**
- Distributed execution overview
- Standalone mode
- Mesh mode basics
- Node configuration
- Execution on clusters
- Network configuration
- Failure handling and recovery

**Length:** ~2500 words

---

### 11. docs/guides/registry.md

**Purpose:** Registry management and operations

**CLI Commands:**
- chorais registry
- sutarti registry

**Related Existing Content:**
- docs/user/sutarti/04-registry-commands.md

**Sections:**
- Registry overview
- Registering programs
- Managing versions
- Querying registry
- Consistency checking
- Registry replication

**Length:** ~1500 words

---

### 12. docs/guides/governance.md

**Purpose:** Governance framework and compliance

**CLI Commands:**
- chorais governance
- chord inspect

**Sections:**
- Governance overview
- Security policies
- Audit trails
- Compliance checking
- Access control
- Approval workflows

**Length:** ~1500 words

---

### 13. docs/guides/abyss-storage.md

**Purpose:** Abyss versioned storage system

**CLI Commands:**
- chorais abyss
- chord --namespace

**Sections:**
- Abyss overview
- Storage hierarchy
- Versioning strategies
- Namespace organization
- Retention policies
- Recovery and backup

**Length:** ~1500 words

---

### 14. docs/guides/namespace-organization.md

**Purpose:** Organizing work with namespaces

**CLI Commands:**
- chord --namespace
- chorais abyss

**Sections:**
- Namespace concepts
- Namespace patterns
- Team organization
- Environment segregation
- Access control with namespaces
- Best practices

**Length:** ~1000 words

---

### 15. docs/guides/mesh-configuration.md

**Purpose:** Configuring Sutarti mesh networks

**CLI Commands:**
- sutarti start --mode mesh
- sutarti cluster
- sutarti health

**Sections:**
- Mesh fundamentals
- Node configuration
- Cluster formation
- Network topology
- Load balancing
- Failure detection
- Network policies

**Length:** ~2000 words

---

## Tier 4: Advanced & Specialized (Optional but Valuable)

### 16. docs/guides/data-lineage.md

**Purpose:** Tracking data flow through programs

**CLI Commands:**
- chorais lineage
- chorais lineage --from [stage]
- chorais lineage --to [stage]

---

### 17. docs/guides/replay-determinism.md

**Purpose:** Replay analysis and determinism verification

**CLI Commands:**
- chorais replay
- chorais determinism

---

### 18. docs/guides/golden-files.md

**Purpose:** Golden file strategies and patterns

**CLI Commands:**
- chord test --generate-golden
- chord test --update-golden

---

### 19. docs/guides/performance-testing.md

**Purpose:** Performance and load testing

**CLI Commands:**
- chord-test-all --pattern perf_*
- chorais profile

---

### 20. docs/guides/mermaid-visualization.md

**Purpose:** Visualizing programs with Mermaid

**CLI Commands:**
- chord visualise
- chord visualise --output ir.mmd

---

### 21. docs/guides/web-ui.md

**Purpose:** Using the web dashboards

**CLI Commands:**
- chorais-web
- chorais web
- chorais presence

---

### 22. docs/guides/security.md

**Purpose:** Security best practices

**CLI Commands:**
- chord config
- chorais governance

---

### 23. docs/guides/performance-optimization.md

**Purpose:** Optimizing Chord programs

**CLI Commands:**
- chorais profile
- chord visualise

---

### 24. docs/guides/publishing.md

**Purpose:** Publishing and distributing programs

**CLI Commands:**
- ensemble publish

---

### 25. docs/guides/compliance.md

**Purpose:** Compliance and audit requirements

**CLI Commands:**
- chorais governance
- chord inspect

---

### 26. docs/guides/workspace.md

**Purpose:** Workspace configuration and management

**CLI Commands:**
- chorais workspace-list
- chorais workspace-validate
- chorais workspace-overlays

---

### 27. docs/guides/distributed-debugging.md

**Purpose:** Debugging distributed systems

**CLI Commands:**
- chorais debug --distributed
- chorais trace --distributed

---

## Implementation Checklist

For each guide:

- [ ] File created at `docs/guides/[name].md`
- [ ] Template structure followed
- [ ] All referenced CLI commands work and tested
- [ ] Examples are copy-paste ready
- [ ] Cross-links to CLI docs complete
- [ ] Cross-links to user guides complete
- [ ] Cross-links bidirectional (CLI docs link back)
- [ ] No dead links
- [ ] Markdown formatting valid
- [ ] Searchable keywords added
- [ ] Added to navigation/index

## File Organization

```
docs/
├── guides/
│   ├── README.md              # Index of all guides
│   ├── GENERATION_BLUEPRINT.md (this file)
│   ├── 01-getting-started.md
│   ├── 02-testing.md
│   ├── 03-configuration.md
│   ├── 04-observability.md
│   ├── 05-ci-cd.md
│   ├── 06-debugging.md
│   ├── 07-trace-analysis.md
│   ├── 08-determinism.md
│   ├── 09-profiling.md
│   ├── 10-distributed-execution.md
│   ├── 11-registry.md
│   ├── 12-governance.md
│   ├── 13-abyss-storage.md
│   ├── 14-namespace-organization.md
│   ├── 15-mesh-configuration.md
│   ├── 16-data-lineage.md
│   ├── 17-replay-determinism.md
│   ├── 18-golden-files.md
│   ├── 19-performance-testing.md
│   ├── 20-mermaid-visualization.md
│   ├── 21-web-ui.md
│   ├── 22-security.md
│   ├── 23-performance-optimization.md
│   ├── 24-publishing.md
│   ├── 25-compliance.md
│   ├── 26-workspace.md
│   └── 27-distributed-debugging.md
```

---

## Cross-Link Mapping

### From CLI Docs

When CLI doc references a guide, link it:

```markdown
## See Also

- [Testing Guide](testing.md)
- [Related command: chord test](../cli/chord/test/index.md)
```

### From Guides

When guide mentions a CLI command, link it:

```markdown
Use `chord test` to run your tests:

\`\`\`bash
chord test program.chord
\`\`\`

See [chord test](../cli/chord/test/index.md) for full options.
```

### From User Guides

Update existing user guides to link to new guides:

```markdown
For more details, see [Testing Guide](testing.md)
```

---

## Quality Metrics

- [ ] All 27 guides created
- [ ] 100% CLI docs have working "See Also" links
- [ ] 0 broken cross-references
- [ ] All examples tested and working
- [ ] 100% of Tier 1 complete
- [ ] 90% of Tier 2 complete
- [ ] 80% of Tier 3 complete
- [ ] 70% of Tier 4 complete

---

## Next Steps

1. Review this blueprint
2. Prioritize based on usage patterns
3. Generate Tier 1 guides first
4. Update all CLI docs with cross-links
5. Consolidate existing user guides where appropriate
6. Create navigation/index for guides directory
