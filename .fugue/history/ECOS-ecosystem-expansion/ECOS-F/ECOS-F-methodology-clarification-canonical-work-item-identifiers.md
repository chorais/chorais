# ECOS-F
# Methodology Clarification
# Canonical Work Item Identifiers for Future Delivery Work

## Status

Authority Methodology Clarification

## Date

2026-11-19

## Directive

Future delivery work shall use the canonical Fugue hierarchical
identifiers, as defined in the fugue governance:

```text
<Programme>-<Tranche>:<WorkUnit>[:<Variant>]
```

Examples:

```text
ECOS-F-2:1
ECOS-F-2:2
ECOS-F-2:M-01
```

Global WP-style numbering shall not be used beyond the accepted
ECOS-F:1 foundation tranche.

---

# Governance Basis

This clarification applies the ratified methodology amendment
**FM-M2 — Canonical Work Item Identifiers** (Governance Core v1.5 §9;
Work Model v1.2 §1) to ECOS-F delivery work:

- Canonical format: `<Programme>-<Tranche>:<WorkUnit>[:<Variant>]`;
  identifiers may themselves contain hyphens; the colon is the
  authoritative separator.
- Every new Work Unit carries a **Canonical ID** and a **Friendly
  Name**; for new work the canonical identifier is authoritative and a
  historical-style label is optional.

## Application To ECOS-F

```text
ECOS-F:1 (Tranche A, foundation tranche)
  The accepted WP-01..WP-08 / TA-nnn / M-01 numbering remains valid —
  historical identifiers are never rewritten out of accepted records
  (FM-M2 backwards-compatibility guarantee).

ECOS-F-2 and later tranches
  All new work units, milestones and follow-up items shall carry
  canonical hierarchical identifiers (for example ECOS-F-2:1,
  ECOS-F-2:M-01). Global WP-style numbering shall not be introduced.
```

## Effect

```text
No historical record is renamed or rewritten.
No accepted identifier is invalidated.
New delivery work (Tranche 2 onward) uses canonical identifiers.
```

## End Of Methodology Clarification

---

# Addendum (2026-11-19)

## Identifier Form Supersession

The FM-M2 Tranche Identity & Work Unit Naming Clarification,
recorded at:

```text
ECOS-F-methodology-clarification-FM-M2-tranche-identity-and-work-unit-naming.md
```

establishes the canonical work-unit form as the colon three-level
hierarchical identifier:

```text
<Programme>:<Tranche>:<WorkUnit>

Examples:

ECOS-F:2:1
ECOS-F:2:2
ECOS-F:2:M-01
```

This supersedes the transitional hyphen form quoted in the original
text of this record above:

```text
<Programme>-<Tranche>:<WorkUnit>[:<Variant>]

Examples:

ECOS-F-2:1
ECOS-F-2:2
ECOS-F-2:M-01
```

## Effect Of This Addendum

```text
The original text of this record is retained verbatim.
For all ECOS-F:2 and successor-tranche work, the colon three-level
form ECOS-F:2:N / ECOS-F:2:M-N is the authoritative identifier form.
The hyphen form ECOS-F-2:N is transitional shorthand only.
No accepted identifier is invalidated; no historical record is
rewritten.
```

## End Of Addendum
