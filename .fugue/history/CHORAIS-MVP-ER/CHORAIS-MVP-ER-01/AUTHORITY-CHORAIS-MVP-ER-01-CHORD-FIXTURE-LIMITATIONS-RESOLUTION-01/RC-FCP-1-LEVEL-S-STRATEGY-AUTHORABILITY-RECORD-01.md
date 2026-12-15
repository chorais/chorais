# RC-FCP-1 — Level-S Strategy Authorability (L-4 Future-Concern Record)

**Concern identifier:** RC-FCP-1
**Alias:** L-4 (Fixture Corpus Limitation 4)
**Type:** FC (future concern)
**Origin:** CHORAIS-MVP-ER-01 / Chord Fixture Corpus Preservation Commission
**(AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01)**
**Entered:** 2026-12-14, by the authority act
**AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01** (§7,
Work Unit D) per FCQR change rule 2.
**Status:** OPEN
**Priority:** Low
**Destination:** Chorais language evolution (FCQR Stream G)

> Catalogue position only. No implementation authority is conferred by this
> record. Final closure is reserved to Authority.

## Originating limitation

The fixture-corpus commission's language-to-fixture assessment recorded
limitation **L-4**: the existing Level-S join declarations (`> wait`,
`> aggregate`) cannot directly author join-strategy qualifiers. FIRST, ANY
and QUORUM strategies are reachable only through Level-I `> parallel`
authoring (and `quorum_<n>` identifiers). The Level-S runtime join
machinery accepts these strategies, but Chord cannot express them on a
`> wait` or `> aggregate` declaration.

## Existing Chord authoring restriction

- `ScenaWaitQualifier` / `ScenaAggregateQualifier` grammar productions carry
  no strategy clause; only the RC-WS4-6 timeout clause was added (Level-S
  timeout authoring, accepted 2026-12-14).
- Level-I `> parallel` supports `strategy ALL | FIRST | ANY | NAMED | quorum_<n>`.
- The fixture `tests/fixtures/concurrency/parallel_strategy.chord` and the
  corpus's strategy fixtures exercise Level-I forms; no Level-S strategy
  authoring form exists.

## Runtime capabilities already realised (WS-4, R4 RUNTIME-REALISED)

Bounded parallel execution; invocation-level fan-out; stage-level
coordination; ALL / FIRST / ANY / NAMED (Level-S) / QUORUM (`quorum_<n>`)
completion; deterministic aggregation; participant context isolation;
governance-preserving concurrent execution; participant timeouts (continue /
partial / freeze); deferred cancellation with bounded drain; join-level
provenance and replay evidence.

## Missing language representation

Strategy qualifier authoring on `> wait` / `> aggregate` declarations,
equivalent in fidelity to the Level-I `strategy …` clause.

## Expected user-facing semantics

A Chord author writing `> wait A, B strategy FIRST` (exact syntax to be
fixed by a future G4-first amendment) would obtain the same FIRST-completion
join behaviour already realised at runtime, without dropping to Level-I
`> parallel` authoring.

## Parser and grammar blast radius

By the WS-4 grammar blast-radius report
(`../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-GRAMMAR-BLAST-RADIUS-REPORT-01.md`,
finding G-class language changes):
- G4 amendment to `scenaWaitQualifier` / `scenaAggregateQualifier`
  productions (the same two productions extended for RC-WS4-6 timeouts);
- aligned `spec/chord.ebnf` update and parser regeneration via
  `scripts/rebuild_chord_parser.sh`;
- AST wait/aggregate qualifier extension (strategy field carriage);
- EffectiveIR builder extraction;
- `chorais/scena/ast.py` materialisation carriage into the existing
  coordinator strategy pathway;
- tree-sitter-chord `grammar.js` alignment.

The RC-WS4-6 execution demonstrates this pipeline end-to-end for the
analogous timeout clause; the blast radius is comparable and bounded.

## Reconsideration trigger

Any future Chorais language-evolution commission covering Level-S join
qualifiers, or any user-facing requirement to author FIRST/ANY/QUORUM joins
at Level-S, SHALL consult and may consume this record. It should be
considered alongside RC-WS4-1 (deterministic qualifier composition), which
concerns the same qualifier surface.

## Required acceptance tests (when implemented)

- Positive: strategy clauses parse on `> wait` and `> aggregate` for ALL,
  FIRST, ANY, NAMED and `quorum_<n>` forms.
- Structural: strategy survives AST → IR → EffectiveIR → materialisation.
- Runtime: authored strategy produces the identical join decision already
  realised by the WS-4 coordinator (LST-19..LST-26 pattern).
- Negative: unsupported strategy combinations refuse loudly; Level-I
  behaviour unchanged; `fanout` / `race` remain runtime-rejected.
- Regression: full fixture corpus, parser regeneration protection gate, and
  XM8 re-freeze discipline per the established sequence.

## Owning programme / tranche

Chorais MVP Execution Realisation (CHORAIS-MVP-ER-01) successors; language
evolution stream. Implementation requires a separate bounded Authority
commission on the RC-WS4-6 precedent (G4-first, EBNF alignment, controlled
parser regeneration, AST preservation gate, XM8 re-freeze as a separate
Authority act).

## Provenance

- Recorded by: Zed, under AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01 §7 (Work Unit D).
- Evidence: fixture-corpus commission D1–D10 (work dir
  `../../work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/`),
  limitation L-4; L-5 refusal evidence in this commission's D6.
- Not a duplicate of RC-WS4-1 (qualifier composition) or RC-WS4-6 (timeout
  authoring); it concerns a distinct authoring gap on the same Level-S
  qualifier surface. RC-WS4-6's own status is governed by its existing
  Stream G row and addenda, not by this record.
