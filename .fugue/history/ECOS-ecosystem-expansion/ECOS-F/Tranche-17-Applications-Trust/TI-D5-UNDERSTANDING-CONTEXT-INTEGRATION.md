# TI-D5 — Understanding Context Integration

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D5 (Understanding Context Integration)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the TI-5 Understanding Context Only integration and
its governing amendment **TI-5A (Understanding Prompt Materialisation
Clarification)**, adopted in full and without deviation. Tension participates
in understanding prompt materialisation **as disclosed contextual information
only**. It is not permitted to participate in corpus construction, relationship
selection, weighting, governance routing, understanding formation, conditioning
behaviour, or any other decision-producing runtime activity.

## 2. Carriage of Record (internal/synthesis)

Synthesis carries tension as declared context metadata, verbatim and inert:

- `Inputs.TensionContext []tension.TensionAssessment` — caller-supplied
  advisory context on the understanding formation request.
- `Formation.TensionContext []tension.TensionAssessment` — the same slice,
  carried through `assemble` by direct field assignment
  (`TensionContext: in.TensionContext`). No transformation, no re-derivation,
  no branching on content.

The carriage is a **disclosure channel, not an input channel**. No synthesis
code path reads tension band, score, drivers or scope to select behaviour;
the slice is placed onto the Formation so downstream presentational surfaces
may disclose it. `Assess()` is never invoked inside synthesis formation —
tension arrives only as caller-supplied assessments (Derivation Without
Ownership: Synthesis may consume, it does not derive understanding tension
under this act).

## 3. Operator Surface of Record (cmd/lattice)

`lattice synthesis run` declares `-tension` (default **false**):

- Derivation is **fail-closed**: `synaptic.AssessRelationshipTension` runs
  read-only over the loaded estate; a derivation error fails the command —
  no partial disclosure, no silent degradation.
- The disclosure block is emitted **only when declared** — silent by default,
  so default output stays byte-identical (TIT-16 posture at the CLI boundary).
- Placement of record: the block sits between the replay report and the
  `estate writes:` line — strictly **post-formation and presentational**.
- Empty estate posture: a declared flag over a tension-free estate prints a
  **disclosed absence** (`tension context: empty (disclosed absence — no
  relationship tension assessment stands over the estate's relationship graph;
  nothing is fabricated)`) rather than fabricating an empty block.
- Block form (relation tension posture of record — HIGH band over a fresh
  pair, drivers `contradiction` + `support-opposition-balance`):

```text
TENSION CONTEXT (advisory disclosure — informational only, never a decision input; ADR-0160 / TI-5A / TDI-PD-5)
scope: fa-assertion|asrt-bob-001->fa-assertion|asrt-carol-001
assessment: HIGH
driver: contradiction
driver: support-opposition-balance
advisory status: informational only
```

This satisfies the TI-5A permitted materialisation form: scope, assessment
band, drivers, advisory status — nothing more. Formatting may evolve; the
semantic role may not.

## 4. TI-5A Prohibited Forms — PT-1..PT-6 Disposition

| Prohibited form | Disposition |
|---|---|
| PT-1 Corpus modification | **NOT IMPLEMENTED.** No code path removes or excludes records on tension. Proven: TIT-16 corpus invariance (same records, count, ordering with and without disclosure) and TIT-19 formation independence. |
| PT-2 Corpus weighting | **NOT IMPLEMENTED.** Corpus weighting inputs are untouched; TensionContext is a slice carried beside them, never folded into them. Proven: TIT-16/TIT-19. |
| PT-3 Relationship weighting | **NOT IMPLEMENTED.** Relationship selection and reprioritisation code paths are untouched by the carriage. Proven: TIT-17. |
| PT-4 Understanding selection | **NOT IMPLEMENTED.** Selection logic has no branch conditioned on band. Proven: TIT-21 selection neutrality across LOW/HIGH/CRITICAL — identical selection logic, band never enters selection. |
| PT-5 Governance routing | **NOT IMPLEMENTED.** No governance code consumes tension (Governance derives Governance Tension only as a future surface; it does not receive tension inputs here). Proven: TIT-20 behavioural governance independence and TIT-23 no-hidden-coupling (no branch conditioned on tension value during relationship review). |
| PT-6 Conditioning influence | **NOT IMPLEMENTED.** Lens/MPV/conditioning untouched (C-4). Proven: TIT-22 conditioning neutrality — perspective and multi-perspective conditioned outputs identical with and without tension. |

The one-way discipline mirrors TDI-PD-4: contradiction contributes to tension;
here, tension contributes to **visibility only**.

## 5. CLI Strip-Invariance Mechanic (TIT-15 evidence)

`TestTIT15AdvisoryContextDisclosure` (cmd/lattice) proves the disclosure is
additive-only at the byte level:

1. Two identical estates; run A without `-tension`, run B with.
2. Assert A contains no `TENSION CONTEXT` marker (default output unchanged).
3. Assert B contains the exact block form of record (header, scope,
   assessment, drivers, advisory status).
4. Strip the block from B at `strings.Index(stdout, "\nTENSION CONTEXT")` up
   to `estate writes:` and byte-compare the remainder against A — proving the
   only difference between the two runs is the disclosure block itself: no
   altered instructions, no altered constraints, no additional output.

The block and its blank-line separation sit exactly between the replay report
and `estate writes:` — stripping to the `estate writes:` content boundary
leaves both runs byte-identical.

## 6. Acceptance Tests Discharged (TI-5A battery)

| Test | Scope | Result |
|---|---|---|
| TIT-15 Advisory Context Preservation | cmd/lattice — HIGH tension disclosed in materialised output | PASS |
| TIT-16 Corpus Invariance | internal/synthesis — same records/count/ordering with and without disclosure | PASS |
| TIT-17 Relationship Invariance | internal/synthesis — no relationship added/removed/reprioritised | PASS |
| TIT-18 Prompt Construction Invariance | internal/synthesis — only the tension disclosure differs (fingerprint of record compared) | PASS |
| TIT-19 Formation Independence | internal/synthesis — formation pipeline identical, no alternative execution path | PASS |
| TIT-21 Selection Neutrality | internal/synthesis — LOW/HIGH/CRITICAL identical selection | PASS |
| TIT-22 Conditioning Neutrality | internal/synthesis — conditioned outputs identical | PASS |
| TIT-20 Governance Independence (behavioural) | internal/synaptic — no governance outcome change under CRITICAL | PASS |
| TIT-23 No Hidden Governance Coupling | internal/synaptic — review process unchanged under injected CRITICAL | PASS |

TIT-8 (governance independence, derivation-side) and TIT-11/TIT-12 (LRV and
conditioning corpora untouched, zero code changes) are recorded in TI-D6.
The full command-level evidence is captured in TI-D7 (`synthesis-tit.txt`,
`cmd-tit15.txt`, `synaptic-tension.txt`).

## 7. Boundary Posture

- No weighting changes, no corpus changes, no prompt routing changes, no
  record selection changes, no conditioning changes — verified by the
  invariance battery above and by zero code changes outside the declared
  carriage (see TI-D6 §6 git-status evidence).
- No authoritative state written: the disclosure is stdout-presentational
  only; the `estate writes:` line of record remains `none`.
- CF-PFR-2 preserved: nothing in this integration asserts Discovery
  Influence. Pathfinder is not touched; Synthesis consumes, which shall not
  be interpreted as evidence of Discovery Influence.
- Advisory integrity holds **simultaneously**: tension visible (TIT-15),
  replayable (TIT-3, TI-D3), derivable (TIT-6/TIT-7), non-authoritative
  (TIT-10/TIT-20/TIT-23) — TI-R11 discharged.

## 8. Traceability

| Finding | Evidence Source | Determination | Implication |
|---|---|---|---|
| Tension carriage is caller-supplied context metadata | `internal/synthesis/synthesis.go` Inputs/Formation (TI-D5 §2) | Disclosure channel, not input channel | No synthesis branch reads tension |
| Disclosure is additive-only at the CLI boundary | `TestTIT15AdvisoryContextDisclosure` strip-invariance | Only the disclosure block differs | Default output byte-identical (TIT-16 posture) |
| Band never enters selection logic | TIT-21 across LOW/HIGH/CRITICAL | PT-4 not implemented | Understanding selection neutral |
| Conditioned outputs identical | TIT-22 | PT-6 not implemented | C-4 preserved |
| Review process unchanged under CRITICAL | TIT-20/TIT-23 behavioural | PT-5 not implemented | TDI-PD-5 preserved |
| Empty estate discloses absence | cmd/lattice disclosed-absence block | Nothing fabricated | Honesty of record over empty graphs |
| Fail-closed derivation | cmd/lattice error path | No partial disclosure | Determinism of the operator surface |

Acceptance criteria engaged: AC-TDI (via TI-R5 Understanding-context
integration passing), TI-5 (Understanding Context Only), TI-5A (Advisory
Integrity), TI-R11.
