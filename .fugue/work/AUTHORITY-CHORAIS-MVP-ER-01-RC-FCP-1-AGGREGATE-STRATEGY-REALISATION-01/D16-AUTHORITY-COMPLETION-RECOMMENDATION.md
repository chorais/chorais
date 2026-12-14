# D16: Authority Completion Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## Recommendation

**PASS WITH RESIDUAL CONCERNS.**

All mandatory structural, conformance and preservation requirements within the
authorised scope are satisfied with complete evidence (D1–D15). The residual
concerns below are explicit, owned, traceable and non-blocking for this
commission's scope; none was silently absorbed, weakened or reinterpreted.

## Commission §18 separate status statements

| Area | Status |
|---|---|
| Aggregate-strategy authorability | **REALISED (pending Authority acceptance)** — FIRST/ANY/ALL/quorum_n authorable on `> aggregate`, full compiler chain, runtime join-determining, System Probe end-to-end (D3–D6, D9, AG-A evidence) |
| Empty-scope refusal | **IMPLEMENTED** — `runtime.join.aggregate_without_participants`, precomputed error StageResult blocks aggregate body; strategy and participant count in diagnostic (D7, AG-13/13b) |
| Participant-scope evidence | **COMPLETE within existing contracts** — ambient deferred-participant population, strategy selection, merge order, drain and refusal classification all evidenced (D7); limitation C-7b recorded: no authored expected-participant-set contract exists |
| Aggregate binding | **ASSESSED, GAPS RECORDED** — D8/D10; participant outputs unreachable from aggregate bodies (C-8b); unresolved `${name}` carried literally without diagnostic (C-8a, inherited WS-1 2a); no interpolation realisation claimed |
| Parser/AST preservation | **SATISFIED** — canonical rebuild, 13-line additive AST diff vs backup, previously accepted AST behaviour intact, lexer/visitor/coordinator digests unchanged (D5/D14) |
| Fixture corpus | **COMPLETE** — 9 additive fixtures, sanity 104/104 both invocations repeat-stable, negative separation intact (D11) |
| XM8 re-freeze readiness | **READY — REQUEST ONLY** — 4-surface population prepared (D15); execution reserved to separate Authority act; manifest untouched |
| RC-FCP-1 closure eligibility | 1A consumed (eligible on acceptance); 1B deferred with recommended split posture (D13) |
| Remaining Authority decisions | XM8 re-freeze approval; D-REQ-1 disposition; tree-sitter follow-up commissioning; C-7a coordinator pin decision; WS-5 opening (reserved) |

## Residual concerns (explicit, owned, non-blocking)

1. **Tree-sitter-chord grammar not mirrored.** The aggregate-strategy amendment
   is implemented in the Chorais generator/EBNF/parser only. The
   `tree-sitter-chord` repository has not been updated. No tree-sitter authority
   was granted by this commission; a follow-up alignment commission is required
   for editor-layer parity.
2. **C-7a — `strategy named` non-empty-buffer silent success.** With a non-empty
   deferred buffer, `strategy named` succeeds silently. The coordinator is a
   pinned surface; the hole was recorded, deliberately left untested (not
   enshrined as passing), and returned for Authority disposition (D7).
3. **C-7b — no expected-participant-set contract.** An additional ambient
   deferred participant is attributed in evidence but cannot be validated
   against an authored expectation because no such contract exists in the
   language/runtime. Recorded, not invented (§7.3 boundary).
4. **C-8a — silent unresolved-reference carriage.** Authored `${name}`
   references that resolve against nothing are carried literally with no
   diagnostic (WS-1 finding 2a inherited; AB-09 pin documents it).
5. **C-8b — participant outputs unreachable from aggregate bodies.** Deferred
   and merged participant results land in `accumulated_outputs` under
   `stage:<id>` keys but no authoring surface can reference them. Any future
   binding surface requires separate Authority approval (would trigger ST-10).
6. **Level-S deferred participants cannot carry tool work.** Tool rows inside a
   `> parallel` stage body become a Level-B `parallel_invocations` block under
   the existing `_extract_parallel_qualifier`. Consequently Addendum AG-A's
   delay-differentiated end-to-end timing is proven on (a) deferred Level-S
   markers for the aggregate locus and (b) the Level-I form
   (`stage Fan : tool > parallel strategy <s>`) for real subprocess timing —
   both consuming the same coordinator strategy code. Closing this gap would be
   a language-semantics change outside this commission's scope.
7. **Aggregate bodies cannot carry invocations.** Tool rows in an aggregate body
   produce `runtime.stage.invocations_unexecuted`; the corpus keeps aggregate
   bodies goto-only with post-join work in separate `: tool` stages (AB-11).
8. **D-REQ-1 unresolved.** `tests/golden/errors/ir_error.chord` and
   `validation_error.chord` lockdown red predates this commission (recorded at
   opening, D1 §13.1); excluded from the re-freeze population; remains an
   open Authority dependency.
9. **ChordVisitor digest transcription note.** D1 recorded a one-character
   transcription error (`cf3` vs live `cf2`); git verifies the file unmodified;
   authoritative digest recorded in D2/D14.

## Governance assertions

- No remote push performed; repository remains local-only (7+ commits ahead of origin).
- WS-4 not reopened; WS-5 not opened; WS-5 remains reserved pending Authority review.
- No grammar change beyond `scenaAggregateQualifier`; no new tokens; wait
  qualifier and D3 §4 untouched; no coordinator semantic changes; no System
  Probe modification; no XM8 manifest modification; no new binding namespace or
  precedence; no block-scoped inheritance.
- Original fixture-corpus evidence preserved unchanged; original L-4 record
  preserved; FCQR Stream G updated by addendum only (no rewriting).

## Required follow-ups (for Authority scheduling, none blocking this package)

1. XM8 four-surface re-freeze determination (D15).
2. Tree-sitter-chord alignment commission.
3. C-7a coordinator pin disposition.
4. D-REQ-1 disposition.
5. RC-FCP-1 split posture decision (D13).
6. WS-5 commissioning decision.

## Executor statement

This recommendation is made with evidence cited throughout D1–D15. Completion
determination and concern closure remain reserved to the Authority. The
Executor does not self-certify.
