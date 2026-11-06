# END-TO-END-CONTINUITY-REPORT — CORE-D6 Addendum D

**Programme:** ECOS-CORE · **Date:** 2026-11-05
**Purpose:** Identify every point where platform execution cannot continue naturally — every discontinuity, manual bridge, injected transition, and missing runtime seam — so that CORE-D7 begins with an explicit map of where ECOS is *a continuous platform* and where it remains *correctly behaving components joined by external composition*.
**Evidence bases:** VR-6 `ADR-WIRING-MATRIX.md`, `GOLDEN-PATH-EVIDENCE.md` (bridges B1–B9), `STAGE-FAILURE-VALIDATION.md`, `SEAM-VALIDATION-MATRIX.md`, VR-2/VR-3 audit records.

---

## Section 1 — Runtime-Wired Paths

Actual runtime edges with observed execution (all executed in the golden path and/or dedicated probes):

| # | Edge | Consumer (file + line) | Provider (file + line) | Execution evidence |
|---|---|---|---|---|
| R1 | 0101 admission pipeline | `plugin_admission.py` `admit_plugin` (pipeline internal: identity→manifest→admission→sink) | — | GP-S1: acme.tools@1.2.0 admitted, 2 entries, origin preserved |
| R2 | 0104 selection→resolution→verify chain | `selection_stage.py` `select_candidate` → `resolution_stage.py` `resolve_candidates` → `verify_resolution_record` | CandidateSet from `realise_candidate_set` (`candidate_set_contract.py` L184) | GP-S4: terminal `CANDIDATE_SELECTED`, `verify_resolution_record()==()` |
| R3 | 0104 admission choke point | `admission_stage.py` `admit_candidate` L134 | concerns incl. §11A trust carrier (B7) | GP-S4b: 5 concerns in ADMISSION_CONCERN_ORDER, admitted, no short-circuit |
| R4 | 0105 freeze/verify | `evaluation_records.py` `freeze_evaluation_inputs`/`verify_frozen_input_equality` | evaluation inputs (GP-S5) | frozen digest `3906b95a…`; tampering detected (D6-S5) |
| R5 | 0106→0105 replay composition | `collection_semantics.py` L62 (import), L744/L764 (`record_query_evaluation` → `freeze_evaluation_inputs`) | `evaluation_records.py` | recorded digest `9a528f8cf1…` == replay digest; VR-6 traceback proved `plugin_admission.py` L143 reachable from `provenance_evaluation.py` L322 (separate edge) |
| R6 | 0106 collections over real artefacts | `collection_semantics.py` `collection_over_candidate_set` L301, `collection_over_findings` L362, `project` L632 | realised CandidateSet (B8), trust findings (B9) | GP-S6: `COLLECTION_RESULT`; trust projection equals real stances |
| R7 | 0104→0101 fabrication guard | `candidate_set_contract.py` L43 (import), L174 (`is_fabricated_source`) | `plugin_admission.py` L150–L159 | substring detection proven post-F-02 remediation (VR-5) |
| R8 | 0102 manifest hydration | `capability_contract.py` `parse_manifest_capability_declarations` / `hydrate_capability_declarations` | real `PluginManifest` objects | GP-S2; VR-6 runtime probe (`source='acme.tools@1.2.0'` from manifest) |
| R9 | 0105 observation transport posture | `integrity_evaluation.py` L399 (consume by reference) → estate gate `resource_contract.py` L511; direct raise L423 | resource transport posture | D6-S3: ungoverned transport raises `ObservationTransportIntegrityError` (probe-captured) |

## Section 2 — Caller-Mediated Continuations

Locations where a caller/harness/test must manually bridge stages (golden-path bridges, all recorded in `GOLDEN-PATH-EVIDENCE.md` §bridge table):

| Bridge | Seam | Location (golden-path test) | Artefact transferred | Reason | Replacement possibility |
|---|---|---|---|---|---|
| B1 | 0101→0102 (match inputs) | L321–337 → L349 | Admitted identities + hydrated capability metadata as registry-object mappings | Interface adaptation: registry-object ontology → matching-engine input ontology | Convenience adapter in ECOS-E if registry-object metadata becomes the standard carrier |
| B2 | 0102→0103 | L366–372 → L376 | Matched possibilities paired with observed `Resource`s | Ontology separation (matching terminus vs resource observation) | Resource-observation adapter contract — requires architecture decision |
| B3 | 0102+0103→0104 | L387–396 → L397 | Filter survivors → `Candidate` tuple → `realise_candidate_set` | **By ADR design**: ADR-0100 A5 verbatim carriage names the upstream producer (the caller/estate) | None — wiring a producer inside 0104 would violate the carriage boundary |
| B4 | 0101→0105 (origin) | L435–445 → L436–445 | `PluginOrigin` fields → §6B provenance chain values | ADR-0105 consumes evidence by reference (NR-6); cannot reach into 0101 uninvited | Evidence-harvesting helper (non-blocking) |
| B5 | 0101→0105 (integrity) | L447–450 → L448–453 | Admitted payload recomputed SHA-256 → §8A hash comparison | Same by-reference evidence model | Evidence-harvesting helper (non-blocking) |
| B6 | 0101→0105 (identity trust) | L455–474 → L475 | Manifest metadata → §7A identity evidence record | Same | Evidence-harvesting helper (non-blocking) |
| B7 | 0105→0104 (concern) | L494–506 → L507 | §11A carrier frozen-input signature → `ConcernResult` in `admit_candidate` | Participation surface assembly (resolution-time carrier constructed for admission-time check) | 0104-owned; could gain a convenience constructor |

No continuity discontinuity exists inside stages 0104 (R2/R3) or 0105→0106 (R5/R6) — those chains run unbroken at runtime.

## Section 3 — Mocked or Injected Continuations

Every place where evidence/failure/candidates/results are injected instead of produced naturally (complete inventory from VR-2/VR-3 plus the D6 suites):

| Location | What is injected | Reason | Scope | Replacement possibility |
|---|---|---|---|---|
| `tests/dark/test_ecoscore_plugin_substrate_dark.py` L28–L37 (`_ExplodingSink`) | A registry sink that raises on commit (test-injected failure) | Dark-test of atomic admission rollback; a real partially-failing sink would need a custom sink class — noted in VR-7 FP-8 as claim inflation, not blindness (genuine atomicity covered by the duplicate-address path, `plugin_admission.py` L229 + unit L265–L275) | Test-only | Real two-phase sink (commit first entry, raise on second) — VR-7 FP-8 remediation, LOW |
| `tests/unit/test_ecoscore_resolution_pipeline.py` `candidate_failures` | Injected failure records into pipeline inputs | Simulates upstream producer failures without constructing full upstream failure scenarios | Test-only | Extend DT-D6 dark suite to produce failures from real upstream inputs (D7 candidate) |
| One-time mutation experiment on `chorais/execution/hub.py` (VR-7 §D) | `return None` inserted before the synthesis raise, to prove the new dark test detects removal | Mutation verification; **restored byte-identical from backup** before the record was written | Ephemeral, reverted, recorded | None needed — experiment served its purpose |
| DT-D6 suites (`test_ecoscore_d6_stage_failures.py`) | Failure injection via **real invalid inputs to real APIs** (malformed identity, wrong vocabulary, ungoverned transport, exhausted candidate sets, contradictory evidence) | Mandated stage-failure scenarios | Test-only, no mocks/monkeypatch | None — this is the correct injection mode |

No production code path injects candidates, results, evidence, or failures. No mock or monkeypatch exists anywhere in the ECOS-CORE suites (grep-verified in VR-1/VR-2).

## Section 4 — Platform Gaps

Gaps preventing fully natural (caller-free) platform flow:

| # | Gap | Type | Evidence |
|---|---|---|---|
| G-1 | No runtime adapter: matched possibilities + observed resources → `Candidate` population (caller assembles B2+B3 inputs) | Missing Adapter | B2/B3; SV-02/SV-03 |
| G-2 | No runtime producer wiring 0101 admission artefacts (origin, payload hash, manifest metadata) into 0105 evidence records (caller harvests B4/B5/B6) | Missing Producer | B4/B5/B6; SV-04 |
| G-3 | No convenience constructor for the §11A admission-time `TrustParticipationCarrier` from a resolution record (caller assembles B7) | Missing Adapter | B7; SV-04 |
| G-4 | No match-input adapter: registry-object metadata → `CapabilityMatchingEngine.match` input shape (caller assembles B1) | Missing Adapter | B1; SV-01 |
| G-5 | `hub.py` links to the ADR modules by docstring reference only (imports none of the six modules; marker string duplicated conceptually via `plugin_admission.FABRICATED_SOURCE_MARKERS` reference) | Missing Runtime Link (observation) | VR-5 §hub.py; VR-6 hub edge NOT-WIRED at code level |

**No missing Contract and no missing Consumer were found** — every consumer API exists and executes; every ratified contract is implemented (VR-5 hostile review found no contract violations after remediation).

## Section 5 — Classification

| Gap | Intent classification | Blocking classification |
|---|---|---|
| G-1 | INTENTIONAL (ontology separation; matching terminus `candidate-production` is ratified, `capability_matching.py` L60–64) | NON-BLOCKING (golden path completes) |
| G-2 | INTENTIONAL (NR-6 by-reference evidence model is ratified ADR-0105 behaviour) | NON-BLOCKING |
| G-3 | INTENTIONAL (participation-surface assembly is an estate act) | NON-BLOCKING |
| G-4 | INTENTIONAL (interface adaptation between ratified ontologies) | NON-BLOCKING |
| G-5 | UNKNOWN-leaning-INTENTIONAL (hub predates the ADR estate; loud-failure semantics hold either way — every shipped registry implements `get_entry`, so no fabricated entry is ever constructed) | NON-BLOCKING |

No ACCIDENTAL discontinuity was found. No gap blocks golden-path execution; every gap is a composition-convenience or ratification-consistent boundary, not a defect.

## Section 6 — Recommendation Matrix

| Gap | Recommendation | Target |
|---|---|---|
| G-1 | Record Only + D7 Validation Target (assert reduced-space semantics at the seam during D7) | CORE-D7 |
| G-2 | Record Only (by-reference model is correct); evidence-harvesting helper = Future ECOS-E Discovery | ECOS-E |
| G-3 | Record Only; convenience constructor = Future ECOS-E Discovery | ECOS-E |
| G-4 | Record Only; adapter = Future ECOS-E Discovery (requires authority decision on the standard carrier) | ECOS-E |
| G-5 | Requires Architecture Review at low priority (whether the hub should import ADR-0101 detection machinery directly rather than referencing marker semantics in docstrings) | Future ECOS-E / architecture review |

## Gate

Every discontinuity identified (Section 2 — seven bridges, zero unrecorded); every manual bridge identified with location, reason, and replacement possibility; every injected transition identified (Section 3 — four items, all test-only or reverted, zero production injections); every missing runtime seam identified and classified (Sections 4–5 — five gaps, all classified, none blocking).

**GATE: PASS**