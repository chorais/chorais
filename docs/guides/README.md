# Guides

How-to guides, best practices, and operational documentation for Chorais tools.

## Quick Start

New to Chorais? Start here:

- **[Getting Started](getting-started.md)** — 5-minute quickstart for all tools
- **[Choose Your Tool](#by-use-case)** — Find the right tool for your task
- **[Common Workflows](#common-workflows)** — Copy-paste ready examples

---

## All Guides

### Foundation & Setup

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Getting Started](getting-started.md) | Quickstart for all tools | Everyone |
| [Configuration](configuration.md) | Managing defaults and settings | Developers |
| [Workspace Management](workspace.md) | Organizing your projects | Teams |

### Testing & Validation

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Testing](testing.md) | Running tests and golden files | Developers |
| [Performance Testing](performance-testing.md) | Load and performance testing | QA Engineers |
| [Golden Files](golden-files.md) | Golden file strategies | Developers |

### Execution & Runtime

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Distributed Execution](distributed-execution.md) | Running on clusters | Operators |
| [Mesh Configuration](mesh-configuration.md) | Setting up mesh networks | Operators |

### Observability & Debugging

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Observability Overview](observability.md) | Available observability tools | Everyone |
| [Debugging](debugging.md) | Finding and fixing bugs | Developers |
| [Distributed Debugging](distributed-debugging.md) | Debugging distributed systems | Developers |
| [Trace Analysis](trace-analysis.md) | Understanding execution traces | Developers |
| [Determinism](determinism.md) | Deterministic execution | Developers |
| [Profiling](profiling.md) | Performance profiling | Performance Engineers |

### Data & Lineage

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Data Lineage](data-lineage.md) | Tracking data flow | Data Engineers |
| [Replay & Determinism](replay-determinism.md) | Replay analysis | Operators |

### Storage & Organization

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Abyss Storage](abyss-storage.md) | Versioned storage system | Operators |
| [Namespace Organization](namespace-organization.md) | Organizing with namespaces | Teams |
| [Registry Management](registry.md) | Registry operations | Operators |

### Governance & Security

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Governance Framework](governance.md) | Governance and compliance | Compliance Officers |
| [Compliance](compliance.md) | Audit and compliance | Compliance Officers |
| [Security Best Practices](security.md) | Security hardening | Security Engineers |

### Deployment & Optimization

| Guide | Purpose | Audience |
|-------|---------|----------|
| [CI/CD Integration](ci-cd.md) | Integrating into pipelines | DevOps Engineers |
| [Performance Optimization](performance-optimization.md) | Speed and efficiency | Performance Engineers |
| [Publishing](publishing.md) | Distributing packages | Package Maintainers |

### Visualization & UI

| Guide | Purpose | Audience |
|-------|---------|----------|
| [Mermaid Visualization](mermaid-visualization.md) | Generating diagrams | Developers |
| [Web UI Guide](web-ui.md) | Using web dashboards | Everyone |

---

## By Use Case

### "I'm learning Chorais"
1. [Getting Started](getting-started.md)
2. [Testing](testing.md)
3. [Configuration](configuration.md)

### "I need to run tests"
1. [Testing](testing.md)
2. [Golden Files](golden-files.md)
3. [CI/CD Integration](ci-cd.md)

### "I need to debug"
1. [Observability Overview](observability.md)
2. [Debugging](debugging.md)
3. [Trace Analysis](trace-analysis.md)

### "I'm setting up distributed execution"
1. [Distributed Execution](distributed-execution.md)
2. [Mesh Configuration](mesh-configuration.md)
3. [Registry Management](registry.md)

### "I need to profile for performance"
1. [Observability Overview](observability.md)
2. [Profiling](profiling.md)
3. [Performance Optimization](performance-optimization.md)

### "I need to understand data flow"
1. [Data Lineage](data-lineage.md)
2. [Trace Analysis](trace-analysis.md)

### "I'm a DevOps engineer"
1. [Getting Started](getting-started.md)
2. [CI/CD Integration](ci-cd.md)
3. [Distributed Execution](distributed-execution.md)
4. [Mesh Configuration](mesh-configuration.md)

### "I need compliance and governance"
1. [Governance Framework](governance.md)
2. [Compliance](compliance.md)
3. [Security Best Practices](security.md)

---

## Common Workflows

### Run a test

```bash
chord test program.chord
```

See: [Testing Guide](testing.md)

### Debug a failing program

```bash
chorais debug program.chord --step-to-error
```

See: [Debugging Guide](debugging.md)

### Check determinism

```bash
chorais determinism program.chord
```

See: [Determinism Guide](determinism.md)

### Profile for performance

```bash
chorais profile program.chord
```

See: [Profiling Guide](profiling.md)

### Analyze data flow

```bash
chorais lineage program.chord
```

See: [Lineage Guide](data-lineage.md)

### Set up a cluster

```bash
sutarti start --mode mesh --mesh-id my-cluster
```

See: [Distributed Execution Guide](distributed-execution.md)

### Visualize the program

```bash
chord visualise program.chord
```

See: [Visualization Guide](mermaid-visualization.md)

---

## Guide Resources

### For Guide Writers

- [Generation Blueprint](./GENERATION_BLUEPRINT.md) — Template and checklist
- [CLI Inventory](../COMPLETE_CLI_INVENTORY.md) — What exists and what's needed
- [Contributing Guide](../for-contributors.md) — Style and formatting

### Quick Links

- [CLI Reference](../cli/README.md) — Command documentation
- [User Guides](../user/chord/01-getting-started.md) — Language and runtime guides
- [Architecture](../design/architecture/README.md) — System design and concepts

---

## Contributing

To add a new guide:

1. Copy the template from [Generation Blueprint](./GENERATION_BLUEPRINT.md)
2. Follow the structure: Purpose → Concepts → Prerequisites → Workflow → Examples → Best Practices → Troubleshooting
3. Include copy-paste ready commands with expected output
4. Add cross-links to related CLI commands
5. Link to related user guides
6. Update this README

---

## Status

| Tier | Guides | Status | ETA |
|------|--------|--------|-----|
| Tier 1: Foundation | 5 | ✅ Complete | Done |
| Tier 2: Observability | 4 | ✅ Complete | Done |
| Tier 3: Infrastructure | 6 | ✅ Complete | Done |
| Tier 4: Advanced | 12 | ✅ Complete | Done |
| **TOTAL** | **27** | **27/27 complete** | **Done** |

See [Complete CLI Inventory](../COMPLETE_CLI_INVENTORY.md) for full status.

---

**Last Updated:** 2026-09-18  
**Generated By:** Documentation Audit Task  
**See Also:** [CLI Documentation](../cli/README.md)
