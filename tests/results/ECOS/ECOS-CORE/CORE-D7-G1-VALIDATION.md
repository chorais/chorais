# CORE-D7 — G-1 Seam Validation

Programme: ECOS-CORE
Deliverable: CORE-D7
Date: 2026-11-05

## Subject

Platform gap **G-1** from `END-TO-END-CONTINUITY-REPORT.md`:

> G-1 — No runtime adapter: matched possibilities + observed resources → `Candidate` population (caller assembles B2+B3 inputs). Missing Adapter. Classification: INTENTIONAL (ontology separation; matching terminus `candidate-production` is ratified, `capability_matching.py` L60–64) · NON-BLOCKING (golden path completes).

The continuity report's recommendation matrix assigned G-1: **"Record Only + D7 Validation Target (assert reduced-space semantics at the seam during D7)"**. This record executes that validation target. Per the D7 directive, ADR validation is not revisited; this is seam-behaviour validation only.

## Method

New integration suite `tests/integration/test_ecoscore_d7_g1_seam.py` (6 tests, all passing) composes the G-1 seam through **real platform code only** — the full producer chain, mirroring the golden path:

- ADR-0101: two real manifests admitted through `admit_plugin` into `InMemoryPluginRegistrySink` (`plugin_admission.py:323`) — `tests/integration/test_ecoscore_d7_g1_seam.py:111-183`
- ADR-0102: `CapabilityMatchingEngine().match(...)` over real hydrated registry objects — L172-183
- ADR-0103: `ResourceFilter().filter(...)` (bridge B2) — L185-201
- ADR-0104: field-for-field `Candidate` composition + `realise_candidate_set` (bridge B3 — **the G-1 seam itself**) — L204-227

No mocks, no monkeypatching, no synthetic injection.

## Findings

### G1-A — Information completeness (test L230-257) — CONFIRMED

Every `Candidate` field is derivable field-for-field from producer outputs: `reference` = the ADR-0102 possibility's own `registry_object_identity` (verbatim carriage, ADR-0100 A5 — no identity minting); `origin`/`traits` carry from the possibility; `basis` is descriptive evidence. Membership is the ADR-0103 reduced space (`FilterResult.remaining_possibilities`, `resource_contract.py:360-375`). **No fabricated value is required at the seam.**

### G1-B — Reduced-space semantics (tests L260-288, L290-308) — CONFIRMED

A filter elimination removes the possibility from the composed population: embedder observed at 16 GiB against a 24 GiB floor → `remaining_possibilities == (RUNNER,)` → realised set `frozen_ordering == (RUNNER,)`, EMBEDDER absent, exclusion recorded in `FilterResult.exclusions` with a reason. Ordering is preserved verbatim through the seam (§7.4 frozen ordering): composing from the un-reduced space freezes `(RUNNER, EMBEDDER)` in producer order — the seam neither reorders nor scores.

### G1-C — Empty space is first-class (test L310-348) — CONFIRMED

Full elimination composes an empty population → `realise_candidate_set(())` yields lifecycle `REALISED_EMPTY` (`candidate_set_contract.py:184-202`, NR-5) — **no synthetic candidate is created**. The empty space flows downstream into a typed no-candidate selection: `select_candidate` over `REALISED_EMPTY` returns `selected_ref=None`, `selection_layer=GOVERNANCE`, `fallback_eligible=False`, with evidence citing the governance-preservation rule (`selection_stage.py:239-248`). This is the authorised ADR-0104 terminal-outcome model (No Valid Candidate) operating through the composition seam.

### G1-D — Seam determinism (test L351-368) — CONFIRMED

Two independent compositions of identical producer outputs yield identical candidate sets (`frozen_ordering`, `candidates`, `lifecycle` all equal). The seam introduces no nondeterminism.

### G1-E — Unknown-observation honesty (test L371-389) — CONFIRMED

A possibility whose relevant resource is `UNKNOWN` is excluded with a recorded reason (§12.4: plausibility requires an observation) rather than silently crossing the seam.

## Determination

| Question | Answer |
|---|---|
| Does the seam behave correctly when caller-composed? | YES — G1-A…G1-E all confirmed by execution |
| Is the composition information-complete (adapter feasible without platform change)? | YES — every Candidate field maps 1:1 from producer outputs |
| Does the reduced space survive the seam? | YES — eliminations excluded with reasons; empty space first-class; no fabrication |
| Does G-1 block ECOS-E? | NO — NON-BLOCKING classification upheld |
| Is an adapter required *now*? | NO — "Record Only" recommendation upheld; the ontology separation (matching terminates at candidate-production) is ratified ADR-0102 behaviour |

The caller-side assembly demonstrated in `_compose_candidates` (`test_ecoscore_d7_g1_seam.py:204-227`) is purely mechanical field mapping — a runtime adapter could be introduced in ECOS-E, consuming only public producer outputs, **without modifying platform internals** (consistent with AC-7 extensibility evidence). This remains a recommendation for ECOS-E discovery, not a D7 work item.

## GATE

**PASS**

The G-1 validation target is executed: reduced-space semantics are asserted and confirmed at the seam with file-and-line execution evidence; the gap's INTENTIONAL/NON-BLOCKING classification and Record-Only recommendation are upheld.