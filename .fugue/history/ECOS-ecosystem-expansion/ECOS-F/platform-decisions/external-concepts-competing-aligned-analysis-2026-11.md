# Externally Sourced Competing And Aligned Concepts Analysis — ECOS-F Part 1 Architecture Impact Assessment

## ECOS-F Platform Decisions Artefact

---

# Status

```text
External Concepts Impact Assessment (recorded analysis)

NOT an ADR
NOT an Authority Act
NOT a Future Concern Registration
NOT a Design Note (it recommends Design Notes; it is not one)
NOT an implementation or technology selection
NOT a design change to ECOS-F
```

Recorded at the direction of the Programme Owner, 2026-11-18,
following the platform-decisions analysis-placement precedent
(registry-families, registry-identity-addressability,
registryhub-topology, nested-lattice-registry-hierarchy).

Recording context: this assessment was produced during implementation
planning discussions for Lattice (ECOS-F Part 2). External concepts
from knowledge systems, agent memory, semantic web, and
argumentation literature were reviewed against the ECOS-F Part 1
architecture to determine whether equivalent capabilities already
exist, whether existing hooks are sufficient, and whether future
extension points or blind spots should be documented.

The goal of this exercise was explicitly NOT to introduce new scope.
No design changes are made or assumed by this record.

---

# Inputs Consumed

## Recorded Programme Material (authoritative)

Corpus root: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`

```text
shared-understanding/knowledge-ontology.md
shared-understanding/knowledge-foundations.md
shared-understanding/synaptic-model.md
shared-understanding/engram-model.md
shared-understanding/perspective-model.md
shared-understanding/understanding-model.md

platform-decisions/PSU-004-identity-authentication-attribution.md
platform-decisions/PSU-005-governance-and-core-boundary.md
platform-decisions/PSU-007-reference-resolution-knowledge-lifecycle.md
platform-decisions/PSU-008-understanding-lifecycle-divergence-maturity.md

implementation-architecture/IA-01-persistence-contract.md
implementation-architecture/IA-02-reference-contract.md
implementation-architecture/IA-03-addressability-and-resolution-contract.md
implementation-architecture/IA-04-query-discovery-contract.md
implementation-architecture/IA-05-understanding-and-evaluation-contract.md
implementation-architecture/IA-06-stimulus-surface-contract.md
implementation-architecture/IA-07-knowledge-evolution-contract.md
implementation-architecture/IA-08- engram-lifecycle-and-maturity-contract.md
implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md
```

Programme-level concern material (outside the history root):

```text
.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md
.fugue/future/future-concern-register.md
```

## External Concept Material (context only, not evidence)

The eight concepts under review originate in external literature
(perspective and lens reasoning, computational argumentation,
agent-memory reinforcement models, RDF reification, RDF Named
Graphs, Wikidata qualifiers and provenance). External system names
are used purely as naming context for the concepts. No external
source was treated as evidence for any claim about ECOS-F; every
architectural claim below cites the corpus only.

## Corpus State Note

A previous observation that several IA artefacts and PSU-007 were
zero-byte on disk is now resolved: `IA-01` through `IA-09` and
`PSU-007` are all populated at recording time and were consumed in
full or in part as cited.

---

# Evidence Discipline

- Every architectural claim is cited as `<path> <locator>`.
- Corpus-verified statements are stated as fact; judgements and
  interpretations are labelled as such.
- Where the assessment corrects an earlier session observation
  (e.g. the location of the Engram `Validity` field), the correction
  is recorded inline.

---

# Concept 1 — Perspective Topology

## Summary

External pattern: relationships between Perspectives made first-class
(e.g. Finance `supports` Commercial; Legal `constrains` Commercial;
Customer `challenges` Sales).

## Existing Architectural Hook(s)

- `shared-understanding/perspective-model.md` F:4.1 — a Perspective
  influences how Knowledge is interpreted; F:4.17 is recorded as the
  complete Perspective Data Model and Understanding Topology
  (perspective-model.md L111-112, F:4.17 at L3083).
- Cross-perspective understanding is already a registered future
  concern: `shared-understanding/engram-model.md` Future Concerns
  Register, `F5-FC7 - Cross-Perspective Understanding`
  (engram-model.md L1786).
- Perspective-register concerns F4-FC2 and F4-FC3 are preserved in
  the perspective model (perspective-model.md L3946, L3954).
- Engram-level relationships already support `Engram ↔ Engram`
  abstraction (engram-model.md F:5.8, L869), and Engrams carry
  Perspective Identity (perspective-model.md F:4.13, L1970), so
  perspective-relative understanding artefacts can already be
  related without a new artefact class.

## Architectural Fit Score

3 / 5.

## Blast Radius Assessment

Low-to-moderate. Perspective-to-Perspective relationships are not
first-class in the current model (inference, based on F:4.17's data
model scope and the absence of a perspective-relationship vocabulary
in the corpus). Adding them would touch the Perspective Data Model
(F:4.17), potentially the Understanding Event context, and
governance of a new relationship vocabulary — but the Engram-level
route (F:5.8, F5-FC7) already provides an evolutionary path without
schema change.

## New Capability or Existing Capability?

Existing capability at Engram grade; not-yet-existing at
Perspective-artefact grade.

## Recommended Action

**No Action.** F5-FC7 and F4-FC2/FC3 are the recorded homes. The
topology is available as an emergent pattern via Engram
relationships. If Part 2 planning later wants first-class
perspective relationships, that is a Future PSU / Future ED
conversation, not a Part 1 change.

---

# Concept 2 — Lens Relationship Modelling

## Summary

External pattern: relationships between Lenses (e.g. Strategic
`broadens` Operational; Security `overrides` Convenience).

## Existing Architectural Hook(s)

- `shared-understanding/perspective-model.md` F:4.4 Lens
  Composition — a Lens may be composed from multiple Lenses;
  composition defines the order in which significance, vocabulary,
  thresholds and relationship preferences are applied (L195-201).
- F:4.6 Compound Lens Composition — ordered compositions of Lenses
  with explicit composition modes (Merge etc.) and recorded
  conflict-resolution expectations (L336-443, Finding F:4.6 at
  L480-483).
- F:4.10 Lens Conflict Resolution and Constraint Accumulation —
  lens conflict is modelled as distinct from knowledge conflict,
  with candidate conflict categories including Vocabulary Conflict
  (L957-1036).

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

Low. Composition ordering and conflict machinery already express
the two example semantics: `overrides` is composition-order plus
conflict resolution (F:4.6/F:4.10); `broadens` is composition
combining lenses. A named lens-to-lens relationship vocabulary would
be additive, not structural.

## New Capability or Existing Capability?

Existing capability. Named lens-relationship semantics would be a
vocabulary increment within existing machinery.

## Recommended Action

**No Action.** Understanding Event behaviour is already defined
against composed lens stacks, not lens-pair relationships; a Lens
Network layer would alter that behaviour for little gain.

---

# Concept 3 — Argumentation Networks

## Summary

External pattern (computational argumentation): richer relationship
semantics beyond derivation — Supports, Challenges, Contradicts,
Qualifies, Weakens, Strengthens, Invalidates.

## Existing Architectural Hook(s)

- `shared-understanding/synaptic-model.md` §9 Relationship
  Vocabulary with a Core Vocabulary (synaptic-model.md L384-391)
  and A.3 Relationship Vocabulary Governance as the recorded
  open governance question for vocabulary extension (L1006-1007).
- §11 Contradiction — Synaptic models contradiction but does not
  necessarily resolve it; uncertainty and contradiction are distinct
  (synaptic-model.md L528-583, F:3.7 at L844-845).
- A.4 Relationship Contradiction with open questions including
  whether contradiction itself can become Knowledge (L1052-1070).
- Relationship data model carries Confidence, Contradictions, and
  Metadata fields (synaptic-model.md Addendum B, L1356; candidate
  structure L1402; Contradictions L1657; Metadata "Reserved for
  future evolution" L1673-1674).
- Confidence evolves through evidence accumulation at relationship
  grade (synaptic-model.md §6), corroborated by `corroborates`
  vocabulary (knowledge-ontology.md F:1.9/F:1.10, per ED-31 §6.1).

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

Low, provided the verbs are introduced as relationship vocabulary
rather than as a new mechanism. Challenges/Contradicts map onto
existing contradiction modelling (§11, A.4); Strengthens/Weakens
map onto evidence-accumulated confidence (§6); Qualifies overlaps
the qualifier gap recorded under Concept 8; Invalidates maps onto
supersession semantics. Governance impact flows through A.3
(vocabulary governance) rather than through Assertion or Engram
schema change.

## New Capability or Existing Capability?

Existing capability with a vocabulary extension point. The verbs are
relationship types, not new structures.

## Recommended Action

**Design Note.** Map the argumentation verb set onto the Core /
Extended relationship vocabulary (synaptic-model.md §9), the
contradiction model (§11, A.4), and relationship Confidence
evidence accumulation; route vocabulary admission through open
question A.3. No mechanism change proposed. Note explicitly that
`Qualifies` touches the Concept 8 qualifier gap and should not be
resolved by baking qualifiers into relationship statements.

---

# Concept 4 — Emergent Confidence

## Summary

External pattern: confidence partially emergent from network
structure — supporting/contradicting assertions, authority
weighting, usage signals, validation history.

## Existing Architectural Hook(s)

- Canonical vs Perspective confidence already separated:
  `shared-understanding/knowledge-foundations.md` Addendum B
  Assertion Data Model — Canonical Confidence and Perspective
  Confidence Profiles (L614-615).
- Relationship confidence evolves through evidence accumulation
  (synaptic-model.md §6).
- Understanding Events produce Confidence Adjustment Candidates as
  outputs (understanding-model.md §10, per ED-31 §6.1 row 8).
- Engram Trust metadata exists but trust is Governance-determined
  (perspective-model.md F:4.13 L1980; F:7 §7 per ED-31 §6.2).
- `shared-understanding/engram-model.md` F:5.9 Challenge / Review /
  Reconstitution (L990, L1110) and F:5.10 Decay and Dormancy
  (L1118, L1218) supply validation and usage lifecycle signals.
- `platform-decisions/PSU-008-understanding-lifecycle-divergence-maturity.md`
  PSU-008.16 and PSU-008.17 record the emergent-maturity position
  (L586, L616) — maturity emerges from lifecycle participation
  rather than being a stored property.

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

Low when read as confirmation of existing direction. The corpus
already treats confidence as multi-source and perspective-relative;
network-derived signals (support/contradiction counts, usage,
validation) are precisely the inputs ED-31 classifies per grade.
The hazard is any single global confidence computation absorbing
signal plumbing — that would cross ED-31's recorded boundaries.

## New Capability or Existing Capability?

Existing capability, partially emergent already. Fully emergent
confidence computation would be new, and its home is ED-31.

## Recommended Action

**No Action.** Aligns with ED-31 §5/§6.2 partial answers (stimuli
can influence Confidence at relationship grade; mechanism is
grade-local) and with the PSU-008.16/.17 emergent-maturity posture.
Confidence computation extensibility is exercised under ED-31's
stimulus doctrine, with ADR-0128 (no-tenth-surface) and
ADR-0131/0138 (source-anchoring) as standing boundaries
(ED-31 §4, L214-219).

---

# Concept 5 — Stimulus-Driven Knowledge Evolution

## Summary

External pattern (agent memory systems): recency, frequency,
reinforcement, validation, challenge, usage as drivers of knowledge
evolution.

## Existing Architectural Hook(s)

- ED-31 — Stimulus Surface, Reinforcement And Memory Telemetry is
  the designated home for this entire concept family
  (.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md).
  Its §6.1 artefact classification (L274-288) maps usage signals to
  existing corpus artefacts, its §7 ownership analysis (L315-324)
  assigns every signal grade an existing home, and its §7
  anti-pattern boundary (L333-337) pre-records what a future
  Stimulus Surface must not become.
- Decay indicators already exist: `Last Used`, `Last Referenced`,
  `Last Traversed`, `Review Age` (operational-model.md F:12.2, per
  ED-31 §5 influence table); `Frequently Used → Archived` decay
  states (engram-model.md F:5.10).
- Challenge semantics exist at Engram grade (engram-model.md F:5.9
  — Challenged/Superseded/Removed outcomes).
- IA-06 Stimulus Surface Contract and IA-07 Knowledge Evolution
  Contract are the implementation-architecture counterparts.

## Architectural Fit Score

5 / 5.

## Blast Radius Assessment

None from this assessment. ED-31 already enumerates the follow-on
investigation areas, including the ADR-0128 no-tenth-surface
boundary, the ADR-0131/0138 source-anchoring constraint on stimulus
persistence, and the maturity-prerequisite sequencing note
(ED-31 §8, L362-373).

## New Capability or Existing Capability?

Existing capability (registered future concern). The concept adds
no requirement beyond what ED-31 already owns.

## Recommended Action

**No Action.** ED-31 is sufficient as the future-evolution home.
No additional architecture contracts are required now; ED-31 §8
already identifies that stimulus persistence composing with
source-anchoring would itself require new contract-grade authority
if pursued.

---

# Concept 6 — Assertion-as-Statement Pattern (Reification)

## Summary

External pattern (semantic-web reification): store a statement with
metadata — Statement, Source, Context, Authority, Confidence,
Lineage — rather than a bare fact.

## Existing Architectural Hook(s)

- `shared-understanding/knowledge-foundations.md` Addendum B
  Assertion Data Model is a direct embodiment: Id, Statement,
  Fact Status, Canonical Confidence, Perspective Confidence
  Profiles, Evidence, Provenance, Authority, Behaviour,
  Perspective Interpretations, Derived From, Supersedes,
  Contradictions, Metadata (L606-624).
- Lineage at Engram grade: Engram Data Model carries Provenance,
  Attribution, Trust, Lineage (perspective-model.md F:4.13,
  L1978-1986).
- Identity and reference discipline: IA-02 Reference Contract;
  persistence: IA-01 Persistence Contract.

## Architectural Fit Score

5 / 5.

## Blast Radius Assessment

None. The pattern is already embodied; nothing to reconcile.

## New Capability or Existing Capability?

Existing capability. The comparison confirms the architecture
rather than extending it.

## Recommended Action

**No Action.** Already covered. Any lesson from semantic-web
provenance approaches would enter only via the existing
"reserved for future evolution" metadata surfaces if ever needed.

---

# Concept 7 — Contextual Knowledge Spaces (Named Graphs)

## Summary

External pattern (RDF Named Graphs): multiple contextual
interpretations of the same underlying knowledge (Finance View,
Customer View, Operations View).

## Existing Architectural Hook(s)

- Perspectives fulfil the interpretation role: F:4.1 — a
  Perspective influences how Knowledge is interpreted
  (perspective-model.md L111-112); F:4.17 Perspective Model and
  Understanding Topology (L3083).
- Assertion-level contextual interpretation exists: Assertion Data
  Model carries Perspective Interpretations and Perspective
  Confidence Profiles (knowledge-foundations.md Addendum B,
  L615, L620).
- Engrams fulfil the contextual-artefact role: Engrams carry
  Perspective Identity and Perspective Contributors
  (perspective-model.md F:4.13, L1970-1971) and are the persistent
  record of understanding derived from Knowledge, explicitly "not
  Knowledge" (F:4.13 Principle, L1945-1959).

## Architectural Fit Score

4 / 5.

## Blast Radius Assessment

None. The distinction the external pattern blurs — graph-as-context
vs interpretation-of-shared-statements — is already cleanly drawn in
the corpus: Perspectives interpret shared Assertions; Engrams
materialise perspective-stamped understanding traces.

## New Capability or Existing Capability?

Existing capability. Perspectives + Perspective Interpretations +
Engrams jointly cover the named-graph role without any
named-graph-like second store of truth.

## Recommended Action

**No Action.** Already covered.

---

# Concept 8 — Provenance & Qualifiers (Wikidata Pattern)

## Summary

External pattern (Wikidata): assertions carry first-class qualifiers
— e.g. `Revenue = £100M` with `As of 2026`, `Source = Finance`,
`Method = Audited` — separate from the statement value.

## Existing Architectural Hook(s)

- Provenance is fully covered: Assertion Data Model carries
  Evidence, Provenance, Authority (knowledge-foundations.md
  Addendum B, L616-618); Engram Data Model carries Provenance,
  Attribution, Trust (perspective-model.md F:4.13, L1978-1980);
  PSU-004 governs identity/authentication/attribution.
- Qualifier support is a genuine gap. A corpus-wide search across
  the ECOS-F history root for `qualifier`, `temporal`, and
  `as-of/as of` returns no concept-level match. The only adjacent
  hit is `Temporal` as a Lens Family in the Lens Data Model's
  Relationship Preferences (perspective-model.md F:4.12,
  L1766-1775) — a lens categorisation, not assertion-level
  qualifier semantics.
- Temporal metadata exists only as lifecycle timestamps: Engram
  `Generated At` (perspective-model.md F:4.13, L1987). The Engram
  `Validity` field (L1984; note: recorded in the F:4.13 Engram
  Data Model in perspective-model.md, not in engram-model.md —
  this corrects an earlier session observation) is a
  validity/lifecycle state, not an "as of" qualifier.
- The designated extension points exist: Assertion `Metadata`
  (knowledge-foundations.md Addendum B, L624) and Relationship
  `Metadata` ("Reserved for future evolution", synaptic-model.md
  L1673-1674).

## Architectural Fit Score

3 / 5.

## Blast Radius Assessment

Low-to-moderate, depending on placement. Adding qualifiers via the
Assertion `Metadata` extension surface is additive. The principal
risk is atomicity: baking qualifiers into `Statement` text would
make qualification unqueryable and would contaminate derivation,
contradiction detection, and supersession semantics that operate on
statements (synaptic-model.md §11; Assertion `Contradictions`,
`Supersedes` fields). IA-01 (Persistence) and IA-02 (Reference &
Identity) would need review if qualifiers became first-class
addressable components rather than metadata.

## New Capability or Existing Capability?

Provenance: existing capability. Qualifiers: not-yet-existing
capability with a reserved extension point.

## Recommended Action

**Design Note.** Record the qualifier extension point on Assertion
`Metadata` (knowledge-foundations.md Addendum B); document the
atomicity risk of qualifier-baking into Statement text; note that
provenance is already fully covered and is out of scope of the
gap. This is the only genuine gap identified by the assessment.

---

# Consolidated Findings

## Concepts already present in ECOS-F but named differently

- **Assertion-as-Statement (reification)** — the ECOS-F Assertion
  model is a statement-plus-metadata design already
  (knowledge-foundations.md Addendum B).
- **Contextual Knowledge Spaces (Named Graphs)** — Perspectives +
  Perspective Interpretations + Engrams already provide contextual
  interpretation of shared knowledge.
- **Stimulus-Driven Knowledge Evolution (memory-system signals)** —
  owned end-to-end by ED-31 with existing decay/challenge/usage
  hooks (F:12.2, F:5.9, F:5.10, F9-FC5).

## Concepts that strengthen existing directions

- **Emergent Confidence** — confirms the direction already taken by
  relationship evidence accumulation (synaptic §6), Understanding
  Confidence Adjustment Candidates (F:6 §10), and the PSU-008.16/
  .17 emergent-maturity posture.
- **Lens Relationship Modelling** — confirms that composition
  ordering plus conflict machinery (F:4.4, F:4.6, F:4.10) already
  supply the practical semantics the external pattern names.

## Concepts exposing genuine gaps

- **Provenance & Qualifiers** — the qualifier half only. No
  first-class, queryable qualifier or "as of" temporal semantics
  exists anywhere in the corpus; the only temporal artefacts are a
  Lens Family categorisation (F:4.12) and lifecycle timestamps.
  The extension point (Assertion `Metadata`) is reserved and
  documented.
- **Argumentation Networks** — a partial gap at vocabulary level
  only (`Qualifies`, `Weakens`, `Strengthens`, `Invalidates` are
  not in the Core vocabulary); the mechanism slots exist and A.3
  already owns vocabulary governance.

## Concepts likely to create unnecessary complexity

- **Perspective Topology as a first-class capability** — a
  perspective-to-perspective relationship layer would duplicate
  what Engram-level relationships and the cross-perspective
  concerns (F5-FC7, F4-FC2/FC3) are positioned to provide, and
  would require a new relationship vocabulary over an artefact
  class that is currently a viewer, not a participant.
- **Lens Networks** — a lens-to-lens relationship graph would
  alter Understanding Event behaviour that is already well-defined
  over ordered composition.
- **A single global emergent-confidence computation** — would
  concentrate signal plumbing that ED-31 deliberately assigns
  per-grade, and risks crossing the ADR-0128 / ADR-0131 / ADR-0138
  boundaries.

## Reconciliation notes recorded

- Earlier session observations corrected at recording time: IA-01
  through IA-09 and PSU-007 are populated and were used as
  evidence; the Engram `Validity` field is located in the F:4.13
  Engram Data Model (perspective-model.md), not in
  engram-model.md.
- Minor textual tension: ED-31 §5/§6.2 records "no maturity concept
  exists in the corpus (PSU-008 Area A)" while PSU-008.16/.17
  record an emergent-maturity position. Reconciled as: ED-31
  refers to the absence of a stored maturity property/mechanism;
  PSU-008.16/.17 position maturity as emergent from lifecycle
  participation. No conflict of substance; no action.

---

# Recommendations

## Adopt Conceptually

- **Argumentation relationship verbs** as vocabulary candidates
  routed through synaptic A.3 governance, when Part 2 planning
  needs richer epistemic stances. Mechanism-free.
- **Emergent confidence signals** as confirmation of the ED-31 and
  PSU-008 direction; no new capability.
- **Stimulus-driven evolution** — already adopted via ED-31;
  external memory-system concepts validate its scope.

## Defer

- **Perspective Topology** as a first-class capability — defer to
  the F5-FC7 / F4-FC2 / F4-FC3 concern register path; revisit only
  if Part 2 demonstrates a concrete need.
- **Lens Networks** — defer indefinitely; composition machinery is
  sufficient.
- **First-class qualifiers** — defer beyond the Design Note; the
  `Metadata` extension point is reserved and the atomicity risk is
  documented. Placement decisions belong to a future PSU or
  implementation concern if ever exercised.

## Reject

- **A global emergent-confidence engine** as a single computation —
  contradicts ED-31's per-grade ownership analysis and risks the
  pre-recorded anti-pattern boundaries.
- **Named-graph-style second stores of contextual truth** —
  Perspectives and Engrams already prevent any duplicated truth
  store; introducing one would be redundant architecture.
- **Any Part 1 design change arising from this assessment** — the
  exercise was an impact assessment; no design change is made or
  assumed.

## Already Covered

- **Assertion-as-Statement (reification)** — fully embodied by the
  Assertion Data Model.
- **Contextual Knowledge Spaces** — fully covered by Perspectives,
  Perspective Interpretations, and Engrams.
- **Provenance** (the provenance half of Concept 8) — fully
  covered at Assertion and Engram grades and governed by PSU-004.
- **Stimulus-driven knowledge evolution** — fully owned by ED-31
  with IA-06/IA-07 implementation counterparts.

---

# Disposition Summary

| # | Concept | Fit | Blast Radius | Verdict | Action |
|---|---------|-----|--------------|---------|--------|
| 1 | Perspective Topology | 3 | Low-moderate | Emergent pattern available | No Action |
| 2 | Lens Relationship Modelling | 4 | Low | Existing capability | No Action |
| 3 | Argumentation Networks | 4 | Low (vocabulary-gated) | Vocabulary extension point | **Design Note** |
| 4 | Emergent Confidence | 4 | Low | Confirms existing direction | No Action |
| 5 | Stimulus-Driven Knowledge Evolution | 5 | None | ED-31 owned | No Action |
| 6 | Assertion-as-Statement | 5 | None | Already covered | No Action |
| 7 | Contextual Knowledge Spaces | 4 | None | Already covered | No Action |
| 8 | Provenance & Qualifiers | 3 | Low-moderate | Provenance covered; qualifier gap | **Design Note** |

Actions within this record are recommendations only. No Design Note
document is created by this record; no Authority Act, ED, or PSU is
proposed as a current act. Any future Design Note, Future ED, or
Future PSU remains a separate, authority-gated step.

---

# Record Provenance

```text
Produced during:  ECOS-F Part 2 (Lattice) implementation planning
Assessment type:  Impact assessment — alignment review only
Recorded:         2026-11-18
Recorded by:      Advisory session at Programme Owner direction
                  (not a Fugue skill run; no lifecycle state mutated)
Placement:        ECOS-F/platform-decisions/, following the
                  analysis-placement precedent of the four
                  2026-11 pre-concern and topology analysis records
Mutability:       Analysis record; appended to the platform-decisions
                  set. Body preserved unaltered once ratified.
```
