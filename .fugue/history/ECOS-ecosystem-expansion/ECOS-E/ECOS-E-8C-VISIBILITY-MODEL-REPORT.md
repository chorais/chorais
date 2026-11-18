# ECOS-E:8C — Visibility Model Report

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Visibility Model Report (SPC-5)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107…0111 (normative); AP-4/AP-5; E:8B scope report
("deployment-scoped and execution-unscoped"), shared memory assessment
(SHR-4: "substrate partition only; no declared visibility"), namespace
report (no discovery of spaces within a backend); code evidence cited
by path/line.

---

## Principle

**Visibility is a declared property of a space, enforced at operation
time.** Today visibility is the accidental by-product of substrate
co-tenancy: same declaration config ⇒ same data, unowned and undeclared
(P-B5). The model replaces accident with declaration.

## Visibility levels (SPC-5)

| Level | Meaning | Default for |
|---|---|---|
| **owner-private** | Only the owning construct's executions may access | All space kinds (default) |
| **granted** | Named principals hold read/write/observe grants | S-4 Shared Lanes; any space with grants |
| **member-scoped** | Members of the owning assembly (S-3) or persona set may access per the assembly's declaration | S-3 Assembly Space |
| **global-read** | All bound executions in the deployment may read; write remains restricted | S-5 Global Space only |

Rules:

1. **Default deny across spaces.** An execution sees its own Execution
   Memory (AP-4) and the spaces it holds declared or granted access to.
   Nothing else. Cross-space access without a grant fails governance.
2. **Execution Memory is invisible to all other executions** — absolute,
   per CM-1 (AP-4). The three lawful cross-execution routes (persist /
   export / log) are unchanged.
3. **Visibility ≠ content listing.** Even granted read does not imply an
   enumeration surface; content is reached through governed read/search
   operations only.

## Reference without visibility (C-3 question)

**Yes — reference and visibility are separate.** A declaration may
*reference* a space by name (in a composition block, a lineage
reference, or documentation) regardless of whether the referencing
principal holds visibility. Determinations:

- Name resolution is a declaration-time act (the space exists and is
  named); visibility is an operation-time act enforced by governance.
- An ungranted reference resolves but fails at operation time with a
  governance denial — never silently, never with partial data. This
  preserves the FC-004 governance vocabulary (Reject/Warn) at the space
  boundary.
- Rationale: composition declarations must be able to *name* the
  topology (including spaces the composer cannot read) without that
  naming becoming an access path.

## Discoverability (C-3 question)

- **Declared spaces are discoverable** through declaration surfaces
  (the declaring construct's memory configuration) and — recommended —
  a space-observation surface listing spaces, kinds, owners, and
  visibility levels. Today no such surface exists: registry listing
  covers backends only (`memory/registry.py` L183–202); nothing
  enumerates prefixes/collections/namespaces (code evidence, Q7).
  The gap is recorded; implementation belongs to later work units.
- **Undeclared substrate partitions are not discoverable as spaces**
  and have no space identity. They remain observable only as
  configuration (admission metadata, key names only — never values).
- **Invisible content:** content the principal has no grant for is
  invisible and unenumerable; there is no ambient introspection of
  other principals' spaces.

## Disposition

| Acceptance | Outcome |
|---|---|
| SPC-5 Space visibility assessed | Four visibility levels; default deny; reference/visibility separated; discovery gap recorded |
