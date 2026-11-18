# ECOS-E:8C — ADR Impact Assessment

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** ADR Impact Assessment (ADR-1…ADR-5)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; ADR changes reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Commission constraint: E:8C shall not modify ADRs; it may recommend new
ADRs, amendments, or successors for authority review.

---

## Per-ADR impact review (ADR-1, ADR-2)

| ADR | Impact | Amendment needed? |
|---|---|---|
| **ADR-0107** Memory Layer Separation | None. The taxonomy operates entirely within the ratified separation: spaces exist on the Provider Memory side; Execution Memory remains outside the space hierarchy (private). No decision in this work unit touches the layer model. | **No** |
| **ADR-0108** Execution Memory Contract | Compatibility confirmed. ADR-0108 deliberately left scope-vocabulary extension undefined ("new scopes require a governance-model extension, which this ADR deliberately does not define") and routed "execution-scoped isolation inside the scope store" to this work unit. Determination: scopes remain qualitative (no vocabulary extension); execution isolation is achieved at the space layer and via attribution, not by adding execution dimensions to Family A scopes. This determination is a *consumption* of ADR-0108's deferred decision, not a revision of it. | **No** — determination recorded here, ratifiable via the new-ADR route below |
| **ADR-0109** Provider Memory Contract | None. Namespace-as-declaration-config is preserved verbatim (L-1 layer unchanged); space names resolve onto declaration namespaces rather than replacing them. Providers gain no policy duties. One documentation consequence: the reserved metadata-key scheme (`chorais.*`) must land in the provider configuration documentation surface per ADR-0111 Follow-On — a docs duty, not an ADR change. | **No** |
| **ADR-0110** Memory Boundary Layer | None. Space/composition resolution is consistent with the boundary's translation responsibility ("implements what those concerns decide"); namespace travelling as configuration matches the ratified direction of knowledge. Implementation routing (boundary realises L-2 resolution) is unchanged. | **No** |
| **ADR-0111** Identity Carriage Model | None. Attribution and scoping labels are consumed as designed; the anticipated extension ("scena-level attribution, if adopted, extends the scoping labels via a declared surface — composition/sharing concern") is exactly what the S-2 space + composition model provides. | **No** |

**ADR-2 determination: no amendments required.** All five ADRs absorb
the topology model without revision; the one deferred decision inside
ADR-0108 (scope-store isolation) is discharged by determination and
recorded for ratification through the new-ADR route.

## New ADR need (ADR-3)

**Yes — one new ADR recommended:** **ADR-0112 — Memory Space Topology
(Taxonomy, Ownership, Visibility, Sharing, Composition, Namespace
Model)**, consuming the seven E:8C reports as its evidence basis.

Rationale for a single ADR rather than several: the taxonomy, ownership,
visibility, sharing, composition, and namespace determinations are one
interdependent operating model — fragmenting them would create
partially-ratifiable slices of a single design (the programme has just
recorded, in FC-006's disposition, that co-dependent decisions should be
inherited together). ADR-0112 would depend on ADR-0107…0111 and reopen
none of them.

## Recommendations (ADR-4)

1. **CREATE ADR-0112** — Memory Space Topology, ratifying: five space
   kinds (S-1…S-5); Project rejected; Session reclassified; chorus as
   governance scope not space owner; singular declaration-bound
   ownership; declared visibility with default deny; explicit sharing
   via owner-declared grants (implicit sharing = disclosed co-tenancy,
   superseded per declared space); one-level declared composition;
   Global→Shared→Assembly→Scena→Persona containment hierarchy with
   Execution Memory outside it; three-layer namespace model (substrate
   partition × space name × execution scope) with namespace-scoped ids
   and reserved-key namespacing.
2. **No amendments** to ADR-0107…0111 (determination recorded above).
3. **Documentation alignment duty** (not an ADR act): reserved-key
   scheme and space-visibility configuration surface land in the
   provider configuration documentation per the FC-004B consumed-or-
   disclosed discipline, when implemented.

## Guidance (ADR-5)

- ADR-0112 should be produced as an ADR candidate package for authority
  review following the FC-006 precedent (candidate → quality/DECOR →
  ratification by disposition).
- Successor consumption: E:8D (lifecycle/retention) and E:8E (boundary
  implementation, repair shapes) inherit the topology model through
  ADR-0112 once ratified; until ratification, the E:8C reports are the
  authoritative advisory record.

## Disposition

| Acceptance | Outcome |
|---|---|
| ADR-1 Existing ADR impacts assessed | Per-ADR table — all compatible, none reopened |
| ADR-2 ADR amendment need assessed | None required |
| ADR-3 New ADR need assessed | One new ADR (ADR-0112) |
| ADR-4 ADR recommendations produced | Recommendations 1–3 |
| ADR-5 ADR guidance produced | Candidate-package route; successor consumption noted |
