# ECOS-F:3:2
# D-2 — FA Understanding Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:2
F-A Knowledge Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for:

```text
FA-ENGRAM                (CCR-STAGE-6)
FA-UNDERSTANDING-EVENT   (CCR-STAGE-7)
FA-PERSPECTIVE           (CCR-STAGE-4)
FA-LENS                  (CCR-STAGE-5)
```

Derivation order followed the mandatory sequence (FA-ENGRAM and
FA-UNDERSTANDING-EVENT at positions 3-4; FA-PERSPECTIVE and FA-LENS at
positions 5-6). Register location:

```text
lattice/contracts/families/fa-knowledge.yaml
```

---

# FA-ENGRAM (CCR-STAGE-6)

## Owning Record

```text
ADR-0122 — Engrams
D-5 responsibility table (L493-592, 16 responsibilities) + D-6 (L592-716)
```

## D-5 Source Correction (Load-Bearing)

ADR-0122 D-5 contains an in-record source correction: "Fact Status" cannot
exist on an Engram; Trust Metadata is corrected to four sub-fields:

```text
Engram Confidence
Engram Acceptance State
Authority
Approval State
```

with the Trust Metadata responsibility "provisionally elevated" to
responsibility grade (elevation recorded in the owning record). The
derivation transcribes these as **four separate fields**. Engram Acceptance
State is recorded as distinct from Fact Status, Relationship Acceptance
State and Confidence (INV-2). Engram Acceptance State and Approval State are
LadderPosition, reference-carrying, with no enum ratified in the register —
rung ownership is CAND-0126 (recorded via per-field `owning_adr`).

## Derived Field Surface (20 fields)

| # | Field | Source locator |
|---|-------|----------------|
| 1 | Id | ADR-0122 D-5 Identity (unique identifier) |
| 2 | Name | ADR-0122 D-5 Identity — identifier AND human-readable name → two fields |
| 3 | Version | ADR-0122 D-5 — evolves independently of source Knowledge |
| 4 | Perspective Identity | ADR-0122 D-5; F:4.18; ADR-0121 D-1 pos 4 — owning Perspective or None; typed [FA-PERSPECTIVE] |
| 5 | Perspective Contributors | ADR-0122 D-5; ADR-0121 D-10 — provenance only |
| 6 | Source Knowledge | ADR-0122 D-5 — references to Assertions, Relationships and referenced Engrams; typed [FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM] |
| 7 | Understanding Event | ADR-0122 D-5; ADR-0123 D-2 — every Engram records its producing Event; exactly-one, typed [FA-UNDERSTANDING-EVENT] |
| 8 | Provenance | ADR-0122 D-5 — illustrative classes ("for example: AI Generated, Human Curated, Imported, Hybrid Generated, Understanding Derived") NOT a closed set → StructuredRecord, never enumerated |
| 9 | Attribution | ADR-0122 D-5 — Created By, Updated By, Curated By, Approved By, Authorised By; "every Engram should be attributable"; CAND-0126 |
| 10 | Engram Confidence | ADR-0122 D-5 corrected Trust Metadata (Provisional elevated) |
| 11 | Engram Acceptance State | ADR-0122 D-5 corrected Trust Metadata; reference-carrying; rungs CAND-0126 |
| 12 | Authority | ADR-0122 D-5 corrected Trust Metadata |
| 13 | Approval State | ADR-0122 D-5 corrected Trust Metadata; reference-carrying; rungs CAND-0126 |
| 14 | Preservation Mode | ADR-0122 D-6 — enum [Mutable, Immutable, Historical, Snapshot, Transient, Reconstructable]; Provisional elevated; history retained even for Mutable; governs evolution, never reference traceability |
| 15 | Materialisation | ADR-0122 D-6 — enum [transient, materialised, snapshot] (values verbatim, lowercase); non-authoritative forms per ADR-0120; Materialised name-collision note (lifecycle state vs Materialisation classification — distinct concerns) |
| 16 | Reconstructability | ADR-0122 D-6 — enum [rebuildable, partially rebuildable, non-rebuildable] (values verbatim, lowercase) |
| 17 | Validity | ADR-0122 D-6 — enum [Valid, Stale, Review Required, Rebuild Eligible, Affected] |
| 18 | Lineage | ADR-0122 D-6 — Derived From, Evolved From, Expanded From, Reconstructed From; Merged From replaced by Evolved From; reconstitution policy F5-OQ3 → CAND-0126 |
| 19 | Generated At | ADR-0122 D-5 — creation timestamp |
| 20 | Metadata | ADR-0122 D-5 Metadata (extension point); ADR-0140 D-2 Metadata rule |

## Derived Invariants

| # | Invariant | Source |
|---|-----------|--------|
| INV-1 | References never embed | IR-3; ADR-0122 D-5 |
| INV-2 | No Fact Status on Engrams | ADR-0122 D-5 source correction |
| INV-3 | Exactly one producing Understanding Event | ADR-0123 D-2; ADR-0122 D-4 |
| INV-4 | Perspective exclusivity — at most one owning Perspective; may exist without one (None) | ADR-0121 D-1 pos 4 |
| INV-5 | Evolution through Understanding Events; Evolved From not Merged From | ADR-0122 D-6 |
| INV-6 | Challenge separation — challenge to Knowledge ≠ challenge to Engram; challenge to Engram never challenges source Assertions; staleness never mutates Assertions/Relationships | ADR-0122 D-6 |

---

# FA-UNDERSTANDING-EVENT (CCR-STAGE-7)

## Owning Record

```text
ADR-0123 — Understanding Events
D-6 responsibility table (L763-881, 19 responsibilities)
D-2 (execution artefact; candidate discipline)
D-7 (replay); D-8 (lifecycle)
Remediation F-3 co-citation (CAND-0137)
```

## Grade Recording

D-6: event structure/provider distinction **Settled**; Reasoning Goal and
Understanding Strategy **Provisional elevated** (sub-structure deferred, not
elaborated — F6-OQ1/F6-OQ2 Open). D-8 lifecycle **Provisional elevated**.
These grades are recorded in the field notes; sub-structures were NOT
elaborated beyond the owning record.

## Derived Field Surface (19 fields)

| # | Field | Source locator |
|---|-------|----------------|
| 1 | Id | ADR-0123 D-6 Identity |
| 2 | Driving Perspective | ADR-0123 D-6 — owning Perspective or None, with its version; typed [FA-PERSPECTIVE] |
| 3 | Perspective Contributors | ADR-0123 D-6; ADR-0121 D-10 — provenance only |
| 4 | Lens Chain | ADR-0123 D-6 — applied lenses with version and declared position of each; compound composition mode where applicable; composition order deterministic (F:4.4) |
| 5 | Reasoning Goal | ADR-0123 D-6 — goal and its version; Provisional elevated; F6-OQ1 Open |
| 6 | Understanding Strategy | ADR-0123 D-6 — strategy and its version; Provisional elevated; F6-OQ2 Open |
| 7 | Understanding Provider | ADR-0123 D-6 — provider + relevant versions incl. underlying model versions; execution capability, not Registry Artefact |
| 8 | Input Knowledge | ADR-0123 D-6 — Assertions, Relationships and Engrams consumed by reference (ADR-0122 discipline); recursive understanding valid (D-2) |
| 9 | External Context | ADR-0123 D-6 — contextual sources recorded as context, never as Knowledge; untyped (provenance-grade locators, ADR-0116 D-5 note discipline) |
| 10 | Input State Reference | ADR-0123 D-6 — knowledge-state reference against which execution occurred |
| 11 | Conflict Record | ADR-0123 D-6 — conflicts, classes (Vocabulary, Significance, Threshold, Relationship Preference, Governance — ADR-0121 D-6 pos 1), modes applied, outcomes; CAND-0137 consumption (remediation F-3) |
| 12 | Output Engram | ADR-0123 D-6 — primary resulting Engram; absent under Abort (D-5/D-8); typed [FA-ENGRAM] |
| 13 | Candidate Outputs | ADR-0123 D-2 — typed [FA-ASSERTION, FA-RELATIONSHIP]; candidate kinds (Assertion, Relationship, Confidence Adjustment, Metadata, Classification Candidates); non-class candidates provenance-grade |
| 14 | Determinism Profile | ADR-0123 D-7 |
| 15 | Provenance | ADR-0123 D-6 — illustrative classes (System Initiated, Human Initiated, Persona Requested, Replay) NOT a closed set → StructuredRecord |
| 16 | Attribution | ADR-0123 D-6 — Requested By, Executed By, Reviewed By, Approved By |
| 17 | Replay Metadata | ADR-0123 D-7 — replay is an Event with provenance class Replay, not an edit |
| 18 | Lifecycle | ADR-0123 D-8 — enum [Created, Executing, Completed, Failed, Superseded, Archived, Retired]; Provisional elevated; Completed record immutable as history |
| 19 | Metadata | ADR-0123 D-6 Metadata; ADR-0140 D-2 Metadata rule |

## Derived Invariants

| # | Invariant | Source |
|---|-----------|--------|
| INV-1 | Execution artefact, not Registry Artefact | ADR-0123 D-2 |
| INV-2 | References never embed | IR-3 |
| INV-3 | Candidate discipline — execution never directly mutates Lattice or Synaptic; "Understanding may propose. Owning systems decide." | ADR-0123 D-2 |
| INV-4 | Context never becomes Knowledge — External Context never automatically converted into Assertions | ADR-0123 D-2 |
| INV-5 | Completed immutability — supersession and replay never mutate Engram source knowledge, Assertions or Relationships | ADR-0123 D-8 |

---

# FA-PERSPECTIVE (CCR-STAGE-4)

## Owning Record

```text
ADR-0121 — Perspectives and Lenses
D-2 pos 5 (L211-253 region): §4.17 perspective data model adopted at
responsibility grade — identity, purpose, configuration, governance,
scope, lifecycle, lineage and metadata responsibilities are ratified;
field-level serialisation remains an implementation concern.
D-6 Costs (L621-623): "Data models are ratified at responsibility grade,
not field grade."
```

## Derivation Boundary (Anti-Over-Derivation)

Exactly the eight ratified responsibilities were transcribed. No field was
invented beyond them. D-1 (executable representation, ordered Lens Chain,
many-to-many participation), D-2 (identity + version in identification),
D-3 (preference state), D-6 pos 2 (conflict modes) and D-7 (lifecycle,
governance acts) are carried as field semantics, not as additional fields.

## Derived Field Surface (9 fields)

| # | Field | Source locator |
|---|-------|----------------|
| 1 | Id | ADR-0121 D-2 pos 1 — globally unique, stable, independently addressable |
| 2 | Version | ADR-0121 D-2 pos 1 — "with the version as part of its identification in use"; pos 2 — every change produces a new version |
| 3 | Purpose | ADR-0121 D-2 pos 5 (purpose) — why; interpretive stance |
| 4 | Configuration | ADR-0121 D-2 pos 5 (configuration) + D-1 pos 2 — ordered Lens Chain; composition order part of deterministic definition (F:4.4); may carry D-6 pos 2 conflict-mode configuration (Override, Merge, Preserve, Abort, Escalate, Least Privilege — configurable properties, not field enums) |
| 5 | Governance Rules | ADR-0121 D-2 pos 5 (governance); D-9 — transitions are governance acts; CAND-0126 |
| 6 | Scope | ADR-0121 D-2 pos 5 (scope) — no closed set ratified; never value-carried |
| 7 | Lifecycle | ADR-0121 D-7 pos 1 — six-state lifecycle enum [Draft, Review, Approved, Active, Superseded, Archived] (F:4.20); transitions are governance acts (D-9) |
| 8 | Lineage | ADR-0121 D-2 pos 5 (lineage); D-2 pos 2 — versions immutable once superseded from Active; retained for replay/audit |
| 9 | Metadata | ADR-0121 D-2 pos 5 (metadata); ADR-0140 D-2 Metadata rule |

## Derived Invariants

| # | Invariant | Source |
|---|-----------|--------|
| INV-1 | No epistemic properties | ADR-0121 D-1 pos 1 |
| INV-2 | Reuse without inheritance — many-to-many participation | ADR-0121 D-1 pos 3 |
| INV-3 | Immutable versions | ADR-0121 D-2 pos 2; D-7 pos 2 |
| INV-4 | Preference never on records — never a field on Assertions/Relationships/Engrams | ADR-0121 D-3 |

---

# FA-LENS (CCR-STAGE-5)

## Owning Record

```text
ADR-0121 — Perspectives and Lenses
D-2 pos 5: §4.12 lens data model adopted at responsibility grade
(same eight responsibilities as the Perspective)
plus D-4 pos 1: "A lens's Vocabulary field stores references to
registry entry identities"
```

## Derived Field Surface (10 fields)

| # | Field | Source locator |
|---|-------|----------------|
| 1 | Id | ADR-0121 D-2 pos 1 |
| 2 | Version | ADR-0121 D-2 pos 1, pos 2 |
| 3 | Purpose | ADR-0121 D-2 pos 5 (purpose) — how; configured mechanism of understanding |
| 4 | Configuration | ADR-0121 D-3 — preference state (Relationship Preference, Relationship Weighting, Interpretation Preference = Fact Thresholds + Confidence Thresholds; thresholds select, never modify); D-6 pos 2 conflict modes as configurable properties |
| 5 | Governance Rules | ADR-0121 D-2 pos 5 (governance); D-9 |
| 6 | Scope | ADR-0121 D-2 pos 5 (scope) — no closed set; never value-carried |
| 7 | Vocabulary | ADR-0121 D-4 pos 1 — RecordReferenceSet, untyped: registry entries are not Lattice contract classes; targets are ADR-0119 registry identities; Registry Owns Meaning. D-4 pos 3 — a lens can never create, rename, redefine or approve vocabulary entries (INV-3) |
| 8 | Lifecycle | ADR-0121 D-7 pos 1 — six-state enum (F:4.15) |
| 9 | Lineage | ADR-0121 D-2 pos 5 (lineage); D-2 pos 2 |
| 10 | Metadata | ADR-0121 D-2 pos 5 (metadata); ADR-0140 D-2 Metadata rule |

## Derived Invariants

| # | Invariant | Source |
|---|-----------|--------|
| INV-1 | No epistemic properties | ADR-0121 D-1 pos 1 |
| INV-2 | Preference is not knowledge-state; Knowledge Preservation Principle (may Prioritise/Weight/Rank/Suppress/Hide/Promote/Deprioritise; never remove/invalidate/demote/destroy) | ADR-0121 D-3 pos 1, pos 3; D-6 pos 3 |
| INV-3 | Vocabulary reference-only, never self-admission | ADR-0121 D-4 pos 1, pos 3 |
| INV-4 | Immutable versions | ADR-0121 D-7 pos 2 |
| INV-5 | Lens Behaviour is Understanding Behaviour — version in effect recorded in any Engram produced | ADR-0121 D-7 pos 3 |

## Newly-Surfaced Reference Dependencies (Recorded, Not Amended)

As with D-1, execution surfaced reference-typed dependencies not present in
the ECOS-F:3:1 derivation-ordering map (that map covered ordering edges
D1-D4 and framework edge D12):

```text
FA-ENGRAM → FA-PERSPECTIVE, FA-UNDERSTANDING-EVENT
    evidence: ADR-0120 D-2; ADR-0121 D-5; ADR-0123 D-2
FA-UNDERSTANDING-EVENT → FA-PERSPECTIVE, FA-ENGRAM
    evidence: ADR-0123 D-2 (Driving Perspective; Output Engram;
              Candidate Outputs)
```

These are field-reference edges, not derivation-ordering edges. The
ECOS-F:3:1 artefacts are not amended; this report records them explicitly.

## No Synthetic Derivation

All illustrative value lists in ADR-0122/ADR-0123 ("for example:") remain
StructuredRecord — none was promoted to an enum. Only inline-ratified sets
were enumerated. No field exists without an owning-record locator.

## End Of D-2
