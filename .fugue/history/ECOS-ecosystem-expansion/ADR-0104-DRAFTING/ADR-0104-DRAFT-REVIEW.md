# ADR-0104 Draft Review

**Programme:** ECOS-ecosystem-expansion — Plugin Architecture ADR Programme
**Review Class:** Draft Review (pre-amendment)
**Artefact Under Review:** `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md`
**Date:** 2026-10-27
**Authority:** figurativelycthulhu (Tech Lead)
**Prepared By:** Programme executor — evidence-based review
**Verdict:** PASS WITH AMENDMENTS

---

## 0. Preconditions Verification

Commission precondition checks, executed before review:

| # | Condition | Finding | Outcome |
|---|-----------|---------|---------|
| P-1 | Draft exists and is readable | Observed: `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md` present, read in full | PASS |
| P-2 | Draft was manually added | Observed: `git status` shows the draft untracked (`?? docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md`); supplied by the authority. The executor authored only `ADR-0104-DRAFTING/00-COMMISSION-RECORD.md` | PASS |
| P-3 | Reviewed artefact is the live draft | Observed: review performed against the repository draft at the commission-specified path | PASS |
| P-4 | Only one ADR-0104 exists in the repository | Observed: path search returns exactly one ADR document plus the programme directory; no duplicate | PASS |

**Precondition outcome: PASS. Review proceeds.**

Baseline state at review time (Observed):

- Ratified and committed: ADR-0101 (`781d0f40`), ADR-0102 (`8723c479`), ADR-0103 (HEAD `d9daea88`).
- ADR-0104 status field: Draft. Depends-on: ADR-0006, ADR-0095–ADR-0103. Blocks: ADR-0105, ADR-0106.
- `ADR-0104-DRAFTING/` contains only `00-COMMISSION-RECORD.md` (this review joins it).

Evidence-honesty note (Observed):

- Topic 5 positions are cited from a direct full read of `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01.md`.
- Topic 6 positions are cited as recorded in the ECOS-E evidence records — `ECOS-E-PREPARATORY-EVIDENCE-REVIEW/D2-TOPIC-BY-TOPIC-REVIEW.md` (Topic 6 review and Part II), which quote `CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md` directly.
- Code locators are package-relative as recorded by the estate census. Two were re-verified this session at full path: `chorais/runtime/orchestration_surface.py` and `chorais/execution/hub.py`.

---

## 1. Executive Summary

1. **Observed:** ADR-0104 establishes Candidate, Candidate Set, Selection, Resolution, Admission and Outcome as first-class architectural concepts (§4, §5), preserves Matching ≠ Selection ≠ Resolution and Admission ≠ Resolution (§4, §5.3–§5.5, NR-1…NR-8), treats failure as a first-class outcome (§5.4, §11, §12), composes ADR-0096 determinism without introducing a competing model (§8.3, §13.1–§13.3), confines trust and governance to participation surfaces (§10.3, §14), explicitly defers Scheduling rather than omitting it (§15), and keeps the relationships to ADR-0101/0102/0103/0105/0106 as consume-not-redefine (§16–§20).

2. **Observed:** The rejection set RA-1…RA-8 (§22) mirrors the commission's AR-1…AR-8 and is rejected with reasons; open questions OQ-1…OQ-6 (§23) are recorded as Deferred.

3. **Inferred:** The draft is faithful to the Topic 5 (Resolution, Selection & Runtime Admission) and Topic 6 (Candidate Sets) Shared Understanding positions and to the ADR-0104 Commission Record. No contradiction with any ratified ADR was found.

4. **Observed:** Five ratification-material gaps remain:
   - no baseline-relationship section citing ADR-0006 or ADR-0095–ADR-0100 (precedent: ADR-0102 §14A, ADR-0103 §13A);
   - no FB-3 disposition and no carriage of the ADR-0101 §13 outcome taxonomy and §13.4 fabricated-identity distinguishability constraint;
   - no candidate-set lifecycle (Unrealised / Realised-empty / Realised), no frozen-at-selection / no-refresh rule, no persistence posture;
   - "determinism begins at Selection" is never stated;
   - Scheduling is deferred while the ratified baseline (ADR-0102 §17/§17A BC-2; ADR-0103 §14) verbatim assigns Scheduling ownership to ADR-0104 — ownership must be recorded as received, with the model deferred.

5. **Observed:** Estate conflicts concentrate in the resolution/selection pipeline: inline matching, candidate sets as mapping fields rather than a first-class type, FB-3 fallback synthesis, raise-based failure recording, dual scheduler modules, and a partial precedence lattice. These are migration implications rather than ADR defects — except FB-3, which is the single genuine estate-vs-intent conflict and must be dispositioned inside the ADR.

6. **Inferred:** All gaps are recordable as text amendments without redesign. Scope discipline and boundary integrity are intact.

**Verdict: PASS WITH AMENDMENTS** — 5 ratification-material and 10 clarification amendments recommended.

---

## 2. Strengths

| # | Strength | Label |
|---|----------|-------|
| S-1 | Commission traceability: RA-1…RA-8 (§22) mirror AR-1…AR-8 (Matching = Selection; Selection = Resolution; Filtering = Selection; Trust Owns Resolution; No-Candidate-not-an-outcome; Replay-requires-different-logic; Candidate-Sets-are-implementation-detail; Failure-paths-are-exceptional) and are all rejected. | Observed |
| S-2 | The NR-1…NR-8 normative-rule structure (§4A) carries the separations as rules rather than prose: NR-3 (resolution consumes selection outputs without redefining Matching or Resource Filtering), NR-6 (equivalent inputs → equivalent outcomes, ADR-0096 authoritative), NR-8 (trust external). | Observed |
| S-3 | §3A Illustrative Syntax defers all language concerns to ADR-0106 — consistent with the ADR-0102 A-11 precedent that example syntax is not ratified convention. | Observed |
| S-4 | Failure-first-class posture satisfies AP-6 / AR-5 / AR-8: §5.4 Resolution may succeed or fail; §11.2 failure classes recorded (illustrative, taxonomy open per OQ-2); §11.3 loud failure; §12 Outcome Model. | Observed |
| S-5 | Trust participation-not-ownership satisfies AP-7 / AR-4: §10.3 and §14 provide participation surfaces only; ownership remains ADR-0105. | Observed |
| S-6 | ADR-0096 composition satisfies CD-4: §13.1 declares ADR-0096 authoritative with no competing determinism model; §13.2 replays from recorded decision inputs with no alternate logic path; §13.3 frozen-selection composition defines participation only. | Observed |
| S-7 | Scheduling is explicitly deferred, not silently omitted (§15) — satisfying the commission's review requirement that scheduling be either explicitly owned or explicitly deferred. | Observed |
| S-8 | Candidate-set ownership satisfies AP-3 / AR-7: §7.2 sets are owned by ADR-0104 with production external to ADR-0102/ADR-0103; §5.2 states sets are "not implementation artefacts". | Observed |
| S-9 | Selection ≠ Resolution preserved: §5.3 Selection chooses without executing, admitting, or trusting; §5.4 Resolution transforms Selection into a concrete outcome; §9.3 enumerates Resolution inputs (Selected Candidate, Selection Evidence, Resource Inputs, Capability Inputs). | Observed |
| S-10 | Scope discipline: no grammar, no query syntax, no trust policy, no resource or capability redefinition; §16–§20 relationships are consume-not-redefine. | Observed |
| S-11 | Honest open-question posture: OQ-1…OQ-6 (hub artefacts; outcome taxonomy; admission policy; scheduling governance; trust interfaces; candidate ties) recorded as Deferred rather than resolved by fiat. | Observed |

---

## 3. Estate Conflicts

| # | Conflict | Label | Amendment |
|---|----------|-------|-----------|
| EC-1 | Matching has no distinct estate stage. Capability/trait matching is inline within `_build_chorus_provider_invocation_profile` (`chorais/runtime/orchestration_surface.py:8760–8973`); D2 5.2 records the Matching stage as Does Not Exist. Draft §6 expects matching as an external producer of possibilities — direction consistent; migration to a distinct stage implied. | Observed | A-13 |
| EC-2 | Candidate Sets are not first-class in the estate. Frozen candidate data lives as dict fields inside the `provider_selection` Mapping (`orchestration_surface.py:8967–8984`; type record `:2547–2551`). D2 II.5 bottom line: "candidate sets exist as frozen internal tuples with deterministic selection already applied… first-class type, lifecycle, query objects, persistence and APIs do not." Draft §5.2/§7 requires an architectural concept; D3 grades the CS type change High on runtime. | Observed | A-3, A-12 |
| EC-3 | **FB-3: the estate fabricates instead of failing.** `RuntimeRegistryHub.get_entry` (`chorais/execution/hub.py:376–378`) synthesises a fallback registry entry rather than failing (L394–405: `construct_registry_entry({"name": name, "version": "1.0.0", …})`, `namespace="workspace"`, `source="runtime_hub_fallback"`; ECOS-E D-records cite the same window as `hub.py L395–417`). Draft §5.4 and §11.3 require Resolution to be able to fail loudly. This is the sharpest estate-vs-intent conflict (D2 5.6). | Observed | A-2 |
| EC-4 | Registry-candidate progression does not exist: single-candidate evaluation with fallback synthesis; no A → Admission-Failure → B → C progression (D2 5.9). Draft §11 does not distinguish candidate-level failure from resolution failure. | Observed | A-6 |
| EC-5 | Selection precedence is partial and unlayered. `orchestration_surface.py:8816–8830` implements a fixed if/elif chain (registry_forced → annotation_override → scena_default → lexicographic). Topic 5 §6 policy layers (intent / governance / node-defaults / runtime-fallback) are not implemented; D2 5.5 records precedence unresolved; D3 P17 grades the precedence lattice the single most determinism-sensitive change. ECOS-D-1 additionally records a six-layer precedence reality (RUNTIME_HUB > WORKSPACE_OVERLAY > SCENA_OVERLAY > PLUGIN_OVERRIDE > LOADER_DISCOVERY > STDLIB_DEFAULT) with emitted-layer drift. Draft §8 records neither the layering nor the open precedence question. | Observed | A-7 |
| EC-6 | Admission exists only as an evaluator package (`execution/evaluators/__init__.py:3`; `pipeline.py:100–135` stops on `allowed=False`); inexpensive-first ordering (Topic 5 §9.3) is not implemented (D2 5.7). Additionally the hub evaluator pipeline (`hub.py:377`, governance/trust choke `hub.py:419–433`) gates **during resolution** — a distinct surface from the pre-execution admissibility engine. Inferred: the draft's single Admission stage must not collapse these two surfaces. | Observed / Inferred | A-8, A-9 |
| EC-7 | Failure/outcome recording is raise-based. Failures surface as raised invariant strings / `ChordIRError` (`orchestration_surface.py:9002–9037`, `9221–9227`), not first-class outcome records; the `propagation_outcome` enum (`:13560–13596`) is a partial precedent. Draft §12 first-class outcomes imply migration. | Observed | A-13 |
| EC-8 | Dual scheduler modules: `routing/distributed_scheduler.py:111` and `runtime/distributed_scheduler.py:68`, wired at `distributed/endpoints/execution.py:169`; `schedule_profile` validated at `orchestration_surface.py:601–631`. Draft §15 defers scheduling; the dual-surface estate must be inventoried before any successor scheduling work. | Observed | A-5, A-13 |
| EC-9 | Compatibility surfaces: `compatibility_gate.py:377` shadow mode (`memory/runtime.py:63–68`); CompatibilityEvaluator X7CP01 hard stop. ADR-0006 owns compatibility; the draft is silent on the relationship. | Observed | A-1 |
| EC-10 | Replay machinery: verify-equality semantics (`validation.py:831` "verify equality, do NOT recompute"; `replay_harness.py:518–534`); realised-snapshot persistence precedent in StateCaptureEngine (`runtime_debugger_v1.py:356–456`) with `REPLAY_SCHEMA_VERSION` (`replay_contract.py`). Note: "AF-6" is documentation terminology, not a code symbol. Draft §13 composes; candidate ordering as an explicit replay input is not yet covered. | Observed | A-3, A-6, A-14 |
| EC-11 | Loud-resolution precedent on the CLI path (ECOS-D-5 §12.1.2/§12.3 substance: non-empty `--provider`/`--model`, fails loudly, no silent default) aligns with draft §11.3. Note: the label "M-S9" appears nowhere in the ECOS-D files — cite substance, not label. | Observed | — (aligns) |
| EC-12 | Estate robustness gaps recorded by ECOS-D-1: no collision guard on the plugin `providers` category; accumulate-and-continue error paths with zero logging. Relevant to inventory scope. | Observed | A-13 |

### 3A. Blast Radius Validation

- **Observed:** D3 grades P17 (precedence lattice) High on runtime/governance/replay and P20 (registry-candidate progression) High on runtime/replay; D3 row CS grades the first-class candidate-set type High on runtime. The draft's expected blast radius (selection, resolution, admission, replay, candidate sets, outcome handling) is consistent with these grades once A-3, A-6 and A-7 are applied.
- **Inferred — hidden couplings identified:**
  1. Selection ↔ replay: frozen candidate ordering is a replay input (A-3, A-6, A-14).
  2. Admission reordering ↔ governance outcomes: D2 records the requirement that admission reordering keep governance outcomes byte-identical (A-8).
  3. Candidate-set type ↔ replay schema (`REPLAY_SCHEMA_VERSION`, `replay_contract.py`) (A-3).
  4. FB-3 fallback synthesis ↔ ADR-0101 §13.4 fabricated-identity distinguishability (A-2).

---

## 4. Missing Decisions

| # | Missing Decision | Label | Amendment |
|---|------------------|-------|-----------|
| MD-1 | FB-3 disposition. ADR-0101 §13 routed resolution behaviour to the future pipeline architecture (§13.1 success-not-guaranteed; §13.2 no Resolve-or-Fail mandate; §13.3 outcome taxonomy Resolved / Fabricated / Deferred / Failed; §13.4 "fabricated registry-object identities must not become architecturally indistinguishable from resolved identities"). The ADR-0101 ratification record routes FB-3, the §13.3 taxonomy and OQ-5 to ADR-0104. Draft §11 and §16 carry none of this. | Observed | A-2 |
| MD-2 | Candidate-set lifecycle and frozen-at-selection rule. Topic 6 lifecycle Unrealised / Realised-empty / Realised; persistence posture (realised-snapshot first — `runtime_debugger_v1.py:356–456`, `REPLAY_SCHEMA_VERSION`; unrealised persistence deferred until query objects exist; rehydration under changed trust = new execution under current governance); frozen-at-selection with no refresh mid-deterministic-stage (D2 Part II; D5 guardrail). Absent from §7/§13. | Observed (via D2/D5) | A-3 |
| MD-3 | Determinism boundary. Topic 5 §7.1: determinism begins at Selection, not Matching. ADR-0102 already carries the position; the draft omits it. | Observed | A-4 |
| MD-4 | Scheduling ownership reconciliation. Ratified ADR-0102 §17 lists ADR-0104 as owning "Selection, Resolution, Admission, Scheduling, Candidate Sets", and §17A BC-2 assigns "Candidate ordering, Candidate selection, Resolution, Admission, Scheduling" exclusively to ADR-0104 (ADR-0102 L926–951, L973–983). ADR-0103 §14 repeats the same grant (ADR-0103 L1143–1155). Draft §15 defers scheduling with ownership "unresolved" — read against the ratified baseline this is a latent inconsistency, not merely missing traceability. Ownership must be recorded as received, with any scheduling model/policy deferred. | Observed | A-5 |
| MD-5 | Candidate failure model. Topic 5 §12: candidate failure ≠ resolution failure; progression A → Admission Failure → B → C → Success; failure only on Candidate Set Exhaustion (R3 rejected). D2 5.9 records progression Does Not Exist; D3 P20 grades it High. | Observed | A-6 |
| MD-6 | Selection policy layering and precedence. Topic 5 §6.1–§6.3 layers (Scena intent / Governance constrains / Node defaults / Runtime fallback) with exact precedence subject to future review (Topic 5 OQ-1). Draft records candidate ties (OQ-6) but neither the layers nor the precedence question. | Observed | A-7 |
| MD-7 | Admission concern enumeration and ordering. Topic 5 §9 concerns (Reachability, Existence, Resource Availability, Trust, Governance); §9.3 inexpensive-first as illustrative with no mandatory ordering; §9.4 trust/governance checks unnecessary when basic checks fail. Draft §10 omits all three. | Observed | A-8 |
| MD-8 | Stage-model completeness. Discovery is never mentioned, although it opens the canonical pipeline (Topic 5 §2/§3.1: Discovery → Matching → Candidate Set → Selection → Resolution → Runtime Admission → Scheduling → Execution). Freeze/Audit placement relative to the ADR-0096 chain (Selection → Freeze → Audit → Replay → Recovery) is unrecorded. The estate's two admission-like surfaces (EC-6) are unmapped. | Observed / Inferred | A-9 |
| MD-9 | Vocabulary admission. ADR-0099 binding rule 3: new terms enter through their own ADRs. Candidate, Candidate Set, Admission and Outcome are new terms introduced by this ADR; the draft's Resolution must also be related to ADR-0099's Resolution notion (identity-then-validate substrate) to prevent two divergent "Resolution" concepts. §7.1's single "Filtering" box additionally collapses Trait Filtering (ADR-0102) and Resource Filtering (ADR-0103). | Observed / Inferred | A-10 |
| MD-10 | ADR-0103 ownership-grant acceptance. ADR-0103 §13A grants "what enters frozen selection composition is owned by ADR-0104"; §14 grants unrealised/realised sets, rehydration, collection semantics and frozen-selection composition; §14.1 grants pipeline ownership with ADR-0105 retaining trust/consequences; §14.2 grants frozen-selection composition and replay-evidence determination with replay identity owned by ADR-0096. The draft does not explicitly accept these grants. (On the suspected pointer defect: ADR-0103's internal cross-reference convention — L1097 "(§13)", L1109 "(§19, OQ-1)" — indicates L1103's "(§14)" is a self-reference to ADR-0103 §14, not to ADR-0104 §14; no pointer defect is claimed.) | Inferred | A-11 |
| MD-11 | Candidate-set API/semantics posture. Topic 6/D5: Realise / Refresh / Count / Select / Iterate / Aggregate / Map / Transform; All() unordered fan-out; AllInOrder() deterministic ordering (namespace → plugin identity → registry identity → resolved reference); Chord preference runtime-only → existing extension → new syntax; find/map/filter/query not adopted. D2 II.4 concludes the core model is expressible within existing grammar with only runtime machinery new. Draft §7 records no posture. | Observed (via D2/D5) | A-12 |
| MD-12 | Outcome-recording migration. Estate raise-based failure recording (EC-7) versus draft §12 first-class outcomes — the migration implication should be recorded as successor implementation scope. | Observed | A-13 |

---

## 5. Boundary Issues

| # | Finding | Label | Amendment |
|---|---------|-------|-----------|
| B-1 | Boundaries against ADR-0102 (§17), ADR-0103 (§18), ADR-0105 (§14, §19) and ADR-0106 (§3A, §20) are clean: no capability/trait redefinition, no resource redefinition, no trust policy, no query syntax or grammar. Matching ≠ Selection and Filtering ≠ Selection preserved (§6, §7.1, NR-3). No leakage found. | Observed | — |
| B-2 | No identity-resolution mechanism is introduced, consistent with ADR-0100 A5. However, the ADR-0100 relationship itself is unrecorded. | Observed | A-1 |
| B-3 | ADR-0096 composition is clean (§8.3, §13.1–§13.3) with no competing determinism model and no weakening of the freeze chain. | Observed | — |
| B-4 | Boundary-recording gap: the draft never cites ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099 or ADR-0100. Precedent: ADR-0102 §14A and ADR-0103 §13A baseline-relationship sections. | Observed | A-1 |
| B-5 | ADR-0103 §13A/§14/§14.1/§14.2 ownership grants are not explicitly accepted by the draft. Per the cross-reference convention reading (MD-10), no pointer defect is claimed; acceptance is a clarity matter. | Inferred | A-11 |
| B-6 | §7.1's single "Filtering" stage label collapses Trait Filtering (ADR-0102 §11.4) and Resource Filtering (ADR-0103 §13) into one box. Not a boundary breach, but an ambiguity that could later read as ADR-0104 owning a merged filtering concept. | Observed / Inferred | A-10 |

Non-blocking side observation (Observed): ADR-0006's status field reads "Proposed" — legacy labelling predating the programme's status conventions. Baseline treatment of ADR-0006 as ratified is governed by the programme record and the ADR-0101/0102/0103 ratification acts; no action arises for ADR-0104 beyond the A-1 relationship recording.

---

## 6. Recommended Amendments

Ratification-material amendments are required before the ratification package can be prepared. Clarification amendments are additive records. All follow the amendment-cycle precedent (ADR-0101: A-1…A-15; ADR-0102: A-1…A-12; ADR-0103: A-1…A-13).

| ID | Class | Locus | Amendment | Basis |
|----|------|-------|-----------|-------|
| A-1 | **Ratification-material** | New section before §16 (precedent: ADR-0102 §14A, ADR-0103 §13A) | Add a Ratified Baseline Relationship section covering: ADR-0095 four-domain model (candidate production consumes Capability/Trait/Constraint/Identity domains; no collapse — ADR-0095 Decision 4); ADR-0096 (determinism/freeze/replay authoritative; stage composition; recorded tie-break requirement); ADR-0097 (RegistryHub owns no selection/resolution/admission stage — F1–F9; align OQ-1 hub-artefact posture); ADR-0098 (evaluator layering as participation surface; layered binding RC-6); ADR-0099 (new-term admission per binding rule 3; Resolution relationship); ADR-0100 (A5 — no generic identity resolution); ADR-0006 (compatibility consumed at selection/admission, not redefined — compatibility_gate.py:377 surfaces noted as estate reality). | Commission §2; B-2, B-4; EC-5, EC-9 |
| A-2 | **Ratification-material** | §11, §16 | Record the FB-3 disposition: acknowledge ADR-0101 §13.1–§13.4 as binding inputs; carry the Resolved / Fabricated / Deferred / Failed taxonomy into the §12 outcome model; carry the §13.4 constraint that fabricated registry-object identities must not become architecturally indistinguishable from resolved identities; record the estate fallback-synthesis behaviour (`chorais/execution/hub.py:394–405`, `source="runtime_hub_fallback"`) as the FB-3 estate conflict to be resolved by successor implementation, with loud failure preferred per §11.3. | MD-1; D5 ADR-D scope row ("resolution-may-fail (FB-3 disposition)"); EC-3 |
| A-3 | **Ratification-material** | §7, §13 | Add the candidate-set lifecycle (Unrealised / Realised-empty / Realised); add the frozen-at-selection rule (candidate ordering frozen at Selection; refresh never mid-deterministic-stage); add the persistence posture (realised-snapshot persistence first — `runtime_debugger_v1.py:356–456`, `REPLAY_SCHEMA_VERSION` precedent; unrealised persistence deferred until query objects exist; rehydration under changed trust = new execution under current governance). | MD-2; D2 Part II; D5 guardrail; D3 CS row; EC-2, EC-10 |
| A-4 | **Ratification-material** | §8, §13.1 | State explicitly that determinism begins at Selection, not at Matching or Filtering; pre-selection stages produce possibilities and sit outside the ADR-0096 determinism chain. | MD-3; Topic 5 §7.1; D5 guardrail |
| A-5 | **Ratification-material** | §15 | Reconcile scheduling with the ratified baseline: record that Scheduling ownership is received from ADR-0102 §17/§17A BC-2 and ADR-0103 §14; adopt an ownership-accepted / model-and-policy-deferred posture (deferral destination: future governance act or successor concern); retain the Topic 5 §10 definition ("When"; outcomes Execute / Queue / Pause / Backoff / Retry / Federate / Fail; policy-driven; R5 Scheduling = Admission rejected) as received-not-adopted; note the dual-scheduler estate (EC-8) as inventory input. | MD-4; EC-8; commission review objective §12 |
| A-6 | Clarification | §11, §7 | Record: candidate failure ≠ resolution failure; registry-candidate progression (A → Admission Failure → B → C → Success); failure only on Candidate Set Exhaustion; candidate ordering frozen for progression replay. | MD-5; Topic 5 §12 (R3 rejected); D2 5.9; D3 P20 |
| A-7 | Clarification | §8, §23 | Record the selection-policy layering (Scena intent / Governance constrains / Node defaults / Runtime fallback) as received-not-mandated; record precedence as an explicit open question distinct from OQ-6 ties; note the estate lattice (`orchestration_surface.py:8816–8830`) and ECOS-D-1 six-layer drift as inventory inputs. | MD-6; Topic 5 §6.1–§6.3, OQ-1; D2 5.5; D3 P17; EC-5 |
| A-8 | Clarification | §10 | Enumerate admission concerns (Reachability, Existence, Resource Availability, Trust, Governance); record inexpensive-first as illustrative ordering with no mandatory ordering; record that trust/governance checks are unnecessary when basic checks fail. | MD-7; Topic 5 §9, §9.3, §9.4; D2 5.7 |
| A-9 | Clarification | §4/§5/§6/§10 | Stage-model completeness: acknowledge Discovery as the upstream stage of the canonical pipeline; place Freeze/Audit relative to the ADR-0096 chain (Selection → Freeze → Audit → Replay → Recovery); record the estate mapping note that hub evaluator gating (during resolution) and the evaluator-package admissibility engine (before execution) are distinct surfaces that the single Admission stage must not collapse. | MD-8; Topic 5 §2/§3.1; ADR-0096 chain; EC-6 |
| A-10 | Clarification | §5, §7.1, new vocabulary note | Record ADR-0099 rule-3 vocabulary admission (Candidate, Candidate Set, Admission, Outcome enter via ADR-0104); relate this ADR's Resolution to ADR-0099's Resolution substrate to prevent a second Resolution concept; split the §7.1 "Filtering" label into Trait Filtering (ADR-0102 §11.4) and Resource Filtering (ADR-0103 §13). | MD-9; B-6 |
| A-11 | Clarification | §13.3, §20 | Explicitly accept the ADR-0103 ownership grants: frozen-selection composition and replay-evidence determination (§13A, §14.2); unrealised/realised sets, rehydration and collection semantics (§14); pipeline ownership with ADR-0105 retaining trust and governance consequences (§14.1). | MD-10 |
| A-12 | Clarification | §7 | Record the candidate-set API/semantics posture as anticipated or explicitly deferred: Realise / Refresh / Count / Select / Iterate / Aggregate / Map / Transform; All() unordered fan-out; AllInOrder() deterministic ordering (namespace → plugin identity → registry identity → resolved reference); Chord preference ordering (runtime-only → existing extension → new syntax); find/map/filter/query not adopted. Examples remain illustrative (ADR-0102 A-11 precedent). | MD-11; D2 Part II (II.4/II.5); D5 ADR-D scope row |
| A-13 | Clarification | §21 | Consumption-inventory guardrail (ADR-0102 A-10 precedent): successor implementation must inventory existing selection/admission/compatibility/scheduling/outcome surfaces before extending them — precedence lattice (`orchestration_surface.py:8816–8830`), evaluator package and pipeline stop (`execution/evaluators/__init__.py:3`; `pipeline.py:100–135`), hub governance/trust choke (`hub.py:419–433`), compatibility shadow mode (`compatibility_gate.py:377`; `memory/runtime.py:63–68`), dual schedulers (EC-8), replay validation (`validation.py:831`; `replay_harness.py:518–534`), raise-based outcome recording (`orchestration_surface.py:9002–9037`, `9221–9227`). Architectural governance only. | MD-12; EC-1…EC-8, EC-12 |
| A-14 | Clarification | §23 OQ-6 | Link candidate-tie handling to the ADR-0096 binding requirement of a deterministic winner plus recorded tie-break; note the estate precedent (`selection_phase="lexicographic"` with recorded tie-break, `orchestration_surface.py:8976`). | EC-10; ADR-0096 freeze requirements |
| A-15 | Clarification | §11 | Record the received placement leaning for Prerequisites Unsatisfied: ADR-0102 §12 records the Topic 2 leaning towards lowering-time failure with a `Prerequisites Unsatisfied` style error and against late runtime discovery failure, as "input to ADR-0104 and not a decision of this ADR" (ADR-0102 L716); D2 Part II records the near-term estate shape (empty-match → Prerequisites Unsatisfied at the selection/lowering boundary; governance-fatal code). Final placement remains within the OQ-2 taxonomy. | ADR-0102 L712–716; D2 Part II |

Application notes:

- Do not edit ADR-0103 when applying A-11 — the grants are accepted inside ADR-0104.
- Examples and illustrative syntax introduced by the amendments remain illustrative (ADR-0102 A-11 precedent).
- No amendment expands ADR-0104 scope into Resources, Trust, or Query Language; no successor ADR boundaries change.

---

## 7. Ratification Readiness Assessment

**Verdict: PASS WITH AMENDMENTS.**

Reasoning:

1. **Observed:** The core architecture — Candidate / Candidate Set / Selection / Resolution / Admission / Outcome as first-class concepts, with Matching ≠ Selection ≠ Resolution, Admission ≠ Resolution, failures first-class, trust participation-only, and ADR-0096 composed without a competing model — is faithful to Topics 5 and 6 and to the commission (S-1…S-11).
2. **Observed:** No contradiction with any ratified ADR was found. The gaps are unrecorded relationships (A-1), undispositioned routed questions (A-2, A-5), and missing records (A-3, A-4) — all repairable by text amendment without redesign, scope change, or successor-boundary change.
3. **Observed:** Estate conflicts are migration implications for successor implementation. FB-3 (EC-3) is the single genuine estate-vs-intent conflict; A-2 requires the ADR itself to carry the disposition and the ADR-0101 §13.4 constraint, with the estate resolution routed to successor work.
4. **Inferred:** The amendment scale (5 ratification-material + 10 clarification = 15) is within programme precedent (ADR-0101: 15; ADR-0102: 12; ADR-0103: 13).
5. ADR-0104 is **not** ready for ratification-package preparation until the amendment cycle completes and validation confirms the amendments are present.

What would change the verdict: REQUIRES REWORK would be triggered if the amendment cycle revealed a conflict between the candidate-set/frozen-selection model and the ADR-0096 freeze requirements, or if the FB-3 disposition required redesign of the §11/§12 outcome model. Neither is expected on the evidence reviewed.

---

## Annex A — Commission Objective Disposition

| Commission Objective | Disposition | Findings |
|----------------------|-------------|----------|
| §1 Authority Alignment | Faithful to Topics 5/6; missing decisions recorded | S-1…S-11; MD-1…MD-7 |
| §2 Ratified Baseline Alignment | No contradiction; ADR-0101/0102/0103/0096 particular attention clean; baseline-recording gap | B-2, B-3, B-4; A-1 |
| §3 Estate Alignment | Conflicts catalogued with locators; migration implied | EC-1…EC-12 |
| §4 Architectural Boundary Validation | All four successor boundaries clean | B-1 |
| §5 Matching vs Selection | Preserved (§6, NR-3); §7.1 label ambiguity minor | S-8; B-6 |
| §6 Selection vs Resolution | Preserved (§5.3/§5.4, §9.3) | S-9 |
| §7 Filtering vs Selection | Preserved (§6); single-label ambiguity | B-1, B-6 |
| §8 Candidate Set Review | Ownership defined; lifecycle/API/persistence missing | S-8; MD-2, MD-11 |
| §9 Failure Behaviour Review | First-class; FB-3 disposition missing | S-4; MD-1, MD-5; EC-3, EC-7 |
| §10 Admission Review | Distinguished from Selection/Resolution/Trust; concerns and ordering missing; estate dual-surface risk | EC-6; MD-7, MD-8 |
| §11 Determinism & Replay | ADR-0096 composition confirmed; boundary statement and candidate-ordering replay input missing | S-6; MD-2, MD-3; EC-10 |
| §12 Scheduling Review | Explicitly deferred (not silent); ownership must be reconciled with received routing | S-7; MD-4; EC-8 |
| §13 Blast Radius Validation | Consistent with D3 once amendments applied; four hidden couplings identified | §3A |
| §14 Missing Decisions | Twelve recorded | MD-1…MD-12 |
| §15 Ratification Readiness | PASS WITH AMENDMENTS | §7 |

---

## Annex B — Constraints Compliance and Evidence Notes

Constraints compliance (Observed):

- Review only: no draft text rewritten, no replacement sections drafted, no successor ADRs drafted, no implementation planning or work performed, no ratification activity, no README changes, no commits.
- All findings labelled Observed / Inferred / Recommended.
- Evidence-backed: every finding carries a draft §, ratified-ADR, Shared-Understanding, evidence-record, or code locator.

Evidence notes (Observed):

- Topic 5 SU read directly and in full; Topic 6 SU cited via D2 Topic 6 review and D2 Part II, which quote the SU directly.
- "AF-6" and "M-S9" are documentation labels; "M-S9" appears nowhere in the ECOS-D files and "AF-6" nowhere in code — substance cited instead (ECOS-D-5 §12.1.2/§12.3; `validation.py:831`, `replay_harness.py:518–534`).
- FB-3 locators: census and ECOS-E D-records cite `hub.py L395–417`; this review verified the same behaviour at `chorais/execution/hub.py` (`RuntimeRegistryHub.get_entry`, fallback synthesis L394–405). Both citation forms refer to the same code region.
- Verified full paths this session: `chorais/runtime/orchestration_surface.py`, `chorais/execution/hub.py`. Remaining locators are package-relative as recorded by the estate census.
- ADR-0006 status field reads "Proposed" (legacy labelling; non-blocking; see §5 side note).