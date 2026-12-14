# WS4-D6-SYSTEM-PROBE-PARALLELISM-EVIDENCE-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D6)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§12 System Probe preservation)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Instrument:** System Probe `distributions/chorais-probe/` (unchanged — four canonical operations only; WS4-SP-3 satisfied, no extension proposed)
**Status:** COMPLETE — runtime coordination proven through observable execution behaviour of real probe subprocesses.

---

## 1. Method

All evidence was gathered through the canonical pathway, not test doubles: child-process execution of `run_chord_source` over real Chord compositions (harness pattern preserved from WS-1 Phase 4), with a `Popen` observer recording actual probe subprocess starts and timestamps. The probe distribution itself was **not modified** (WS4-SP-1/SP-2/SP-3). Primary operations: `delayed_echo(identifier, delay)` — the Commission-designated conformance instrument; `greet` used as the permitted control in the governance scenario.

## 2. Concurrency evidence (WS4-B)

**P4-02** (`test_p402_concurrent_execution_overlap`): three participants with 0.5 s / 0.4 s / 0.3 s `delayed_echo` sleeps inside one `> parallel { … }` block.

- Timestamped per-participant starts (`at_ms`) recorded from the observer.
- Pass condition: **earliest printf start < first-sleep start + 800 ms** — observed ≈ **727 ms**; the sequential floor for the same composition is ≈ **900 ms**. Execution overlaps in time.

## 3. Subprocess shapes observed

| Operation | argv sequence |
|---|---|
| `delayed_echo` | `["sleep", "<delay>"]` then `["printf", "%s", "<identifier>"]` |
| `greet` | `["printf", "Hello %s", "Calum"]` |

Starts are recorded individually per participant; refused participants contribute **zero** start rows (§5).

## 4. Join evidence shape (STG-06 surface)

Join evidence extracted from real execution traces (`stage_execution_end` + `join_flush` → loop locus; `stage_end` + `join_evidence` → executor locus). Observed deterministic shape:

- `join_strategy` ∈ {`all`, `any`, `quorum`, `named`}; `quorum_n` where applicable;
- `decision` `{kind, stage_status, winner, metadata{quorum_n, success_count}}`;
- `merge_order` (authored source order); `cancelled_keys`;
- `drain` per participant `{abandoned_outcome, post_join}`;
- `participant_deadline_s`, `timeout_mode`;
- participants `[{key: "tool:delayed_echo#N" | "stage:stage_X", terminal_status: succeeded|abandoned|timeout|failed|refused, attribution_codes, authored_order, post_join}]`.

## 5. Governance refusal and non-start evidence (WS4-E under concurrency)

| Scenario | Evidence |
|---|---|
| Tool-denylist refusal inside a parallel block (P4-11) | The denied `delayed_echo` row is refused with attribution, **zero subprocess starts** for that participant, while the permitted `greet` participant executes normally — governance preserved under concurrency |
| Impossible quorum, `quorum_5` of 3 (P4-09) | Loud materialisation failure `scena.materialisation.impossible_quorum`, status `error`, **zero probe subprocess starts** — detected before execution |
| Bare `> wait B` (P4-05) | Loud `scena.materialisation.wait_target_not_parallel`, zero starts |
| Level-I `strategy named` (P4-05) | Materialises (STG-04) then loud runtime refusal `runtime.join.named_required_set_unresolvable`, zero starts — never silently degraded |

## 6. Provenance (WS4-F support)

Every participant row carries `plugin_identity: probe@0.1.0` provenance and bridge invocation attribution (EBC-1B provider-carriage correction made this possible on parallel rows — ledger §3-F4b). Invocation identities are stable and distinct (`tool:delayed_echo#N`); see D9 for replay treatment.

## 7. Result propagation (STG-07 surface)

- Level-I multi-row outputs: `outputs["stage_<name>"]["delayed_echo#N"]["output_text"]`.
- ANY merges **only the winner row**; ALL/QUORUM merge in authored order.
- Sequential stages keep the plain key `"delayed_echo"` (no index) — unchanged WS-1 behaviour (P4-01).

## 8. System Probe sufficiency (WS4-L, Outcome A)

All demonstrated scheduling/coordination primitives were exercised with the **existing four operations** — `delayed_echo` (fan-out, joins, timeout, failure injection via out-of-bounds delay `99.0`), `greet` (permitted governance control), `system_name`/`read_fixture` (retained for sequential baseline). **No probe extension was required or proposed.** Gap documentation (D12 findings) concerns language expressiveness, not probe capability.

---

*Prepared under the WS-4 commission. All child-process runs executed 2026-12-13 via the canonical entry path; probe distribution unchanged.*
