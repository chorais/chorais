# E — Publication structure recommendation

Status: Advisory. No navigation policy adopted or site generated.

## Recommendation: a hybrid, multi-axis projection

Use the **Chorais platform's meanings, tasks and evidenced capabilities** as the
content basis. Provide audience, capability, architecture, historical and
governance entry views over shared source-qualified content. No single one of
these axes is a complete organising system.

Evidence: explicit developer-oriented entrypoints (E01/E16/E35), six peer platform
components (E24/E34), cross-audience translation gaps (E20/E21), deep historical
context (E22/E25) and distinct governance record classes (E23/E26/E28).
These findings arise from Chorais, not from Lattice's site layout.

| Option | Useful for | Limitation |
|---|---|---|
| Audience-only | Fast role entry | Duplicates concepts and hides cross-role dependencies |
| Capability-only | Task discovery and capability comparison | Can imply implementation/support that only architecture establishes |
| Component/API-only | Engineering reference | Repeats today's repository topology; weak first contact and executive navigation |
| Architecture-only | Responsibilities and rationale | Does not provide operational or adoption journeys |
| Historical/governance-only | Evidence and evolution | Overwhelms first-time users and obscures current scope |
| **Hybrid** | Multiple questions and cross-links | Requires explicit metadata, status and provenance discipline |

## Candidate entry structure

These are recommended view responsibilities, **not an approved sitemap or page
count**:

1. **Understand Chorais:** purpose, platform/component orientation, recorded
   capabilities, non-goals and maturity limits.
2. **Choose a route:** separate End User, Administrator, Developer, AI Engineer,
   Architect, Executive, Enthusiast and Manager routes. Label roles visibly;
   never silently redirect every role into developer onboarding.
3. **Explore capabilities:** runtime execution, orchestration/cognition,
   registry, memory, providers/integration, governance, federation and operator
   tooling. Each capability exposes its component, concept and evidence scopes.
4. **Build and operate:** distinct developer/author and administrator journeys,
   with versioned references and supported-environment limits.
5. **Architecture and decisions:** context, boundaries, contracts, alternatives,
   amendments and implementation-conformance evidence.
6. **Evolution and experiments:** dated eras, reconciliations, retired or
   abandoned directions where explicitly evidenced, and recorded lessons.
7. **Governance and Fugue:** runtime controls separate from programme method;
   authority/review/acceptance records, and Fugue methodology explanations.
8. **Evidence and open knowledge:** source/ADR explorer, interview records,
   unresolved questions, contradictions and missing evidence.

The eight view responsibilities above are a recommendation derived here;
they are not Lattice's eight publication areas. Final subdivision depends on
completion of source analysis and audience evidence.

## Per-page navigation

Recommend stable content identity plus:

- primary/secondary audiences, concepts, capability and component associations;
- domain and era; current/historical/proposed/experimental interpretation;
- relevant patterns, journeys and reference surfaces;
- source passages, evidence limitations and controlling authority where known;
- related items and backlinks, with candidate associations distinguishable from
  evidenced semantic relationships;
- interview provenance and open gaps where relevant.

Audience adaptation changes explanation and sequence, not a source's meaning.
One concept may need scope-specific records, not one synthetic definition.
Keep current and historical material discoverable without placing both in the
same default reference view.

## Publication state is not authority

Retain independent fields for source status, documentary lifecycle,
implementation evidence, interview lifecycle and publication eligibility.
Existing Lattice states demonstrate a useful separation (X04), but their
adoption for Chorais needs an explicit project decision.

Recommend eligibility such as `Publish`, `PublishWithWarning`, `InternalOnly`
and `Unknown`, independent of whether an ADR is Ratified or an interview Held.
These are candidate field values, not newly authorised Chorais statuses.
Until policy is established, `Unknown` must not enter a public package.

Draft publication with warnings may be useful later; this discovery grants no
such permission. Ratified architecture is not equivalent to a supported
installation, implemented feature or proven organisational outcome.

## Historical and evidence navigation

Do not turn every historical source into a normal user-facing page.
Provide curated event/decision views and a filtered source explorer:

`era -> programme/tranche -> commission/work -> assessment/review ->
authority act -> reconciliation/closure -> later amendment/successor`

Links express recorded relationships only. A compilation that cites an act is
not the act; a newer timestamp is not sufficient proof of supersession.
Keep original text unchanged. Derived annotations carry their own provenance.

## Interview navigation

Separate interview topics, candidate investigations, reviewed findings and
controlling closure/hold records. A completed interview can retain unresolved
questions; a Held topic is not completed; publication changes neither state.
The current [candidate register](interview-candidates.json) is not an interview
programme or a set of captured responses.

## Preconditions

Resolve missing project policy, source eligibility, term scope, priority
audience journeys and temporal authority links before implementing this view
model. Report sparse/orphan candidates; never invent relationships to satisfy
the shared graph contract's minimum degree.
