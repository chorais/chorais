# W2-M1-D6 — Milestone Acceptance Report and W2-M2 Recommendation (NOT RELEASED)

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `4a4ff049`

## 1. Acceptance-criteria disposition

| AC | Requirement | Disposition | Evidence |
|---|---|---|---|
| AC-01 | All four managed-path cognition/config loss points addressed, no fabricated values | **GREEN** | D2 §2 LP-1..LP-4; conversion skips non-convertible values (`test_registry_route_skips_non_convertible_declared_values`); lookup failure → prior behaviour (`_resolve_declared_payload` returns None) |
| AC-02 | Registry, assembly and Scena routes preserve declared identity/version/provenance and established config precedence | **GREEN** | D2 §4 precedence statement; resolved (never invented) versions asserted in scena resolution tests; collision semantics preserved |
| AC-03 | Real managed Scena cluster-stage integration succeeds with declared members, no fake executor | **GREEN** | D3 §2 flagship test — real chain Scena→Cluster→Persona→registry→provider, both models invoked |
| AC-04 | Missing/ambiguous/unsupported targets fail explicitly and canonically | **GREEN** | D3 §3 dark table; D4 §1 live typed-failure capture; versionless `using` now correctly typed (D2 §3 disclosed correction) |
| AC-05 | Canonical Chord path, WS6-C/D and WS-7 semantics unchanged | **GREEN** | WS3 corpora 42+44 subtests green; WS6 417 green (+C-1..C-3 standing); WS-7 178 green |
| AC-06 | No second engine/evaluator/resolver/scheduler; no new runtime module or CLE grammar | **GREEN** | Diff = 3 existing runtime files + 1 new test file only (D2 §1) |
| AC-07 | x140/XM8/M7/parser/certified surfaces unchanged | **GREEN** | Freeze suites pass; pins untouched; DS18/M7 failures reproduced as standing (D5 §3) |
| AC-08 | Golden/dark/integration tests and regression evidence, all failures/skips attributed | **GREEN** | D3; D5 ledger — 1,128+62 passed, 3 failed all standing C-1..C-3, zero unattributed |
| AC-09 | No plugin/tool scope creep or successor ownership change | **GREEN** | No RC-WS5A/ECOS-J/RC-I11-1/RC-P4-1/RC-WS3C-3 surface touched; D-REG-1 separation held |
| AC-10 | Exact baseline, diff, local commits, scratch preservation, no remote push, GREEN/AMBER/RED return | **GREEN** | D7 (recording evidence); scratch preserved; local-only |

**Milestone disposition: W2-M1 GREEN.** One disclosed item for Authority attention: the pre-existing `AssemblyNodeError` mis-construction correction (D2 §3) — minimal, on-path, required for AC-04 typed behaviour; no existing test asserted the broken behaviour.

## 2. Known limitations (carried, honest)

1. Bare-name resolution is registry-backed only — hubs without a resolvable registry keep the legacy fallback shape (stub populations); this is deliberate compatibility, not a defect.
2. Cognition carriage carries declared values only; no synthesis of missing provider/model — payload-absent nodes still require node-declared provider (pre-existing requirement).
3. The historical "33-red-test" residual was re-rooted to WS3-C 39 failures + 1 error in the WS-2 assessment (ebbde6d9) and remains an unissued RC-WS3C-3 triage concern — untouched here.
4. Cluster communication, bounded fan-out parallelisation and strategy/weight metadata remain out of scope (W2-M2..M4, INC-5 behind CLE AR-02/AR-03).

## 3. W2-M2 recommendation (NOT RELEASED)

**Recommendation:** W2-M2 (bounded fan-out through the existing WS-4 `ParallelCoordinator`, per WS2-D5 design) is technically unblocked by W2-M1 and the natural next increment, **but release remains a separate Authority act**. Recommended sequencing if released: (1) Authority accepts W2-M1 return; (2) confirm no interplay with pending post-WS-3 test-estate triage; (3) issue a bounded W2-M2 commission with the same four-stage structure (entry baseline → implementation → real-route fixtures → regression/preservation). W2-M2 must reuse `ParallelCoordinator` (no new scheduler) and preserve first_non_empty deterministic post-join merge semantics. **Nothing in this report releases W2-M2/M3/M4, INC-5, CLE, ECOS-J, RC work or WS-2 closure.**

## 4. Programme posture after W2-M1

- WS-2: IN EXECUTION (W2-M1 complete, pending Authority acceptance); W2-M2..M4 NOT RELEASED.
- WS-LE: CLOSED / GREEN WITH CARRIED QUALIFICATIONS (unchanged; C-1..C-9 carried).
- CLE: OPEN / DESIGNED / RATIFIED / NOT STARTED (unchanged, not activated).
- MVP-ER-01: open; WS-8..WS-11 not started; WS-2 closure and programme acceptance remain reserved to Authority.

— W2-M1-D6 END —
