# PROJECTION-NOT-AUTHORITY-01
# Projection Not Authority Principle

## Purpose

Defines authority boundaries.

---

# Rule

Generated documentation is not authoritative.

Generated websites are not authoritative.

Generated diagrams are not authoritative.

---

# Authority Chain

Authority flows:

```text
Design Concerns
        ↓

Architecture
        ↓

Source Code
        ↓

Tests
        ↓

Content Graph
        ↓

Website
```

Never upward.

---

# Consequence

The website may explain understanding.

The website may not redefine understanding.

---

# Source Priority

When content conflicts:

```text
Design Concerns

over

Website Content
```

and

```text
Code

over

Generated Reference
```

---

# Generator Behaviour

Generators should:

```text
Reflect

Project

Summarise

Visualise
```

Authority.

They must not:

```text
Create

Replace

Override
```

Authority.

---

# Final Principle

The website is a window.

The website is not the thing being observed.