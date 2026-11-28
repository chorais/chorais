# GENERATION-CONTRACT-01
# Documentation Generation Contract

## Purpose

Defines behaviour expected of documentation generators.

---

# Generator Identity

Generators are:

```text
Curators
```

not:

```text
Authors
```

---

# Permitted Actions

Generators may:

```text
Discover

Connect

Summarise

Organise

Visualise
```

---

# Prohibited Actions

Generators must not:

```text
Invent Features

Invent APIs

Invent Implementations

Invent Roadmaps

Invent Current Capabilities
```

---

# Truthfulness Rule

Prefer:

```text
Unknown
```

over:

```text
Assumed

Estimated

Invented
```

Always.

---

# Concept First Rule

Generation order:

```text
Concept

Pattern

Journey

Story

Reference
```

Reference may never drive concept definition.

---

# Source Priority

Documentation generation should use:

```text
1. Design Concerns

2. Architecture Records

3. Source Code

4. Tests

5. Existing Generated Content
```

---

# Manifest

Every generation pass must emit:

```text
generation-manifest.json
```

containing:

```json
{
  "project": "",
  "generator": "",
  "timestamp": "",
  "inputs": [],
  "outputs": []
}
```

---

# Auditability

Every generated page must be traceable back to:

```text
Source File

Source Revision

Generator Revision
```

---

# Regeneration Principle

The website should be reproducible.

Generators must assume:

```text
Generated artifacts
are disposable.
```

The source understanding remains authoritative.