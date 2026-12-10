# WEBSITE-CONTRACT-01
# Generated Website Contract

## Purpose

Defines ownership and structure of generated websites.

---

# Website Ownership

Generated content is not authoritative.

The website is a projection.

---

# Generated Output

Required location:

```text
website/<project>/generated/
```

---

# Human Content

Reserved locations:

```text
website/<project>/custom/

website/<project>/assets/
```

Area ownership, archive access and asset sourcing are defined in full by:

```text
WEBSITE-AREAS-CONTRACT-01
```

---

# Ownership Rules

## Generated

The generator may:

```text
Create

Replace

Delete

Regenerate
```

anything under:

```text
generated/
```

---

## Custom

The generator must never modify:

```text
custom/
```

---

# Generated Page Metadata

Every generated page must include:

```yaml
generated_from:
generated_at:
generator:
source_revision:
```

---

# Navigation Ownership

Generated navigation belongs beneath:

```text
generated/navigation/
```

Human navigation belongs beneath:

```text
custom/navigation/
```

---

# Regeneration Rule

The following operation must always succeed:

```text
Delete generated/

Regenerate generated/
```

using source artefacts alone.