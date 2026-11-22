# ECOS-F Tranche A
# TSD-1 — Go Module Path Authority Determination

> **Transcription note.** Recorded verbatim from Authority direction supplied
> in session on 2026-11-18. No wording altered. Determination text follows.

---

# TSD-1

## Status

APPROVED

## Determination

The Go module path for the
Lattice repository shall be:

```text
github.com/chorais/lattice
```

## Reason

The selected path aligns with
repository provenance, supports
future import stability, imposes
no architectural coupling, and
avoids a future module-identity
migration.

## Consequence

WP-03 may proceed.

WP-03 shall initialise:

```text
go.mod
```

using:

```text
module github.com/chorais/lattice
```

## End Of Authority Determination
