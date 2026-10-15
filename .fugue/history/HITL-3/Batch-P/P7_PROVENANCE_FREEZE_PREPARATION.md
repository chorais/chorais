# P7 Preparation — HITL-3 Provenance Freeze (Batch P)

**Status:** PREPARED — NOT COMMENCED. This document performs none of the freeze. The freeze activity itself awaits a separate recorded tech-lead commencement authority. Per P-R10 the reconciliation gate is ordering only; reconciliation has not commenced and is not authorised by this preparation.
**Work unit:** P7 — HITL-3 Provenance Freeze (named by P-R10; see §2 for the naming relationship to the P-R5-scheduled activity).
**Direction authority:** P-R10 (Work Session 5 authority, received 2026-10-13; "Prepare P7 (HITL-3 Provenance Freeze) as the final execution activity before reconciliation."; verbatim `session-log.md` §13.1; DECOR.md P-R10 row) and P-R5 (xm8 Scheduling Decision: "The xm8 lockdown manifest is not to be re-frozen during P3 or P4. The manifest review, correction, and re-freeze activity is scheduled as a late-stage Batch P provenance activity immediately prior to reconciliation."; DECOR.md P-R5 row).
**Date of preparation:** 2026-10-13.
**Mode:** preparation record only. No manifest file, code, test, fixture, configuration, or docs surface touched by this preparation.

---

## 1. Purpose (from the recorded scheduling, P-R5)

- capture the final accepted HITL-3 capability state in the xm8 lockdown manifest
- avoid repeated manifest churn during active implementation (the reason the manifest was held unfrozen through P3/P4)
- support closure provenance and deterministic hash evidence

The freeze is the last execution activity before reconciliation: it pins the manifest to the capability state Batch P actually leaves behind, so that reconciliation, ratification, and closure operate on deterministic hash evidence of the final state.

## 2. Naming relationship (recorded explicitly — never silently equated)

- **P-R5** scheduled the "**xm8 Manifest Review and Provenance Freeze**" — described entirely in xm8 terms (the xm8 lockdown manifest; review, correction, re-freeze; deterministic hash evidence) — as the late-stage Batch P provenance activity immediately prior to reconciliation, in the recorded expected sequence P3 → P4 → P5 → xm8 Manifest Review and Provenance Freeze → Reconciliation → Ratification → Closure.
- **P-R10** directs "Prepare **P7 (HITL-3 Provenance Freeze)**" as the final execution activity before reconciliation.
- P7 as named by P-R10 **appears to designate the P-R5-scheduled activity under a broader name** (HITL-3-wide rather than xm8-only). The equivalence is a tech-lead/reconciliation determination — this preparation does not silently equate the two. Preparation is therefore bounded to the P-R5-scheduled activity's scope (xm8 manifest review, correction, re-freeze, deterministic hash evidence) plus the provenance-freeze framing P-R10's name implies. If the tech lead intends P7 to freeze additional HITL-3 provenance beyond the xm8 manifest, that additional scope requires its own recorded direction before execution; this preparation does not invent it.

## 3. Object of the freeze (verified at preparation, read-only)

- **Manifest:** `tests/fixtures/mvp/lockdown_manifest.json` — a `{"files": {<repo path>: <sha256>, …}}` lockdown map pinning repository file content.
- **Pin suite:** `tests/mvp/test_xm8_lockdown.py` (`MANIFEST_PATH = ROOT/tests/fixtures/mvp/lockdown_manifest.json`).
- **Residual state at preparation:** the manifest is stale against the Batch P work surface — the recorded P1–P5 posture observations (`p1-…` through `p5-xm8-residual-posture-pytest.txt`) show a stable mismatch set in membership-identical form across P1→P5 (6 failed / 3 passed / 403 subtests, byte-identical captures except runtime): `chorais/governance_metadata_family.py`, `chorais/runtime/chorus_executor.py`, `chorais/runtime/persona_executor.py`, and the three chord generated parser files (the pre-existing entry-baseline R1 set), plus related pin assertions. The residual has been governed throughout under P-S3: OPEN / TRACKED / OWNED / VISIBLE — surfaced, highlighted, attributable to the manifest-owning authority, and visible in validation outputs — never silently corrected, silently ignored, or silently removed.
- **Manifest-owning authority identity:** UNKNOWN (never silently resolved — entry-baseline record L112; carried through every P posture record). The freeze execution therefore requires the tech lead to act as (or designate) the manifest-owning authority, or to record the authority identity as part of the freeze ruling.

## 4. Prepared scope of the freeze execution (for commencement; nothing here is authorised to start)

1. **Review** the manifest against the final accepted HITL-3 capability state (post-P1–P5, post-P6): enumerate every manifest entry whose pinned file changed during Batches L–P execution and every file the final state requires pinning that the manifest lacks (or pins that the final state no longer contains). Each divergence attributed and recorded — never silent.
2. **Correction** — regenerate/repair the manifest entries to the final accepted capability state (deterministic sha256 evidence per entry). Corrections are behavioural-manifest changes and remain bounded by the commencement ruling's terms; any correction outside the recorded scope is refused loudly, not worked around.
3. **Re-freeze** — commit the corrected manifest as the frozen provenance record of the final HITL-3 capability state, with deterministic hash evidence captured under `tests/results/HITL-3/Batch-P/` (e.g. `p7-provenance-freeze-*.txt`: before/after manifest diff, per-entry hash evidence, frozen-manifest digest).
4. **Validation** — post-freeze, `tests/mvp/test_xm8_lockdown.py` must run green (the residual resolved by the freeze, not by test changes); the recorded Batch P regression slice and corpus suite re-captured to evidence non-interference; any remaining full-suite residual (R2 Batch-M timeouts, R3 fastlane intermittent) unchanged and still routed per Decision 2 / the reconciliation inventory.
5. **Provenance record** — the freeze record (who authorised, what changed, before/after hashes, suite outcomes) as reconciliation input evidence, supporting the closure provenance and deterministic hash evidence purpose (§1).

**Explicit bounds carried into execution (from the recorded posture):**

- The xm8 residual must never be silently corrected, silently ignored, or silently removed — the freeze is the LOUD, recorded, attributed correction event the P-R5 scheduling deferred to this stage.
- During execution the residual remains surfaced/highlighted/attributable/visible in validation outputs until the freeze record supersedes it.
- Owner identity UNKNOWN is resolved by (or within) the commencement ruling — not by executor inference.
- P-S1/P-S2 expiry with Batch P closure is unaffected; the freeze grants no authority beyond P7.
- "No ADR-RX-01 implementation" remains in force; protected-area rules (interview item 12) apply; O-R10 binds.

## 5. Preconditions (gates to commencement)

| # | Precondition | State at preparation |
|---|---|---|
| 1 | P5 record accepted | MET — P-R10 ("P5 accepted.") |
| 2 | P6 complete | MET (upon §13.2/§24 recording) — the census executed and recorded (`P6_GOVERNANCE_FIELD_CENSUS.md`) |
| 3 | P7 preparation produced | MET (this artefact) |
| 4 | Separate recorded commencement authority for the freeze | **NOT MET — this is the gate**; the freeze does not execute on preparation |
| 5 | Manifest-owning authority identity resolved or resolvable within the commencement ruling | NOT MET — remains UNKNOWN (never silently resolved) |
| 6 | Reconciliation not commenced | MET — gated by P-R10 until P6 and P7 are complete; reconciliation itself awaits its own recorded authority |

## 6. Exit evidence of the freeze execution (when commenced)

- `tests/results/HITL-3/Batch-P/p7-…` capture set: manifest review table (before/after per entry), correction record, frozen-manifest digest, post-freeze xm8 suite green capture, regression-slice and corpus re-captures.
- `session-log.md` §-level execution record; `CHARTER_EVALUATION.md` execution-disposition section; DECOR row for the commencement ruling (if minted by the tech lead).

## 7. not_touched by this preparation

`tests/fixtures/mvp/lockdown_manifest.json` (untouched — the freeze does not execute on "Prepare"); all code, tests, fixtures, configuration, docs, grammar surfaces; Batch-O and other tranches' records; no git commits. Writes by this preparation: this artefact, `session-log.md` §13.3, `CHARTER_EVALUATION.md` §25, the session-log status line.