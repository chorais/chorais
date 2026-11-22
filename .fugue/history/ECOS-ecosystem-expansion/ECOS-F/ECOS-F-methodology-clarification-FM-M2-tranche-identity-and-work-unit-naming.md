> Transcription note: recorded verbatim from Authority direction
> 2026-11-19. No wording, ordering or determination altered.

# FM-M2
# Tranche Identity & Work Unit Naming Clarification

## Status

Methodology Clarification Note

## Purpose

Clarify the required identification, naming and referencing conventions for:

```text
Programmes

Tranches

Work Units

Milestones
```

within the Fugue methodology.

This note is corrective in nature.

It addresses terminology drift observed during transition from:

```text
ECOS-F:1

to

ECOS-F:2
```

and establishes the canonical naming convention for future work.

---

# Background

ECOS-F:1 was frequently referenced using implementation-oriented terminology such as:

```text
Tranche A

WP-01

WP-02

WP-03
```

which was acceptable during foundation delivery but obscures:

```text
Programme Lineage

Tranche Purpose

Work Unit Context
```

once multiple tranches exist.

As ECOS-F expands, globally numbered work packages and unnamed tranche identifiers become progressively less meaningful.

---

# Finding

## F-1

A tranche identity consists of two independent dimensions:

```text
Lineage

Purpose
```

Both are required.

---

## F-2

A numeric tranche identifier alone is insufficient.

Example:

```text
Tranche-2
```

communicates sequence but not intent.

---

## F-3

A purpose name alone is insufficient.

Example:

```text
Provider Validation
```

communicates intent but not programme or lineage.

---

## F-4

The canonical form must preserve:

```text
Programme

Tranche

Purpose
```

simultaneously.

---

# D-1 Programme Identity

## Determination

Every programme shall possess a unique programme identifier.

Example:

```text
ECOS-F
```

---

## Principle

Programme identity is stable.

Programme identity does not change across tranches.

---

# D-2 Tranche Identity

## Determination

Every tranche shall possess:

```text
Lineage Identifier

and

Purpose Name
```

---

## Canonical Form

```text
ECOS-F:2

Persistence Portability &
Provider Validation
```

---

## Usage

References to a tranche shall include both dimensions wherever practical.

---

## Examples

Preferred:

```text
ECOS-F:1
Foundation Delivery

ECOS-F:2
Persistence Portability &
Provider Validation
```

Avoid:

```text
Tranche A

Tranche B

Tranche-2
```

except when quoting historical artefacts.

---

# D-3 Work Unit Identity

## Determination

Work unit identifiers are tranche-scoped.

---

## Canonical Form

```text
<Programme>:<Tranche>:<WorkUnit>
```

---

## Examples

```text
ECOS-F:2:1

ECOS-F:2:2

ECOS-F:2:3
```

---

## Principle

A work unit has meaning only within its tranche.

Global work-unit numbering is prohibited.

---

## Consequently

Avoid:

```text
WP-09

WP-10

WP-11
```

because such identifiers lose tranche context.

---

# D-4 Milestone Identity

## Determination

Milestones are tranche-scoped.

---

## Canonical Form

```text
<Programme>:<Tranche>:M-<Milestone>
```

---

## Examples

```text
ECOS-F:2:M-01

ECOS-F:2:M-02
```

---

## Principle

Milestones belong to tranches.

Milestones are not global programme objects.

---

# D-5 Record Naming

## Determination

Tranche records shall use both:

```text
Tranche Identifier

and

Purpose Name
```

within human-readable references.

---

## Example

Preferred:

```text
ECOS-F:2

Persistence Portability &
Provider Validation
```

---

## Avoid

```text
Tranche-2
```

as a standalone identifier.

---

# D-6 Filesystem Naming

## Determination

Filesystem structures should remain lineage visible.

---

## Preferred

```text
ECOS-F/
    Tranche-2-Persistence-Portability-Provider-Validation/
```

or

ECOS-F/
    ECOS-F-2-Persistence-Portability-Provider-Validation/
```

---

## Avoid

```text
Tranche-2/
```

without contextual naming.

---

# D-7 ECOS-F:2 Clarification

## Determination

The currently active tranche shall be referenced as:

```text
ECOS-F:2

Persistence Portability &
Provider Validation
```

---

## Clarification

References to:

```text
Tranche-2
```

should be treated as transitional shorthand only.

---

# D-8 Future Governance

## Determination

Future tranche opening acts shall establish:

```text
Programme Identity

Tranche Identity

Purpose Name

Milestone Naming

Work Unit Naming
```

during tranche opening.

---

## Consequence

Naming conventions become part of tranche governance and not an implementation concern.

---

# Authority Statement

The Fugue methodology requires preservation of:

```text
Lineage

Purpose

Scope
```

within identifiers.

Accordingly:

```text
Programme:
ECOS-F

Tranche:
ECOS-F:2

Purpose:
Persistence Portability &
Provider Validation

Work Units:
ECOS-F:2:N

Milestones:
ECOS-F:2:M-N
```

are the canonical forms for successor work.

---

# Expected Outcome

Successful application of this clarification shall ensure that future records communicate:

```text
Where work belongs

Why it exists

What it contributes
```

without requiring examination of supporting artefacts.

## End Of Methodology Clarification
