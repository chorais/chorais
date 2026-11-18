# ECOS-E:8C — Findings Report

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Final Determination (all acceptance matrices)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Consumes: Memory Space Taxonomy Report; Ownership Model Report;
Visibility Model Report; Sharing Model Assessment; Composition Model
Assessment; Namespace Model Report; Governance Surface Report;
INV-8C-2 Global Memory Viability; ADR Impact Assessment; the ratified
record (APS-MEM-001, ADR-0107…0111, E:8B/FC-005/FC-006); code evidence
cited per report.

---

## Final Determination

Within the ratified memory architecture, memory ownership, visibility,
sharing and composition operate as follows (advisory, for authority
ratification via the proposed ADR-0112):

1. **Memory spaces exist only on the Provider Memory side.** Five kinds:
   Persona (S-1), Scena (S-2), Assembly (S-3), Shared Lane (S-4), Global
   (S-5). Project Space is rejected (no construct exists); "session" is
   reclassified as a Family A scope name only; chorus is a governance
   scope, not a space owner; Execution Memory is not a space and never
   becomes one (AP-4/AP-9/AP-10).
2. **Ownership is singular and declaration-bound.** Each space has
   exactly one owning construct. Write access may be delegated by
   grant; ownership may not be shared, transferred at runtime, or
   inherited — lineage inherits access, never ownership. Entry-level
   attribution (producing execution, ADR-0111 carriage) is attribution,
   not access control. Providers own storage; the boundary owns
   carriage; executions own their identities (unchanged).
3. **Visibility is declared, default-deny, and reference-separated.**
   Four levels (owner-private, granted, member-scoped, global-read).
   A space may be referenced by name without visibility; ungranted
   access fails governance at operation time. Declared spaces are
   discoverable through declaration surfaces and a recommended
   space-observation surface (gap recorded — none exists today).
4. **Sharing is explicit.** INV-8C-1 answered: explicit sharing is the
   correct target model (five-point evidence case). Sharing is declared
   by the owner as typed grants (read/write/observe), revoked by
   declaration revision. Implicit sharing is classified as disclosed
   co-tenancy — the documented transitional reality, superseded per
   declared space, never ratified as a model.
5. **Composition is declared, one-level, and grant-bounded.** Spaces
   contain records, not spaces. A composition is a named declaration
   that fans out to member spaces the principal can access, merging per
   declared strategy with per-space provenance preserved. Membership is
   dynamic within a static declared shape; no dynamic space creation;
   no composition-of-composition.
6. **The namespace model composes three layers** (R-2 discipline):
   substrate partition (L-1, unchanged declaration config), space name
   (L-2, new — derived from declared construct identities,
   replay-stable, execution-unique segments excluded), execution scope
   (L-3, unchanged Family A vocabulary). Collision prevention becomes a
   platform expectation: registry-unique construct ids, namespace-
   scoped entry ids (closing the P-B2 overwrite surface), reserved
   metadata keys under a platform prefix (documentation duty per
   ADR-0111).
7. **Governance surfaces:** read/write explicit and per-space
   (scope-model controls carry over); share/compose/delegate
   declaration-time and owner-governed; observation implicit only for
   own operations. Error semantics use the accepted FC-004 vocabulary;
   Filtered remains Reserved.
8. **Hierarchy (INV-8C-3):** Global → Shared → Assembly → Scena →
   Persona, with one evidence-based amendment to the commission's
   candidate: Execution Memory is not a level (private per AP-4); it
   sits outside the hierarchy, feeding spaces through the Memory
   Boundary. Chorus governs within a run.
9. **Global memory (INV-8C-2):** valid, useful, governable — adopted as
   S-5 with strict constraints (declared-only, write-restricted,
   attribution mandatory). Ambient globality is rejected.

## Acceptance matrix

| Area | Items | Outcome |
|---|---|---|
| Spaces | SPC-1…SPC-5 | ✅ all determined (Taxonomy, Ownership, Visibility reports) |
| Sharing | SHR-1…SHR-5 | ✅ all determined (Sharing Model Assessment; INV-8C-1 answered) |
| Composition | CMP-1…CMP-5 | ✅ all determined (Composition + Namespace reports; INV-8C-3 answered) |
| Governance | GOV-1…GOV-5 | ✅ all determined (Governance Surface Report) |
| ADR Impact | ADR-1…ADR-5 | ✅ all determined (ADR Impact Assessment; ADR-0112 recommended) |
| Investigations | INV-8C-1, INV-8C-2, INV-8C-3 | ✅ all answered with evidence |

## Explicit non-scope honoured

No boundary implementation, protocol repair, bridge repair, payload
conversion, or provider changes (consumer E:8E); no lifecycle,
retention, hibernate, recovery, or replay policy (consumer E:8D); no
memory-architecture reopening (governed by ADR-0107…0111). No ADRs were
modified.

## Honest findings

1. **The topology model is design, not reality.** L-2 space names,
   grants, compositions, and the space-observation surface do not exist
   in code. Realisation routes: space/composition resolution → boundary
   implementation (E:8E consumer); observation surface → future
   platform work; provider documentation alignment → FC-004B docs
   surface. Until implemented, ADR-0107's recorded caveat applies
   mutatis mutandis: the adopted model documents direction, not current
   behaviour.
2. **Implicit sharing persists until superseded.** The explicit-sharing
   determination cannot be enforced by this concern; today's ambient
   co-tenancy and the P-B2 overwrite surface remain live behaviours
   until spaces are declared and the boundary realises namespace
   scoping.
3. **Dead-declared surface noted:** `memory_write_policy.
   write_visibility (local|global)` is declared and validated but
   storage-inert (`scena_invocation.py` L760–826). The S-1…S-5 model
   supersedes it conceptually; its fate (consume, map, or retire) is an
   implementation decision for the boundary work, recorded here for
   routing.
4. **Hierarchy amendment is a deliberate deviation** from the
   commission's candidate (Execution as a level) — grounded in AP-4/
   AP-9, recorded explicitly so the authority can confirm or restore
   the candidate form at ratification.
5. **No new code executed and no tests run** (design work unit);
   evidence is record synthesis plus code verification (paths/lines
   cited per report).

## Successor inheritance

- **ECOS-E:8D** inherits: the space taxonomy (S-1…S-5) as the surfaces
  lifecycle/retention policy attaches to; the determination that
  runtime revocation/eviction is lifecycle-owned; execution-private
  persistence namespaces remain Execution Memory facilities (AP-10)
  keyed on execution-unique identity, outside L-2 shared space names.
- **ECOS-E:8E** inherits: namespace-resolution and space-governance
  enforcement as boundary implementation responsibilities; the
  write_visibility inert-surface disposition; the reserved-key
  documentation duty; the continuing F-8A-1/payload-divergence repair
  constraints (boundary translation, metadata carriage, providers never
  execution-aware).
- **ECOS-E:9/E:10** inherit: the topology model via the proposed
  ADR-0112 once ratified.

## Contract state

Unchanged: CED-15/17 Remain Open; AE-7 Remain Open (consumer E:8E);
PR-2 escalation candidate retained; F-8A-1 RECORDED (consumer E:8E);
CR-002/CR-005 ROUTED. Awaiting: E:8C authority closure; ADR-0112
candidate production decision (if commissioned); **ECOS-E:8D
commission** (next in sequence) — not self-created.
