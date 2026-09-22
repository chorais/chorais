# chorais governance

Governance analysis, compliance, and policy management for security and regulatory requirements.

## Synopsis

```bash
chorais governance <subcommand> [OPTIONS]
```

## Description

`chorais governance` manages governance posture, compliance policies, and security verification:
- Analyze governance for Chord files
- Show active governance posture and policies
- Check compliance against policies
- Detect policy drift
- Monitor SLO metrics
- View governance dashboards

## Subcommands

### analyze

Analyze governance and security posture for a Chord file.

```bash
chorais governance analyze <file> [--verbose] [--format {json|text|yaml}]
```

**Options:**
- `<file>` — Path to .chord source file
- `--verbose` — Detailed output
- `--format {json|text|yaml}` — Output format

**Example:**
```bash
chorais governance analyze program.chord --verbose --format json
```

---

### summary

Show current active governance posture and policies.

```bash
chorais governance summary [--format {json|text|yaml}]
```

**Example:**
```bash
chorais governance summary --format json
```

**Output:**
```json
{
  "active_posture": "standard",
  "namespace_policies": {
    "stdlib": "restricted",
    "workspace": "standard",
    "plugins": "monitored"
  },
  "policies": [
    {
      "name": "audit_logging",
      "status": "enabled",
      "enforcement": "mandatory"
    },
    {
      "name": "encryption",
      "status": "enabled",
      "enforcement": "mandatory"
    }
  ],
  "provenance_chain": {
    "length": 3,
    "verified": true
  }
}
```

---

### defaults

Show default governance profiles from registry.

```bash
chorais governance defaults [--namespace {stdlib|workspace|plugins|all}] [--format {json|text|yaml}]
```

**Example:**
```bash
chorais governance defaults --namespace all --format json
```

---

### inspect

Inspect a governance profile file.

```bash
chorais governance inspect <profile> [--format {json|text|yaml}]
```

**Options:**
- `<profile>` — Path to governance profile file (YAML or JSON)

**Example:**
```bash
chorais governance inspect governance.yaml --format json
```

---

### compliance

Check compliance status against governance policies.

```bash
chorais governance compliance [--namespace <NS>] [--strict] [--format {json|text|yaml}]
```

**Options:**
- `--namespace <NS>` — Specific namespace (default: all active)
- `--strict` — Fail on any policy violation
- `--format {json|text|yaml}` — Output format

**Example:**
```bash
chorais governance compliance --strict --format json
```

**Output:**
```json
{
  "status": "compliant",
  "violations": 0,
  "warnings": 1,
  "checks": [
    {
      "policy": "audit_logging",
      "status": "pass",
      "message": "Audit logging enabled"
    },
    {
      "policy": "encryption",
      "status": "pass",
      "message": "End-to-end encryption enabled"
    },
    {
      "policy": "retention",
      "status": "warning",
      "message": "Retention policy below recommended minimum"
    }
  ]
}
```

---

### drift

Detect governance policy drift.

```bash
chorais governance drift [--baseline-envelope <FILE>] [--output-diff <FILE>] [--format {json|text|yaml}]
```

**Options:**
- `--baseline-envelope <FILE>` — Path to baseline governance envelope
- `--output-diff <FILE>` — Save drift analysis as diff
- `--format {json|text|yaml}` — Output format

**Example:**
```bash
chorais governance drift \
  --baseline-envelope baseline.json \
  --output-diff drift.diff \
  --format json
```

---

### slo

Display SLO (Service Level Objective) status.

```bash
chorais governance slo [--metric {policy_violations|audit_lag|remediation_time|all}] [--format {json|text|yaml}]
```

**Options:**
- `--metric <METRIC>` — Specific SLO metric (default: all)
- `--format {json|text|yaml}` — Output format

**Example:**
```bash
chorais governance slo --metric all --format json
```

**Output:**
```json
{
  "slo": {
    "policy_violations": {
      "target": 0,
      "actual": 0,
      "status": "met"
    },
    "audit_lag": {
      "target_seconds": 60,
      "actual_seconds": 12,
      "status": "met"
    },
    "remediation_time": {
      "target_seconds": 3600,
      "actual_seconds": 1200,
      "status": "met"
    }
  }
}
```

---

### dashboard

Show comprehensive governance dashboard.

```bash
chorais governance dashboard [--format {json|yaml|text|html}] [--include-trends] [--output <FILE>]
```

**Options:**
- `--format {json|yaml|text|html}` — Dashboard format
- `--include-trends` — Include historical trend data
- `--output <FILE>` — Save dashboard to file

**Example:**
```bash
chorais governance dashboard --format html --include-trends --output governance-dashboard.html
```

## Examples

### Analyze program governance

```bash
chorais governance analyze program.chord --verbose
```

### Check compliance status

```bash
chorais governance compliance --strict --format json | jq '.status'
```

### Detect policy drift

```bash
# Save baseline
chorais governance summary --format json > baseline.json

# ... make changes ...

# Check for drift
chorais governance drift --baseline-envelope baseline.json
```

### View SLO metrics

```bash
chorais governance slo --format table
```

### Generate governance report

```bash
chorais governance dashboard --format html --include-trends --output report.html
```

## Output Format

### JSON Format

Complete governance data in structured JSON.

### Text Format

```
Governance Analysis
===================

File: program.chord
Status: Compliant

Posture: standard
Policies: 5 (5 met, 0 violations)

Namespace: workspace
  Policy: audit_logging — ✓ pass
  Policy: encryption — ✓ pass
  Policy: retention — ⚠️  warning (below minimum)

Compliance: 95%
SLO Status: Met
```

### YAML Format

Human-friendly YAML representation.

### HTML Format

Interactive dashboard with visualizations.

## Environment Variables

- `CHORAIS_GOVERNANCE_POSTURE` — Default governance posture
- `CHORAIS_GOVERNANCE_STRICT` — Strict mode by default
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Compliant
- `1` — Non-compliant
- `2` — File not found
- `3` — Governance error
- `4` — Policy violation

## Related Commands

- [`chorais registry`](./registry.md) — Registry with governance metadata
- [`chorais run`](./run.md) — Execute with governance tracking
- [`chorais abyss`](./abyss.md) — Storage with governance

## See Also

- [Governance Framework](../../guides/governance.md)
- [Compliance Guide](../../guides/compliance.md)
- [Security Best Practices](../../guides/security.md)
