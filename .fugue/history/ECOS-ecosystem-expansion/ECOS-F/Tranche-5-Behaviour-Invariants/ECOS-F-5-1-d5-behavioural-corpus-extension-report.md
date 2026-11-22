# ECOS-F:5:1 — D-5 Behavioural Corpus Extension Report

## Status

Submitted for Authority Acceptance Review (Commission S-6; AC-13).
First execution of the ECOS-F:5:0 D-5 corpus-extension strategy. All
additions are mechanical, deterministic and add-only; layer-1 corpus
outputs are byte-identical (D-6).

## 1. Population Produced

```text
lattice:tests/fixtures/generated/behaviour/
  12 behavioural fixtures + index_gen.yaml   (13 files; 12 index
                                              entries; 0 orphans)
```

Every fixture carries the provenance header
`# Generated behavioural fixture (behaviourgen). DO NOT EDIT.` plus
class, surface, layer-1 expectation, expected outcome, source posture
and view-rule lines (RE-2).

## 2. Fixture Inventory (closed traceability chains)

| Fixture | Class | Surface | L1 | Expected | View rule |
|---|---|---|---|---|---|
| fb-governance-routed-positive | FB-GOVERNANCE-RECORDS | OBS-4:3-C (+TemporalInstant positive) | accepted | pass | none |
| fb-governance-temporal-negative | FB-GOVERNANCE-RECORDS | TEMPORAL-INSTANT | accepted | violation | none |
| fb-governance-closed-set-negative | FB-GOVERNANCE-RECORDS | OBS-4:3-C | accepted | violation | none |
| fa-relationship-epistemic-negative | FA-RELATIONSHIP | INV-2 (epistemic) | accepted | violation | none |
| fa-assertion-duplicate-identity | FA-ASSERTION | INV-4 (identity, node-level) | accepted | violation | none |
| fa-assertion-ghost-unresolved | FA-ASSERTION | OBS-V-01-D | accepted | observation | empty |
| fa-assertion-ghost-resolved | FA-ASSERTION | OBS-V-01-D | accepted | pass | ghost-target |
| fa-assertion-ghost-target | FA-ASSERTION | OBS-V-01-D (target) | accepted | pass | none |
| fabric-ff-c-unique-collision-a | FABRIC-FF-C | INV-1 (corpus-unique) | accepted | violation | a+b |
| fabric-ff-c-unique-collision-b | FABRIC-FF-C | INV-1 (corpus-unique) | accepted | violation | a+b |
| fa-assertion-fail-closed-unknown-key | FA-ASSERTION | LAYER-1-CONFORMANCE | rejected | fail-closed | none |
| ff-maturity-evidence-minimum-surfaces | FF-MATURITY-EVIDENCE | INV-5 (min-refs) | accepted | not-evaluable | none |

Coverage: routed obligations (positive + negatives), direct-kind
negatives (epistemic, identity, corpus-unique), fail-closed gate
behaviour, ghost observation/resolution edges, and the min-refs
withheld-surface posture (NOT-EVALUABLE, recorded never guessed).

## 3. Indexing

The index declares the RE-3 discipline in its header: expectations are
fixture-declared, never executable; evaluation logic remains engine
code. Index fields: `file, class, inventory, owning_adr, l1_expected,
expected, surface, view_rule, note` — a machine-checkable
fixture ↔ inventory-entry ↔ owning-ADR ↔ register-class chain (TR-1).

IN-1 resolution: each corpus directory holds exactly one index. The
layer-1 corpus index at `tests/fixtures/generated/index_gen.yaml` is
unchanged (add-only discipline, GE-3); the behavioural corpus is a
distinct corpus subdirectory with its own single
`behaviour/index_gen.yaml`. `registergen -verify` skips directories
(verified empirically), so the layer-1 regeneration gate sees no
change; the behaviourgen gate verifies the behavioural index
(0 orphans).

## 4. Generation Machinery

`internal/behaviourgen` (483 lines) + `cmd/behaviourgen`
(`generate` / `-verify`): mechanical generation from the register and
the layer-1 positives (declared mechanical-mutation postures), keyed
struct literals, deterministic ordering, byte-stable output.
Hand-editing of generated output remains prohibited; the DO-NOT-EDIT
header is on every file.

Gate: `go run ./cmd/behaviourgen -verify` — empty diff, 0 orphans
(PASS). The machinery is add-only: it never alters layer-1 outputs
(GE-3), evidenced by the unchanged layer-1 empty-diff result (D-6).

## 5. Strategy Compliance

| Strategy clause | Compliance |
|---|---|
| RE-1 register-shaped behavioural records | all 12 are register-shaped, layer-1-admissible except the declared fail-closed fixture |
| RE-2 provenance metadata (inventory/ADR/class) | header + index on every fixture; INV-B-1 / owning ADR / class |
| RE-3 fixture-declared expectations, never executable | index `expected` fields; engine holds the evaluation logic |
| RE-4 ghost/untyped populations as evaluation populations only | ghost fixtures evaluate against views; layer-1 admission fixtures untouched |
| GE-1 mechanical generation, no hand-editing | behaviourgen machinery; DO-NOT-EDIT headers |
| GE-2 determinism + diff verification | TestGenerationDeterminism; `-verify` empty diff |
| GE-3 add-only; layer-1 byte-identical | registergen -verify empty diff (D-6) |
| GE-4 direct tests when generator/store internals touched | not triggered; internals untouched (D-4 §2 DI-4) |
| OR-1 behaviour-scoped naming/segmentation | `behaviour/` subdirectory; distinguishable at a glance and by tooling |
| OR-2 per-inventory-entry organisation | INV-B-1 population at 5:1; family-scoped populations remain 5:2/5:3 destinations |
| OR-3 cross-component populations labelled | collision pair and ghost view-rules labelled in index |
| IN-1/IN-2 single index per corpus; 0 orphans | §3; behaviourgen gate |
| CE-1/CE-2 per-family suites at acceptance evidence, consolidated 5:4/5:5 | this suite is the 5:1 acceptance-evidence population; consolidation destinations unchanged |
| CE-3 provider-scoped populations feed CP-2 C-6 | provider round-trip evaluation evidence produced (D-6); full populations remain 5:2..5:5 |
| TR-1/TR-2/TR-3 closed traceability | index metadata machine-checkable; routed fixtures cite D-3 reconciliation entries; no fixture without an inventory entry |

## 6. Preserved Discipline Properties

| Property | Mechanism | Verified |
|---|---|---|
| 0 Orphans | single-index invariant; behaviourgen gate | PASS |
| Determinism | GE-2 generation + rerun diff | PASS |
| Traceability | RE-2/TR-1 closed chains from index metadata | PASS |
| Byte Stability | add-only extension; layer-1 empty diff | PASS |

## 7. Disposition

**Behavioural Corpus Extension — PRODUCED.** 12 fixtures + single
index, 0 orphans, mechanically generated, fully traceable, layer-1
byte-stable. The strategy is now in first execution; expansion
continues at 5:2/5:3 and consolidates at 5:4/5:5 under separate
commissions.
