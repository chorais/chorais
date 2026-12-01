# KG-05 Navigation Failure Report

**CHORAIS-KNOWLEDGE-GRAPH-VALIDATION-01 | DRAFT - PENDING REVIEW**

## Actual source-link probe

The frozen system under test comprises 33 Markdown documents: five Foundations,
five reviews, five LX, eight DM, nine IA and the AM-01 record. Following
existing inline/reference-definition links to Markdown files inside that
set, including the starting file:

| Starting document | Reachable | Unreachable |
|---|---:|---:|
| [Foundations Narrative][N] | 5 | 28 |
| [LX-01][LX1] | 10 | 23 |
| [IA-01][IA1] | 33 | 0 |

All 761 scanned local link targets/anchors resolve. That does **not** make
the corpus equally navigable from every entry point. References to a directory,
plain-text filenames/IDs and proposed logical site routes are not current
Markdown-to-Markdown edges. Manual filesystem browsing may find more material;
this probe makes no claim that files are inaccessible in an editor.

This is not a website crawl. No exported site was supplied as the system
under test; no HTTP 404, search failure or broken rendered page is asserted.
New KG report links are excluded from the frozen source probe.

## Failure and difficulty scenarios

| Scenario | Affected Audience | Severity | Where looked / found / insufficient | Suggested Mitigation | Finding |
|---|---|---|---|---|---|
| Start at Narrative and seek a term's current review status | End User, Executive, Technical Enthusiast; any deep-link reader | Major | Original five files link among themselves; no path to the Lexicon/reviews/AM record. The required review trace cannot be completed without an unlinked jump | Commission an explicit current corpus entry/bridge and test reverse routes; do not rewrite semantic edges | KGF-01; Q037/Q039/Q200 |
| Read FR-03 or LX-05 alone and infer AM-01 is still open | Architect, contributor, Manager | Moderate | Historical Open statements are intact; closure is discoverable through IA, not forward from the old snapshot | Surface a subsequent-status pointer while preserving original finding/history | KGF-02; Q038/Q156/Q195 |
| Follow a Resolution prerequisite as if every process use requires Selection first | Developer, AI Engineer | Moderate | DM supplies stage-only conditions, but the reader lacks a paired process/stage worked example | Offer sourced contrast examples or an explicit explanation limit; do not invent a pipeline | KGF-04; Q077/Q078 |
| Encounter the governance projection without its caption | Architect, Executive | Minor | Bare Governs edges omit the design/invocation/evolution qualifiers supplied nearby | Preserve caption and catalogue access with every extracted figure | KGF-05; Q057 |
| Try to interpret context-free without leaving the memory account | AI Engineer, End User | Minor | Sharing role is clear; neither the term entry nor its source expands the phrase | Seek a source-grounded clarification; retain uncertainty meanwhile | KGF-03; Q124 |
| Follow IA logical routes as if they were working website links | All eight audiences | Moderate | IA explicitly describes proposed routes; no actual export establishes routing, base-path or offline behaviour | Validate an authorised rendered prototype before a release claim | KGF-10; Q040/Q115/Q192 |
| Look for installation, payload schemas or a recovery command | Administrator, Developer | Observation | Foundations roles are present but executable procedures are outside scope | State coverage limits and link only genuinely available, authorised deeper references | KGF-06/KGF-13; Q030/Q046-Q048/Q111 |

## Audience routes that resist the challenge

[IA-04][IA4] supplies eight differentiated routes with the same foundation
and six requested route fields. [DM-04][DM4] retains the architect shortcut
and manager-to-programme entrance. Q171-Q178 are answerable as recommendations.
No evidence demonstrates a missing audience definition or a requirement that
managers complete compiler detail first.

However, a route specification is not implemented navigation or a successful
reader study. Q179 remains unanswerable at the requested empirical depth;
KGF-11 records that limitation without inventing failed user research.

[N]: ../../../docs/foundations/foundations-narrative-draft.md
[LX1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[IA1]: ../chorais-website-information-architecture-01/IA-01-site-hierarchy-draft.md
[IA4]: ../chorais-website-information-architecture-01/IA-04-reader-journeys-draft.md
[DM4]: ../chorais-concept-dependency-matrix-01/DM-04-reading-journeys-draft.md
