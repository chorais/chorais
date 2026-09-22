# Compliance

Meeting audit and compliance requirements by checking governance posture and inspecting program artifacts.

## Quick Start

```bash
# Check compliance against active governance policies
chorais governance compliance

# Analyze a program's governance and security posture
chorais governance analyze program.chord

# Inspect the scena diagnostics artifact with origins and inheritance
chord inspect scena program.chord --origins --inheritance

# Inspect the effective IR
chord inspect effective-ir program.chord
```

## Concepts

**Compliance** is the process of verifying that programs and systems meet required governance policies. Chorais provides two complementary surfaces:

- **Governance compliance** (`chorais governance`) — checks the current execution against active policies, detects drift, and reports SLO status.
- **Artifact inspection** (`chord inspect`) — inspects deterministic diagnostics artifacts (scena, IR, effective IR, assembly) to verify structure, origins, and inheritance.

Key concepts:

- **Posture** — the active set of governance policies (e.g., `default`, `strict`).
- **Compliance** — whether a program or system meets the required policies.
- **Drift** — when actual behavior or policy state diverges from a recorded baseline.
- **SLO** — Service Level Objectives that define acceptable behavior.
- **Inspect target** — the artifact being inspected: `scena`, `ir`, `effective-ir`, or `assembly`.
- **Inheritance flags** — `--origins`, `--inheritance`, `--conflicts`, `--traces`, and `--round-trip` reveal where elements came from and how they were merged (available for `scena` and `assembly`).

## Prerequisites

- The toolchain installed
- A Chord program to analyze and inspect
- Understanding of your organization's governance and audit requirements
- Familiarity with the [Governance Guide](governance.md)

## Step-by-Step Workflow

### 1. Analyze a program's posture

```bash
chorais governance analyze program.chord
```

Runs the program and produces a security audit report plus the execution log. Use `--verbose` for more detail.

### 2. Check compliance

```bash
chorais governance compliance
```

Checks compliance against active governance policies. Use `--namespace <ns>` to scope the check, and `--strict` to fail on any policy violation.

### 3. Detect drift

```bash
chorais governance drift
```

Compares current governance state against a recorded baseline. Use `--baseline-envelope <file>` to compare against a specific baseline and `--output-diff <file>` to save the diff.

### 4. Review SLO status

```bash
chorais governance slo
```

Displays SLO compliance. Use `--metric {policy_violations|audit_lag|remediation_time|all}` to focus on a specific metric.

### 5. Inspect the scena artifact

```bash
chord inspect scena program.chord
```

Inspects the scena diagnostics artifact. Add inheritance flags to see provenance:

```bash
chord inspect scena program.chord --origins --inheritance --conflicts --traces --round-trip
```

### 6. Inspect the IR and effective IR

```bash
chord inspect ir program.chord
chord inspect effective-ir program.chord
```

Inspect the intermediate representation and the final optimized IR.

### 7. Inspect the assembly

```bash
chord inspect assembly program.chord --origins --inheritance
```

Inspect the assembly artifact. Like `scena`, it supports the inheritance flags.

### 8. View the governance dashboard

```bash
chorais governance dashboard
```

Shows a unified view of posture, compliance, drift, and SLO. Use `--format {json|yaml|text|html}` and `--include-trends` for historical data.

## Example: Compliance Audit

```bash
# 1. Analyze the program's posture
chorais governance analyze program.chord

# 2. Check compliance strictly
chorais governance compliance --strict

# 3. Detect drift against a baseline
chorais governance drift --baseline-envelope baseline.json

# 4. Inspect the scena with full provenance
chord inspect scena program.chord --origins --inheritance --conflicts --traces --round-trip

# 5. Inspect the effective IR
chord inspect effective-ir program.chord

# 6. Review the dashboard
chorais governance dashboard
```

## Best Practices

- **Analyze before deploy** — run `chorais governance analyze` on every program before shipping.
- **Fail CI on violations** — use `chorais governance compliance --strict` in your pipeline.
- **Record baselines** — save a baseline envelope so `chorais governance drift` has something to compare against.
- **Inspect provenance** — use `--origins`/`--inheritance`/`--conflicts`/`--traces` on `scena` and `assembly` to verify where elements came from.
- **Verify round-trip stability** — `--round-trip` confirms deterministic behavior, which is important for auditability.
- **Use `--output json` for records** — machine-readable output is easier to archive and audit.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Compliance check fails | Review the failing policies; use `--namespace` to scope and `--strict` to fail fast |
| Drift detected | Use `chorais governance drift` to find where behavior diverged from baseline |
| SLO not met | Use `chorais governance slo` to see which objectives are missed |
| Inheritance flags ignored | `--origins`/`--inheritance`/`--conflicts`/`--traces`/`--round-trip` only apply to `scena` and `assembly` |
| Artifact not found | Verify the inspect target (`scena`, `ir`, `effective-ir`, `assembly`) matches the artifact |

## Performance Considerations

- Governance analysis runs the program — run it in CI or before deploy, not on every run.
- The dashboard aggregates many checks; use it for periodic review.
- Compliance and drift checks are fast and safe to run frequently.
- `chord inspect` is deterministic and cheap; run it in CI to catch structural regressions.

## Advanced Topics

- [Governance Guide](governance.md) — the governance framework in depth
- [Security Guide](security.md) — security hardening
- [Trace Analysis Guide](trace-analysis.md) — understanding execution traces

## See Also

- Related CLI commands: `chorais governance analyze/summary/defaults/inspect/compliance/drift/slo/dashboard`, `chord inspect scena/ir/effective-ir/assembly`
- Related guides: [Governance](governance.md), [Security](security.md), [Trace Analysis](trace-analysis.md)
- Reference: [Chorais CLI](../cli/chorais/index.md), [Chord CLI](../cli/chord/index.md)
- Examples: [Governance Commands](../cli/chorais/governance.md), [Inspect Commands](../cli/chord/inspect/index.md)
