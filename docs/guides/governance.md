# Governance Framework

Governance, security, and compliance for Chorais — analyzing posture, applying policies, and validating security.

## Quick Start

```bash
# Analyze governance and security posture for a chord file
chorais governance analyze program.chord

# Show current active governance posture and policies
chorais governance summary

# Show default governance profiles
chorais governance defaults

# Check compliance status
chorais governance compliance

# Show the comprehensive governance dashboard
chorais governance dashboard
```

## Concepts

**Governance** in Chorais is the framework for security, compliance, and policy enforcement. It's built around a **posture** model — a set of policies that define how programs should behave.

Key concepts:

- **Posture** — the active set of governance policies (e.g., `default`, `strict`).
- **Policies** — rules that programs must satisfy (security, compliance, SLOs).
- **Compliance** — whether a program or system meets the required policies.
- **Drift** — when actual behavior diverges from declared policy.
- **SLO** — Service Level Objectives that define acceptable performance.

The governance tooling (`chorais governance`) lets you analyze posture, inspect profiles, check compliance, detect drift, and view SLO status.

## Prerequisites

- The toolchain installed
- A Chord program to analyze
- Understanding of your organization's governance requirements

## Step-by-Step Workflow

### 1. Analyze a program's posture

```bash
chorais governance analyze program.chord
```

This analyzes the governance and security posture of a Chord file.

### 2. View the active posture

```bash
chorais governance summary
```

This shows the current active governance posture and policies.

### 3. View default profiles

```bash
chorais governance defaults
```

This shows the default governance profiles from the registry.

### 4. Inspect a governance profile

```bash
chorais governance inspect profile.yaml
```

This inspects a specific governance profile file.

### 5. Check compliance

```bash
chorais governance compliance
```

This checks compliance status against governance policies.

### 6. Detect drift

```bash
chorais governance drift
```

This detects governance policy drift — where actual behavior diverges from declared policy.

### 7. View SLO status

```bash
chorais governance slo
```

This displays Service Level Objective status.

### 8. View the dashboard

```bash
chorais governance dashboard
```

This shows a comprehensive governance dashboard.

## Example: Governance Review

```bash
# 1. Analyze the program's posture
chorais governance analyze program.chord

# 2. Check compliance
chorais governance compliance

# 3. Detect drift
chorais governance drift

# 4. View the full dashboard
chorais governance dashboard
```

## Best Practices

- **Analyze before deploy** — run `chorais governance analyze` on every program before shipping.
- **Check compliance in CI** — add `chorais governance compliance` to your pipeline.
- **Monitor drift** — run `chorais governance drift` regularly to catch policy divergence.
- **Review the dashboard** — `chorais governance dashboard` gives a comprehensive view.
- **Use strict posture for sensitive workloads** — configure policies to match your risk tolerance.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Program fails governance | Run `chorais governance analyze` to see which policies it violates |
| Compliance check fails | Review the failing policies and fix the program |
| Drift detected | Use `chorais governance drift` to find where behavior diverged |
| SLO not met | Use `chorais governance slo` to see which objectives are missed |

## Performance Considerations

- Governance analysis adds overhead — run it in CI or before deploy, not on every run.
- The dashboard aggregates many checks; use it for periodic review, not real-time monitoring.
- Compliance and drift checks are fast and safe to run frequently.

## Advanced Topics

- [Compliance Guide](compliance.md) — audit and compliance requirements
- [Security Guide](security.md) — security hardening
- [Registry Guide](registry.md) — governance profiles in the registry

## See Also

- Related CLI commands: `chorais governance analyze/summary/defaults/inspect/compliance/drift/slo/dashboard`
- Related guides: [Compliance](compliance.md), [Security](security.md), [Registry](registry.md)
- Reference: [Chorais CLI](../cli/chorais/index.md)
- Examples: [Governance Commands](../cli/chorais/governance.md)
