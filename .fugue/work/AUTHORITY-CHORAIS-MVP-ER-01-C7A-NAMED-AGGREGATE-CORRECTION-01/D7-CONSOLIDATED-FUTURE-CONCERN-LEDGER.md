# D7: Consolidated Future-Concern Ownership and Closure Ledger

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

Binding as a routing and acceptance schedule per §8, subject to reconciliation
with existing Fugue identifiers and conventions. Every row cites its evidence;
no concern is self-closed; no identifier is duplicated (FCQR Stream G rows for
C-8a/C-8b added by addendum only, referencing D5/D6 herein).

| Concern | Owner / destination | Current disposition | Closure requirement | Evidence |
|---|---|---|---|---|
| **C-7a** NAMED aggregate silent success | CHORAIS-MVP-ER-01, this corrective commission | **IMMEDIATE CORRECTION — implemented** (`runtime.join.aggregate_named_strategy_unsupported` at the runtime flush locus; C7A-01..14 green; coordinator untouched). Closure **Authority-reserved** | Explicit refusal before participant execution; C7A-01..14 pass; all §5 criteria met — closure eligible upon Authority acceptance | D2, D3, D4; FCQR INDEX Disposition Log 2026-12-14 |
| **C-7b** Aggregate expected-participant set | FCQR Stream G, coordination-contract evolution | DEFERRED — no authored participant-scope contract exists; an additional ambient participant is attributed in evidence but not validatable | Accepted participant-scope contract and tests; no new named-scope syntax without authority | Parent commission D7/D16 (RC-FCP-1); FCQR Stream G |
| **C-8a** Unresolved invocation references | CHORAIS-MVP-ER-01 / **WS-3 Data Flow** | OPEN — REQUIRED FOR WS-3; routed this commission (§6.1) | Accepted resolution contract; WS3-C8A-01..06 pass; intentional literals preserved | D5; AB-09 pin (`test_aggregate_strategy.py::TestAggregateBindingPins`); FCQR Stream G row |
| **C-8b** Participant-result access | CHORAIS-MVP-ER-01 / **WS-3 Data Flow** | OPEN — REQUIRED FOR WS-3; routed this commission (§6.2) | Accepted result-binding contract; WS3-C8B-01..10 pass | D6; AB-02 pin; parent commission D8/D10/D16; FCQR Stream G row |
| **RC-FCP-1A** Aggregate strategy authorability | Current aggregate-strategy commission (RC-FCP-1) | IMPLEMENTED — acceptance/preservation PENDING ( Authority acceptance + XM8 re-freeze) | Authority acceptance of D1–D16 package; XM8 4-surface re-freeze executed as separate Authority act; fully green lockdown | D9/D10 herein; parent commission D1–D16, D15 re-freeze request |
| **RC-FCP-1B** Named-subset relaxed joins | FCQR Stream G | DEFERRED — NOT implementation-eligible; composition equivalence ≠ named-subset validation | Separate semantics decision and conformance (participant identity validation, required-set semantics, ambient-scope membership, D3 §4 rule) | Parent commission D13; FCQR Stream G |
| **Tree-sitter-chord aggregate-strategy alignment** | Chord editor-tooling successor commission | OPEN — grammar not mirrored; no tree-sitter authority granted by parent commission | Grammar and corpus parity demonstrated | Parent commission D16 residual 1 |
| **Level-S participant work** | Chorais runtime/language evolution; WS-5 dependency review | OPEN — tool rows inside `> parallel` stage bodies become Level-B blocks; real-subprocess timing proven at Level-I | Authorised execution contract and end-to-end evidence | Parent commission D16 residual 6 |
| **Aggregate-body invocation** | Chorais runtime execution; **WS-3 dependency review** | OPEN — tool rows in aggregate bodies produce `runtime.stage.invocations_unexecuted`; corpus keeps bodies goto-only | Canonical post-join tool execution demonstrated | Parent commission D16 residual 7; C-8b dependency (D6) |
| **D-REQ-1** Two golden-fixture pins | Fixture-corpus preservation | BLOCKING PRESERVATION ITEM — pre-existing red lockdown (`ir_error.chord` `89c15117…`, `validation_error.chord` `583ab009…`); excluded from re-freeze population | Authorised two-entry re-pin; green lockdown | D1 §3, D9 §3; original fixture-corpus commission records |
| **RC-I11-1** Plugin identity collision | ECOS-J | OPEN (pre-existing, untouched) | Authorised collision-resolution contract and tests | FCQR Stream G / ECOS-J records |
| **RC-P4-1** Refusal attribution | ECOS-J / bridge diagnostics | OPEN (pre-existing, untouched) | Chord-visible refusal attribution demonstrated | FCQR Stream G / ECOS-J records |

## Routing-rule compliance (§8)

- Authoritative `.fugue/future/` records inspected; existing identifiers reused
  (C-7a, C-7b, C-8a, C-8b, RC-FCP-1A, RC-FCP-1B, D-REQ-1, RC-I11-1, RC-P4-1);
  no duplicate concern created.
- Original originating evidence preserved unchanged (FCQR append-only addenda;
  parent commission D-records untouched).
- Exact ownership, destination, reconsideration triggers and closure criteria
  recorded per row.
- No Authority disposition altered; no closed programme reopened; routing
  confers no implementation authority.
- FCQR counts consistency: the two additive Stream G rows keep the catalogue
  at **38 numbered (35 OPEN · 3 CLOSED · Stream G 7 OPEN)** — consistent with
  the FCQR-CURRENT-STATE.md addendum appended this commission.

## Reconsideration triggers (consolidated)

| Concern | Trigger |
|---|---|
| C-7a | Authority acceptance of this package (closure); any coordinator semantic change proposal |
| C-7b / RC-FCP-1B | Any participant-scope or named-subset semantics proposal; WS-5 dependency review |
| C-8a / C-8b | WS-3 commissioning; any interpolation/binding-surface proposal |
| RC-FCP-1A | XM8 re-freeze Authority act |
| Tree-sitter alignment | Editor-tooling commissioning |
| Level-S participant work / Aggregate-body invocation | WS-5 or WS-3 commissioning decisions |
| D-REQ-1 | Fixture-corpus preservation Authority act |
| RC-I11-1 / RC-P4-1 | ECOS-J scheduling |
