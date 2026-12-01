# IA-01 Site Hierarchy

**CHORAIS-WEBSITE-INFORMATION-ARCHITECTURE-01 | DRAFT - PENDING REVIEW**

## Scope and evidence

This is a proposed information architecture for the existing Foundations
publication package, not the complete historical Chorais estate. It creates
neither website pages nor a new platform model. The nine IA documents are
design recommendations; all source concepts remain Draft.

The five Foundations drafts are consumed through the
[Narrative][N], [Graph][G], [Audience Matrix][A], [Boundary Register][BR] and
[Entry Framework][EF]. The actual review and Lexicon locations differ from
earlier shorthand paths; their existing files are referenced, not duplicated.
[DM-01][DM1] through [DM-08][DM8] supply the available dependency analysis.
No new dependency scores or semantic edges are derived here.

**Amendment overlay:** [AM-01 application and review][AM] closes the required
wording correction. FR-01 through FR-05, LX-05 TG-21 and the Dependency suite
retain their pre-amendment snapshot statements. Read those with this subsequent
record, not as evidence that AM-01 is still open or that publication is approved.
All other findings and reservations remain as recorded.

## Proposed site map

Paths below are logical publication routes, **not existing files or deployed
URLs**. A nested item is a browsing location, not Contains, ownership or
execution order. An anchor is a section of its parent page, not another
definition. C identifiers retain the existing graph inventory.

```text
Home                                              /
Foundations                                       /foundations/
    What Is Chorais (C01)                         /foundations/what-is-chorais/
    Why Chorais Exists                            /foundations/why-chorais-exists/
    Organised Intelligence                        /foundations/organised-intelligence/
    Governance First (C02)                        /foundations/governance-first/
        Runtime Governance (C11)                  #runtime-governance
        Architectural Governance (C12)            #architectural-governance
        Programme Governance (C13)                #programme-governance
Execution                                         /execution/
    Chord (C03)                                   /execution/chord/
        Scena (C36), later lookup                  #scena
    Runtime (C04)                                 /execution/runtime/
        EffectiveIR (C37), later lookup            #effectiveir
    Cognition (C05)                               /execution/cognition/
        Personas (C35)                            #personas
    Participants (C39)                            /execution/participants/
Participation                                     /participation/
    Registry (C06)                                /participation/registry/
        RegistryHub (C17), implementation view     #registryhub
        Registry Identity (C18)                    #registry-identity
    Discovery (C19)                               /participation/discovery/
        Candidate Sets (C20)                      #candidate-sets
    Selection (C21)                               /participation/selection/
    Resolution (C22)                              /participation/resolution/
    Admission (C23)                               /participation/admission/
    Freeze (C24)                                  /participation/freeze/
    Providers (C40)                               /participation/providers/
Boundaries                                        /boundaries/
    Engine Boundaries (C09)                       /boundaries/engine-boundaries/
        Host (C14)                                #host
        Boundary (C15)                            #boundary
        Engine (C16)                              #engine
        Envelopes (C38), bounded lookup             #envelopes
    Memory (C07)                                  /boundaries/memory/
        Execution Memory (C29)                    #execution-memory
        Provider Memory (C30)                     #provider-memory
        Memory Boundary (C31)                     #memory-boundary
    Federation (C08)                              /boundaries/federation/
        Authority Domains (C32)                   #authority-domains
    Replay (C25), scope chooser                    /boundaries/replay/
        Selection-Equivalence Replay (C26)         #selection-equivalence-replay
        Recorded-Artefact Replay (C27)             #recorded-artefact-replay
    Restart (C28), contrast not replay subtype     /boundaries/restart/
Programme                                         /programme/
    Fugue (C10)                                   /programme/fugue/
    Records (C33 Programme Records)                /programme/records/
    Working State (C34)                           /programme/working-state/
Reference                                         /reference/
    Foundations Lexicon (40 LX-01 term anchors)     /reference/lexicon/
    Anti-Collapse Index (LX-02)                     /reference/anti-collapse/
    Relationship Index (LX-03)                     /reference/relationships/
    Audience Visibility Matrix (LX-04)             /reference/audience-visibility/
    Terminology Gaps (LX-05, amendment annotated)   /reference/terminology-gaps/
    Dependency Suite (DM-01 through DM-08)           /reference/dependencies/
Learning Paths                                    /learning-paths/
    Executive                                     /learning-paths/executive/
    Manager                                       /learning-paths/manager/
    Architect                                     /learning-paths/architect/
    Developer                                     /learning-paths/developer/
    AI Engineer                                   /learning-paths/ai-engineer/
    Administrator                                 /learning-paths/administrator/
    End User                                      /learning-paths/end-user/
    Technical Enthusiast                          /learning-paths/technical-enthusiast/
Evidence                                          /evidence/
    Corpus and source map                          /evidence/sources/
    Review findings (FR-01)                        /evidence/findings/
    Reservations (FR-02)                           /evidence/reservations/
    Amendments (FR-03 plus AM-01 record)             /evidence/amendments/
    Integration review (FR-04)                     /evidence/integration-review/
    Publication status (FR-05 plus IA-09 overlay)   /evidence/publication-status/
```

The four initial Foundations topics reuse Narrative sections 1-4; Organised
Intelligence is a topic heading, not a new forty-first concept. Home offers
purpose, a visible Draft notice, the eight routes and direct reference lookup.
It does not lead with the graph or claim a demonstrated provider workflow.

## Major-section justification

| Section | Reason and source | Guardrail |
|---|---|---|
| Home | Purpose-first entrance, Narrative sections 1-3 and [FR-04][FR4] | No product-readiness, ROI or implementation promise |
| Foundations | Level 1 and LX-04 Foundations cluster | Awareness of three scopes, not a hierarchy of institutions |
| Execution | Level 2 and LX-04 Execution cluster | Description, execution and reasoning cooperate; not a containment stack |
| Participation | Level 3 and LX-04 Participation cluster | Stage comparisons stay scoped; not a universal pipeline |
| Boundaries | Corrected Level 4; [DM-07][DM7] topic-specific entrances | Memory is relevant to ordinary execution; federation requires an authority crossing |
| Programme | Level 5 and LX-04 Programme cluster | Direct manager shortcut; no runtime authority assigned to Fugue |
| Reference | [LX-01][LX1] through [LX-05][LX5], plus Dependency suite | One definition source, no reconstructed glossary or dependency analysis |
| Learning Paths | Eight audience rows, LX-04, [DM-04][DM4] | Recommended explanations, not validated audience research |
| Evidence | Narrative provenance and FR-01 through FR-05 | Disclosure-aware source navigation; draft and review status remain visible |

Primary concept placements reuse LX-04's five clusters. Governance scope
mechanics are revisited from Boundaries/Programme without creating duplicate
definitions. Early ownership reminders, participants and the provider example
can appear before their detailed landing sections.

## Package navigation

[IA-02 Navigation](IA-02-navigation-model-draft.md) specifies movement;
[IA-03 Routing](IA-03-concept-routing-matrix-draft.md) maps all 40 concepts;
[IA-04 Journeys](IA-04-reader-journeys-draft.md) supplies eight routes;
[IA-05 Search](IA-05-search-and-discovery-design-draft.md) specifies lookup;
[IA-06 Cross-links](IA-06-cross-link-strategy-draft.md) preserves distinctions;
[IA-07 Risks](IA-07-website-risk-register-draft.md) records hazards;
[IA-08 Traceability](IA-08-traceability-architecture-draft.md) preserves evidence;
[IA-09 Readiness](IA-09-publication-readiness-assessment-draft.md) separates
candidate suitability from release evidence.

[N]: ../../../docs/foundations/foundations-narrative-draft.md
[G]: ../../../docs/foundations/foundation-concept-graph-draft.md
[A]: ../../../docs/foundations/audience-translation-matrix-draft.md
[BR]: ../../../docs/foundations/boundary-register-draft.md
[EF]: ../../../docs/foundations/documentation-entry-framework-draft.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
[FR4]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-04-website-integration-recommendation.md
[LX1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[LX5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
[DM1]: ../chorais-concept-dependency-matrix-01/DM-01-concept-dependency-matrix-draft.md
[DM4]: ../chorais-concept-dependency-matrix-01/DM-04-reading-journeys-draft.md
[DM7]: ../chorais-concept-dependency-matrix-01/DM-07-documentation-navigation-recommendations-draft.md
[DM8]: ../chorais-concept-dependency-matrix-01/DM-08-lexicon-integration-review-draft.md
