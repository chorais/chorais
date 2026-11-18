# ECOS-E:8C — Memory Space Taxonomy Report

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Memory Space Taxonomy Report (SPC-1, SPC-2)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107…0111 (normative), APS-MEM-001 (AP-1…AP-10), E:8B
scope/namespace/shared-memory records, FC-005 ownership/boundary reports,
FC-006 architecture reports. Code evidence cited by path/line below.

---

## Foundational distinction

Per ADR-0107, Chorais memory is one concept in two layers. The taxonomy
therefore recognises two kinds of memory surface, and only one of them
hosts *spaces*:

- **Execution Memory surfaces (Family A) — scopes, not spaces.** The
  fixed vocabulary `short_term / long_term / persona / session`
  (`chorais/runtime/memory_adapter.py` L68–79) is *qualitative* — it
  names kinds of working memory (lifetime/purpose), not possessive
  partitions. Scopes are execution-private (AP-4), process-resident, and
  governed per-scope (ADR-0108). Scopes are **not** memory spaces and do
  not participate in the space taxonomy.
- **Provider Memory surfaces (Family B) — spaces.** A *memory space* is
  a named, declared, ownable, governable partition of Provider Memory.
  Per ADR-0109, the namespace identifies the space, not the writer; per
  AP-5, Provider Memory is the authorised sharing surface.

This distinction directly discharges the E:8B finding that the two
namespace families must be *composed*, never conflated (R-2), and the
R-6 requirement that any topology model name which family it governs.

## Space definition

**Memory Space (normative definition proposed):** a named partition of
Provider Memory that (a) is declared by exactly one owning construct,
(b) has an explicit visibility policy, (c) is reachable only through
declared access, and (d) carries attribution on every record via the
ADR-0111 carriage model. A substrate partition (Redis prefix, Qdrant
collection, SQLite db/KV namespace) that is not declared as a space
remains bare co-tenancy — reachable, but not a space.

## Space taxonomy (SPC-1)

Five space kinds are proposed, one rejected, two reclassified:

| Kind | Owner construct | Purpose | Exists today? |
|---|---|---|---|
| **S-1 Persona Space** | persona declaration | A persona's durable memory, readable across its executions | Implicitly — `persona:{id}:{scope}` helper (`chorais/memory/adapter.py` L121–127); persona label in writeback dicts (`memory/runtime.py` L133–139) |
| **S-2 Scena Space** | scena declaration | Memory shared across executions of one scena; replay-attributable via `correlation_id` | No scena namespace exists (E:8B: `scena_context` never reaches memory identity) |
| **S-3 Assembly Space** | assembly declaration | Working memory shared among an assembly's member personas within a chorus run | Partially — assembly has a grammar `memory` field (`Chord.g4` L715–732), `assembly_id` identity (`context.py` L469), and a slot-op store (`execution/memory_store.py`) that is execution-local, not shared |
| **S-4 Shared Lane** | any declaring construct (owner) | Explicitly granted sharing surface between named principals (H-2/H-3 target) | No — sharing is implicit today (P-B5) |
| **S-5 Global Space** | deployment | Deployment-wide declared memory with explicit visibility (H-4 target) | Mechanics exist; no distinguished surface (E:8B §B-4) |
| ~~Project Space~~ | — | **Rejected** — no project construct exists in grammar or runtime; not an alias | Deferred to future family expansion if a project construct is ever adopted |
| ~~Session~~ | — | **Reclassified** — a Family A scope name only; no session object, identity, or lifecycle exists anywhere in the memory path (`memory_adapter.py` L74–79) | Not a space |

**Chorus — governance scope, not a space owner.** The chorus memory
surface (`orchestration_surface.py` L8292–8459) is a *policy*
composition surface (allow/deny/propagate/redact/merge across chorus +
annotations + registry entries). Chorus governs spaces created by its
member constructs; it does not own a space kind. This keeps the taxonomy
one level shallower and matches the code reality.

## Distinct vs alias determinations (SPC-2)

- **"Persona memory" is two different things** and must be family-
  qualified wherever named: the *persona scope* (Family A, qualitative,
  execution-private) and a *Persona Space* (S-1, Family B, shareable by
  declaration). Conflating them repeats the F-8A-1 drift pattern (INV-8B-1).
- **"Workspace" is a registry boundary label, not a space** — the
  default `namespace="workspace"` (`registry.py` L68/L91) is registry
  metadata, not a data partition.
- **"Deployment" is the implicit owner of today's declaration-config
  namespaces.** Every declared space resolves onto a declaration
  namespace; undeclared declaration namespaces remain bare co-tenancy.
- **Execution Memory is not a space and never becomes one** (AP-4, AP-9,
  C-1/C-5). Execution-private persistence, if adopted by E:8D, uses
  provider substrates but remains an Execution Memory facility (AP-10).

## Disposition

| Acceptance | Outcome |
|---|---|
| SPC-1 Memory spaces identified | Five kinds S-1…S-5; two rejections; two reclassifications |
| SPC-2 Space taxonomy documented | This report |

All determinations advisory. ADR impact: see ADR Impact Assessment
(proposed ADR-0112 consumes this taxonomy).
