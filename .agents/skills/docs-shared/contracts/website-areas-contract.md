# WEBSITE-AREAS-CONTRACT-01
# Website Areas and Asset Sourcing Contract

## Purpose

Defines the areas of a generated website, their ownership, and how
design-concern assets may enter the deployed site.

All documentation skills depend on this contract.

---

# Website Areas

A generated website project consists of:

```text
website/<project>/generated/    generator-owned, disposable
website/<project>/custom/       protected, human-owned
website/<project>/assets/       protected, human-owned
```

The generator may create, replace, delete and regenerate anything under
`generated/`.

The generator must never modify:

```text
custom/

assets/
```

`assets/` holds hand-crafted styling, imagery, scripts and other deployed
chrome. It is a protected area on the same terms as `custom/`.

---

# Archive

The website family may carry:

```text
website/archive/
```

The archive is a frozen record.

It must never be modified, regenerated or deleted.

Reading the archive is permitted and expected for before/after comparison
checks, such as validating that a regeneration preserves reader-facing
content.

---

# Asset Sourcing

Design concerns may provide asset source directories:

```text
<project>/design-concerns/assets/

<project>/design-concerns/additional-assets/
```

These are special directories. They are the only sanctioned origin for
imagery and visual material entering a deployed subsite.

Assets move into the website by copying:

```text
design-concerns/assets/           →
design-concerns/additional-assets/ →     website/<project>/assets/
```

The copy is one-way.

A copied asset becomes part of the protected `assets/` area and is never
written back to its design-concerns source.

Generated and deployed output must reference only site-relative copied
assets. Output must never reference repository-relative paths back into
`design-concerns/`.

---

# Final Principle

Generated content is disposable.

Protected areas are not.

The archive is memory, not workspace.
