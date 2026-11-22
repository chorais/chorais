# ECOS-F:5:0 — D-4 Observation & Design-Input Assessment

## Status

Submitted for Authority Acceptance Review (Commission S-4; feeds AC-16
and the D-7 crosswalk).

Scope: OBS-V-01-A, OBS-V-01-B, OBS-V-01-C, OBS-V-01-F — catalogued as
design inputs per the commission. **No authority exists in ECOS-F:5:0
to resolve or reclassify these observations**; the task is Identify,
Understand, Position, Trace. (OBS-V-01-D is reconciled separately in
D-3 §5; OBS-4:5-B and OBS-4:6-A remain with Derivation Authority
Review, untouched per charter Governance Note N-6.)

## 1. OBS-V-01-A — Graph Component Separation

```text
IDENTIFY     Typed-reference graph is not fully connected: 4
             components over 42 realised classes; the 6 FB bridge
             classes link to other families only via untyped
             Identifier-bearing references; FA-LENS is isolated
             (untyped Vocabulary). (V-01 D-2 / determination §3)

UNDERSTAND   A property of the ratified register, not a generator
             defect. Cross-family semantic flows that cross
             components must traverse untyped reference surfaces.
             Any tightening is register/derivation authority work,
             never ECOS-F:5 execution work.

POSITION     Charter RA-1 CONSTRAINT: layer-2 evaluation operates
             per component; cross-component semantic flows run over
             untyped reference surfaces with recorded governance
             implications (RA-2). Binds INV-B-3/B-4 relationship and
             collection semantics and any multi-hop evaluation in
             INV-B-1.

TRACE        ECOS-F-4-V-01-validation-review-determination-closure-
             recommendation.md §3 (recorded) → charter Analysis
             Register RA-1 → this assessment → design constraint on
             ECOS-F:5:1..5:3 behaviour design → Derivation Authority
             Review (owning authority for any future change).
```

## 2. OBS-V-01-B — Untyped Reference Surfaces

```text
IDENTIFY     9 registered RecordReference/RecordReferenceSet fields
             carry no typed_targets, so runtime accepts any target
             class for them. (V-01 D-2 / determination §3)

UNDERSTAND   A register-ratified surface; the validator cannot
             exceed register authority. Behaviour semantics over
             these fields must be designed against the recorded
             posture — never assumed away.

POSITION     Charter RA-2 SCOPE INPUT: behaviour semantics over
             untyped references designed against the recorded
             posture; any runtime typing-tightening is a Derivation
             Authority matter. Binds INV-B-3 (relationship edges),
             INV-B-4 (reference-set collections) and engine
             reference evaluation (INV-B-1).

TRACE        ECOS-F-4-V-01-…-determination-…md §3 → charter Routed
             Obligations Register row + RA-2 → this assessment →
             design constraint on 5:1..5:3 → Derivation Authority
             Review (destination unchanged).
```

## 3. OBS-V-01-C — Effective Multiplicity Cap

```text
IDENTIFY     RecordReference + zero-or-more (11 instances) is
             effectively capped at zero-or-one by type shape;
             RecordReferenceSet is the list form. (V-01 D-2 /
             determination §3)

UNDERSTAND   Faithful to the register's type vocabulary; the
             classification refinement was already ACCEPTED
             (OBS-4:5-C). Behaviour engines may rely on the
             effective multiplicity as a recorded assumption.

POSITION     Charter RA-3 ASSUMPTION: behaviour engines assume the
             effective multiplicity; flagged for derivation-
             authority confirmation as part of the recorded
             classification refinement. Binds INV-B-1 invariant
             evaluation over reference cardinality and INV-B-3
             relationship edge semantics.

TRACE        ECOS-F-4-V-01-…-determination-…md §3 → charter RA-3 →
             this assessment → standing assumption for 5:1..5:3 →
             Derivation Authority Review (confirmation owed).
```

## 4. OBS-V-01-F — Indirect-Only Gen/Store Coverage

```text
IDENTIFY     internal/contract/gen and internal/store carry no
             direct unit tests; coverage is indirect (harness,
             conformance, certification, provider suites). (V-01
             D-2 / determination §3; SI-4 flags any tranche touching
             generator or store internals.)

UNDERSTAND   Acceptable for the ECOS-F:4 posture (both packages
             continuously exercised by certification, conformance
             and restart estates, pinned by determinism gates) — but
             a live test-discipline obligation wherever ECOS-F:5
             work touches those internals.

POSITION     Chartered as Constraint C-9 / Governance Note N-8 by
             the Charter Approval Determination (AM-3): any ECOS-F:5
             work unit touching generator or store internals shall
             supplement indirect coverage with direct tests within
             that work unit's acceptance evidence.

TRACE        ECOS-F-4-V-01-…-determination-…md §3 → Charter Approval
             Determination AM-3 → charter Constraint C-9 + Note N-8
             → this assessment → binding test discipline on 5:1
             (engine implementation, if it touches gen/store) and
             any later F:5 unit that does; recorded into the D-7
             crosswalk and D-8 recommendations.
```

## 5. Assessment Statement

All four design inputs are identified, understood, positioned against
concrete inventory entries (D-1) and traced end-to-end to their owning
authorities. None is resolved, reclassified or closed by this work
unit; none is silently absorbed. Each now binds named ECOS-F:5 work
through the D-7 crosswalk.

## 6. Disposition

**Observation & Design-Input Assessment — COMPLETE.** 4/4 catalogued
(Identify/Understand/Position/Trace); 0 resolved in excess of
authority; 0 reclassified; 0 silent.
