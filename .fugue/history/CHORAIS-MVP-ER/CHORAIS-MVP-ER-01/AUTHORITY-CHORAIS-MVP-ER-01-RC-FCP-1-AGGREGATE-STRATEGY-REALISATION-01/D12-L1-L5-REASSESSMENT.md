# D12: L-1..L-5 Reassessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

Reassessment performed against the corrective commission
(AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01) dispositions
and the evidence produced by this aggregate-strategy commission.

| Limitation | Required reassessment | Disposition | Evidence |
|---|---|---|---|
| L-1 | Confirm supported `chord-sanity-all` invocation remains operational | **CONFIRMED OPERATIONAL** | Both `.venv/bin/python scripts/chord-sanity-all` and `.venv/bin/python scripts/chord-sanity tests` return 104/104, repeat-stable (D11 §3). No duplicate validation machinery was introduced; the wrapper still delegates to the canonical implementation. |
| L-2 | Confirm structural-vs-semantic validation boundary remains explicit | **CONFIRMED UNCHANGED** | Sanity proves structural conformance only; runtime refusals (e.g. `aggregate_strategy_unknown.chord`) are proven by runtime tests (AG-08/AG-SP-08), not claimed by sanity. Boundary matrix ownership unchanged. |
| L-3 | Confirm IR and validation negative markers remain enforced | **CONFIRMED ENFORCED** | The three new marked parser-negatives (`@expect_parse_error`) are enforced at the parser layer (D11 §2). No expected-failure fixture passes merely by incidental exception. |
| L-4 | Determine which Level-S strategy authorability gaps are now resolved | **PARTIALLY RESOLVED — SEE BELOW** | Aggregate-strategy authorability is realised by this commission. Wait NAMED semantics, named-subset relaxed joins (RC-FCP-1B) and block-scoped inheritance remain deferred. **L-4 is NOT declared universally resolved.** |
| L-5 | Confirm legacy fanout/race refusal remains explicit | **CONFIRMED** | `parallel_strategy.chord` preserved untouched; fanout/race remain runtime-refused explicitly (AG-08 family); the new `aggregate_strategy_unknown.chord` mirrors the same treatment pattern. No silent fallback to ALL introduced. |

## L-4 detailed determination (commission §12 required split)

| Capability | Status |
|---|---|
| Aggregate strategy authorability (FIRST/ANY/ALL/QUORUM on `> aggregate`) | **RESOLVED by this commission** — parser, AST, IR carriage, runtime consumption all evidenced (D3–D6, D9). Proposed consumption of RC-FCP-1A. |
| Wait NAMED semantics | **UNCHANGED** — `scenaWaitQualifier` untouched (D3 §3); AG-18 green. |
| Named-subset relaxed joins | **DEFERRED** — remains RC-FCP-1B; D3-§4 ambiguity guard binding; no participant-scope contract established (C-7b). |
| Block-scoped strategy inheritance | **DEFERRED** — excluded by §14 of both the fixture commission and this commission; not implemented. |

## RC-FCP-1 posture recommendation (§12 final question)

RC-FCP-1 **cannot be closed outright**. Recommendation (detailed in D13):

- RC-FCP-1A (aggregate strategy authorability): **consumed by this commission**;
  eligible for closure upon Authority acceptance of this package.
- RC-FCP-1B (named-subset relaxed joins): **remains deferred**; the concern
  should survive closure of 1A, either by splitting into a successor concern or
  by retaining RC-FCP-1 partially open with 1B as its residual scope.

## Honest-limitation rule (§12.3 compliance)

This reassessment does **not** repeat a blanket "resolved" claim. What changed:
aggregate-strategy authoring moved from deferred to realised (pending Authority
acceptance). What remains unchanged: wait semantics, coordinator strategy
vocabulary, deferred relax-join capability, no block-scoped inheritance. All
remaining limitations are owned and traceable (C-7a/C-7b/C-8a/C-8b in D7/D8;
tree-sitter gap and Level-S participant-work boundary in D16).
