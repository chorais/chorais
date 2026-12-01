# DM-01 Concept Dependency Matrix

**CHORAIS-CONCEPT-DEPENDENCY-MATRIX-01 | DRAFT - PENDING REVIEW**

## Basis and interpretation

The primary reference layer is [LX-01 definitions][LX1],
[LX-02 distinctions][LX2], [LX-03 relationships][LX3],
[LX-04 visibility][LX4] and [LX-05 gaps][LX5]. Definitions are referenced,
not regenerated. Categories below reuse LX-01 unchanged. C identifiers locate
its term entries; introduction levels reuse LX-04, including its qualified
early mentions, starred mappings and audience overrides.

The supplied Lexicon paths resolve to the existing generated suite, not a
second copy under the foundations directory. The supplied review paths resolve
to the existing [commission review directory][REV]. Neither suite was moved.
The five foundations drafts remain supporting inputs through those references.
All 15 input fingerprints are preserved in [the manifest](generation-manifest.json).

**Requires Understanding Of** means recommended role-level context supplied
before or within an explanation, not a required completed page or course.
These proposed Type A learning contexts are justified individually in
[DM-03](DM-03-learning-dependencies-draft.md). They are not new semantic edges.
The common purpose-first opening supplies C01/C02 together; roots have no
formal prerequisites. Extra scoped comparisons are listed separately.

**Helps Explain** is only an outgoing Explains projection from LX-03, not a
new catalogue or a reversal of every graph edge. A dash means no such edge
recorded, not that the concept is unhelpful. C01's incoming explanatory edges
do not make its components introductory prerequisites.

**Common Misunderstandings:** recurrence is Unknown for every row. AC references
are distinctions or preventive risks, not observed reader errors. Known
clarifications in BR-05/06/07/08/12 retain their bounded status; BR-12 records
a clarification need, not proven erroneous belief.

## Matrix

| Concept | Category | Requires Understanding Of | Helps Explain | Common Misunderstandings: distinction/risk only | Recommended Introduction Level |
|---|---|---|---|---|---|
| C01 Chorais | Platform Concept | None | - | AC-01/63 | L1 |
| C02 Governance | Governance Concept | None | C01 (E01) | AC-05/06/07/08 | L1 |
| C03 Chord | Language Concept | C01 | C01 (E02) | AC-02/04 | L2 |
| C04 Runtime | Execution Concept | C01 | C01 (E03) | AC-01/03 | L2 |
| C05 Cognition | Cognition Concept | C01 | C01 (E04) | AC-03/04/54 | L2; AI first, EU intermediate |
| C06 Registry | Registry Concept | C39, C02 | C01 (E05) | AC-18/19 | L3; overview distinct from internals |
| C07 Memory | Memory Concept | C04 | C01 (E06) | AC-34/35/36 | L4 family mapping; EU/AI intermediate |
| C08 Federation | Federation Concept | C32 | C01 (E07) | AC-41/42/43/44 | L4; architect/enthusiast intermediate |
| C09 Engine Boundaries | Boundary Concept | C04, C02 | C01 (E08) | AC-13/14/15/17 | L2 rule; L4 detail; architect early |
| C10 Fugue | Programme Concept | C13 | C01 (E09) | AC-45/46/47 | L5; manager first |
| C11 Runtime Governance | Governance Concept | C02 | - | AC-06/07/10 | L1 awareness; L4 detail |
| C12 Architectural Governance | Governance Concept | C02 | - | AC-06/08/11 | L1 awareness; L4 detail |
| C13 Programme Governance | Governance Concept | C02 | - | AC-07/08/09/12 | L1 awareness; L5 detail |
| C14 Host | Boundary Concept | C09 | - | AC-13/14/17 | L2 rule; L4 detail |
| C15 Boundary | Boundary Concept | C09 | - | AC-14/15/16 | L2 rule; L4 detail |
| C16 Engine | Boundary Concept | C09 | - | AC-13/14/17 | L2 rule; L4 detail |
| C17 RegistryHub | Registry Concept | C06 | C06 (E22) | AC-18/19 | L3; per-audience depth U |
| C18 Registry Identity | Registry Concept | C06, C02 | C06 (E23) | AC-23/58 | L3; AD first mapping |
| C19 Discovery | Registry Concept | C06 | C06 (E24) | AC-20 | L3; per-audience depth U |
| C20 Candidate Sets | Registry Concept | C06 | C19 (E25) | AC-24 | L3; TG-04 |
| C21 Selection | Registry Concept | C20, C19 | - | AC-20/21/24 | L3; per-audience depth U |
| C22 Resolution | Registry Concept | C06, C02; C21 only for stage comparison | - | AC-21/22/25 | L3; DV/AI intermediate |
| C23 Admission | Registry Concept | C06, C02; C22 only for stage comparison | - | AC-22/23/59 | L3; TG-05 |
| C24 Freeze | Registry Concept | C21 | - | AC-26/28/30 | L3 role; L4 comparison |
| C25 Replay | Execution Concept | C04; C24 only for selection-replay comparison | - | AC-26/27/29/32 | L4; AD intermediate |
| C26 Selection-Equivalence Replay | Execution Concept | C25, C24 | - | AC-29/30 | L4; AD intermediate mapping |
| C27 Recorded-Artefact Replay | Execution Concept | C25, C09 | - | AC-29/31/32 | L4; AD intermediate mapping |
| C28 Restart | Execution Concept | C04 | C04 (E33) | AC-27/28/33 | L4; support unverified |
| C29 Execution Memory | Memory Concept | C07 | C31 (E37) | AC-34/35/40 | L4; EU/AI intermediate mapping |
| C30 Provider Memory | Memory Concept | C07 | C31 (E38) | AC-34/36/39 | L4; TG-06/FND-03 retained |
| C31 Memory Boundary | Boundary Concept | C29, C30 | - | AC-37/38/60 | L4; architect advanced mapping |
| C32 Authority Domains | Federation Concept | C02 | - | AC-41/42/43 | L4; before federation crossing |
| C33 Programme Records | Programme Concept | C10 | C10 (E41) | AC-48/49 | L5; manager intermediate |
| C34 Working State | Programme Concept | C10 | C10 (E42) | AC-48/49 | L5; manager intermediate |
| C35 Personas | Cognition Concept | C05 | - | AC-54/56; no recurrence evidenced | L2; AI first, EU intermediate |
| C36 Scena | Language Concept | C03 | C03 (E44) | AC-57; no term-specific error evidenced | L2 later detail; TG-01 |
| C37 EffectiveIR | Execution Concept | C04 | C04 (E45) | AC-57; no term-specific error evidenced | L2 later detail; TG-02 |
| C38 Envelopes | Boundary Concept | C09 | - | No term-specific error evidenced; TG-03 | L4 |
| C39 Participants | Participation Concept | C01 | - | AC-56/63 | L1 premise; L2 roles |
| C40 Providers | Participation Concept | C39 | - | AC-54/55/59 | L1 example; L3 role mapping |

Other graph classes remain available in LX-03 without being converted into
Explains edges or automatically into reading dependencies.

## Four dependency types and companion outputs

| Type | Meaning here | Where analysed |
|---|---|---|
| A Conceptual | Context needed for the chosen explanatory depth | [DM-02](DM-02-foundational-concepts-draft.md), [DM-03](DM-03-learning-dependencies-draft.md) |
| B Anti-collapse | Contrast needed before using a potentially misleading shortcut | [DM-06](DM-06-anti-collapse-dependencies-draft.md) |
| C Audience | Existing first/intermediate/advanced guidance and qualified shortcuts | [DM-04](DM-04-reading-journeys-draft.md) |
| D Documentation | Explanation/evidence needed before a deeper teaching claim | [DM-05](DM-05-concept-bottlenecks-draft.md), [DM-07](DM-07-documentation-navigation-recommendations-draft.md) |

[DM-08](DM-08-lexicon-integration-review-draft.md) assesses reuse, extension and
remaining limits. No definition, authority, execution, deployment or implementation
hierarchy is created. All source review findings remain open as recorded.

[LX1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[LX2]: ../../../website/chorais/generated/foundations-lexicon/LX-02-anti-collapse-index-draft.md
[LX3]: ../../../website/chorais/generated/foundations-lexicon/LX-03-relationship-index-draft.md
[LX4]: ../../../website/chorais/generated/foundations-lexicon/LX-04-audience-visibility-matrix-draft.md
[LX5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
[REV]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/
