# WS4-RESIDUAL-CONCERNS-REGISTER

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Acceptance disposition: AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/`)
Authority: figurativelycthulhu
Executor: Zed
Classification: Executor register — WS-4 residual concerns, destinations and acceptance gates
Date: 2026-12-13

Purpose: record the residual concerns adopted by the Authority for WS-4 (disposition §5, D-6), using the disposition §7 template fields. This is the underlying record for any future-concern routing (see `WS4-FUTURE-CONCERN-ROUTING-LEDGER-01.md`). No concern is closed without Authority determination. A future-concern entry confers no implementation authority and is not evidence that the underlying concern is resolved.

Carried concerns from WS-1 — RC-I11-1 and RC-P4-1 — are NOT recorded here; they retain their existing identifiers and ECOS-J routing in `../AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-RESIDUAL-CONCERNS-REGISTER.md`, preserved untouched per disposition D-9.

---

## RC-WS4-1 — Deterministic qualifier authoring

- **Origin:** CHORAIS-MVP-ER-01 / WS-4
- **Originating evidence:** `WS4-D10-EXECUTIVE-RECOMMENDATION-01.md` §5/§6 (AI-7); D11/D12 traceability rows for `> deterministic`
- **Authority disposition:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01 §4 (AI-7) and §5 (RC-WS4-1)
- **Concern:** `> deterministic` cannot be combined with `> parallel` on the same stage through the existing grammar (one qualifier per stage); deterministic join evidence is currently produced by default rather than authored assertion, so the author cannot explicitly declare determinism.
- **Current realisation:** DESIGN-REALISED for the default deterministic evidence; CONTRACT-REALISED for authored determinism (unreachable through existing grammar).
- **Destination:** Chorais language/contract evolution, with ECOS-J consultation where plugin and execution-contract formalisation is affected.
- **Deferral rationale:** correcting the authoring gap requires grammar evolution, which is excluded by the strategy-semantics determination and addenda without separate Authority authorisation; the realised default deterministic evidence covers the accepted WS-4 scope.
- **Reconsideration trigger:** any future Chord language-evolution commission, or an ECOS-J execution-contract formalisation requiring authored determinism.
- **Required acceptance:** authored `deterministic` qualifier on a parallel stage survives parse → AST → EffectiveIR → materialisation and materially alters or asserts runtime join behaviour, with STG-01..07-class evidence.
- **Dependencies:** Chord grammar/AST/EffectiveIR (frozen); D3 Join Semantics Contract; ECOS-J.
- **Restrictions:** no implementation authority conferred; grammar changes require separate Authority authorisation; existing D11/D12 evidence preserved.
- **Status:** OPEN, DEFERRED (future-concern routed — Stream G row)

## RC-WS4-2 — Zero-deferral wait

- **Origin:** CHORAIS-MVP-ER-01 / WS-4
- **Originating evidence:** `WS4-D10-EXECUTIVE-RECOMMENDATION-01.md` §5/§6 (AI-8); D11 traceability `sequential_only`/wait rows
- **Authority disposition:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01 §4 (AI-8) and §5 (RC-WS4-2); corrective instrument Addendum WS4-B
- **Concern:** a Level-S `> wait` with no available deferred participant set can silently complete without performing meaningful coordination, creating ambiguity between declared Chord semantics and actual Chorais execution.
- **Current realisation:** COMPONENT-REALISED with a loudness gap — loud only when deferred markers exist (`scena.materialisation.wait_target_not_parallel`); silent in the zero-deferral-buffer case.
- **Destination:** CHORAIS-MVP-ER-01 / WS-4 (retained corrective gate — SHALL NOT be transferred to a future programme merely to permit closure).
- **Deferral rationale:** none — this is an active pre-closure gate, not a deferral.
- **Reconsideration trigger:** immediate — corrective execution under Addendum WS4-B (priority IMMEDIATE, PRE-CLOSURE).
- **Required acceptance:** W2-01..W2-12 family passing, including: no silent success on empty coordination scope; typed diagnostic (proposed `runtime.join.wait_without_participants`, checked against existing runtime conventions) naming the wait stage, required names, available participants, completion-evidence existence and reason; completed-dependency success only with valid completion evidence; no synthetic completion; canonical child-process demonstration (W2-11); existing NAMED/ALL behaviour intact.
- **Dependencies:** `chorais/runtime/runtime_loop.py` (F3); existing loud-code conventions; D3 contract; freeze ledger.
- **Restrictions:** modification limited to wait-target validation, deferred-participant resolution, completed-participant evidence lookup if already supported, explicit diagnostics, join-result integrity; no second scheduler; no parser/EffectiveIR change; Executor recommends resolution only — closure reserved to the Authority.
- **Status:** OPEN, PRE-CLOSURE CORRECTIVE GATE → CORRECTIVE EXECUTED — RESOLVED, CLOSURE RECOMMENDED (2026-12-13) → **CLOSED** (2026-12-13, Authority review — see dated closure entry below)

**Dated corrective entry (2026-12-13, Addendum WS4-B):** the required acceptance conditions are satisfied. The W2 family (13 tests, `tests/unit/test_ws4_wait_semantics_w2.py`) passes in full: zero-deferral and unknown-target waits fail loudly with the typed diagnostic `runtime.join.wait_without_participants` (adopted identifier, checked against existing `runtime.join.*` conventions); completed dependencies satisfy waits only via authorised completion evidence (stage outputs or execution trace — W2-05a/b); no synthetic participant completion is fabricated; canonical child-process demonstration passes (W2-11); existing NAMED/ALL behaviour intact (W2-01/02 + T3-16); repeated execution deterministic (W2-10); governance preserved (W2-12). All changes confined to `chorais/runtime/runtime_loop.py` (ledger F3c chain). Executor recommendation: **RC-WS4-2 RESOLVED, CLOSURE RECOMMENDED** — final closure reserved to the Authority.

**Dated closure entry (2026-12-13, Authority review):** the Authority's corrective-phase review determination — **RC-WS4-2: CLOSE** — is recorded as binding at `WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §2. The corrective acceptance disposition `AUTHORITY-CHORAIS-MVP-ER-01-WS4-CORRECTIVE-ACCEPTANCE-DISPOSITION-01` (drafted for formal issue) memorialises this closure. Concern disposition: **RC-WS4-2 CLOSED.** No successor concern is required; the wait-integrity behaviour is retained permanently in `runtime_loop.py` under freeze ledger F3c, and W2 family evidence remains the regression baseline.

## RC-WS4-3 — Partial and freeze timeout consumption

- **Origin:** CHORAIS-MVP-ER-01 / WS-4
- **Originating evidence:** `WS4-D3-JOIN-SEMANTICS-CONTRACT-01.md` §7 (binding contract); `WS4-D5-TIMEOUT-CANCELLATION-MODEL-01.md` (admitted-without-consumption finding); D11/D12 timeout rows
- **Authority disposition:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01 §4 (AI-6) and §5 (RC-WS4-3); corrective instrument Addendum WS4-C
- **Concern:** `timeout partial` and `timeout freeze` are represented and admitted, but runtime consumption has not been demonstrated — a carriage-versus-consumption inconsistency for timeout modes other than `continue`.
- **Current realisation:** CONTRACT-REALISED for partial/freeze; RUNTIME-REALISED for continue (participant deadline).
- **Destination:** CHORAIS-MVP-ER-01 / WS-4 (retained corrective gate — SHALL NOT be silently transferred to a future programme merely to permit closure).
- **Deferral rationale:** none — this is an active pre-closure gate, not a deferral.
- **Reconsideration trigger:** immediate — corrective execution under Addendum WS4-C (priority IMMEDIATE, PRE-CLOSURE).
- **Required acceptance:** per WS4-C §2, for each mode per the D3 contract: partial — scope deadline expires → completed successes aggregated per strategy with a distinguishable partial outcome, unfinished excluded and attributable via bounded drain, late results cannot alter the join; freeze — scope deadline expires → stop waiting, explicit timeout-attributed stage failure, unfinished excluded and drained, late results cannot convert failure to success, no forced subprocess termination. Host-limit precedence (authored timeout may tighten, never relax the host ceiling) verified for all three modes. T3-01..T3-16 passing, including canonical child-process demonstration (T3-15) and existing-strategy regression (T3-16). Deterministic, replayable timeout decisions per WS4-C §6.
- **Dependencies:** `chorais/runtime/parallel_coordinator.py`, `runtime_loop.py` (F3), `stage_executor.py` (F2) only; D3 §7 binding contract; host execution limits; freeze ledger.
- **Restrictions:** `scena/ast.py` modification prohibited for this work; no new timeout semantics beyond D3; no grammar/parser/EffectiveIR change; no plugin-admission, tool-governance, provider-adapter, System Probe or lattice/MCP surface change; Executor recommends resolution only — closure reserved to the Authority.
- **Status:** OPEN, PRE-CLOSURE CORRECTIVE GATE → CORRECTIVE EXECUTED — RESOLVED, CLOSURE RECOMMENDED (2026-12-13) → **CLOSED** (2026-12-13, Authority review — see dated closure entry below)

**Dated corrective entry (2026-12-13, Addendum WS4-C):** the required acceptance conditions are satisfied. All three authored timeout modes now have operational runtime consumers matching the D3 §7 contract: `continue` preserved (T3-01); `partial` — scope expiry aggregates the completed successful subset per strategy with a distinguishable partial outcome, unfinished participants excluded and bounded-drain attributable, late results never alter the join (T3-02/03/04/08/12); `freeze` — scope expiry stops the join with an explicit attributed stage failure, unfinished drained post-join, late results cannot convert failure to success, no forced subprocess termination (T3-06/07/14b). Host-limit precedence verified for all three modes (T3-09 + executor clamp tests); invalid modes refused loudly before dispatch (T3-10, including the fix of four latent flush-locus crash sites); governance refusal under concurrency (T3-11); repeated execution stable (T3-12); Level-I and Level-S scopes covered (T3-13/14a/b/c); canonical child-process chain evidence (T3-15); no strategy regression (T3-16). Changes confined to `parallel_coordinator.py` + `runtime_loop.py` (ledger F3c chain, §7). Executor recommendation: **RC-WS4-3 RESOLVED, CLOSURE RECOMMENDED** — final closure reserved to the Authority.

**Dated closure entry (2026-12-13, Authority review):** the Authority's corrective-phase review determination — **RC-WS4-3: CLOSE** — is recorded as binding at `WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §2. The corrective acceptance disposition `AUTHORITY-CHORAIS-MVP-ER-01-WS4-CORRECTIVE-ACCEPTANCE-DISPOSITION-01` (drafted for formal issue) memorialises this closure. Concern disposition: **RC-WS4-3 CLOSED.** No successor concern is required. The Authority's review explicitly separated this closed consumption concern from the **Level-S timeout authoring gap** (a language-authorability matter, now recorded as RC-WS4-6 below); RC-WS4-3 is not reopened and the Level-S gap is not absorbed here. The partial/freeze/drain behaviour is retained in `parallel_coordinator.py` and `runtime_loop.py` under freeze ledger F3c, subject to the separately authorised XM8 re-freeze, and T3 family evidence remains the regression baseline.

## RC-WS4-4 — Concurrency entry-point parity

- **Origin:** CHORAIS-MVP-ER-01 / WS-4
- **Originating evidence:** disposition §2 (acceptance scope — R4 only); `WS4-D7-ACCEPTANCE-TEST-RESULTS-01.md` (in-process + canonical runtime evidence; no CLI/HTTP parity family)
- **Authority disposition:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01 §2 and §5 (RC-WS4-4)
- **Concern:** concurrency is R4 RUNTIME-REALISED, but equivalent execution through the accepted CLI and HTTP entry points (`chord run`, `chorais run`, `run_chord_source`, `run_chord_file`, Sutarti POST /api/execute — the WS-1 Phase-5 five-path precedent) has not been demonstrated for parallel/join compositions.
- **Current realisation:** R4 RUNTIME-REALISED with an explicit parity limitation; no R5 concurrency claim is made.
- **Destination:** CHORAIS-MVP-ER-01, with a dedicated R5 validation commission following the WS-1 Phase 5 precedent.
- **Deferral rationale:** parity validation is a separate validation activity; the disposition gates any R5 concurrency claim on it without requiring it for WS-4 closure (unless a subsequent act makes it mandatory).
- **Reconsideration trigger:** commissioning of the WS-4 R5 parity assessment, or any R5 concurrency claim by any actor.
- **Required acceptance:** the five required entry points execute a representative parallel/join composition with equivalent observable coordination semantics (per the WS-1 Phase-5 evidence pattern), plus regression and freeze-attribution evidence.
- **Dependencies:** WS-1 Phase-5 parity precedent; canonical runtime; Sutarti HTTP surface; freeze ledger.
- **Restrictions:** no implementation authority conferred; does not invalidate R4; blocks any R5 concurrency classification.
- **Status:** OPEN, DEFERRED WITH ACCEPTANCE GATE (future-concern routed — Stream G row)

## RC-WS4-5 — Concurrent replay golden evidence

- **Origin:** CHORAIS-MVP-ER-01 / WS-4
- **Originating evidence:** `WS4-D9-REPLAY-ASSESSMENT-01.md` (join-level replay demonstrated through execution evidence; no dedicated concurrent replay golden digests)
- **Authority disposition:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01 §2 and §5 (RC-WS4-5)
- **Concern:** join-level replay is demonstrated through execution evidence, but dedicated concurrent replay golden digests are not established as a preservation population.
- **Current realisation:** RUNTIME-REALISED for join-level replay evidence; COMPONENT-REALISED for golden-digest preservation of concurrent replay.
- **Destination:** Chorais runtime replay/conformance successor activity, consulting existing RC future-concern lineage rather than reopening it automatically.
- **Deferral rationale:** golden-digest establishment is a preservation activity beyond the WS-4 permitted surfaces; the accepted join-level evidence is not invalidated by its absence.
- **Reconsideration trigger:** commissioning of a replay/conformance preservation activity for the concurrent execution model.
- **Required acceptance:** stable golden digests over concurrent join replay evidence, demonstrated across repeated execution and entry-point equivalence where applicable.
- **Dependencies:** existing replay/provenance model; XM8 freeze machinery; RC lineage records.
- **Restrictions:** no implementation authority conferred; does not invalidate the accepted join-level replay evidence.
- **Status:** OPEN, DEFERRED (future-concern routed — Stream G row)

## RC-WS4-6 — Level-S timeout authoring

- **Origin:** CHORAIS-MVP-ER-01 / WS-4 (corrective phase)
- **Originating evidence:** `WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01.md` Addendum 3; `WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md` dated addendum; session Grammar Blast-Radius Report; `WS4-CD7-AUTHORITY-CLOSURE-RECOMMENDATION-01.md`
- **Authority disposition:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-CORRECTIVE-REVIEW (recorded verbatim at `WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §3–§4)
- **Concern:** the runtime can consume a coordination-scope timeout for Level-S joins (demonstrated via payload injection under RC-WS4-3), but Chord cannot author a timeout on `> wait` or `> aggregate` — `ScenaWaitQualifier` and `ScenaAggregateQualifier` carry no `TimeoutClause` (Level-I `> parallel timeout …` can). This is a language-authorability gap, not a runtime-consumption gap.
- **Current realisation:** RUNTIME-REALISED for Level-S timeout consumption (payload-injected, RC-WS4-3 evidence); DESIGN-REALISED only for Level-S timeout authoring (no Chord form exists).
- **Destination:** Chorais language evolution — **PRIORITISED** per the Authority's review; the strongest candidate for a future narrow Chord language commission.
- **Deferral rationale:** grammar/qualifier carriage changes are excluded by the strategy-semantics determination and addenda without separate Authority authorisation; the gap does not affect the evidenced R4 subset because the unsupported authoring form remains loud and distinguishable.
- **Reconsideration trigger:** commissioning of a Chord language-evolution commission covering scheduling qualifiers; or any user need to author Level-S timeouts in source.
- **Required acceptance:** `TimeoutClause` carriage on wait/aggregate qualifiers surviving parse → AST → EffectiveIR → materialisation, with STG-01..07-class source-to-runtime evidence and no regression to existing Level-I timeout behaviour.
- **Dependencies:** Chord grammar, parser, AST (`scena/ast.py` F4/F4b), EffectiveIR (all frozen); D3 §7 timeout contract; RC-WS4-3 evidence as the runtime-consumption baseline.
- **Restrictions:** no implementation authority conferred; RC-WS4-3 remains CLOSED and is not reopened; NOT a prerequisite for WS-4 closure (explicit Authority direction); grammar changes require separate Authority authorisation per WS4-PC-6.
- **Status:** OPEN, DEFERRED, PRIORITISED (future-concern routed — Stream G row)

---

## Register summary

| Concern | Status | Blocks WS-4 closure? | Routing |
|---|---|---|---|
| RC-WS4-1 | OPEN, DEFERRED | No | Language evolution + ECOS-J consultation (FCQR Stream G) |
| RC-WS4-2 | **CLOSED** (2026-12-13, Authority review) | No — closed | Retained gate resolved; no FCQR row (never was one) |
| RC-WS4-3 | **CLOSED** (2026-12-13, Authority review) | No — closed | Retained gate resolved; no FCQR row (never was one) |
| RC-WS4-4 | OPEN, DEFERRED WITH ACCEPTANCE GATE | No (blocks R5 concurrency claims) | R5 validation successor (FCQR Stream G) |
| RC-WS4-5 | OPEN, DEFERRED | No | Replay/conformance successor (FCQR Stream G) |
| RC-WS4-6 | OPEN, DEFERRED, PRIORITISED | No (not a closure prerequisite — Authority direction) | Chorais language evolution, prioritised (FCQR Stream G) |

Executor obligations: RC-WS4-2 and RC-WS4-3 are **CLOSED** by the Authority's 2026-12-13 corrective-phase review (recorded at `WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §2); their citation remains in the dated closure entries above and the behavioural evidence (W2/T3 families) remains the regression baseline. WS-4 closure additionally requires the separately authorised XM8 re-freeze and final regression evidence per the acceptance disposition §10. The Executor recommends (never declares) closure of WS-4; make no claim that a future-concern record resolves its underlying concern.

RC-WS4-6 records the Level-S timeout authoring gap (D11 Addendum 3) as the prioritised language-evolution future concern per the Authority's corrective-phase review; RC-WS4-3 is not reopened and no WS4-PC-6 request is made.
