# POST-STRATUM-5 VALIDATION RECORD — Closing Summary

**Programme:** ECOS-CORE · **Directive:** Post-Stratum-5 Validation Directive (MANDATORY) · **Date:** 2026-11-05

## 1. Gate Disposition (Addendum C — exactly one outcome each)

| Deliverable | File | Final Gate |
|---|---|---|
| VR-1 Real Path Verification | `tests/results/ECOS/ECOS-CORE/REAL-PATH-VERIFICATION.md` | **PASS** |
| VR-2 Synthetic Test Audit | `tests/results/ECOS/ECOS-CORE/SYNTHETIC-TEST-AUDIT.md` | **PASS** (1 Rejected test remediated; remediation record §Remediation) |
| VR-3 Dark Test Authenticity | `tests/results/ECOS/ECOS-CORE/DARK-TEST-AUTHENTICITY.md` | **PASS** (78/79 authentic; hub-test flag discharged post-remediation) |
| VR-4 Full Harness Execution | `tests/results/ECOS/ECOS-CORE/VR-4-FULL-HARNESS-EXECUTION.md` + `full-testrun.json` | **COMPLETE** (no Addendum C gate defined; all failures demonstrated pre-existing/sanctioned, zero in ECOS-CORE scope) |
| VR-5 Hostile Code Review | `tests/results/ECOS/ECOS-CORE/HOSTILE-CODE-REVIEW.md` | **PASS** (FAIL → remediated: F-02 fixed at root cause, F-01/F-03/F-04 fixed, F-05 accepted with record, F-06 referred to authority) |
| VR-6 ADR Wiring Matrix | `tests/results/ECOS/ECOS-CORE/ADR-WIRING-MATRIX.md` | **PASS** (6 edges runtime-proven; per-ADR criterion met for all six ADRs) |
| VR-7 False Positive Analysis | `tests/results/ECOS/ECOS-CORE/FALSE-POSITIVE-ANALYSIS.md` | **PASS** (FAIL → remediated: FP-1 HIGH fixed; mutation-verified detection) |

Superseded intermediate FAIL gates are preserved verbatim inside each deliverable's remediation record — failures were recorded, then remediated with re-rendered gates. Nothing was overwritten silently.

## 2. Remediations Executed During This Validation Phase

1. **`is_fabricated_source` widened to marker-substring detection** (`chorais/execution/plugin_admission.py` L150–L159) — closes the F-02 exact-match bypass (`runtime_hub_fallback:acme.tools@1.2.0` previously passed the fabrication guard). New unit + pipeline coverage added. Root-cause fix; all production callers are refusal paths, so semantics only strengthened.
2. **Hub synthesis-refusal dark test made behavioural and mutation-verified** (`tests/dark/test_ecoscore_resolution_pipeline_dark.py` L236–L262) — discharges FP-1 (HIGH): the ADR-0104 §11.5 / FB-3 loud-failure raise at `hub.py` L410 is now dispatched through a real `hub.get_entry` call; removing the raise makes the test fail (mutation experiment, byte-identical restore).
3. **Echo-assertion test rewritten to real §8.3 behaviour** (`tests/unit/test_ecoscore_provenance_trust.py` L236+) — discharges the single Rejected item in VR-2.
4. **Documentation/API-hygiene fixes:** inverted error message corrected (`trust_evaluation.py` L452); `parse_plugin_identity` docstring corrected (`plugin_identity_contract.py` L126–L133); `__all__` omissions closed (`trust_evaluation.py` L88–L89, `capability_matching.py` L57).

## 3. Recorded Items Referred To Authority (no gate impact)

- **F-06 (Low):** `assert_query_surface_is_expression_only` verb guard is lexical; semantic strengthening (inspecting `exposes`) is an implementation-semantics decision requiring authority direction (`query_surface_contract.py` L245–L260).
- **VR-6 NOT-WIRED edges:** 0102→0103, 0103→0104, 0104→0105 are bridged manually by callers/tests rather than code-level API edges; `hub.py` links to the ADR modules by docstring reference only. The per-ADR wiring gate is met (every ADR connects to ≥1 other); the chain-continuity observation is material for the CORE-D6/CORE-D7 integration pass and any "continuous pipeline" claim.
- **XM8 lockdown frozen-manifest refresh** (including the sanctioned `hub.py` Stratum-3 hash) — separate authority act, repository-wide lockdown outside ECOS-CORE scope. Pre-existing XM8 failures corroborated by `tests/results/ECOS/ECOS-D/ECOS-D-6-xm8-after.log` (77 failures pre-ECOS-CORE).
- **Pre-existing HITL-3 Batch M golden failures and M5S4A timeouts** — committed-code behaviour, no ECOS-CORE module in any trace; pre-existing programme debt.

## 4. Completion Question (Addendum E)

> If ECOS-E fails tomorrow, can we confidently determine whether the platform is wrong or the consumer is wrong?

**Answer: YES — supported by direct evidence, not inference.**

- **Platform failures are loud, typed, and located.** Every refusal path traced in VR-3 originates at a specific production raise site with a typed error: candidate exhaustion with replayable reason (`resolution_stage.py` L389–L412, DT-0104-03), governance-preservation enforcement (`selection_stage.py` L182), fabrication guards (`plugin_admission.py` L168/L355, `candidate_set_contract.py` L174, now substring-exact), empty-collection fabrication refusal (`collection_semantics.py` L661), query-syntax adoption gate (`query_surface_contract.py` L290), synthesis refusal (`hub.py` L410, behaviour-tested and mutation-verified). A consumer error surfaces as a typed platform refusal naming the violated contract; a platform error surfaces as a defect at a named raise site.
- **Failures are replayable and attributable.** ADR-0105 §19D/ADR-0106 `record_query_evaluation`/`replay_query_evaluation` compose frozen-input freeze/verify with SHA-256 digests (`collection_semantics.py` L62, L744–L810): a disputed outcome can be replayed against frozen inputs — same digests reproduce the platform's evaluation (platform deterministic), divergence localises to the consumer's inputs (consumer defect). This is exactly the platform-defect/consumer-defect discriminator the directive demands.
- **The ADR implementations demonstrably interact.** VR-6 proves six cross-ADR edges at runtime with pinned call sites (0101→0102, 0104→0101, 0105→0101, 0105→0103, 0106→0104, 0106→0105) — platform behaviour is integrated, not a collection of isolated components.
- **Tests can fail for real defects.** VR-7's five mutation probes on core guarantees were all detected, and the FP-1 remediation was mutation-verified end-to-end.

**Programme-level exit gate (Addendum E): all seven deliverables report PASS with file/line/execution evidence. ECOS-CORE may now advance to Validation Complete / Ready For Acceptance Assessment (CORE-D6/CORE-D7, CORE-R3 integration + golden pass).** ADR-0101…0106 remain **IMPLEMENTED, not VALIDATED** in the Compliance Register — VALIDATED progression requires the CORE-R3 integration/golden evidence and remains governed by the register's evidence gates.

## 5. Authoritative Harness Evidence

`tests/results/ECOS/ECOS-CORE/full-testrun.json` — 1252 files, 18 627 executed, 18 621 passed, 4 pre-existing failure groups, 2 pre-existing timeouts, 0 errors (post-remediation run; see VR-4 report for the full regression analysis).