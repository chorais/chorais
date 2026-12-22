# W2-M3-D6 — Milestone Acceptance Report (AC-01..AC-14) and Milestone Return

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3` — Strategy and Weight Metadata Realisation
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** entry HEAD `110d67bc` · **Product diff:** 3 files +107/−0 + new suite · **Regression:** 1,350 passed + 82 subtests, 3 standing failures, zero new

## Verdict: **GREEN** — W2-M3 RECOMMENDED FOR ACCEPTANCE WITH CARRIED QUALIFICATIONS

All fourteen acceptance gates evidenced. All 28 minimum test-matrix cases dispositioned (D3). No unexplained regression. No unauthorised change. **This report is the W2-M3 milestone return; execution STOPS here for Authority review.**

## 1. Acceptance-gate dispositions

| Gate | Verdict | Evidence |
|---|---|---|
| **AC-01** Existing strategy/weight contracts correctly identified; six concepts never conflated | **GREEN** | D1 contract map (declared strategy, declared member weight, runtime arbitration, governed agreement, consensus, attribution metadata — each separately owned and separately evidenced). Strategy declared = typed rejection (D01); weight declared = inert metadata (D06); arbitration = 0-line diff (D4 §1); WS6-C/D = 0-line diff (D4 §6) |
| **AC-02** Declared strategy metadata preserved | **GREEN** | Strategy carriage through reconstruction and Scena dispatch (G04: `test_scena_resolve_carries_declared_weights_and_strategy`; collision test: declared cognition wins). Unsupported strategies are NOT silently preserved-as-interpreted — they are explicitly dispositioned typed failures per M3-B (D01, I03). No declared strategy value exists that the managed path is authorised to interpret, so preservation = verbatim carriage + explicit rejection of interpretation |
| **AC-03** Declared member weights preserved without fabrication | **GREEN** | G02 (exact numeric representation, int stays int, float stays float), G03 (no fabricated equal weights for undeclared members), string weight verbatim not coerced, D03 (absence fabricates nothing, `declared_weights` key absent never empty) |
| **AC-04** Identity, version and provenance preserved | **GREEN** | G05 (`WeightedCluster@2.0` version retention through resolver AND real route), G02 (member-to-weight association, sorted declared-key order independent of registration order), I01 (two-hop real-route carriage) |
| **AC-05** Deterministic metadata association under concurrency | **GREEN** | C01 (gated completion inversion), C02 (repeated runs + 2 gated permutations → byte-identical projection), C03 (worker isolation), D4 §3 (attribution is a pure function of the IR) |
| **AC-06** Existing arbitration semantics unchanged | **GREEN** | `_arbitrate` 0-line diff; G06 (weighted vs undeclared byte-equal except `declared_weights` key); I02 (real route, weights 100:1 favouring later member still selects first sorted member); D01 (ANY declared strategy incl. literal `first_non_empty` rejected, never interpreted as a different policy); D06 (no voting/quorum/consensus keys) |
| **AC-07** Unsupported/malformed metadata handled explicitly, fail-closed | **GREEN** | D01 (unsupported strategy typed "unsupported execution strategy '<value>'"), D02 (malformed weights typed "malformed weights … got <TypeName>", ListIR/StringIR), D04 (ambiguous target typed "ambiguous" naming both versions), I03 (through the FULL real managed Scena route). No validation weakened to make fixtures pass — all rejections pre-existing typed conventions |
| **AC-08** Governance and WS6-C/D contracts preserved | **GREEN** | D05 (refusal precedence preserved with weights favouring the denied member; denied provider never invoked; strategy rejection precedes ALL member execution); WS6-A/B/C/D populations 634 passed + 22 subtests + 3 standing (D5 rows 5–6); WS6-C/D sources 0-line diff |
| **AC-09** WS-7 error identity, attribution, journal and replay preserved | **GREEN** | WS-7 population 178 passed (D5 row 7); journal/replay 0-line diff; I04 PASS-by-substitution with equivalent evidence (D3, D4 §5); zero-call replay unaffected — no diff path can introduce a replay-time provider call |
| **AC-10** Real managed-path integration demonstrated | **GREEN** | I01 (real Scena→Cluster→Persona→Registry→provider, no fake ClusterExecutor), I02 (arbitration through real route), I03 (typed failure through real route with `hub.backend.calls == []`), C04 (real `threading.Barrier(2)` overlap proof) |
| **AC-11** No unauthorised runtime, grammar or protected-surface expansion | **GREEN** | Exact product diff = 3 files +107/−0 (D2 §1); protected-surface ledger all-clean (D5 §3); no pin/pause/fixture/manifest/grammar path touched; no new module/scheduler/engine |
| **AC-12** Regression evidence complete and attributable | **GREEN** | D5 ledger: 1,350 passed + 82 subtests, exactly C-1/C-2/C-3 standing, zero new failures, exact predecessor reconciliation (1,326+76 + 24+6); full-sweep deferred with evidence-based justification and programme-close trigger of record |
| **AC-13** Repository and Fugue recording integrity | **GREEN** | Explicit per-path staging plan executed at the implementation commit (D7); 17 scratch entries preserved; local commits only; no remote push; rollback = single-commit revert/checkout (D7) |
| **AC-14** Milestone return complete with explicit STOP | **GREEN** | This report; D1–D7 complete; W2-M4 recommendation NOT RELEASED below; STOP at Authority review |

## 2. Test-matrix summary (28 cases, full detail in D3)

- **Golden G01–G06:** 6/6 PASS — carriage, association, partial weights, Scena dispatch, versioned provenance, arbitration unchanged.
- **Dark D01–D06:** 6/6 PASS — unsupported strategy, malformed weights, absence, ambiguity, governance refusal, no implicit voting/consensus.
- **Concurrency C01–C04:** 4/4 PASS — completion-order inversion, repeated-run identity (incl. recorded C02 fixture-authoring defect resolution), worker isolation, real bounded overlap.
- **Integration I01–I04:** I01/I02/I03 PASS (real route, no fake ClusterExecutor); **I04 PASS by SUBSTITUTION** (journal/replay 0-line diff + WS-7 178 + managed-Scena 106 as equivalent existing evidence, recorded per commission §6).
- **Regression R01–R06:** PASS by recorded D5 ledger populations; R06 = justified deferral with programme-close trigger.
- **Preservation P01–P02:** PASS (D7 recording evidence; this report).

## 3. Disclosed items

1. **C02 fixture-authoring defect (NOT implementation):** the initial gated completion orders referenced `model.b`, which no three-member fixture member declares; corrected to the members' actually declared models. Implementation behaved correctly throughout. Recorded in D3.
2. **Assembly test by-construction assertion:** the assembly-executor strategy-carriage test asserts carriage by construction (IR shape) rather than execution, because the test cluster executes on the weights-only IR; execution/attribution evidence is provided by the real-executor tests. Recorded in D2.
3. **D1 amendment — `_value_ir_to_plain`:** the sanctioned additive renderer (ValueIR → plain Python, sorted-key for MapIR) added to `cluster_executor.py` beyond the original D1 helper list; recorded in D1/D2 as a dated amendment.
4. **Three standing failures reproduced:** C-1/C-2/C-3 with identical digest-mismatch signatures (code produces LOCKED XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; pin constants stale). Standing qualifications, unchanged, never waived.

## 4. Carried qualifications (unchanged, not discharged)

- **W2-M2-Q1** — three standing regression failures C-1/C-2/C-3 carry unchanged.
- **W2-M2-Q2** — managed execution remains deadline-free; deadline policy assessed separately.
- **W2-M2-Q3** — full-unit regression deferred; cumulative reconciliation MANDATORY before WS-2 closure (also the W2-M3 R06 trigger of record).
- **W2-M2-Q4** — concurrent-abort attribution concern carried. W2-M3 worsens nothing: all W2-M3 dispositions are pre-dispatch admission rejections with zero effects (D4 §4); no completed effect is represented as unexecuted by any W2-M3 code path.

## 5. Milestone status and successors

| Item | Status |
|---|---|
| W2-M1 | ACCEPTED (historical) |
| W2-M2 | ACCEPTED / GREEN WITH RECORDED QUALIFICATIONS (historical) |
| **W2-M3** | **IMPLEMENTED / MILESTONE RETURNED — GREEN RECOMMENDATION — PENDING AUTHORITY ACCEPTANCE** |
| W2-M4 final integration | **NOT RELEASED** |
| INC-5 cluster communication | NOT RELEASED |
| Plugin/tool successors (RC-I11-1, RC-P4-1, RC-WS5A-TOOL-BINDING-01, ECOS-J, post-WS-3 triage) | NOT RELEASED / UNTOUCHED |
| CLE `CHORD-LANGUAGE-EXTENSIONS` | OPEN / DESIGNED / RATIFIED / NOT STARTED |
| WS-2 closure | OPEN — full-unit reconciliation prerequisite stands |
| MVP-ER-01 | OPEN |

**W2-M4 recommendation: NOT RELEASED.** No automatic progression. If the Authority accepts W2-M3, the natural next increment remains W2-M4 (final integration/closure of WS-2), which must include the cumulative full-unit reconciliation required by W2-M2-Q3/Q4-visibility and the concurrent-abort-attribution disposition — each requiring its own explicit commission.

## 6. STOP

W2-M3 execution is COMPLETE. D1–D7 recorded. **Zed STOPs here.** No W2-M4, INC-5, plugin/tool, CLE, WS-2-closure or MVP-closure work begins without an explicit Authority instrument.

— W2-M3-D6 END —
