# Security Best Practices

Hardening Chord programs and Chorais deployments through configuration hygiene and governance analysis.

## Quick Start

```bash
# Review your active configuration and where each value comes from
chord config list --sources-only

# Analyze a program's governance and security posture
chorais governance analyze program.chord

# Check compliance against active governance policies
chorais governance compliance

# View the comprehensive governance dashboard
chorais governance dashboard
```

## Concepts

**Security** in Chorais is enforced through two complementary surfaces: **configuration** and **governance**.

- **Configuration** — the set of runtime defaults and settings that control how Chord behaves. Configuration is layered: built-in defaults are overridden by user and project config files. Knowing which layer supplies a value is the first step to understanding your security posture.
- **Governance posture** — the active set of security and compliance policies applied to programs (e.g., `default`, `strict`).
- **Policies** — rules programs must satisfy, covering security constraints, compliance, and SLOs.
- **Compliance** — whether a program or system currently meets the required policies.
- **Drift** — when actual behavior or policy state diverges from a recorded baseline.
- **SLO** — Service Level Objectives that define acceptable behavior (e.g., policy violation rates, audit lag, remediation time).

The `chord config` command manages the configuration layer, while `chorais governance` analyzes posture, checks compliance, detects drift, and reports SLO status.

## Prerequisites

- The toolchain installed
- A Chord program to analyze
- Understanding of your organization's security and governance requirements
- Familiarity with the [Governance Guide](governance.md)

## Step-by-Step Workflow

### 1. Inventory your configuration sources

```bash
chord config list --sources-only
```

This shows only the config file locations that are loaded, so you know which files are actually in effect.

### 2. Review the loaded defaults

```bash
chord config list
```

Shows the loaded defaults and their sources. Use `--format json` or `--format yaml` for machine-readable output, and `--persona-only` to see only persona defaults.

### 3. Validate your configuration

```bash
chord config validate
```

Validates configuration files for syntax and semantic correctness. Run this after any manual edit.

### 4. Edit configuration safely

```bash
# Edit the user config in $EDITOR
chord config edit

# Edit the project config (./chorais.yaml) instead
chord config edit --project
```

### 5. Reset to built-in defaults

```bash
chord config reset --force
```

`--force` skips the confirmation prompt. Use this to recover from a misconfigured state.

### 6. Analyze a program's posture

```bash
chorais governance analyze program.chord
```

Runs the program and produces a security audit report plus the execution log. Use `--verbose` for more detail.

### 7. Check compliance

```bash
chorais governance compliance
```

Checks compliance against active governance policies. Use `--namespace <ns>` to scope the check, and `--strict` to fail on any policy violation.

### 8. Detect drift

```bash
chorais governance drift
```

Compares current governance state against a recorded baseline. Use `--baseline-envelope <file>` to compare against a specific baseline and `--output-diff <file>` to save the diff.

### 9. Review SLO status

```bash
chorais governance slo
```

Displays SLO compliance. Use `--metric {policy_violations|audit_lag|remediation_time|all}` to focus on a specific metric.

### 10. View the dashboard

```bash
chorais governance dashboard
```

Shows a unified view of posture, compliance, drift, and SLO. Use `--format {json|yaml|text|html}` to change output and `--include-trends` for historical data.

## Example: Security Review

```bash
# 1. Confirm which config files are in effect
chord config list --sources-only

# 2. Validate the configuration
chord config validate

# 3. Analyze the program's security posture
chorais governance analyze program.chord --verbose

# 4. Check compliance strictly
chorais governance compliance --strict

# 5. Detect policy drift
chorais governance drift

# 6. Review the full dashboard
chorais governance dashboard
```

## Best Practices

- **Validate before deploy** — run `chord config validate` after any config change and `chorais governance analyze` on every program before shipping.
- **Check compliance in CI** — add `chorais governance compliance --strict` to your pipeline so violations fail the build.
- **Monitor drift** — run `chorais governance drift` regularly to catch unintended policy changes.
- **Use `--sources-only` to audit provenance** — confirm which config file supplies each value before trusting it.
- **Reset rather than hand-edit** — when a config is corrupted, `chord config reset --force` restores known-good built-in defaults.
- **Use strict posture for sensitive workloads** — configure policies to match your risk tolerance.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Program fails governance | Run `chorais governance analyze` to see which policies it violates |
| Compliance check fails | Review the failing policies and fix the program; use `--namespace` to scope |
| Drift detected | Use `chorais governance drift` to find where behavior diverged from baseline |
| SLO not met | Use `chorais governance slo` to see which objectives are missed |
| Config won't validate | Run `chord config validate`, then `chord config edit` to fix, or `chord config reset --force` |
| Wrong config in effect | Use `chord config list --sources-only` to see which file is loaded |

## Performance Considerations

- Governance analysis runs the program and adds overhead — run it in CI or before deploy, not on every run.
- The dashboard aggregates many checks; use it for periodic review, not real-time monitoring.
- Compliance and drift checks are fast and safe to run frequently.
- `chord config list` is lightweight and safe to run anywhere.

## Advanced Topics

- [Governance Guide](governance.md) — the governance framework in depth
- [Compliance Guide](compliance.md) — audit and compliance requirements
- [Configuration Guide](configuration.md) — managing defaults and settings

## See Also

- Related CLI commands: `chord config list/validate/edit/reset`, `chorais governance analyze/summary/defaults/inspect/compliance/drift/slo/dashboard`
- Related guides: [Governance](governance.md), [Compliance](compliance.md), [Configuration](configuration.md)
- Reference: [Chorais CLI](../cli/chorais/index.md), [Chord CLI](../cli/chord/index.md)
- Examples: [Governance Commands](../cli/chorais/governance.md), [Config Commands](../cli/chord/config/index.md)
