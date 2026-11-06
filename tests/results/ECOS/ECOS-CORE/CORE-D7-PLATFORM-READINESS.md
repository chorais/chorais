# CORE-D7 — Platform Readiness Assessment (Ready-For-Consumer Determination)

Programme: ECOS-CORE
Deliverable: CORE-D7
Date: 2026-11-05

## Question

Per the ECOS-CORE commission exit criteria: can an independent reviewer conclude —

> **ECOS-E can now be built on top of the platform** rather than inside the platform.

And per the Post-Stratum-5 Validation Directive completion question:

> If ECOS-E fails tomorrow, can we confidently determine whether the platform is wrong or the consumer is wrong?

## Exit-Criteria Assessment

### 1. Plugin Foundation Exists — YES

Eleven net-new platform modules in `chorais/execution/`, each tracing to a ratified ADR (Compliance Register "Implemented By" column): identity/manifest/admission (0101), capability/trait contracts + matching (0102), resource contract (0103), resolution policy contract + candidate sets + selection/resolution/admission stages (0104), evaluation records + provenance/trust/integrity/governance-consequence evaluation (0105), query surface contract + collection semantics (0106). Plus the sanctioned FB-3 removal in `hub.py`.

### 2. Plugin Foundation Operates — YES

A single executable flow traverses 0101→0106 through real code with no mocks: golden path GP-01 (`test_ecoscore_d6_golden_path.py`, 8 tests) — manifest admitted, capabilities matched, resources filtered, candidates realised/selected/resolved, trust evaluated with frozen inputs, admission live via §11A carrier, query executed with recorded replay. Stage-failure suite (29 tests) proves every stage fails deterministically, typed, and replayably (stop points probe-verified at `plugin_admission.py:338`, `capability_contract.py:253`, `resource_contract.py:349`, `selection_stage.py:143`, `trust_evaluation.py:296`, `collection_semantics.py:661`).

### 3. Plugin Foundation Is Tested — YES

247 unit + 79 dark + 43 integration tests across all ratified categories for every ADR (`CORE-D7-COVERAGE-ASSESSMENT.md`); hostile postures already applied at VR-1…VR-7 (real-path verification, synthetic-test audit, dark-test authenticity, hostile code review, wiring matrix, false-positive analysis — all PASS with remediations executed and re-validated).

### 4. Plugin Foundation Is Proven — YES

The mandated harness executed at repository scale (1 255 files, 18 670 tests) with zero ECOS-CORE-scope failures and a failure set byte-identical to the VR-4 baseline (`CORE-D7-OPERATIONAL-VALIDATION-RECORD.md`).

## Platform-vs-Consumer Discrimination

The defect-localisation question is answered **YES with direct evidence**:

1. **Typed, located refusals.** Every platform boundary raises a typed, message-located error citing its ADR section (e.g. `ResolutionPolicyError` for contract tampering, `GovernancePreservationBreach`, `CandidateSetContractError`, `ResourceFilteringBoundaryError`, hub synthesis refusal). A consumer that crosses a boundary gets a diagnostic naming the violated rule — not a stack trace of unrelated internals.
2. **Replay discriminators.** Trust evaluation is frozen with verify-equality (`evaluation_records.py:134/154`); resolution records are replayable with offline reconstruction and equality verification (`resolution_stage.py:442`); query evaluations record-and-replay with equality (`collection_semantics.py:744/798`). If ECOS-E replays a recorded resolution and obtains a different outcome, the discriminator is machine-checkable — platform nondeterminism vs consumer misuse becomes decidable.
3. **Determinism boundaries are pinned.** Golden-path double-run equality, G-1 double-composition equality, frozen-ordering semantics — composition is deterministic; a nondeterministic failure observed by a consumer is therefore attributable to consumer state, not platform ordering.
4. **Failure stages are attributable.** The progressive sweep (DT-D6-07) proves each of the six stages fails with an identifiable stop point; a consumer-reported failure can be located to a stage by its typed outcome.

## Standing Conditions (recorded, none blocking)

| Condition | Disposition |
|---|---|
| G-1 adapter absence | Validated at D7 — INTENTIONAL, NON-BLOCKING, Record Only; ECOS-E may add an adapter over public APIs without platform modification (`CORE-D7-G1-VALIDATION.md`) |
| G-2/G-3/G-4 gaps (0101→0105 evidence producer; §11A carrier convenience constructor; match-input adapter) | ECOS-E discovery items; non-blocking; all public-API feasible |
| G-5 hub.py docstring-only linkage | Low-priority architecture review item |
| Caller-mediated composition (B1–B7) | INTENTIONAL per VR-6/continuity report and ADR-0100 A5; documented for consumers |
| Pre-existing estate failures (HITL-3 Batch M, XM8 lockdown, M5S4A timeouts) | Outside ECOS-CORE scope; require separate authority acts (repository-wide concerns) |
| Line-coverage tooling absent | Category-matrix coverage model used (ratified); tooling decision available if demanded |
| Provider-path/transport-path surfaces | Behind the certified-surface authority gate (standing Stratum-4 constraint) |

## Determination

**ECOS-CORE is READY FOR CONSUMER USE.**

ECOS-E can be built **on top of** the platform: its consumption surface is the public module API of `chorais/execution/`, its composition seams are documented and validated, its failure behaviour is typed and attributable, and its governance boundaries are executable. No ECOS-E capability requires modifying platform internals; the recorded gaps are consumer-side conveniences, not platform deficiencies.

Per commission Addendum E and the authority model, this readiness determination is **advisory evidence for the Programme Authority**; formal closure of ECOS-CORE remains an external authority act.

## GATE

**PASS**

All four exit criteria are evidenced; the platform-vs-consumer discrimination question is answered YES with direct, file-and-line-supported evidence; every standing condition is recorded and non-blocking.