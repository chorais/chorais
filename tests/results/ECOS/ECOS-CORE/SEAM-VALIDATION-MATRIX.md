# SEAM-VALIDATION-MATRIX — CORE-D6 D6-D3

**Programme:** ECOS-CORE · **Deliverable:** D6-D3 · **Date:** 2026-11-05
**Evidence bases:** `ADR-WIRING-MATRIX.md` (VR-6), `GOLDEN-PATH-EVIDENCE.md` (GP-S1…GP-S6, bridges B1–B9), `STAGE-FAILURE-VALIDATION.md` (D6-S1…S6, sweep SW1–SW6), suites `tests/integration/test_ecoscore_d6_golden_path.py` (8 tests) and `tests/integration/test_ecoscore_d6_stage_failures.py` (29 tests) — both executed green together (`37 passed in 0.06s`).

**Transfer-mechanism vocabulary:** *runtime edge* = the consumer function receives the provider's artefact as a direct argument and executes against it; *caller-mediated* = the test/caller assembles the consumer's input from the provider's artefacts (shape adaptation), then the consumer executes against those real artefacts. Caller mediation is recorded explicitly per Gate D6-GP; it is observable execution either way — objects genuinely flow through real function calls at runtime.

---

## SV-01 — ADR-0101 → ADR-0102

**Question:** Can capability architecture consume plugin architecture without loss?

| Field | Evidence |
|---|---|
| Transfer mechanism | Both. *Runtime edge:* capability declarations are hydrated from the real `PluginManifest` — `parse_manifest_capability_declarations` returns declarations with `source='acme.tools@1.2.0'` taken from the manifest itself (VR-6 runtime probe; golden path L343). *Caller-mediated:* admitted `RegistrationEntry` identities + `hydrate_capability_declarations` output are assembled into registry-object metadata mappings consumed by `CapabilityMatchingEngine.match` (bridge B1: test L321–337 → L349; provider `capability_matching.py` L201). |
| Runtime proof | `admit_plugin` admitted acme.tools@1.2.0 (2 entries) into real `InMemoryPluginRegistrySink`; match returned `[acme-runner, acme-embedder]` with helper excluded and its exclusion reason recorded (GP-S2). |
| Loss analysis | No loss observed: identity (`name@version`) and source attribution carried verbatim from manifest through declarations into matched possibilities; `assert_no_implicit_capabilities` (test L344) proves nothing is invented. |
| Composition determination | **Manual composition INTENTIONAL at the match-input assembly only** — the metadata-mapping is an interface adaptation between the registry-object ontology (0101) and the matching-engine input ontology (0102). No additional wiring REQUIRED for correctness: identity and origin survive the seam. A convenience adapter (registry-object → match input) is a NON-BLOCKING candidate for ECOS-E, not a D6 requirement. |
| Verdict | **SV-01: PASS** |

## SV-02 — ADR-0102 → ADR-0103

**Question:** Can capability outcomes flow into resource evaluation? *(VR-6: NOT-WIRED at code level — examined explicitly.)*

| Field | Evidence |
|---|---|
| Transfer mechanism | Caller-mediated (bridge B2): matched identities from `matching.candidate_possibilities` are paired with observed `Resource`s (test L366–372) and passed into `ResourceFilter().filter(resource_requirement, resource_candidates)` (test L376; provider `resource_contract.py`, result shape `FilterResult` L359). |
| Runtime proof | OBSERVED fresh (CURRENT) vram resources; filter executed against the real matched set — both possibilities remained, no exclusions (GP-S3). Dark side: real resource deficiency/observation failures reduce the population 3→2 and 3→1 with typed exclusions (D6-S3); malformed requirement halts pre-filter. |
| Loss analysis | No loss: surviving possibilities preserve identity + possibility data into `FilterResult.remaining_possibilities`; exclusion reasons are typed and recorded, never silently dropped. |
| Composition determination | **Manual composition INTENTIONAL.** Capability matching and resource evaluation are deliberately separate ontologies (NR boundaries: matching terminates at candidate-production, `capability_matching.py` L60–64); pairing matched capabilities with *observed estate resources* is an estate-level composition act, not something either ADR is specified to do. Additional wiring would require an architecture decision (a resource-observation adapter contract) — referred to **D7 Validation Target / future ECOS-E discovery**, NON-BLOCKING. |
| Verdict | **SV-02: PASS** |

## SV-03 — ADR-0103 → ADR-0104

**Question:** Can resource evaluation drive selection and resolution? *(VR-6: NOT-WIRED at code level — examined explicitly.)*

| Field | Evidence |
|---|---|
| Transfer mechanism | Caller-mediated (bridge B3): possibilities surviving `filter_result.remaining_possibilities` are mapped field-for-field into `Candidate`s (test L387–396) and handed to `realise_candidate_set(candidates, producer_evidence=…)` (test L397–409; provider `candidate_set_contract.py` L184). |
| Runtime proof | `REALISED` frozen candidate set `[runner, embedder]` (GP-S4); intent selects runner; terminal `CANDIDATE_SELECTED`; `verify_resolution_record() == ()`. Dark side: resource-reduced populations demonstrably flow into 0104 (D6-S3 → SW3/SW4 sweep: last-OK stage 3, first-fail stage 4 with `IntentAmbiguityError` at `selection_stage.py` L143). |
| Loss analysis | No loss: candidate references are carried verbatim (ADR-0100 A5, `validate_candidate_reference`); frozen ordering equals the realised sequence (`candidate_set_contract.py` L155–163). |
| Composition determination | **Manual composition INTENTIONAL BY ADR DESIGN.** `realise_candidate_set` is the sole UNREALISED→REALISED transition and by contract accepts candidates only *from the upstream producer* (ADR-0100 A5 verbatim carriage — the caller/estate IS the specified producer; `candidate_set_contract.py` L184+). Wiring a producer inside ADR-0104 would violate the carriage boundary. No action required; recorded. |
| Verdict | **SV-03: PASS** |

## SV-04 — ADR-0104 → ADR-0105

**Question:** Can selection outcomes participate in trust evaluation? *(VR-6: NOT-WIRED at code level — examined explicitly.)*

| Field | Evidence |
|---|---|
| Transfer mechanism | Caller-mediated bridges B4/B5/B6 (0101 artefacts → 0105 evidence, with the 0104 selection subject as the runtime anchor, test L434) and B7 (§11A admission-time carrier's frozen-input signature → recorded trust concern in `admit_candidate`, test L494–506 → L507; provider `admission_stage.py` L134/L88/L72–77). |
| Runtime proof | Subject taken from the resolution record (runtime edge); provenance chain over 4 known links; integrity PASS via real SHA-256 comparison over the admitted payload (`e7b451a5653a…`); trust evaluated over by-reference evidence records pointing at the real B4/B5 outputs; frozen inputs verified (`3906b95a…`); consequence RECORD (GP-S5). Dark side: hash-mismatch FAIL findings flow through the trust chain; frozen-input equality detects tampering (D6-S5). |
| Loss analysis | No loss: §11A carrier signature computed from real frozen inputs (`participation_inputs_signature`, `trust_evaluation.py` L447–452) embeds into the admission concern verbatim; evidence records are by-reference, never duplicated. |
| Composition determination | **Manual composition INTENTIONAL for evidence harvesting, runtime-wired for participation.** ADR-0105 consumes evidence by reference (NR-6) — it cannot reach into 0101/0104 artefacts uninvited; the caller supplying admission/payload-derived evidence is the specified pattern. The B7 carrier→concern flow is the 0104-owned participation surface and is runtime-executed. Recorded; no wiring required. |
| Verdict | **SV-04: PASS** |

## SV-05 — ADR-0105 → ADR-0106

**Question:** Can trust outputs participate in query replay and collection semantics?

| Field | Evidence |
|---|---|
| Transfer mechanism | **Runtime edges.** B8: `realised` `CandidateSet` handed directly to `collection_over_candidate_set` (test L525; provider `collection_semantics.py` L301). B9: `trust.trust_findings` read through `collection_over_findings("TRUST", …)` + `project(trust_collection, "stance")` (test L531–536; provider L362/L632). §19D: `record_query_evaluation`/`replay_query_evaluation` compose ADR-0105 `freeze_evaluation_inputs`/`verify_frozen_input_equality` (runtime edge: import at `collection_semantics.py` L62, use at L764; VR-6 traceback-proved). |
| Runtime proof | Collection semantics `COLLECTION_RESULT`; trust projection `('UNKNOWN','UNKNOWN','NO_FINDING','NO_FINDING','UNKNOWN')` equals the tuple of real finding stances; recorded digest `9a528f8cf1…` == replay digest on identical inputs, divergence on changed inputs (GP-S6, GP-DET). Dark side: replay digest equality + change detection asserted (D6-S6). |
| Loss analysis | No loss: findings read through without alteration; membership signature unchanged by aggregation (NR-8). |
| Composition determination | **Runtime-wired; no caller mediation.** This seam is the platform's strongest — trust outputs participate in collection semantics and replay natively. |
| Verdict | **SV-05: PASS** |

---

## Composition Determination Summary (commission question)

| Seam | Mechanism | Determination | Blocking? |
|---|---|---|---|
| 0101→0102 | runtime (declarations) + caller-mediated (match inputs) | INTENTIONAL interface adaptation; adapter optional for ECOS-E | NON-BLOCKING |
| 0102→0103 | caller-mediated | INTENTIONAL ontology separation; resource-observation adapter = D7/ECOS-E candidate | NON-BLOCKING |
| 0103→0104 | caller-mediated | INTENTIONAL **by ADR design** (ADR-0100 A5: caller is the specified upstream producer) | NON-BLOCKING |
| 0104→0105 | runtime (subject anchor, carrier→concern) + caller-mediated (evidence harvesting) | INTENTIONAL by-reference evidence model | NON-BLOCKING |
| 0105→0106 | **runtime** | Fully wired | NON-BLOCKING |

**No seam requires additional wiring for the golden path to execute.** All caller mediation is interface/ontology adaptation consistent with ratified ADR boundaries; none hides behaviour (every bridged artefact is real provider output, cited at file+line on both sides).

GATE: PASS