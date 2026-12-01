# IA-02 Navigation Model

**CHORAIS-WEBSITE-INFORMATION-ARCHITECTURE-01 | DRAFT - PENDING REVIEW**

The [site hierarchy](IA-01-site-hierarchy-draft.md) is a browsing projection.
Neither menu nesting nor next/previous links are platform architecture,
authority rank or execution order. Evidence: [Entry Framework][EF],
[LX-04][LX4], [DM-06][DM6] and [DM-07][DM7].

## Five navigation modes

| Mode | Purpose and proposed behaviour | Strengths | Risks and control |
|---|---|---|---|
| Global Navigation | Home; Foundations; Execution; Participation; Boundaries; Programme; Reference; Learning Paths; Evidence. Keep Search reachable from every page. | Stable entry and escape points; lookup need not follow a course | Eight sections can overwhelm: group visibly without concealing Reference/Evidence; validate on narrow screens |
| Section Navigation | Section overview, local topics, breadcrumb, optional recommended next reading and a route back | Preserves local context and topic-specific entrances | Sidebars can imply required order: label suggestions as reading choices, never execution steps |
| Concept Navigation | Definition lookup; DM context links; LX-03 scoped relationships; LX-02 contrasts; Evidence | Supports non-linear understanding and direct deep links | Mixed link types can imply false dependency: use explicit link labels, never one generic dependency arrow |
| Reference Navigation | Alphabetical LX-01 lookup, C identifiers, LX-02 distinctions, E identifiers in LX-03, gap and visibility indexes | Precise retrieval without a full narrative | Reference-first visits can lose purpose: offer a short purpose/context link, not a forced redirect |
| Audience Navigation | Eight optional routes with a shared foundation, early reminders, optional branches and completion points | Distinguishes administrator/developer and executive/manager needs | Routes can harden into doctrine: no role permissions, hidden content or audience-specific definitions |

## Page-level navigation contract

This is a proposed documentation presentation contract, not a new Chorais
conformance rule. Every projected page, including reference entries, search
results and Evidence views, must expose:

1. **DRAFT - PENDING REVIEW**, plus separate publication state and source revision.
   A source labelled Ratified does not ratify its derived page.
2. Home, section and Learning Paths links; no mandatory onboarding gate.
3. For each discussed concept, its C identifier and LX-01 definition target.
4. Distinct actions: **Context for this explanation** (DM), **Related concept**
   (LX-03 with original scope/direction), **Do not confuse with** (LX-02).
5. Evidence, review findings, reservations and current amendment disposition.
6. A return-to-route option after lookup. Browser Back and an explicit route
   link must work without requiring account/session storage.

Not every concept has a direct finding or dedicated BR entry. Show that limit;
do not manufacture evidence to populate a navigation panel. The design-level
traceability invariant is specified in
[IA-08](IA-08-traceability-architecture-draft.md).

## Sequencing controls

- Start every audience explanation with the same platform/purpose foundation.
- Supply DM contexts inline or by a jump, not compulsory completed pages.
- Mention Host/Boundary/Engine ownership whenever delegation appears; detailed
  integration can remain advanced.
- Let managers go from governance-scope awareness directly to Fugue and records.
- Offer architects early responsibility models and AI engineers early Cognition.
- Keep Replay a scope chooser; Restart is a contrast destination, not a child.
- Do not build menus by outward-only traversal from C01: [FR-04][FR4] explains
  why its incoming explanatory edges are not a ready-made reading tree.

## Static and offline navigation

Propose pre-rendered HTML with ordinary relative links, explicit `index.html`
destinations and bundled local assets. IA-01 routes are logical identifiers;
the exporter must resolve them for the selected base path, including a
GitHub Pages project subdirectory. Do not copy leading-slash logical routes
directly into published links.

Home, tables of contents, alphabetical lookup, evidence notices and all eight
routes must remain usable with JavaScript disabled and under `file://`.
Client-side search can enhance them, but must not be the only way to reach a
term. No external font/CDN or server-side rewrite is required by this design.
Private evidence is not bundled merely to make offline links work.

Before release, test the actual export at a hosting root, a project-prefix
mount and an offline file location; test keyboard navigation, focus, heading
anchors, wide tables and accessible graph alternatives. No export or
accessibility test has been performed by this IA commission.

## Status overlay

[AM-01][AM] satisfies the wording correction; historical open-status statements
remain dated snapshots. Display the later disposition beside them, without
silently rewriting historical findings or promoting any draft.
[IA-09](IA-09-publication-readiness-assessment-draft.md) remains the current
package recommendation, not an authority act.

[EF]: ../../../docs/foundations/documentation-entry-framework-draft.md
[LX4]: ../../../website/chorais/generated/foundations-lexicon/LX-04-audience-visibility-matrix-draft.md
[DM6]: ../chorais-concept-dependency-matrix-01/DM-06-anti-collapse-dependencies-draft.md
[DM7]: ../chorais-concept-dependency-matrix-01/DM-07-documentation-navigation-recommendations-draft.md
[FR4]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-04-website-integration-recommendation.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
