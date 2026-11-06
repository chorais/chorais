# CORE-D7 — Coverage Assessment

Programme: ECOS-CORE
Deliverable: CORE-D7
Date: 2026-11-05
Baseline: ADR-0101…ADR-0106 VALIDATED (CORE-D6). ADR validation is not revisited here.

## Method Note (recorded honestly)

No line-coverage tooling (`coverage` / `pytest-cov`) is installed in this repository's virtual environment. Rather than install tooling mid-deliverable or fabricate percentages, this assessment uses the ratified ECOS-CORE coverage model (commission Addendum B): the **ADR Validation Matrix categories** — Unit / Integration / Golden / Dark — with the CORE-R3 rule that no ADR reaches VALIDATED without all four passing. All four categories are already adjudicated per-ADR in `ADR-VALIDATION-MATRIX.md` (CORE-D6); this record verifies the categories remain executable and complete at D7, and inventories the concrete suite↔module mapping.

## ECOS-CORE Test Inventory (all re-executed 2026-11-05)

### Unit — 247 passed

| Suite | Tests | Modules covered |
|---|---|---|
| `tests/unit/test_ecoscore_plugin_substrate.py` | 28 | `plugin_identity_contract.py`, `plugin_manifest_contract.py`, `plugin_admission.py` |
| `tests/unit/test_ecoscore_capability_resource.py` | 38 | `capability_contract.py`, `capability_matching.py`, `resource_contract.py` |
| `tests/unit/test_ecoscore_resolution_pipeline.py` | 81 | `resolution_policy_contract.py`, `candidate_set_contract.py`, `selection_stage.py`, `resolution_stage.py`, `admission_stage.py` |
| `tests/unit/test_ecoscore_provenance_trust.py` | 57 | `evaluation_records.py`, `provenance_evaluation.py`, `trust_evaluation.py`, `integrity_evaluation.py`, `governance_consequence.py` |
| `tests/unit/test_ecoscore_query_collection.py` | 43 | `query_surface_contract.py`, `collection_semantics.py` |

### Dark — 79 passed (`PYTHONPATH=.` — pre-existing suite quirk, unchanged)

| Suite | Tests | Failure behaviour covered |
|---|---|---|
| `tests/dark/test_ecoscore_plugin_substrate_dark.py` | 7 | DT-0101-01…07 (identity/manifest/admission refusals) |
| `tests/dark/test_ecoscore_capability_resource_dark.py` | 14 | DT-0102-01…06, DT-0103-01…08 |
| `tests/dark/test_ecoscore_resolution_pipeline_dark.py` | 9 | DT-0104-01…03 + 6 boundary darks (incl. hub-synthesis refusal, behavioural + mutation-verified) |
| `tests/dark/test_ecoscore_provenance_trust_dark.py` | 34 | DT-0105-01…06 + boundary darks |
| `tests/dark/test_ecoscore_query_collection_dark.py` | 15 | DT-0106-01…04 + 11 boundary darks |

### Integration — 43 passed

| Suite | Tests | Interaction covered |
|---|---|---|
| `tests/integration/test_ecoscore_d6_golden_path.py` | 8 | Golden path 0101→0106 (also serves as the **Golden** category: GP-01 single-flow + deterministic double-run) |
| `tests/integration/test_ecoscore_d6_stage_failures.py` | 29 | Pipeline failure at every stage (DT-D6-01…07), gates D6-S1…S6 |
| `tests/integration/test_ecoscore_d7_g1_seam.py` | 6 | **D7:** G-1 seam reduced-space semantics (see `CORE-D7-G1-VALIDATION.md`) |

### ECOS-D sentinel — 4/4 PASS (no regression; re-confirmed within VR-4 and the D7 harness run)

## Per-ADR Category Matrix (populated from executed evidence)

| ADR | Unit | Dark | Integration | Golden | Complete? |
|---|---|---|---|---|---|
| 0101 | 28 PASS | 7 PASS | GP-S1, DT-D6-01, SV-01 | GP-S1 + GP-DET | YES |
| 0102 | 38 PASS | 14 PASS (shared) | GP-S2, DT-D6-02, SV-01/SV-02 | GP-S2 | YES |
| 0103 | 38 PASS (shared) | 14 PASS (shared) | GP-S3, DT-D6-03, SV-02/SV-03 | GP-S3 | YES |
| 0104 | 81 PASS | 9 PASS | GP-S4/S4b, DT-D6-04, G-1 seam | GP-S4 | YES |
| 0105 | 57 PASS | 34 PASS | GP-S5, DT-D6-05, SV-04 | GP-S5 | YES |
| 0106 | 43 PASS | 15 PASS | GP-S6, DT-D6-06, SV-05 | GP-S6 | YES |

## Known Coverage Boundaries (recorded, not defects)

- **Line coverage is not measured** — no coverage tooling installed. The category matrix above is the ratified coverage model; if line coverage is later demanded, it requires a separate tooling decision.
- **Caller-mediated seams** B1–B7 are exercised as caller composition (by design per VR-6/continuity report); the absent *runtime* adapters (G-1…G-4) are recorded gaps, with G-1 now validated at D7.
- Provider-path and transport-path surfaces remain outside scope under the standing certified-surface authority gate (Stratum 4 constraint) — their coverage absence is a ratified boundary, not a gap.

## GATE

**PASS**

Every ECOS-CORE module is covered by all ratified categories (Unit + Dark + Integration + Golden), every suite re-executed green at D7, and every known boundary is recorded with its ratified justification.