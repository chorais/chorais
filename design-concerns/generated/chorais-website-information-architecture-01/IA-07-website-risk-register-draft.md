# IA-07 Website Risk Register

**CHORAIS-WEBSITE-INFORMATION-ARCHITECTURE-01 | DRAFT - PENDING REVIEW**

Risks are prospective documentation hazards, not new platform findings,
observed reader failures or implementation vulnerabilities. Severity is an
editorial priority: High threatens meaning/provenance/status; Moderate threatens
usable access or depth; Low concerns bounded presentation. These labels do not
reclassify the original review's Critical/Major/Moderate/Minor findings.

All mitigations are proposed unless the row expressly identifies applied AM-01.
Evidence keys: [FR-01][FR1], [FR-02][FR2], [LX-02][LX2], [LX-05][LX5],
[DM-07][DM7] and [AM-01][AM].

| Risk ID | Category | Severity | Description | Mitigation |
|---|---|---|---|---|
| IAR-01 | Concept | High | A component-led homepage makes Chorais appear to be one language, runtime or model; AC-01/63 | Purpose-first Foundations; C01 definition and shared illustrative scenario |
| IAR-02 | Navigation | High | Site nesting, arrows or next-reading labels imply runtime containment, execution or authority order; AC-50/61 | Explicit reading labels; keep semantic links, context and menus separate |
| IAR-03 | Navigation | Moderate | C01's lack of outgoing semantic edges produces an empty or misleading automatic menu; RSV-05 | Use IA-01 routing, not outward-only graph traversal; do not invent edges |
| IAR-04 | Audience | Moderate | Eight entrances become eight meanings, or executive/manager and administrator/developer routes merge; AC-62 | Shared definitions/scenario/invariants, distinct IA-04 questions and completion points |
| IAR-05 | Audience | Moderate | U/starred visibility cells are treated as verified depth ratings; TG-15/16/17, RSV-03 | Preserve all LX-04 codes and mapping explanations; mark recommendations and untested comprehension |
| IAR-06 | Publication | High | Draft pages, source status or passed validation appear ratified; RSV-10, AC-09/52 | Persistent Draft and publication badges, separate source status, no approval inference |
| IAR-07 | Publication | High | Provenance links expose unapproved records or become unusable when exported; RSV-02 | Disclosure-approved destination/metadata treatment; hold unsupported public claims; actual export link checks |
| IAR-08 | Governance | High | Unqualified diagrams make evolution/design/invocation governance universal or transfer authority; FND-02 | Carry E14/E15/E16 scope and captions with extracted views; Host ownership stays explicit |
| IAR-09 | Anti-Collapse | High | RegistryHub replaces Registry, or Discovery/Selection/Resolution/Admission become synonyms; AC-18-25 | Separate targets and scoped comparison labels; no cross-concept search redirect |
| IAR-10 | Anti-Collapse | High | Replay implies execution, side-effect repetition or recovery; AC-26-33, RSV-04 | Scope chooser, recorded-input qualification, Restart contrast and unverified support notice |
| IAR-11 | Concept | High | Memory reduces to storage lifetime or inherits the engine owner model; TG-06/09/10, FND-03 | Privacy/sharing/attribution explanations; retain context-free uncertainty and unspecified policy/ownership |
| IAR-12 | Anti-Collapse | High | Federation becomes a synonym for topology or boundaries are said to prevent legitimate federation; AC-41-44 | Use amended Level 4 wording and actual independent-authority crossing condition; AM-01 applied |
| IAR-13 | Governance | High | A historic Open AM-01 label is presented as current, or closure erases the original finding | Link original snapshot and subsequent AM-01 record side by side; preserve review history |
| IAR-14 | Search | High | Alias/fuzzy matching merges C17/C06, C31/C15 or C30/C40 | Exact term first; same-concept normalisation only; comparison/sense choices for distinct concepts |
| IAR-15 | Search | High | Search snippets lose negation, scope, source status or hypothetical qualifiers | Qualified snippets and Draft/provenance panel; test the IA-05 query cases on the actual index |
| IAR-16 | Search | Moderate | Missing search index looks like no matching documentation | Explicit unavailable state plus HTML lookup; distinguish failure from out-of-corpus results |
| IAR-17 | Publication | Moderate | Tables/diagrams/mobile/offline navigation are unreadable despite valid Markdown; RSV-09 | Test target renderer, keyboard/focus, catalogue alternatives, project-prefix and file browsing |
| IAR-18 | Concept | High | TG gaps become invented schema, policy, chronology, interoperability or ROI claims; RSV-01/04/06/07/08 | Keep bounded lookup content; obtain claim-specific evidence before deeper assertions |
| IAR-19 | Publication | High | Historical LX/DM manifests are treated as fresh validations of the amended source | Preserve original hashes; record new snapshot and intentional AM-01 delta; no silent manifest refresh |
| IAR-20 | Navigation | Moderate | Direct reference/search entry bypasses meaning, evidence or reservations | Universal IA-02/IA-08 context, return, status and evidence links from every entry point |

## Disposition

AM-01 removes the specific source wording ambiguity, not all future
presentation risks in IAR-12/13. FR-02 RSV-01 through RSV-10 remain visible:
source audit, public export, comprehension, implementation, graph scope, memory
policy, history, empirical outcomes, rendering and authority limitations.

No risk count is used to infer readiness. The evidence-based decision table
is [IA-09](IA-09-publication-readiness-assessment-draft.md).

[FR1]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-01-findings-report.md
[FR2]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-02-reservations-register.md
[LX2]: ../../../website/chorais/generated/foundations-lexicon/LX-02-anti-collapse-index-draft.md
[LX5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
[DM7]: ../chorais-concept-dependency-matrix-01/DM-07-documentation-navigation-recommendations-draft.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
