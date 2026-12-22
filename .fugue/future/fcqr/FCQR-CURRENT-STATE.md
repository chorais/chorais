# FCQR CURRENT-STATE BRIEFING
## FCQR-CURRENT-STATE.md

**Registry:** Future Concerns & Open Questions Register (FCQR)

**Point in time:** 2026-11-25, following FCQR-REFRESH-01

**Basis:** Live register state (`INDEX.md`) and committed records —
no historical reconstruction. This briefing is derived, by-reference;
underlying records win on contradiction (INDEX change rule 4).

---

# 1. Governance Position

```text
ALPHA-DEMO        HISTORICAL (COMPLETE · CLOSED)
DEMO-ALIGNMENT    HISTORICAL (COMPLETE · CLOSED)
FCQR              OPEN · ACTIVE · AUTHORITATIVE
XM8 freeze        RE-FROZEN (digest c9561e06…; lockdown green)
Alpha Readiness   READY (terminal state, AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01)
```

Successor rule: all future work draws from this register. Neither
historical programme may be reopened absent a new programme-opening
act.

---

# 2. Register Counts

```text
Streams:   A–F (6)
Items:     31 numbered + §B-1..9 constraint family
           29 OPEN · 2 CLOSED (DA-FC-13, DA-FC-17)
Class mix: FC 19 · OQ 3 OPEN (1 CLOSED) · TD 3 · EX 3 OPEN (1 CLOSED)
           (+ §B family)
```

Closed items (removed from future cycles, retained in streams and
Disposition Log):

| Item | Closed | Authority |
|---|---|---|
| DA-FC-13 (OP-10/US-04 closure confirmation) | 2026-11-25 | AD-FCQR-1-REVIEW-01 §4; re-affirmed AD-GOVERNANCE-BATCH-01 |
| DA-FC-17 (XM8 re-freeze) | 2026-11-25 | AD-XM8-REFREEZE-01 → AUTHORITY-AD-XM8-REFREEZE-CLOSE-01 |

---

# 3. Active Concern Ordering

```text
HIGHEST ACTIVE:  DA-FC-14  _error_payload recursion defect (TD, AL:5)
                 sutarti/cli/client.py:35 — R-15 CARRIED RISK.
                 Handling rule: never trigger; never fix without authority.

P1 sequence:     DA-FC-14 → DA-FC-18 → DA-FC-15 package (R-11, R-12)

Held as bundle:  GOV-DEBT-1 (DA-FC-08 · DA-FC-09 · DA-FC-10 ·
                 DA-FC-11 · DA-FC-12 · FC-8 · FC-9) — assessed
                 together at the Governance Debt Review, not
                 individually.
```

## Priority Queue (current)

| Priority | Items |
|---|---|
| **P1** | DA-FC-14 · DA-FC-18 · DA-FC-15 (+ R-11, R-12) |
| **P2** | Distributed Runtime (DA-FC-03) · MeshPropagation (DA-FC-04) · Chaos (AD-FC-01) · Stress (AD-FC-02) · A2 · A3 |
| **P3** | Authority Calls (DA-FC-09/10/11/12 — via GOV-DEBT-1) · Housekeeping (DA-FC-08 + FC-8/FC-9) · Narrative Monitoring (DA-FC-16) · DA-FC-05 · DA-FC-06 · DA-FC-07 |

---

# 4. Successor Initiatives

| ID | Initiative | Scope | Posture |
|---|---|---|---|
| SI-1 | Distributed Runtime | DA-FC-03 · DA-FC-04 · A2 | Valid — awaiting commissioning act |
| SI-2 | Demonstration Evolution | DA-FC-15 · R-11 · R-12 | Valid — awaiting commissioning act |
| SI-3 | Governance Debt | DA-FC-08/09/10/11/12 · FC-8 · FC-9 | Valid — GOV-DEBT-1 review queued |
| SI-4 | DX Evolution | AD-FC-01 · AD-FC-02 · FC-4 | Valid — awaiting commissioning act |

Standing: G-5 Lattice Evolution = roadmap candidate; G-7 ECOS
Reactivation = invalid as work grouping (ECOS remains OPEN · DORMANT).

---

# 5. XM8 Freeze Position

```text
Authoritative digest: c9561e0689b82006fadd70ec863b4a8bf1117c7158444e64d75690e9fead8893
Historical digest:    72586f2b…8c6 (preserved; supersession by citation)
Membership:           398 (403 → 398; 5 deleted-pinned pruned with reasons)
Validation:           3 passed, 404 subtests passed (first green since 2026-10-13)
Estate:               tests/fixtures/mvp/lockdown_manifest.json
Evidence:             tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/
```

---

# 6. Immediate Governance Horizon

```text
1. Review of FCQR-REFRESH-01          (next authority event)
2. GOV-DEBT-1 Review                  (Stream C + housekeeping bundle)
3. DA-FC-14 disposition               (runtime hardening — highest active)
4. DA-FC-18 → DA-FC-15 package        (P1 continuation)
```

---

**REGISTER STATUS:** OPEN · ACTIVE · AUTHORITATIVE · CURRENT AS OF 2026-11-25

---

# ADDENDUM — Stream G entry (2026-12-13)

Authority act:
`AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01`
(§5/§6, D-8; verbatim receipt at
`.fugue/history/CHORAIS-MVP-ER/programme-history/`).

- **Stream G — CHORAIS-MVP-ER-01 Inheritance** added to `INDEX.md`: three
  deferred WS-4 residual concerns entered by authority act per change rule 2 —
  **RC-WS4-1** (deterministic qualifier authoring → language evolution + ECOS-J
  consultation), **RC-WS4-4** (concurrency entry-point parity → R5 validation
  successor; gates any R5 concurrency claim), **RC-WS4-5** (concurrent replay
  golden digests → replay/conformance successor). Each row is by-reference to
  `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` in the WS-4 work dir, which remains the
  underlying authoritative record.
- **Provenance distinction recorded:** Stream G is the first stream sourced from an
  ACTIVE programme (CHORAIS-MVP-ER-01), entered by authority act rather than
  programme closure — unlike Streams A–F (historical-programme inheritance).
- **Deliberately NOT entered:** RC-WS4-2 (zero-deferral wait) and RC-WS4-3
  (partial/freeze timeout consumption) remain retained pre-closure corrective gates
  owned by CHORAIS-MVP-ER-01 / WS-4 — disposition §5 prohibits transferring them to
  a future programme merely to permit closure. They are not register items and are
  not deferrals.
- **Untouched:** Streams A–F, the disposition log, the priority queue, successor
  initiatives, and the strategic-review evidence corpus (`.fugue/future/` views
  outside `fcqr/`). RC-I11-1 and RC-P4-1 routing unchanged.
- **Executor routing ledger:**
  `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-FUTURE-CONCERN-ROUTING-LEDGER-01.md`
  (includes the conflict finding on FCQR's historical-programme charter and its
  additive resolution).

Register items: 34 numbered + §B family (31 OPEN · 3 CLOSED · Stream G 3 OPEN).

---

# ADDENDUM — Stream G entry RC-WS4-6 (2026-12-13)

Authority act: the Authority's WS-4 corrective-phase review (verbatim receipt at
`WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §2–§4, WS-4 work dir), which
directed the Level-S timeout authoring gap be preserved as a **separate,
PRIORITISED language-evolution future concern** rather than reopening
RC-WS4-3 (CLOSED).

- **RC-WS4-6** added to Stream G: Level-S timeout authoring — the runtime
  consumes Level-S coordination-scope timeouts (RC-WS4-3 evidence, payload
  injection) but Chord cannot author a timeout on `> wait` / `> aggregate`
  (`ScenaWaitQualifier`/`ScenaAggregateQualifier` carry no `TimeoutClause`;
  Level-I `> parallel timeout …` can). Priority **High (PRIORITISED)**;
  destination Chorais language evolution. By-reference to
  `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (RC-WS4-6), which remains the
  underlying authoritative record.
- **Explicitly not a WS-4 closure prerequisite:** the Authority directed the
  grammar enhancement is not gating; the unsupported authoring form remains
  loud and distinguishable.
- **RC-WS4-2 and RC-WS4-3 are CLOSED** (Authority review, 2026-12-13) and
  were never register items — their retained-gate ownership is resolved; no
  Stream G row exists or is created for them.
- **Untouched:** Streams A–F, existing Stream G rows, the disposition log,
  the priority queue, successor initiatives, and the strategic-review corpus.
  RC-I11-1 and RC-P4-1 routing unchanged.

Register items: 35 numbered + §B family (32 OPEN · 3 CLOSED · Stream G 4 OPEN).

---
END OF BRIEFING

# ADDENDUM — RC-WS4-6 consuming activity recorded (2026-12-14)

**Trigger:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-GRAMMAR-BLAST-RADIUS-PRESERVATION-01 (recorded verbatim at
`../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS4-GRAMMAR-BLAST-RADIUS-PRESERVATION-01.md`)
and the subsequent consuming commission AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
(recorded verbatim in the same programme-history directory).

- **RC-WS4-6 status UNCHANGED: OPEN · PRIORITISED · FCQR Stream G.** Its authoritative identifier, priority and
  destination are preserved; the INDEX.md row and the by-reference source record
  (`../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-RESIDUAL-CONCERNS-REGISTER-01.md`)
  remain authoritative. No duplicate concern is created.
- **Consuming activity recorded:** the Level-S timeout language-realisation commission is recorded as the
  commission that consumes RC-WS4-6. Authoritative design input:
  `../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-GRAMMAR-BLAST-RADIUS-REPORT-01.md`
  (SHA-256 `7faa693d64020c6da3ab134314834c7c53aba3b899f88554a3a8c64477619256`, preserved byte-for-byte;
  preservation record `WS4-GBR-PRESERVATION-RECORD-01.md` in the same work dir).
- **Commissioning is NOT concern closure:** RC-WS4-6 remains OPEN until the Authority separately determines
  implementation acceptance and closure after the language commission returns its evidence.
- **Untouched:** all other Stream G rows, Streams A–F, the priority queue, and all other registers.

END OF BRIEFING

---

# ADDENDUM — RC-WS4-6 implementation accepted and five-surface re-freeze executed (2026-12-14)

**Trigger:** AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01 (recorded verbatim at
`../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01.md`),
consuming the completed evidence package D1–D13 of
AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01.

- **RC-WS4-6 status UNCHANGED: OPEN · PRIORITISED · FCQR Stream G.** The Authority's disposition D-7 records the
  concern as **IMPLEMENTATION ACCEPTED, PRESERVATION PENDING**; final closure remains reserved to the Authority
  and no register status field is edited to CLOSED. No duplicate concern is created.
- **Implementation acceptance recorded:** Level-S timeout authoring (`> wait … timeout <dur> continue|partial|freeze`
  and `> aggregate timeout …` in the same three modes) is ACCEPTED as **R4 RUNTIME-REALISED**, subject to
  preservation completion; no R5 end-user determination is made. G4-first rebuild interpretation accepted with the
  recorded interpretation; AST preservation requirements satisfied; tree-sitter-chord alignment accepted
  (chorais `c2d8aa14`, tree-sitter-chord `0f5cd6a` — local commits, not pushed).
- **Preservation evidence recorded:** the authorised narrow five-surface XM8 re-freeze was executed under the
  acceptance disposition (§7) and is fully green — manifest digest `924b3c3f5c65…` →
  `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`, membership unchanged at 397, lockdown
  3 passed / 403 subtests, regression 360 passed + 21 subtests / 0 failures. Execution record:
  `../../work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/RC-WS4-6-XM8-REFREEZE-EXECUTION-RECORD-01.md`.
- **Closure condition remains:** RC-WS4-6 becomes eligible for closure only when the FCQR Stream G record is
  updated by reference to a separate Authority closure determination; commissioning and preservation are not
  concern closure.
- **Untouched:** all other Stream G rows, Streams A–F, the priority queue, successor initiatives and all other
  registers. RC-I11-1 and RC-P4-1 routing unchanged.

END OF BRIEFING

---

# ADDENDUM — Stream G entry RC-FCP-1, fixture-corpus limitation L-4 routed (2026-12-14)

**Trigger:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01 (recorded verbatim at
`../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01.md`),
§7 Work Unit D: fixture-corpus limitation L-4 (Level-S strategy authorability) SHALL be formally deferred
through the authoritative Fugue future-concern mechanism.

- **RC-FCP-1 enters Stream G** (one row added to `INDEX.md`): Level-S strategy authorability — FIRST/ANY/QUORUM
  are runtime-realised (WS-4, R4 RUNTIME-REALISED) and authorable at Level-I, but Chord cannot author a strategy
  qualifier on `> wait` / `> aggregate`. Underlying record (authoritative, content per Commission §7.4):
  `../../work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`.
- **No duplicate concern:** checked against existing Stream G rows and Streams A–F. RC-WS4-1 concerns
  deterministic/parallel qualifier composition; RC-WS4-6 concerns timeout authoring (implementation accepted).
  RC-FCP-1 is a distinct authoring gap on the same Level-S qualifier surface. ECOS-J ownership was explicitly
  NOT assumed (Commission §7.3); destination is Chorais language evolution.
- **Commissioning/disposition is NOT implementation authority:** RC-FCP-1 is a catalogue position only; its
  reconsideration trigger and required acceptance tests are recorded in the underlying record.
- **Untouched:** all other Stream G rows, Streams A–F, the priority queue, and all other registers.

Register items: 36 numbered + §B family (33 OPEN · 3 CLOSED · Stream G 5 OPEN).

END OF BRIEFING

---

# ADDENDUM — Stream G entry RC-FCP-1, split disposition recorded (2026-12-14)

**Trigger:** AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
(+ Addendum AG-A), executed by Zed with evidence package
`../../work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/`
(D1–D16). Commission §3 directed the split disposition of RC-FCP-1.

- **RC-FCP-1A — Aggregate Strategy Authorability: PRIORITISED, CONSUMED** by the
  above commission. Aggregate strategy authoring (`strategy ALL/first/any/quorum_n`
  on `> aggregate`) is implemented G4-first, carriage-recorded, runtime-consumed,
  and System-Probe-proven end-to-end. Concern closure is **eligible upon Authority
  acceptance** of the package; the Executor does not self-certify.
- **RC-FCP-1B — Named-Subset Relaxed Joins: REMAINS DEFERRED.** The commission's
  scope evidence (D7, concern C-7b) confirms no authored expected-participant-set
  contract exists; a composition of defined parallel participants plus a
  strategy-bearing aggregate does not establish equivalence with validated
  named-subset relaxed joins. Any future proposal must separately address
  participant-identity validation, required-set semantics, ambient-scope
  membership, and the D3 §4 ambiguity rule. Recommended posture (D13): close 1A
  on acceptance and either retain RC-FCP-1 open with 1B-only scope or create a
  1B successor concern under Stream G — Authority decision.
- **Original L-4 record preserved untouched:**
  `../../work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`.
  This addendum records current state; it does not rewrite history.
- **Wait NAMED semantics unchanged** (D3 §4 binding; `scenaWaitQualifier` untouched;
  AG-18 green). Block-scoped strategy inheritance remains deferred/excluded.
- **Residuals are NOT owned by RC-FCP-1:** C-7a (`strategy named` non-empty-buffer
  silent success — coordinator pinned), C-7b, C-8a/C-8b (aggregate binding gaps),
  the Level-S deferred-participant tool-work boundary, the tree-sitter-chord
  alignment gap, and the pre-existing D-REQ-1 drift are separately recorded in
  the consuming commission's D7/D8/D16.
- **No XM8 re-freeze executed:** a consolidated four-surface re-freeze REQUEST
  (runtime_loop.py, ir/builder.py, parser/ast.py, ChordParser.py) is prepared in
  the package (D15); execution remains a separate Authority act. Manifest
  `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` unchanged.

**Untouched:** all other Stream G rows, Streams A–F, the priority queue, successor
initiatives and all other registers.

Register items: 36 numbered + §B family (33 OPEN · 3 CLOSED · Stream G 5 OPEN) —
unchanged; consumption of 1A is recorded but closure is Authority-reserved.

END OF BRIEFING

---

# ADDENDUM — C-7a resolution and C-8a/C-8b WS-3 routing (2026-12-14)

**Trigger:** AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01,
executed by Zed with evidence package
`../../work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/`
(D1–D11).

- **C-7a — NAMED aggregate silent success: CORRECTED.** An aggregate declaring
  `strategy named` is refused loudly at the runtime flush locus
  (`chorais/runtime/runtime_loop.py` `_flush_deferred_participants`, aggregate
  strategy-resolution branch) with
  `runtime.join.aggregate_named_strategy_unsupported` BEFORE any participant
  execution, timeout resolution or coordinator dispatch. No synthetic required
  set; no fallback to ALL; the aggregate body never executes. The correction
  locus honours the accepted WS-4 L-ADMIT single-validator decision
  (materialisation stays strategy-neutral). C7A-01..14 acceptance family green
  (including System Probe end-to-end no-subprocess-start evidence). The
  coordinator is pinned and untouched. C-7a closure is **eligible upon
  Authority acceptance**; the Executor does not self-certify.
- **Wait NAMED semantics unchanged** (D3 §4 binding): the wait branch derives
  `strategy="named"` from `wait_for` without `parse_strategy` and is
  structurally unreachable from the refusal; AG-18 / C7A-10 green.
- **C-8a and C-8b entered into Stream G** per commission §6/§8 (binding routing
  schedule): both are mandatory design and acceptance obligations of the
  planned, UNOPENED **WS-3 Data Flow, Interpolation and Memory** workstream,
  with future acceptance requirements WS3-C8A-01..06 and WS3-C8B-01..10
  recorded in the underlying records
  (`../../work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/`
  D5/D6). Catalogue positions only — no implementation authority conferred.
- **Original evidence preserved:** the RC-FCP-1A commission's D7/D8/D16
  residual-concern records (where C-7a/C-7b/C-8a/C-8b were first recorded) are
  untouched; this addendum records current state only.
- **XM8 re-freeze NOT executed:** this commission's runtime_loop.py edit lands
  inside the already-prepared RC-FCP-1A four-surface re-freeze REQUEST
  population; the request is extended (no new population member) in D9 of the
  C-7a package. Manifest unchanged; execution remains a separate Authority act.

**Untouched:** all other Stream G rows, Streams A–F, the priority queue,
successor initiatives and all other registers.

Register items: 38 numbered + §B family (35 OPEN · 3 CLOSED · Stream G 7 OPEN).

END OF BRIEFING

---

## Addendum — 2026-12-14: C-7a Authority closure; WS-3→WS-5 sequencing; XM8 six-entry act stopped

Appended additively after the C-7a corrective-commission addendum above. No
prior addendum, row or register body is altered.

- **C-7a CLOSED by Authority determination**
  (AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01, recorded verbatim in
  programme history): the Authority ACCEPTED D1–D11, determined the
  semantic-integrity defect corrected, and closed the concern. The REJECTED-LOUD
  refusal of `> aggregate strategy named` without an authoritative non-empty
  required-participant set is now the binding semantic determination; the
  `runtime.join.aggregate_named_strategy_unsupported` diagnostic, its
  pre-participant-execution timing, governance/refusal/replay evidence
  (C7A-01..14, D1–D11) and the preservation of ALL/FIRST/ANY/quorum_n and wait
  NAMED (D3 §4) are accepted. The Executor did not self-certify; closure is the
  Authority's act. The prior "RESOLVED (closure Authority-reserved)"
  disposition row remains in INDEX.md as the historical record; this addendum
  records the superseding closure.
- **XM8 population effect:** the Authority recognises the C-7a
  `chorais/runtime/runtime_loop.py` edit as an additional attributable change
  within the pending re-freeze population; the C-7a D9 final digest
  (`0b4dacd9…`) supersedes the earlier aggregate-strategy digest for A1. The
  pending consolidated act is now a SIX-entry re-freeze (A1–A4 + the two
  D-REQ-1 golden fixtures B1–B2), separately attributed to Population A
  (aggregate-strategy + C-7a) and Population B (fixture-limitations
  commission).
- **XM8 six-entry re-freeze: ISSUED, EXECUTION STOPPED AT §4.3.**
  (AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01,
  recorded verbatim in programme history). Pre-execution checklist §4.1/§4.2
  fully passed (all six on-disk digests verified against authoritative ledgers;
  membership 397; pre-edit manifest digest `c29c6aeb…`). §4.3 blocked by two
  pre-existing findings, each requiring a corrective surface outside the
  six-entry scope: (1) legacy dark-pipeline test subfail on
  `tests/golden/errors/validation_error.chord` — `run_chord_source` raises
  `ChordIRError` where the legacy dark test expects `ChordScenaValidationError`;
  introduced exactly at the authorised fixture re-authoring `12ae3728`; an L-2
  layer-classification seam between the sanity validation-layer classification
  and the dark-ingestion IR-layer surfacing; (2) long-standing golden artifact
  fingerprint-pin drift in `tests/fixtures/mvp/golden_artifact_fingerprints.json`
  (fails since `c725cceb`, the RC-WS4-6 lockdown-green preservation point).
  Both are separately attributed, not caused by C-7a or aggregate-strategy
  work, and returned with proposed smallest dispositions. **No manifest
  modification was performed**; D-REQ-1 remains OPEN. Full record:
  `../../work/AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01/D1-STOP-AND-RETURN-RECORD.md`.
- **WS-3→WS-5 sequencing determined**
  (AUTHORITY-CHORAIS-MVP-ER-01-WORKSTREAM-SEQUENCING-REALIGNMENT-01, recorded
  verbatim in programme history): WS-3 Data Flow, Interpolation and Memory is
  repositioned as the next implementation priority, followed by WS-5 Persona
  and Cognitive Execution. C-8a and C-8b are mandatory WS-3 design and
  acceptance obligations (WS3-C8A-01..06, WS3-C8B-01..10 incorporated into the
  WS-3 commissioning baseline). WS-5 must consume the accepted WS-3
  result-binding contract and must not introduce an independent binding or
  interpolation mechanism. Catalogue positions only — neither workstream is
  opened and no implementation authority is granted.
- **Stream G effect of closure:** C-7a leaves the register.
- **C-7b Stream G row added by narrow currency correction** (2026-12-14;
  AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01 §7.3,
  prepared per AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01
  D5 §2.1): the C7A closure instruments routed C-7b to "FCQR Stream G" but no
  dedicated row existed. A `C-7b` row was added to the Stream G table in
  `INDEX.md`, by-reference to the C7A consolidated future-concern ledger and
  the C7A closure disposition; original routing (FCQR Stream G →
  coordination-contract evolution) preserved; duplicate check performed
  (no equivalent row or `.fugue/future/` record existed); no closed concern
  reopened; no implementation authority conferred. Stream G rows now number
  eight (RC-WS4-1, RC-WS4-4, RC-WS4-5, RC-WS4-6, RC-FCP-1, C-8a, C-8b,
  C-7b — all OPEN; the earlier "Stream G 6 OPEN" count line above is
  superseded by the actual row population). Correction record:
  `../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01/C7B-FCQR-CURRENCY-CORRECTION-RECORD-01.md`.
- **C-8a and RC-WS3A-5 CLOSED (2026-12-14):** C-8a resolved and closed within
  the accepted WS3-A scope (WS3-A ACCEPTED AND COMPLETE WITH CARRIED
  CONCERNS; qualification: closure does not establish join-selected result
  accessibility, interpolator-chain runtime consumption, persistent memory
  binding, declared-binding syntax or persona-specific value scopes). The
  C-8a Stream G row remains as a closed catalogue position — underlying
  records govern. RC-WS3A-5 (fixture corpus) also CLOSED. RC-WS3A-1 remains
  OPEN (→ WS3-B); RC-WS3A-2 remains OPEN (→ MVP-GOV1-01). WS3-B formally
  issued subject to opening gate WS3-B0.

**Untouched:** all other Stream G rows, Streams A–F, the priority queue,
successor initiatives and all other registers.

Register items: 38 numbered + §B family (34 OPEN · 4 CLOSED · Stream G 6 OPEN;
actual Stream G row population after the 2026-12-14 corrections: 8 rows, all OPEN).

END OF BRIEFING

---

## Addendum — WS-3 FCQR currency reconciliation (2026-12-15)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01
(recorded verbatim at
`../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01.md`).
This addendum is additive recording only under the act's FCQR recording authority (§2/§4);
**no concern closure implied, no successor programme opened, no implementation authority conferred**.

- **Seven dedicated Stream G rows added** (rows 9–15): RC-WS3D-1, RC-WS3C-2, RC-WS3C-3,
  RC-SUTARTI-1, RC-CLI-A16-1, RC-I11-1, RC-P4-1 — each by-reference to its authoritative
  register row and originating instrument. **Stream G rows now number fifteen**
  (RC-WS4-1, RC-WS4-4, RC-WS4-5, RC-WS4-6, RC-FCP-1, C-8a, C-8b, C-7b, RC-WS3D-1, RC-WS3C-2,
  RC-WS3C-3, RC-SUTARTI-1, RC-CLI-A16-1, RC-I11-1, RC-P4-1 — all OPEN as catalogue positions).
  The earlier "Stream G 6 OPEN" count line and the "8 rows" currency line above are superseded
  by the actual row population, per this file's established supersession convention. The
  Initial Priority Queue is untouched (its authoritative update path remains a separate AD-FCQR act).
- **C-8b currency note:** the participant-result accessibility obligation that C-8b carried
  was implemented within the accepted WS3-B scope (WS3-B acceptance: C8B-01..12 12/12, recorded
  in the MVP residual register's WS3-B addendum). The C-8b row is **retained as a catalogue
  position** per the C-8a precedent (closed obligation, row preserved for traceability); the
  underlying records govern the concern's status. The row itself is unchanged.
- **RC-WS3A-1 destination currency note (by-reference):** the WS-3 closure disposition §7
  concern table records RC-WS3A-1's destination as the **declared-binding authoring language
  phase** (authoring ergonomics deferred from WS3-A, routed through WS3-C and the WS-3 closure
  assessment). No dedicated Stream G row exists for RC-WS3A-1 and none is required — register
  R-12 remains its authoritative record; no duplicate created; no row modified.
- **RC-WS3A-2 / MVP-GOV1-01, RC-FCP-1B, C-7b, RC-WS4-1/4/5/6, the ECOS-J developer-documentation
  concern and all historical GOV, DX and RC lineages:** inspected and preserved unchanged
  (act §3). RC-FCP-1B rides the RC-FCP-1 parent row by-reference. Closed concerns (C-7a, C-8a,
  RC-WS3A-5, RC-WS3C-1) remain closed.

**Untouched:** all other Stream G rows, Streams A–F, the priority queue, successor initiatives
and all other registers.

**MVP register items:** register alignment recorded by-reference in the MVP residual-concerns
register (dated additive addendum, 2026-12-15). Register count unchanged — no new register row
was created; the seven FCQR rows map to existing register rows R-01, R-02, R-22, R-23, R-24,
R-25, R-26.

END OF ADDENDUM

---

## ADDENDUM — D-REQ-1 satisfied and administratively closed (2026-12-15)

**D-REQ-1** (golden-fixture preservation dependency, recorded in the fixture-corpus
limitations commission D-REQ-1 request and the six-entry re-freeze act's §4.3 stop,
not a numbered Stream G concern): **SATISFIED AND ADMINISTRATIVELY CLOSED** by
AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01 §6.2/§6.3
(D-5/D-6). The accepted WS-3 consolidated re-freeze re-pinned both golden fixtures
(B1 `ir_error.chord` → `89c15117…`, B2 `validation_error.chord` → `583ab009…`) and the
fingerprint file (→ `9f26bc98…`), verbatim-superseding the six-entry act's §4.3 stop;
live lockdown verified zero-drift at manifest digest `0cb17142…` (398 members).
Historical OPEN statements (including the "D-REQ-1 remains OPEN" statements in prior
addenda of this file) are PRESERVED UNCHANGED for provenance. Closure record:
`../../state/CHORAIS-MVP-ER/D-REQ-1-CLOSURE-RECORD-01.md`. No fixture modification,
no re-pin, no manifest change.

**Untouched:** all Stream G rows, Streams A–F, the priority queue, successor initiatives
and all other registers.

END OF ADDENDUM

---

## ADDENDUM — C-7b closed on the accepted participant-scope contract (2026-12-16)

**C-7b** (Stream G — no expected-participant-set contract): **CLOSED** by
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-ACCEPTANCE-AND-CONCERN-DISPOSITION-01 §2
("C-7b: CLOSE, SUBJECT TO FCQR RECORDING"), reconsidered under the WS-5 dependency
review trigger (WS5-B). Basis: the C7B-01..07 evidence matrix from the WS5-B P3/P4
populations — expected participants determinable from authored source; unexpected
participants rejected; missing participants classified; abandoned participants
distinguished; participant identity attributable; join eligibility preserved;
selected results restricted to eligible participants. No expected-participant-set
syntax is required; the accepted authoring form for field-level participant-result
consumption is `${joins.J.participants.Ana.output}` (PP16-F09 10/10, end-to-end).

**Scope qualification preserved verbatim** (Authority's WS5-B Closure Review): the
closure "applies to the accepted participant-scope contract, not every conceivable
future coordination model."

**Untouched:** RC-FCP-1B (named-subset relaxed joins remain a separate OPEN future
language capability), R-17 (Level-S participant work — OPEN with split obligations),
C-8a/C-8b qualifications, all other Stream G rows, Streams A–F, the priority queue,
successor initiatives and all other registers. The Stream G C-7b row (INDEX.md) and
the MVP register row R-09 carry additive closure annotations; historical text is
preserved unmodified.

END OF ADDENDUM

---

## ADDENDUM — two WS5-C future-concern registrations (R-28, R-29) and one held candidate (2026-12-16)

Executed under the conditional registration authority of
**AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01** §5
(ownership established under ratified FM-M8 O-1; equivalence classes verified;
all allocation conditions passed; registration ≠ tranche opening per commission §7).
Evidence: `../../../tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/FC-OWNERSHIP-AND-REGISTRATION-EVIDENCE-01.md`.

- **RC-WS5C-CLUSTER-MULTIPLICITY-01** (register **R-28**; Stream G row 16): five
  cluster personas' `multiplicity: multiple` object-typed materialisation and
  downstream consumption unexercised (M4 static, WS5-C PMR). **OPEN, DEFERRED —
  NO CLUSTER IMPLEMENTATION, ACTIVATION OR UNFENCING AUTHORISED**; destination
  WS-6 cluster execution and cognition — **prospective, NOT OPENED**; reconsideration
  trigger: WS-6 commissioning.
- **RC-WS5C-STAGE-MODEL-PROVENANCE-01** (register **R-29**; Stream G row 17):
  stage-provenance `model: null` while model identity is wire-attributable (WS5-C
  Q3 leg). **OPEN, DEFERRED — NO PROVENANCE SCHEMA OR RUNTIME MODIFICATION
  AUTHORISED**; destination provenance-governance successor (prospective WS-7
  family, NOT OPENED); reconsideration trigger: WS-7 commissioning or a separate
  provenance-enhancement assessment.
- **FC-2 (providers-`@` capability representation): HELD, NOT REGISTERED** — E-2
  partial overlap with R-27 (same frozen provider-binding surface family; different
  mechanism and consequence); commission §5 permits registration only for E-3;
  held without mutation per FM-M8 O-2 and returned for owner determination: the
  destination-establishing Authority act fixing R-27's provider-binding governance
  owner should adjudicate FC-2 (link / sibling / split). NOT absorbed into R-27.

**Untouched:** all prior Stream G rows (including R-27/RC-WS5A-TOOL-BINDING-01 —
not modified, extended or absorbed), Streams A–F, the priority queue, successor
initiatives, all other registers and all prior addenda. Namespace disambiguation:
"R-28"/"R-29" strings occur only in the unrelated
`docs/audit/reference-implementation-readiness-review-2026/` readiness catalogue;
the MVP residual-concerns register namespace was free at R-28/R-29 (verified before
allocation). WS-6 NOT OPENED; thirteen standing pauses in force; no implementation
authority conferred by these catalogue positions.

END OF ADDENDUM

---

## ADDENDUM — FC-2 registered as R-30 (provider-binding owner determination, 2026-12-16)

Recorded under AUTHORITY-CHORAIS-MVP-ER-01-PROVIDER-BINDING-OWNER-DETERMINATION-01
(recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-PROVIDER-BINDING-OWNER-DETERMINATION-01.md`),
executing that instrument's conditional registration authority (§5) after its §2
ownership determination discharged the previous FC-2 hold.

- **Ownership determination (instrument §2): ONE OWNER, TWO DISTINCT CONCERNS.**
  CHORAIS-MVP-ER-01 confirmed as CURRENT GOVERNANCE OWNER of both R-27 and FC-2
  (owning subject: the programme's provider-binding and frozen-contract
  governance; FM-M8 O-1). Chord language governance recorded as adjacent, not
  primary owner. No successor programme created; no future tranche opened; any
  later transfer requires separate Authority.
- **FC-2 equivalence determination (instrument §4): E-2, PARTIAL OVERLAP with
  R-27 — NOT AN EXACT EQUIVALENT, NOT MERGED.** R-27 = persona/tool co-execution
  impossibility through canonical Chord provider binding; FC-2 = representation
  of `@`-bearing provider identifiers in capability profiles and governance
  allowlists, independent of whether any composition executes. Overlap is in the
  provider-binding surface family; mechanisms and consequences differ. The two
  concerns MAY share a future implementation commission only after separate
  scope adjudication.
- **R-27 preservation (instrument §3): R-27 REMAINS OPEN AND UNCHANGED.** No
  closure, narrowing or implementation authorised; wording, evidence,
  frozen-contract qualifications, reconsideration trigger, closure requirements
  and historical ownership record preserved verbatim.
- **New registration: RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01 (register
  R-30; Stream G row 18)** — provider identity representation in capability
  profiles and governance allowlists. **OPEN, DEFERRED — NO FROZEN
  PROVIDER-CONTRACT, CHORD GRAMMAR, PROVIDER-ADAPTER OR TRANSPORT CHANGE
  AUTHORISED.** Origin: WS5-C PMR finding (`WS5C-PMR-EVIDENCE-01.md` :292-294,
  PMR-D13 row 6 :502 — providers-block map keys cannot carry `@`; harness-only
  via the accepted `persona_context_override` seam). Destination:
  provider-binding/frozen-contract governance successor, **NOT YET
  COMMISSIONED**; reconsideration trigger: provider-binding or
  capability-governance commissioning requiring deployment-form provider
  identities. Registration is catalogue-only — no implementation authority
  conferred (instrument §10).
- **Supersedes additively:** the previous "FC-2: HELD, NOT REGISTERED" entry
  above is preserved as history; the hold is discharged by instrument §2/§5
  (D-3/D-4) and the concern is now registered as R-30. The prior FC hold row is
  not deleted or rewritten.

**Untouched:** all prior Stream G rows (R-27 preserved verbatim — not merged,
narrowed, extended or absorbed), Streams A–F, the priority queue, successor
initiatives, all other registers and all prior addenda. Identifier allocation
verified before use: "R-30" did not exist in the MVP residual-concerns register
namespace before this addendum. Gates FC2-01..FC2-10 individually evidenced in
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/PB-REGISTRATION-EVIDENCE-01.md`
(PB-D1..D10). WS-5 remains CLOSED; WS-6 and WS-7 NOT OPENED; thirteen standing
pauses in force; no runtime, XM8 or manifest change; no remote push.

END OF ADDENDUM

## ADDENDUM — R-28 formally closed on WS6-C implementation acceptance (2026-12-17)

- **Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01 (recorded verbatim at
  `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01.md`).
  This is additive Executor recording executing the instrument's §5.2/§9 closure authority — no implementation, no manifest change, no remote push.
- **Closure: RC-WS5C-CLUSTER-MULTIPLICITY-01 (register R-28; Stream G row 16) — CLOSED.** Instrument §5.2/D-4: "R-28: CLOSED."
  Basis: the concern-specific reconciliation (`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-R28-CONCERN-RECONCILIATION-EVIDENCE-01.md`)
  resolved the recommendation's conditional favourably — the original R-28 definition does NOT require provider-side cardinality enforcement
  (verified against the original register entry, the WS5-C PMR evidence and the FCQR registration record, quoted verbatim in the reconciliation evidence).
  The accepted contract (authored multiplicity honoured; invalid cardinality fails explicitly via `runtime.stage.persona_output_cardinality_failed`,
  so invalid cardinality cannot produce a successful accepted result) was demonstrated UNIT (M4) + LIVE (M7-FIX — two strictly parsed CIET-validated
  documents from actual `gemma4:12b` execution with authored cardinality min 2/max 3 enforced), with indexed downstream binding
  (`${stages.Deliberate.members.Branches.outputs.1.branch_id}` live, on the Authority-ratified WS6-C alias-indexed contract),
  per-document `{member_id, output_index}` identity and recorded replay.
- **Coverage qualification preserved (instrument §5.1):** DivergentExplorer unit+live; OutcomeReviewer unit; Arbiter/Mediator/Synthesiser shared
  engine coverage — acknowledged and preserved; does not invalidate the demonstrated generic materialisation contract.
- **Register updated:** `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` — R-28 row Current status → CLOSED (2026-12-17) with
  Last determination updated (prior determination preserved as a "Prior:" entry), plus "Register addendum — WS6-C implementation acceptance and
  R-28 formal closure (additive, 2026-12-17)". The original concern definition (observed limitation, closure requirement, origin evidence) and all
  historical evidence remain preserved. FCQR INDEX.md Stream G row 16 updated additively with the closure annotation.
- **Concurrent acceptance recorded:** WS6-C implementation ACCEPTED WITH RECORDED QUALIFICATIONS (instrument §2/D-1) — M7 live conformance 20/20
  (D-2), FIX-C01..C10 10/10, full unit regression 10,946/12/351 ACCEPTED (D-3). WS6-C remains IMPLEMENTATION ACCEPTED, NOT YET CLOSED — formal
  closure AUTHORITY-RESERVED (D-7). Qualifications Q1–Q5 preserved (durable restart; `gemma4:12b` vs "default" attribution; cardinality
  post-materialisation; truthiness dissent; preservation pending).
- **Untouched:** R-17/R-27/R-29/R-30 remain OPEN (D-5); no other Stream G row modified, extended or absorbed; Streams A–F, the priority queue,
  successor initiatives and all prior addenda preserved verbatim. WS6-D and WS-7 NOT OPENED; pause #1's WS6-C exception remains active until formal
  closure; pause #5 and O-R10 binding; consensus engine unwired; XM8 locked `7d4c4093…`/399 with XM8/XM7 preservation SEPARATELY AUTHORISED (D-6 —
  no manifest edit until that act issues); all thirteen standing pauses otherwise in force; no commits (HEAD `6217047b…`); no remote push.

END OF ADDENDUM

## ADDENDUM — Stream G entry RC-WSLE-BRANCH-GOTO-01 (2026-12-21)

- **RC-WSLE-BRANCH-GOTO-01** (register **R-31**; Stream G row 19): conditional
  stage-transition authorability — authored Chord cannot write `goto` (or
  `when`/`on_error`) inside an `if`/`else` branch body (pre-existing accepted
  WS6-D D2 LANG-D07 fail-closed grammar contract; spec/chord.ebnf :583-584,
  :622-626; grammar pin `test_ws6d_d2l1_grammar.py` :331-335), so a stage's
  outgoing routing cannot depend on evaluated data at statement level.
  Surfaced during LE-M4 DARK04 fixture authoring (2026-12-21: fixture
  conditional body carrying `goto End` failed at parse with
  `ChordParseError: missing token near 'goto'`; fixtures corrected to
  branch-legal bodies). **OPEN, DEFERRED — NO CHORD GRAMMAR, PARSER, AST/IR
  OR RUNTIME CHANGE AUTHORISED**; the LANG-D07 fail-closed posture remains
  binding accepted behaviour and is not a defect against any accepted
  contract; destination Chord language evolution (WS-LE successor or future
  language commission, NOT OPENED); reconsideration trigger: any Chord
  conditional/control-flow commissioning or branch-body admissibility
  proposal. Registered on Executor-recording basis under direct user
  direction during LE-M4, pending Authority ratification at the next
  acceptance instrument; catalogue position only — no implementation
  authority conferred. Identifier allocation verified before use: "R-31"
  did not exist in the MVP residual-concerns register namespace before this
  addendum.

**Untouched:** all prior Stream G rows (R-17/R-27/R-29/R-30 remain OPEN;
R-28 remains CLOSED per the 2026-12-17 closure), Streams A–F and H, the
priority queue, successor initiatives, all other registers and all prior
addenda. WS-LE LE-M4 remains the active milestone; thirteen standing pauses
in force; XM8 LOCKED (`43060214…`/405); no grammar, parser, AST/IR or
runtime change; no remote push.

END OF ADDENDUM

## ADDENDUM — Stream G entry RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY (2026-12-22)

**Registration basis:** Executor-recording registration executing AUTHORITY-CHORAIS-MVP-ER-01-WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-COMMISSION-01 §11 (recorded verbatim, 2026-12-22), following the complete WS-LE block-scope and primitive-admissibility assessment — analysis only, tracked source tree unchanged at `15d0a2ce`. Recorded as a catalogue position pending Authority ratification at the next acceptance instrument; **catalogue-only, no implementation authority conferred**. Identifier allocation verified before use: "R-32" did not exist in the MVP residual-concerns register namespace before the register addendum of this date.

**New Stream G row 20 — R-32 · RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY:**
Chord block × primitive admissibility coherence, scope consistency and dead/reserved
vocabulary remediation. Surfaced by the assessment's complete block × primitive
matrix (D04) and 19 analytical probes: `stage X: memory` parses, lowers and
materialises but the runtime dispatch list has no memory branch and fails loud
`runtime.stage.unsupported_stage_type` (IMPLEMENTATION GAP — grammar/runtime
divergence); `when` is dead vocabulary (zero real transition uses across 196
tracked `.chord` files; the 8 raw occurrences are English prose) and `when true
-> Target` parses at grammar level then fails canonicalisation with the
confusing message "Conditional transition 'Run->Next' (authored kind 'when')
requires a condition" while `when "ok" -> Target` executes; `goto` is
load-bearing (a two-stage scena without it silently runs only stage 1 and
terminates success-shaped — the language has no sequential-by-default semantics
and the builder's `implicit_next` metadata is never consumed by the runtime,
grep-verified); the `tool` invocation prefix is DX-redundant inside a `: tool`
stage but load-bearing for kind discrimination (EBC-1A loudness) and DSL→
provider-ID conversion; `terminal` stage type and `default`/`never` transition
kinds are reserved-but-unreachable. Branch/loop/with/as body exclusions
(transitions, foreach, with, as, conditionals) and stage-level-only `define`
publication are classified INTENTIONAL RESTRICTIONS. **OPEN, DEFERRED — NO CHORD
GRAMMAR, PARSER, AST/IR OR RUNTIME CHANGE AUTHORISED**; remediation deadline:
ECOS programme completion (programme-level target); destination Chord language
evolution — ECOS programme, NOT OPENED; reconsideration trigger: any ECOS Chord
language-design commissioning or block-body admissibility / sequencing-default /
reserved-token proposal. **R-31 (RC-WSLE-BRANCH-GOTO-01) is LINKED as a related
sub-concern and is NOT merged, closed, narrowed or re-routed — R-31 remains
OPEN/DEFERRED with its status unchanged.** Priority MEDIUM
(programme-deadline-bounded). Full findings taxonomy and remediation priorities:
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-REPORT-01.md`
§12-§13.

**Untouched:** all prior Stream G rows (R-17/R-27/R-29/R-30 remain OPEN; R-28
remains CLOSED per the 2026-12-17 closure; R-31 remains OPEN/DEFERRED per the
2026-12-21 registration), Streams A–F and H, the priority queue, successor
initiatives, all other registers and all prior addenda. WS-LE remains in
closure-readiness posture (LE-M5 complete, WS-LE closure RESERVED for
Authority); thirteen standing pauses in force; XM8 LOCKED (`43060214…`/405);
no grammar, parser, AST/IR or runtime change; no remote push.

END OF ADDENDUM
