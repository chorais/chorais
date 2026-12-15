# D6: C-8b WS-3 Routing Record — Participant Result Accessibility

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

## 1. Concern identifier

**C-8b — Participant results unreachable from aggregate bodies.**

Destination (§8 binding table): **CHORAIS-MVP-ER-01 / WS-3 (Data Flow,
Interpolation and Memory)** — design and acceptance obligation, not optional
enhancement. WS-3 remains unopened; this record grants no implementation
authority. FCQR Stream G row added by addendum (INDEX.md), pointing here.

## 2. Accepted finding

Participant outputs ARE retained deterministically at runtime: deferred and
merged participant results land in `RuntimeState.accumulated_outputs` under
`stage:<id>` keys, in merge order, with distinct identities and no silent
overwrite (pinned by
`tests/unit/test_aggregate_strategy.py::TestAggregateBindingPins::test_ab02_participant_outputs_stage_keyed_distinct`
— `merge_order` keys exactly `{stage:stage_Fan, stage:stage_Alt}`).

However, **no authoring surface can reference those results**. Chord provides
no participant-qualified result access, no selected-aggregate-result access,
and no interpolation into aggregate-stage bodies (the AB pin family of
AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01,
D8/D10/D16, established this; D16 residual concern 5).

Full evidence: prior commission D8 (execution-object inventory), D10 (binding
conformance AB-01..12), D16 (§18 "Aggregate binding: ASSESSED, GAPS RECORDED").

## 3. Why this is a semantic-integrity concern

The coordinator performs attributable join decisions and retains the selected
result population, but the language cannot consume it. This is silent
capability asymmetry: runtime state exists that composition authors cannot
address. §6.2's binding principle: *a downstream stage SHALL consume only
results admitted by the completed join decision, through explicit and
attributable bindings* — a contract that does not yet exist and must not be
invented piecemeal (a new binding namespace would trigger ST-10 of the parent
commission).

## 4. WS-3 responsibilities (§6.2, binding)

WS-3 SHALL establish, by design and acceptance:

1. A canonical result-binding contract.
2. Participant-qualified result access.
3. Selected aggregate-result access.
4. Result eligibility following ANY, FIRST and QUORUM decisions.
5. Failed and refused participant treatment.
6. Late-result exclusion.
7. Binding ambiguity handling (multi-participant collisions — AB-02 evidence).
8. Deterministic result identity and provenance.
9. Cross-stage data propagation.
10. Aggregate-to-tool hand-off.

No new interpolation syntax or binding precedence is selected by this record.

## 5. Future acceptance requirements (WS3-C8B-01..10, §7 binding)

| ID | Concern | Required behaviour |
|---|---|---|
| WS3-C8B-01 | One participant output | Addressable through accepted contract |
| WS3-C8B-02 | Two participant outputs | Distinct identities preserved |
| WS3-C8B-03 | ANY join | Only eligible selected result exposed |
| WS3-C8B-04 | QUORUM join | Selected result population exposed |
| WS3-C8B-05 | Failed participant | Failure not silently treated as success |
| WS3-C8B-06 | Late participant | Cannot mutate completed bindings |
| WS3-C8B-07 | Missing participant result | Explicit failure or defined absence |
| WS3-C8B-08 | Aggregate-to-tool hand-off | Actual value consumed by downstream tool |
| WS3-C8B-09 | Canonical Chord execution | Source-to-runtime-to-result evidence |
| WS3-C8B-10 | Governance | Result access respects applicable restrictions |

These are future acceptance requirements — **not** tests authorised for
implementation under C-7a. The AB pins (notably AB-02 and AB-09) remain in
force and will make any unauthorised binding-surface change loud.

## 6. Preservation notes

- Original originating evidence (RC-FCP-1A D8/D10/D16; AB pin family)
  preserved unchanged; this record routes, it does not rewrite.
- No duplicate FCQR concern created; Stream G rows reference this record.
- Distinction preserved (§9): participant-result access is **WS-3 immediate
  design scope**; named-subset relaxed joins and block-scoped strategy
  inheritance remain **deferred** (C-7b / RC-FCP-1B, FCQR Stream G).
- Reconsideration trigger: WS-3 commissioning, or any proposal touching
  binding namespaces, accumulated_outputs consumption, or aggregate-body
  execution semantics (also flagged in the §8 ledger row
  "Aggregate-body invocation → WS-3 dependency review").
