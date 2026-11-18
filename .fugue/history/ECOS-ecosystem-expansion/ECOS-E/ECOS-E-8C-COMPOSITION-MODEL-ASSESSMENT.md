# ECOS-E:8C — Composition Model Assessment

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Composition Model Assessment (CMP-1…CMP-5; INV-8C-3)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107…0111 (normative); AP-4/AP-5/AP-9; E:8B namespace
report (two-family composition, R-2), FC-005 findings (layered-and-
bridged target); code evidence: single-backend-per-operation
(`context.py` L400–422, `memory/runtime.py` L87–109), per-node backend
override as the only fan-in (`scena_invocation.py` L883–903), no
retrieval fan-out (`memory/pipeline.py`), chorus governance composition
(`orchestration_surface.py` L8292–8459).

---

## Observed composition reality

Composition of *data* does not exist: one backend per operation, no
fan-out across backends/namespaces, the only multi-source merge is the
bridge's local-buffer + one-backend concatenation (`memory/runtime.py`
L110–115). Composition of *governance* exists (chorus memory profile
merges allow/deny/propagate/redact with defined precedence). Any
composition model is therefore a new declared layer — mechanism, not
repair, and implementation is outside E:8C scope.

## Composition determinations (CMP-1…CMP-3)

**Can memory spaces contain other spaces? No — containment is
structural, not record-level.** Spaces contain records; the space
hierarchy (below) is a naming/visibility/ownership containment tree,
not nested storage. This keeps provider namespaces flat (they are flat
today: one prefix / one collection / one db) and avoids recursive
partition semantics no substrate supports.

**Can a memory request span multiple spaces? Yes — only via declared
composition.** A *composition* is a declared, named construct listing
member spaces and a merge strategy. A memory operation against a
composition fans out to the member spaces the requesting principal
holds access to and merges results per the declared strategy. Every
result carries its source-space provenance (attribution preserved — see
Namespace Model Report). Undeclared spanning remains impossible.

**Can composition be dynamic? Membership dynamic, shape static.** A
composition may resolve to different effective member sets per
principal (a principal composes exactly the spaces it has grants for),
but the composition declaration itself is static per deployment.
Spaces are never created dynamically.

**Can composition be hierarchical? One level — no composition-of-
composition.** Compositions reference leaf spaces (S-1…S-5), not other
compositions. Rationale: unbounded composition graphs create
unresolvable visibility questions (a composition of compositions has no
clear owner or visibility) and no evidence demands depth. Revisit only
with evidence.

## INV-8C-3 — Memory Space Hierarchy

The commission's candidate: Global → Shared → Assembly → Scena →
Execution.

**Determination: adopt a declared containment hierarchy, with one
evidence-based amendment — Execution Memory is not a level.** AP-4/CM-1
makes Execution Memory private and non-shareable; AP-9 excludes it from
provider negotiation. A private surface cannot be a containment level
of shareable spaces. Execution Memory sits *outside* the hierarchy as
the private working layer that feeds spaces through the Memory Boundary
(ADR-0110) — the three-layer ratified model (Execution → Boundary →
Provider) already encodes this.

**Adopted hierarchy (provider-memory spaces):**

```
Global (S-5, deployment-owned)
  └─ Shared (S-4 lanes, owner-declared)
       └─ Assembly (S-3, assembly-owned)
            └─ Scena (S-2, scena-owned)
                 └─ Persona (S-1, persona-owned, leaf)
```

- Containment direction = namespace derivation + default visibility
  inheritance *of naming*, never of access (access always requires
  declaration — Sharing Model).
- **Chorus** is the governance composition scope *within a run*
  (existing chorus memory profile governs member spaces); it is not a
  space level (see Taxonomy Report).
- Scena `extends` maps onto the hierarchy as declared lineage: an
  extending scena may reference its parent's space via composition,
  inheriting access per the owner's visibility policy — never ownership.
- This composes, never replaces, the two namespace families (R-2):
  substrate partition (deployment config) remains the physical
  realisation; the hierarchy is the logical layer above it; Family A
  scopes remain the execution-side qualitative vocabulary.

## Disposition

| Acceptance | Outcome |
|---|---|
| CMP-1 Composition model assessed | Declared, named compositions; fan-out via grants |
| CMP-2 Hierarchical composition assessed | Hierarchy adopted with Execution-Memory amendment (evidence-based) |
| CMP-3 Dynamic composition assessed | Dynamic membership within static declared shape; no dynamic space creation |
| CMP-4 Namespace impact assessed | See Namespace Model Report (flat substrates, logical layer above) |
| CMP-5 Composition recommendation produced | One-level declared composition; ADR-0112 consumes |
| INV-8C-3 | Answered: hierarchy adopted with amendment; rationale above |
