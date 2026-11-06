# CORE-D2 — ADR-0104 Resolution, Selection, Admission & Candidate Sets: Implementation Record

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:4:resolution-selection-admission` (Stratum 3)
ADR: ADR-0104 — Resolution, Selection, Admission & Candidate Sets (digest L305–405)
Policy basis: AD-ECOS-CORE-OQ7-01 Decision B (OQ-7 resolution policy, RESOLVED FOR IMPLEMENTATION); Stratum 3 authority commission (Resolution Policy Contract elevated to first-class deliverable; FB-3 removal directed)
Date: 2026-11-04

## 1. Gate records (rendered before implementation, per §21 / authority direction)

- **§21 estate inventory & dispositions:** `CORE-D2-ADR-0104-SURFACE-DISPOSITIONS.md` — all seven §21 surfaces inventoried against live code: **7 CONSUME / 0 MIGRATE / 0 SUPERSEDE**, plus the separately sanctioned FB-3 removal (§11.5) recorded as the one existing-code exception with detection machinery retained.
- **Resolution Policy Contract (first-class deliverable, created before broader implementation):** `chorais/execution/resolution_policy_contract.py` — the authority-approved OQ-7 model as an executable artefact (AC-0104-15).
- **Acceptance criteria authored before implementation (CORE-R5):** `CORE-D2-ADR-0104-ACCEPTANCE-CRITERIA.md` — 17 criteria.

## 2. Modules created (net-new except the sanctioned FB-3 removal)

- `chorais/execution/resolution_policy_contract.py` — **Resolution Policy Contract** (first-class): `POLICY_LAYER_PRECEDENCE = ("governance", "intent", "node_defaults", "fallback")` (authority-fixed, caller-tampering rejected); `GOVERNANCE_PRESERVATION_RULE` carrying the verbatim MUST NOT / CANNOT / SHALL NOT formulation; authority-named constraint vocabularies (`MANDATORY_CONSTRAINT_KINDS`: trusted_provider / approved_capability / integrity_requirements / admission_rules; `PREFERRED_CONSTRAINT_KINDS`: local / cheapest / fastest / lowest_latency preferred) with `classify_constraint` derivation and unknown-kind loud rejection; layer activation conditions (node defaults: no_intent_expressed / intent_is_silent / intent_cannot_produce_deterministic_result; fallback: execution_cannot_continue / no_valid_deterministic_outcome_reachable); terminal outcomes CANDIDATE_SELECTED / NO_VALID_CANDIDATE / EXECUTION_STOPPED / SCENA_FROZEN all equally valid; frozen `ResolutionPolicyContract` carrier (precedence + vocabulary tampering rejected at construction); enforcement functions `assert_fallback_within_governance` (Governance Preservation Rule boundary — loud `GovernancePreservationBreach`), `assert_mandatory_constraints_binding`, `assert_node_defaults_activation`, `assert_defaults_do_not_override_intent`, `assert_fallback_activation`, `assert_valid_terminal_outcome`.
- `chorais/execution/candidate_set_contract.py` — **Candidate Set as architectural concept** (§7.3–§7.4, NR-1): lifecycle `UNREALISED → REALISED_EMPTY → REALISED` with realisation as the only transition and REALISED_EMPTY first-class (NR-5); frozen-at-realisation ordering carried verbatim from upstream producers (§7.4, NR-6) with ordering/sequence coherence enforced; frozen dataclass immutability; `Candidate` with verbatim reference carriage and ADR-0100 A5 validation (no generic identity resolution) refusing fabricated source markers (§11.5 machinery consumed from `plugin_admission`, retained unchanged); realisation consumes ADR-0102 `MatchingResult.candidate_possibilities` and ADR-0103 `FilterResult.remaining_possibilities` (NR-2).
- `chorais/execution/selection_stage.py` — **Selection** (§8, §9, OQ-7 Decision B): governance produces the admissible candidate set (filter/constrain/eliminate — never selects; every exclusion carries a recorded reason, evidence discipline); intent selects the highest-ranked admissible candidate (governance precedes intent); intent failure leaves fallback eligible (fallback may relax intent requirements, never governance); node defaults activate only under the three ratified conditions, confined to the admissible set, never overriding explicit intent; empty admissible set is terminal with fallback NOT eligible (fallback cannot recover a governance-emptied space); no selection performed for governance/none layers; determinism NR-6 (§8.4 determinism begins at Selection); caller-supplied policy variants rejected (authority-fixed contract).
- `chorais/execution/resolution_stage.py` — **Resolution + first-class Outcome model** (§9, §11): consumes Selected Candidate + Selection Evidence (NR-3); candidate-level failure progression in frozen ordering until **Candidate Set Exhaustion** — resolution failure declared only on exhaustion (§11.4); failure classes NO_CANDIDATE / PREREQUISITES_UNSATISFIED / RESOLUTION_FAILURE / NOT_ADMITTED as first-class attempt values (§11, OQ-2 taxonomy open — no taxonomy governance adopted); mid-stage refresh detection (`FrozenOrderingViolation` — changed set = new execution input, §7.4); fallback recovery steps assert `assert_fallback_within_governance` per step (governance-excluded candidates structurally unreachable); terminal outcomes: CANDIDATE_SELECTED / NO_VALID_CANDIDATE (empty realisation or exhaustion, DT-0104-03) / EXECUTION_STOPPED (governance eliminated all of a non-empty set, DT-0104-02) / SCENA_FROZEN permitted but never synthesised here; replayable `ResolutionRecord` freezing ordering, admissible set, selection evidence, policy contract, ordered attempts, outcome and replayable reason (NR-7, §13) with `verify_resolution_record` verify-equality validation (no re-execution, no alternate path, estate surface 6 posture); no execution/scheduling semantics (§15.2); candidate materialisation received as evidence (§15.4 scheduling deferred).
- `chorais/execution/admission_stage.py` — **Admission follows Resolution** (§10, NR-4): five concerns in canonical order (reachability → existence → resource_availability → trust → governance) with short-circuit permitted and trailing concerns recorded NOT_EVALUATED; concern results received as evidence (NR-8: no trust evaluation performed — trust external, §14; no evaluator-pipeline re-ownership, §21 surfaces 2–4 consumed); canonical-order gaps and misplaced concerns loudly rejected; `NOT_ADMITTED` as first-class failure-class outcome value, never a governance verdict; no authority act (no accept/reject/promote/dispose/state mutation).

## 3. Sanctioned existing-code modification — FB-3 removal (§11.5, authority Stratum 3 commission)

- `chorais/execution/hub.py`:
  - **Removed** the `get_entry` fallback synthesis block (formerly L395–417) that constructed a synthetic `RegistryEntry` with `BoundaryContext(source="runtime_hub_fallback")` for registries lacking a `get_entry` surface.
  - **Added** nested loud error `RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError(RuntimeError)` citing ADR-0104 §11.5 / FB-3; the synthesis site now raises it.
  - **Migrated the typed adapter getters** (`get_provider`, `get_memory_backend`, `get_safety_pipeline`): when `get_entry` loudly refuses synthesis, they degrade to the registry's own object (`registry.get(name)`) raising the category NotFound error if absent. **No fabricated identity is constructed** — the returned adapter is the registry's own object, identical to what `_unwrap_adapter`'s fallback branch already returned. Discovery finding: FB-3 was load-bearing for the persona/assembly/cluster executor adapter lookups (`runtime/persona_executor.py` L443 via `get_provider`); without the degradation the full unit suite failed 39 tests. This migration is part of the sanctioned removal (the removal is not executable without it) and creates no entry, no identity, and no admission.
  - **Retained unchanged:** `plugin_admission.FABRICATED_SOURCE_MARKERS` / `is_fabricated_source` / `assert_fabrication_distinguishable` (§11.5 / ADR-0101 §13.4 detection machinery, AC-0104-9); all hub evaluator gating, precedence enforcement, and the canonical `get_entry` path.
- **Test migration:** `tests/unit/test_ecosd_plugin_substrate_real_wired.py` — the ECOS-D characterisation test pinning the synthesis behaviour (`test_get_entry_fallback_synthesises_entry_for_registry_without_get_entry`) is replaced by `test_get_entry_loudly_refuses_registry_without_get_entry`, asserting the loud error cites ADR-0104 §11.5 and FB-3 and identifies the offending category; the docstring contract-gap narrative updated to the loud-failure posture. `test_list_entries_empty_...` renamed (behaviour unchanged).

## 4. Acceptance criteria disposition (CORE-R5 record `CORE-D2-ADR-0104-ACCEPTANCE-CRITERIA.md`)

| AC | Criterion | Result |
|---|---|---|
| AC-0104-1 | Determinism NR-6 (§8.4) | **MET** — selection + resolution double-run deep-equality unit tests |
| AC-0104-2 | Frozen-at-Selection ordering as replay input; no mid-stage refresh (§7.4) | **MET** — frozen dataclass immutability tests; ordering/sequence coherence guard; `FrozenOrderingViolation` on ordering mismatch ("new execution input") |
| AC-0104-3 | Lifecycle Unrealised / Realised-Empty / Realised (§7.3) | **MET** — realisation as only transition; invalid states loudly rejected; REALISED_EMPTY first-class |
| AC-0104-4 | Progression until Candidate Set Exhaustion (§11.4) | **MET** — single-candidate failure progresses; resolution failure only on exhaustion |
| AC-0104-5 | First-class failure classes, loud posture (§11, §11.3) | **MET** — all four §11 classes recorded as attempt/outcome values; structural misuse raises typed errors |
| AC-0104-6 | Replayable per-candidate progression (NR-7) | **MET** — ordered attempts in record; tampering detected by `verify_resolution_record` |
| AC-0104-7 | Replay without alternate path; verify-equality (§13, surface 6) | **MET** — `verify_resolution_record` verifies recorded facts only; no re-execution branch exists |
| AC-0104-8 | FB-3 removal → loud failure | **MET** — synthesis block removed; typed loud error; real-wired ECOS-D test updated and passing; grep confirms no `runtime_hub_fallback` emission remains |
| AC-0104-9 | Fabrication-distinguishability retained (ADR-0101 §13.4) | **MET** — detection machinery unchanged; DT-0101-05 and fabricated-marker unit tests pass; candidate boundary refuses fabricated markers |
| AC-0104-10 | Five concerns, short-circuit, no trust evaluation (§10, §14, NR-8) | **MET** — short-circuit at each of the five positions unit-tested; trust concern consumed as external evidence only; no trust code in pipeline modules (structural) |
| AC-0104-11 | Admission follows Resolution; distinct from evaluator surfaces (§10, §21) | **MET** — non-selected outcome refuses admission; no evaluator-pipeline invocation in admission modules; §21 surfaces 2–3 CONSUME |
| AC-0104-12 | ADR-0100 A5 identity validation | **MET** — empty/whitespace references rejected; fabricated markers refused; no generic identity resolution performed |
| AC-0104-13 | Offline-reconstructable outcome records (NR-7) | **MET** — record carries frozen ordering, admissible set, selection evidence, policy contract, attempts, outcome, replayable reason |
| AC-0104-14 | §21 inventory before extension | **MET** — `CORE-D2-ADR-0104-SURFACE-DISPOSITIONS.md` rendered before implementation (7 CONSUME / 0 SUPERSEDE) |
| AC-0104-15 | Resolution Policy Contract as executable artefact | **MET** — see §2 above; verbatim governance-preservation language; authority-fixed precedence; vocabulary + activation + terminal-outcome enforcement |
| AC-0104-16 | DT-0104-01…03 authority-mandated dark tests | **MET** — `tests/dark/test_ecoscore_resolution_pipeline_dark.py`: DT-0104-01 (alternative governance-compliant candidate selected; governance predicate asserted), DT-0104-02 (execution stopped, no candidate, deterministic audit trail), DT-0104-03 (No Candidate + replayable reason + deterministic record, double-run identical) |
| AC-0104-17 | Defaults never override intent; mandatory binding / preferred degradable | **MET** — activation guards unit-tested; `assert_mandatory_constraints_binding` raises `GovernancePreservationBreach`; preferred kinds rejected from binding checks (degradation permitted) |

**17/17 criteria MET.**

## 5. Boundary compliance

- **NR-1** Candidate Set is an architectural concept with lifecycle/ordering/realisation as first-class operations — not an implementation detail.
- **NR-2** Selection consumes candidate sets; candidate production remains with ADR-0102 Matching / ADR-0103 Resource Filtering (realisation consumes producer output verbatim).
- **NR-3** Resolution consumes Selection (Selected Candidate + Selection Evidence); never redefines Matching/Filtering.
- **NR-4** Admission follows Resolution; non-selected outcomes refuse admission.
- **NR-5** Failures first-class; loud failure for structural misuse (§11.3).
- **NR-6** Deterministic pipeline; double-run equality tested at selection, resolution and dark level.
- **NR-7** Replayable records; verify-equality posture consistent with estate surface 6.
- **NR-8** Trust external — no trust evaluation anywhere in the pipeline; governance received as evidence.
- **OQ-7 (Decision B)** Layer precedence authority-fixed; Governance Preservation Rule enforced structurally (fallback operates only within the admissible set; per-step assertion; breach loudly refused); mandatory/preferred distinction enforced.
- **OQ-2** No outcome-taxonomy governance beyond first-class failure-class representation.
- **ADR-0100 A5** No generic identity resolution; verbatim reference carriage.
- **§15A/ADR-0097** All five modules sit outside RegistryHub; hub touched only at the sanctioned FB-3 site and the typed-getter degradation.
- **§15.2/§15.4** No execution or scheduling semantics; candidate materialisation received as evidence.
- **§21** Seven surfaces CONSUMEd, none modified except the sanctioned FB-3 block; §13.3-style guardrail satisfied by the dispositions record.
- **ADR-0105 surfaces** not authorised: no provenance/trust/integrity implementation; participation surfaces only.

## 6. Validation evidence

- **New unit tests:** 79 PASS — `tests/unit/test_ecoscore_resolution_pipeline.py` (policy contract constants/constraints/activation; candidate-set lifecycle + identity validation incl. fabricated-marker refusal; selection layers/determinism/terminal postures; resolution progression/exhaustion/failure classes/replay/offline reconstruction; admission concerns/short-circuit/follows-resolution; end-to-end producer→pipeline happy path).
- **New dark tests:** 9 PASS — `tests/dark/test_ecoscore_resolution_pipeline_dark.py` (DT-0104-01, DT-0104-02, DT-0104-03 + boundary darks: frozen-ordering refresh, unrealised-set entry, fabricated-reference refusal, admissible-set invariant, policy tampering, hub loud-refusal error contract).
- **FB-3 impact regression:** real-wired ECOS-D suite 5/5 PASS (updated characterisation); fabricated-marker suites PASS unchanged; snapshot-authority and large-graph goldens PASS (2/2); Stratum 1–2 suites 87/87 PASS.
- **Full unit suite:** 9731 passed / 1 skipped (prior baseline 9651+1 — delta = 80 new unit tests, no estate regression after the typed-getter degradation migration).
- **Full dark suite:** 275 PASS.
- Status per CORE-R2/CORE-R3: **IMPLEMENTED** (unit + dark complete; integration/golden outstanding → not VALIDATED).

## 7. OQ posture

- **OQ-1 (failure taxonomy):** OPEN — first-class representation only; no taxonomy governance adopted (§11 illustrative classes).
- **OQ-7 (resolution policy):** RESOLVED FOR IMPLEMENTATION (AD-ECOS-CORE-OQ7-01 Decision B) — materialised as `resolution_policy_contract.py`; conformance evidence recorded; freeze point remains ADR-0104 VALIDATED.
- **Scheduling ownership (§15.4):** received, model deferred — no scheduling semantics created (§21 surface 5 CONSUME by reference).
- No other OQ posture changed by this stratum.