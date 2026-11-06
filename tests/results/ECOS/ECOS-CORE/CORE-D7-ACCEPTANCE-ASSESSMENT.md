# CORE-D7 — Acceptance Assessment

Programme: ECOS-CORE
Deliverable: CORE-D7
Date: 2026-11-05
Basis: ECOS-CORE commission, Acceptance Criteria AC-1…AC-7.

Per the D7 directive, ADR-0101…ADR-0106 are treated as a validated baseline (CORE-D6); this assessment evaluates the **platform-level** acceptance criteria of the ECOS-CORE commission. Authority note: acceptance of ADRs for operational use (`ACCEPTED FOR OPERATIONAL USE` in the Compliance Register status model) is an **external authority act** — this record assesses and recommends; it does not progress register states.

## AC-1 — Architectural Fidelity

*Every implemented component can be traced to ADR-0101…ADR-0106.*

**MET.** Every ECOS-CORE module was implemented against a recorded digest of the ratified ADRs, with pre-implementation surface dispositions and post-implementation records:

- `CORE-D2-ADR-0101…0106-IMPLEMENTATION-RECORD.md` (one per ADR) — surfaces ↔ digest maps, acceptance-criteria dispositions (14/14, 14/14, 15/15, 17/17, 18/18, 17/17 MET).
- Pre-implementation consume/supersede gates: `CORE-D2-ADR-0068-DISPOSITION.md`, `CORE-D2-ADR-0102…0106-SURFACE-DISPOSITIONS.md` — all rendered **before** implementation.
- Per-ADR acceptance criteria authored before implementation (CORE-R5): `CORE-D2-ADR-010X-ACCEPTANCE-CRITERIA.md`.
- Traceability is live in `CORE-ADR-COMPLIANCE-REGISTER.md` (Implemented By column names the exact module files per ADR).

## AC-2 — Runtime Completeness

*Platform supports Discovery, Registration, Resolution, Activation without manual intervention.*

**MET, with one recorded scope note.** Executed evidence:

- **Registration** without manual intervention: manifest → `parse_plugin_identity` → `admit_plugin` → real `InMemoryPluginRegistrySink` — golden path stage 1 (`test_ecoscore_d6_golden_path.py:263-302`).
- **Discovery** without manual intervention: capability declarations hydrated and matched over registry objects — `CapabilityMatchingEngine().match` (golden path stage 2, L343-349; also `test_ecoscore_d7_g1_seam.py:172-183`).
- **Resolution** without manual intervention: candidate realisation → governance → intent selection → resolution → admission, all real code (golden path stages 4/4b, L387-507; resolution `resolution_stage.py:194`, admission `admission_stage.py:134`).
- **Activation** — recorded scope note: execution/scheduling semantics are deliberately outside the ratified ADR-0101…0106 surface (ADR-0104 §15.2: "no execution/scheduling semantics"; ADR-0106 is expression-only, Class A Runtime Only). The platform's last ratified stage is admission; activation-by-execution belongs to the estate/ECOS-E by design. This is a ratified architecture boundary, not an implementation gap.

## AC-3 — Registry Completeness

*Capabilities can be Registered, Located, Resolved, Inspected through supported APIs.*

**MET.** Registered: `hydrate_capability_declarations` / `parse_manifest_capability_declarations` over admitted plugins (`capability_contract.py`). Located: `CapabilityMatchingEngine` with recorded exclusions. Resolved: candidate sets → selection → resolution (`candidate_set_contract.py`, `selection_stage.py`, `resolution_stage.py`). Inspected: registry-object metadata introspection, frozen evaluation inputs with verify-equality (`evaluation_records.py:134,154`), replayable resolution records with offline reconstruction (`verify_resolution_record`, `resolution_stage.py:442`). All exercised by the 247 unit tests and the golden path.

## AC-4 — Test Completeness

*The platform has Unit, Integration, Golden and Dark tests implemented and executable.*

**MET.** Unit 247, Dark 79, Integration 43 (incl. the 8-test golden path serving the Golden category), plus the 4-test ECOS-D real-wired sentinel. All re-executed green at D7 — see `CORE-D7-COVERAGE-ASSESSMENT.md` for the full suite↔module matrix. All four ratified categories exist and execute for every ADR.

## AC-5 — Test Pass

*All mandatory validation suites pass; no unresolved platform-breaking failures remain.*

**MET.** The mandated full harness (`FASTLANE_SLA_SEC=8 chord-test-all --max-workers 4 --verbose --json`, 1 255 files, 18 670 tests) executed with **zero failures in ECOS-CORE scope**; the failure/timeout set is byte-identical to the VR-4 baseline and entirely pre-existing/sanctioned estate noise (HITL-3, XM8, M5S4A) — see `CORE-D7-OPERATIONAL-VALIDATION-RECORD.md`.

## AC-6 — Governance Traceability

*Capability resolution paths are observable and attributable.*

**MET.** Executed evidence:

- Resolution produces a replayable `ResolutionRecord` with verify-equality validation and offline reconstruction (golden path L420: `verify_resolution_record(resolution.record) == ()`; `resolution_stage.py:442`).
- Trust evaluation is frozen and equality-verified (`freeze_evaluation_inputs` / `verify_frozen_input_equality`, `evaluation_records.py:134/154`; golden path L476-477; frozen digest pinned in GP-S5 evidence).
- §11A participation carriers bind trust evidence to typed resolution/admission surfaces (`trust_evaluation.py`; golden path L478-479, bridge B7 feeds `admit_candidate` live).
- Governance preservation is executable: fallback asserts operate only within the governance-approved space (`assert_fallback_within_governance`, `resolution_policy_contract.py`; DT-0104-02 dark test proves execution stops rather than governance being violated).
- Query evaluations are recorded and replayed with equality (`record_query_evaluation`/`replay_query_evaluation`, `collection_semantics.py:744/798`; golden path L538-543).

## AC-7 — Extensibility

*A new plugin can be introduced using documented extension mechanisms without modifying platform internals.*

**MET.** The D7 G-1 suite introduces a fresh two-plugin estate through the entire chain — manifest → identity → admission → capability hydration/matching → resource filtering → candidate realisation → selection — using only public platform APIs, with **zero platform modifications** (`test_ecoscore_d7_g1_seam.py:111-227`). Capability vocabulary is extensible by design (controlled core + extensible vocabulary, `capability_contract.py`). The G-1 determination additionally confirms an ECOS-E-side runtime adapter is feasible consuming only public producer outputs (`CORE-D7-G1-VALIDATION.md`).

## Per-ADR Acceptance Recommendation

| ADR | Acceptance Criteria | Evidence | Recommendation |
|---|---|---|---|
| 0101 | 14/14 MET | Implementation record §3; unit+dark+golden+integration | Ready for authority acceptance |
| 0102 | 14/14 MET | Implementation record §3; §13.3 gates cleared | Ready for authority acceptance |
| 0103 | 15/15 MET | Implementation record §3; §12.5 guardrail | Ready for authority acceptance |
| 0104 | 17/17 MET | Implementation record §4; OQ-7 contract materialised | Ready for authority acceptance |
| 0105 | 18/18 MET | Implementation record §3; §18C gates cleared | Ready for authority acceptance |
| 0106 | 17/17 MET | Implementation record §3; §19C gates cleared | Ready for authority acceptance |

The register states remain **VALIDATED**; `ACCEPTED FOR OPERATIONAL USE` requires a recorded authority act.

## GATE

**PASS**

All seven acceptance criteria are MET on executed evidence; the single scope note (activation/execution out of ratified ADR surface) is a ratified architecture boundary recorded at ADR level, not an unresolved gap.