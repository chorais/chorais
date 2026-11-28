# DESIGN-CONCERNS-CONTRACT-01
# Design Concerns Contract

## Purpose

Defines the minimum structure that a project must provide in order to participate in documentation generation.

All documentation skills depend on this contract.

---

# Canonical Location

Documentation discovery begins at:

```text
<project>/design-concerns/
```

---

# Required Files

Every project must contain:

```text
documentation-invariants.md

semantic-docs-generation.md

content-graph-updates-spec.md

repository-layout-spec.md
```

---

# Theme File

Every project must contain exactly one:

```text
<project>-theme.md
```

Examples:

```text
lattice-theme.md

chorais-theme.md

chord-theme.md
```

---

# Required Responsibilities

The design-concerns directory defines:

```text
Purpose

Audience

Theme

Generation Behaviour

Navigation Philosophy

Documentation Rules
```

---

# Discovery Rule

Documentation skills must always read:

```text
documentation-invariants.md
```

first.

Invariants override all other guidance.

---

# Violation

If required files are missing:

```text
Generation Stops
```

and a validation error is produced.