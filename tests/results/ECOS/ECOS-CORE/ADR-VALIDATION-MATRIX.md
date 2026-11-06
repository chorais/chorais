# ADR-VALIDATION-MATRIX — CORE-D6 Evidence & Progression

**Programme:** ECOS-CORE · **Date:** 2026-11-05
**Evidence bases:** `tests/unit/test_ecoscore_*.py` (247 unit tests), `tests/dark/test_ecoscore_*_dark.py` (324 dark tests), `tests/integration/test_ecoscore_d6_golden_path.py` (8) + `tests/integration/test_ecoscore_d6_stage_failures.py` (29), `GOLDEN-PATH-EVIDENCE.md`, `STAGE-FAILURE-VALIDATION.md`, `SEAM-VALIDATION-MATRIX.md`, VR-1…VR-7 records.

## 1. Validation Matrix (populated with actual evidence)

| ADR | Unit | Dark | Integration | Golden | Status |
|---|---|---|---|---|---|
| ADR-0101 | ✓ (substrate suite; plugin admission/identity/manifest) | ✓ (dark substrate + DT-D6-01 + SW1) | ✓ (GP-S1→GP-S2 bridge B1; SV-01) | ✓ (GP-S1, B4/B5/B6 downstream) | **VALIDATED** |
| ADR-0102 | ✓ (capability/resource suite) | ✓ (dark capability/resource + DT-D6-02 + SW2) | ✓ (GP-S2, B1→B2→B3; SV-01/SV-02) | ✓ (GP-S2 declarations→match terminus) | **VALIDATED** |
| ADR-0103 | ✓ (capability/resource suite) | ✓ (dark resource + DT-D6-03 + SW3) | ✓ (GP-S3, B2→B3; SV-02/SV-03) | ✓ (GP-S3 filter survivors → candidates) | **VALIDATED** |
| ADR-0104 | ✓ (resolution pipeline suite) | ✓ (DT-0104-01…03 + DT-D6-04 + SW4) | ✓ (GP-S4/GP-S4b, B3→B7→B8; SV-03/SV-04/SV-05-via-B8) | ✓ (GP-S4 select/resolve/admit/verify) | **VALIDATED** |
| ADR-0105 | ✓ (provenance/trust suite) | ✓ (dark provenance/trust + DT-D6-05 + SW5) | ✓ (GP-S5, B4/B5/B6/B7; SV-04/SV-05) | ✓ (GP-S5 chain/trust/integrity/consequence/replay) | **VALIDATED** |
| ADR-0106 | ✓ (query/collection suite) | ✓ (dark query/collection + DT-D6-06 + SW6) | ✓ (GP-S6, B8/B9 runtime edges; SV-05) | ✓ (GP-S6 traversals/aggregation/projection/replay) | **VALIDATED** |

Test counts at time of writing: ECOS-CORE unit 247 passed; dark 324 passed (`PYTHONPATH=.`); integration 37 passed (8 golden-path + 29 stage-failure); full repository unit suite 9832 passed / 1 skipped.

## 2. Progression Gates (VG-0101 … VG-0106)

### VG-0101 — Plugin Substrate
- **Golden path participation proven:** GP-S1 (`admit_plugin` real admission into `InMemoryPluginRegistrySink`, `PluginOrigin` preserved); downstream participation via B1 (declarations/match inputs), B4 (origin→provenance), B5 (payload→integrity), B6 (metadata→trust evidence) — `GOLDEN-PATH-EVIDENCE.md` §GP-S1, §GP-S5, bridge table L74–L79.
- **Dark failure proven:** DT-D6-01 (5 refusals: `PluginIdentityError`, `ShorthandResolutionError`, `ManifestAdmissibilityError` at `plugin_admission.py` L338, `AtomicAdmissionError`, `PluginOriginLossError`); registry stays empty past every refusal; stage 2 unreachable — `STAGE-FAILURE-VALIDATION.md` §D6-S1, sweep SW1.
- **Integration participation proven:** SV-01 PASS; hub synthesis-refusal behaviour-tested and mutation-verified (VR-7 §D).
**GATE VG-0101: PASS → ADR-0101 VALIDATED**

### VG-0102 — Capability & Trait Architecture
- **Capability flow proven:** GP-S2 — 2 source-attributed declarations from the real manifest; `CapabilityMatchingEngine.match` → `[acme-runner, acme-embedder]`; terminus `candidate-production` (`capability_matching.py` L60–64).
- **Capability failure proven:** DT-D6-02 — `CapabilityVocabularyError` (§7.2, `capability_contract.py` L253), `CapabilityHydrationError` (NR-7), zero-possibility matching with recorded exclusions; no candidate produced.
- **Downstream consumption proven:** capability outcomes flow into resource evaluation (B2, SV-02) and into candidate production (B3, SV-03) with no loss.
**GATE VG-0102: PASS → ADR-0102 VALIDATED**

### VG-0103 — Resource Architecture
- **Resource flow proven:** GP-S3 — observed fresh (CURRENT) resources; `ResourceFilter().filter` executes against the matched set; `FilterResult.remaining_possibilities` carries survivors.
- **Resource failure proven:** DT-D6-03 — deficiency/observation failures reduce population 3→2 and 3→1 with typed exclusions; `ResourceObservationError` (`resource_contract.py` L349); ungoverned transport → `ObservationTransportIntegrityError` (§11.6/§10.1, estate gate `resource_contract.py` L511 via `integrity_evaluation.py` L399).
- **Resolution participation proven:** filter survivors become the realised candidate population (B3, SV-03); reduced-space impact on 0104 demonstrated in the sweep (last-OK stage 3 → first-fail stage 4).
**GATE VG-0103: PASS → ADR-0103 VALIDATED**

### VG-0104 — Resolution / Selection / Admission
- **Selection proven:** GP-S4 — `REALISED` frozen ordering; `IntentDirective` selects runner under `DEFAULT_RESOLUTION_POLICY_CONTRACT`; terminal `CANDIDATE_SELECTED`.
- **Governance preservation proven:** DT-D6-04 governance stop → `EXECUTION_STOPPED` (0 attempts, governance-preservation replayable reason); DT-0104-01/02 dark tests (fallback never admits governance-excluded candidates); post-stop admission refused.
- **No-candidate path proven:** DT-D6-04 exhaustion → `NO_VALID_CANDIDATE` (DT-0104-03 pattern: 3 attempts, `verify_resolution_record() == ()`).
**GATE VG-0104: PASS → ADR-0104 VALIDATED**

### VG-0105 — Provenance / Trust / Integrity
- **Trust participation proven:** GP-S5 — provenance chain over 4 known links; integrity PASS via real SHA-256 comparison of the admitted payload; trust over by-reference evidence; §11A carrier → admission concern (B7).
- **Replay participation proven:** `freeze_evaluation_inputs`/`verify_frozen_input_equality` verified (`3906b95a…`); frozen-input equality detects tampering (D6-S5); query replay composes ADR-0105 freeze/verify at runtime (SV-05, `collection_semantics.py` L62/L764).
- **Consequence chain proven:** hash-mismatch FAIL → trust consumption → `determine_operational_consequence` RECORD outcome (D6-S5); §8.3 class-independence refusal; §6B immutability.
**GATE VG-0105: PASS → ADR-0105 VALIDATED**

### VG-0106 — Chord Query Surfaces & Collection Semantics
- **Query participation proven:** GP-S6 — `QuerySurface` over the realised set; `assert_query_surface_is_expression_only`; §6 surfaces execute against real candidates.
- **Collection participation proven:** B8/B9 runtime edges — `collection_over_candidate_set(realised)`, `collection_over_findings("TRUST", …)` + projection equal to real stances; All()/AllInOrder() traversals; NR-8 aggregation with unchanged membership signature.
- **Empty-set behaviour proven:** DT-D6-06 — `EMPTY_RESULT`/`NO_RESOLUTION` first-class, `EmptyCollectionFabricationError` (`collection_semantics.py` L661), no fabrication under any derivation path.
**GATE VG-0106: PASS → ADR-0106 VALIDATED**

## 3. Register Progression

All six ADRs advance **IMPLEMENTED → VALIDATED** on evidence (not assertion):

| ADR | Evidence Anchor |
|---|---|
| ADR-0101 | VG-0101 above; golden path GP-S1 + bridges B1/B4/B5/B6 |
| ADR-0102 | VG-0102; GP-S2 + B1→B3 |
| ADR-0103 | VG-0103; GP-S3 + B2/B3 |
| ADR-0104 | VG-0104; GP-S4/GP-S4b + DT-D6-04 |
| ADR-0105 | VG-0105; GP-S5 + B4–B7 |
| ADR-0106 | VG-0106; GP-S6 + B8/B9 |

Progression basis: every VG gate criterion is satisfied by an executed, file-and-line-cited artefact in the four suites named in §1. No confidence judgement is exercised; absence of any criterion would have rendered that ADR **NOT VALIDATED**.

GATE: PASS