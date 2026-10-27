# ADR-0103 Draft Review — Resource Architecture

**Review of:** `docs/adr/ADR-0103-resource-architecture.md` (Status: Draft — not ratified, not approved, not implementation authority)
**Review date:** 2026-10-27
**Reviewer:** Current Fugue Executor (read-only evidence review)
**Inputs used:** ADR-0006, ADR-0095–ADR-0102 (ratified baseline); `RESOURCES-AND-EXPOSURE-SHARED-UNDERSTANDING-01.md` (Topic 3 SU); ECOS-E Preparatory Evidence Review D1–D7 (Topic 3 material primary); `PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md`; `ADR-0103-DRAFTING/00-COMMISSION-RECORD.md`; live estate code.
**Constraints honoured:** review only — no ADR rewrite, no replacement sections, no successor drafting, no implementation planning, no implementation work, no status change, no README edit, no commit.

---

## Preconditions Findings

All three preconditions verified before proceeding (Observed):

1. **Draft exists and is readable — PASS.** `docs/adr/ADR-0103-resource-architecture.md` present: 1,016 lines, 11,554 bytes, mtime 2026-10-27 13:34, git state `??` (untracked). Read in full from the working tree.
2. **Draft was manually added — PASS.** The executor's commission-acceptance record of 2026-10-27 (`ADR-0103-DRAFTING/00-COMMISSION-RECORD.md` §2) verified `docs/adr/` contained ADR-0101 and ADR-0102 with **no ADR-0103 file**. The draft appeared after commission acceptance, outside executor sessions — the same manually-supplied pattern recorded in the ADR-0102 draft review preconditions.
3. **Reviewed artefact is the live draft; only one ADR-0103 exists — PASS.** Repo-wide search (`**/ADR-0103*`) returns exactly three hits: the draft, `ADR-0103-DRAFTING/` (this review's phase directory), and the commission record within it. No duplicate or colliding artefact.

Observation (Observed, non-blocking): repository state has improved since the ADR-0102 cycle — `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` and ADR-0102 are now git-tracked (commits `781d0f40`, `8723c479`); `docs/adr/` carries no untracked entries other than this draft. Unrelated untracked artefacts at repo root are out of scope and untouched.

---

# 1. Executive Summary

**Verdict: PASS WITH AMENDMENTS** (see §7).

ADR-0103 faithfully captures the core of the Topic 3 Shared Understanding: Resource as an observed environmental attribute, the Capability ≠ Trait ≠ Resource separation, observation-not-assumption, federation-of-observations-not-assumptions, filtering-not-selection, and freshness/staleness as first-class concerns. Commission coverage is strong: all of CD-1…CD-4, AP-1…AP-7 and AR-1…AR-7 have corresponding ADR content (NR-1…NR-8, §5–§12, RA-1…RA-7), and the boundaries against ADR-0102/0104/0105/0106 are clean, including the pre-anchored ADR-0102 BC-1/NR-3/§16 resource routing, which this ADR consumes exactly as ratified.

Three gaps are ratification-material (Recommended amendments A-1…A-3):

1. **No baseline-relationship section for ADR-0095–ADR-0100.** The draft declares `Depends On: ADR-0095` but never relates Resource to the ratified ADR-0095 four-domain model (Capability / Trait / Constraint / Identity) — and Resource Filtering's "narrows candidate possibilities" (§12.1, §12.4) sits verbally adjacent to the ADR-0095 Constraint domain's ratified role ("constraints narrow and gate"). The ADR-0102 amendment cycle established this as a mandatory section (ADR-0102 §14A precedent).
2. **The Topic 3 RegistryHub-category leaning is silently demoted.** The SU reached shared understanding that Resources *should become a first-class RegistryHub registry category* (SU §4.1, §4.3, §10.1, repeated in the §16 Outcome). The draft reduces this to OQ-1 ("Deferred.") without acknowledging the SU position — the ADR-0102 A-2/PD-1 precedent requires explicit acknowledgement over silent divergence.
3. **The SU's evaluation-topology model is absent.** Local evaluation "Always Just-In-Time" vs federated evaluation "latest advertised observations", with federated resource information = Most Recently Known State — recorded in the SU as shared understanding and "fundamental to federated execution" (SU §7.3, §8.1–8.2, §16). The draft's freshness model (§10) is generic and does not carry this distinction.

The remaining findings (A-4…A-13) are additive estate-alignment and guardrail amendments: the unacknowledged Chord/Scena `resources {}` grammar block (declared requirements, not observed resources), the unattributed `gpu_available` execution-environment gate (X7CP25) that is directionally resource-filter-shaped but violates NR-2's provenance posture if read as a Resource, the SU §11A resolution-pipeline acknowledgement, candidate-language tightening against ADR-0104, and an observation-transport integrity boundary note feeding ADR-0105.

No estate conflict requires architectural redesign. The core model stands.

---

# 2. Strengths

- **Separation triad preserved exactly (Observed).** §5.2/§5.3/§13.1 restate Capability = "What can it do?", Trait = "How does it do it?", Resource = "What environment exists?" verbatim against the commission AP-1 and ADR-0102 §4/§5 model. RA-1/RA-2 reject the collapses. Ownership §6 correctly places Resources with execution environments and not with Capabilities/Traits/Plugin Identity, while permitting reference ("although those concepts may reference them", §6).
- **Observation discipline is normative, not decorative (Observed).** NR-2 ("Resources SHALL originate from observation. … Unobserved state SHALL NOT be represented as observed state"), §7.1's Observed-vs-Assumed contrast, §7.3's three distinct states (Observed/Unknown/Unavailable — "shall not be collapsed"), and RA-7 together deliver commission AP-1 and the SU's "Resources are observed. Resources are not assumed." (SU §6.3).
- **Filtering/selection boundary is explicit four-way (Observed).** §12.3: "Resource Filtering is not Selection. … not Resolution. … not Admission. … not Scheduling. These concerns belong to ADR-0104." §12.4 constrains output to reduced candidate possibilities with no destination choice. NR-6 adds the SHALL-level prohibition. This is a suitably constrained input for ADR-0104.
- **Freshness preserves the trust boundary (Observed).** §10.2 "Freshness does not describe trustworthiness" and §10.3 "A stale Resource remains an observation. A stale Resource does not automatically become invalid" keep ADR-0105 territory clean while satisfying NR-4.
- **Federation posture correct (Observed).** NR-5, §11.2 ("Federation does not create architectural truth. Federation does not imply correctness"), §11.3 (conflicting observations legitimately coexist; resolution of conflicts is a separate concern), §11.4 ownership list (owns Observation Exchange / Visibility; does not own Trust/Selection/Identity). Matches AP-5 and rejects AR-5.
- **Exposure rejection recorded (Observed).** RA-6 ("Interfaces expose Resources. Interfaces are not themselves Resources") captures SU §12 and AP-7 without dragging exposure architecture into scope.
- **Rejections mirror the commission exactly (Observed).** RA-1…RA-7 correspond one-to-one with commission AR-1…AR-7, including the two the commission flagged as estate-relevant (federated-truth and assumption).
- **Open-question discipline (Observed).** §19 defers five genuinely-open items (registry category, freshness thresholds, taxonomy governance, conflict surfacing, provenance relationship) as OQs rather than silently deciding or silently ignoring them — with the A-2 caveat on OQ-1 below.
- **Draft hygiene (Observed).** Header uses `**Blocks:**` (not Precedes) per ratified convention; Status/Date populated; no Filed footer (correct for Draft); §3A explicitly quarantines all examples as illustrative and non-normative (pre-empting the ADR-0102 A-11 finding); grammar is untouched (§16).

---

# 3. Estate Conflicts

Evidence gathered from the live estate this session (Observed unless labelled).

## 3.1 Chord/Scena already has a declared `resources` grammar block — unacknowledged naming collision

- `chord/Chord.g4` `scenaResourcesBlock` (L553–567, per D2 3.1/D4 row 4); `chord/parser/ast.py` `visitScenaResourcesBlock` (L1242–1246) builds `ResourceCategoryAST`; `chord/emitter/common.py` carries a canonical ordered category list `_RESOURCE_CATEGORY_ORDER = [compute, memory, gpu, npu, network, tokens, concurrency, time]` (L72–81) plus free-form `custom.*`; `chord/ir/validator.py` `_validate_scena_known_resource_category` (L1128–1195) enforces per-category entry semantics (compute cores/threads ≥ 1; memory/gpu/npu size patterns; `gpu.capability` must be a string; network bandwidth/latency patterns).
- The draft never mentions this surface. Two distinct concepts now share the word "resource": **declared resource requirements** inside the program (intent: what the Scena claims it needs) vs **observed Resources** (fact: what the environment exhibits, ADR-0103 §5.1). The collision is currently harmless because the Scena block is decorative — nothing consumes it at runtime (D2 3.1 risk (b): "the resources grammar block Exists but is currently decorative … wiring it is the real work") — but successor work wiring that block will collide with ADR-0103 vocabulary unless the distinction is recorded.
- Grammar ownership is not threatened (ADR-0106 owns it; draft §16 correctly defines no syntax), but ADR-0103 should record the declared-vs-observed distinction explicitly (Recommended amendment A-6).

## 3.2 Execution-environment resource gating exists without observation provenance

- `chorais/execution/evaluators/compatibility.py` L227–239 (X7CP25, BLOCK): `step.get("requires_gpu")` gated against `execution_env.get("gpu_available", False)`; L241–254 (X7CP26, BLOCK): `required_execution_context_capabilities` against `execution_env.get("capabilities")`. Test evidence: `tests/unit/test_compatibility_evaluator_x82g.py` L100–102, L206–208 (`execution_environment={"gpu_available": False, "capabilities": ["network","cpu"]}`).
- This is directionally the Resource Filtering shape (requirement vs environment attribute → exclusion), and the draft's §12 model covers the pattern cleanly. The conflict is provenance: `gpu_available` is an unattributed boolean in a mapping — no observation source, no observation time, no freshness. Read as a Resource, it violates NR-2/NR-3; the estate today has no way to satisfy NR-3 attribution for it.
- Also of note: X7CP22–X7CP24 gate streaming/multi-turn-memory/pipe-type against provider/persona/pipe capabilities — capability-domain surfaces (ADR-0102), not resource surfaces; ADR-0103 correctly does not absorb them.
- No redesign required: the draft should acknowledge this surface and record a migration posture (Recommended amendment A-7), plus the ADR-0102-A-10-style consumption-inventory guardrail for successor implementation work.

## 3.3 No resource observation machinery exists — NR-2/NR-3 are currently unsatisfiable in the estate

- Negative evidence (Observed, this session): repo-wide grep for `free_vram|hasCmd|endpoint_reachable|core_count|free_memory|free_space` → **zero matches**. No collector, schema, or runtime reader of environment metrics exists (D2 3.4/3.5 concurs: "Does Not Exist … no command-probe or reachability-probe machinery").
- `gpu`/`vram`/`cpu_count` hits exist only in Chord grammar/validation/tests (the declared block) — reinforcing §3.1: the estate's only "resource" vocabulary is declarative, not observational.
- This is expected for a foundation ADR (D3 P9 rates collectors as net-new build, FED **H**) and §17 Negative ("Introduces Observation Requirements … for future implementation work") acknowledges it. Recorded here so ratification readers do not mistake NR-2 for a description of current behaviour (Inferred).

## 3.4 Federation today syncs registry objects, not observations — transport posture hazard

- `chorais/runtime/distributed_registry_sync_engine.py` L184–224 runs `verify_signatures=False` (Inherited; D2 3.6, D3 P10). There is no observation plane; the closest estate adjacencies to observation federation are cache-invalidation hooks (`runtime_cache.py` `invalidate_for_federated_context` L219–232; `hub.py` `invalidate_evaluator_cache_for_federated_change` L938–942 — the natural freshness-invalidation mechanism per D3 P10).
- The draft's §11 defines observation exchange/visibility but is silent on transport integrity. Since observations are designed to feed later trust-relevant decisions (SU §11A; D3 P10: "observations feed trust"), observation federation must not inherit the sync engine's verification-disabled posture. This belongs to ADR-0105, but ADR-0103 should record the boundary so the hazard is not inherited silently (Recommended amendment A-10).

## 3.5 Node metadata surfaces partially align; freshness adjacency exists only as node liveness

- `chorais/runtime/distributed_routing.py` `RouteNode` (L70–98): node advertising with `capabilities`, `discovered_at`/`heartbeat_at` ISO timestamps — the closest estate freshness indicators, but they express **node liveness**, not resource-observation freshness. `RouteNode.composite_score` (L126–140) mixes capability (30%), trust (25%), governance (20%), posture (15%), reliability (10%) into a selection-adjacent routing score — the estate already blends the dimensions the ADR series separates; ADR-0103 correctly does not touch this (it is ADR-0104/ADR-0095 territory), but it is the concrete reason the A-12 determinism clause matters.
- `chorais/execution/mesh_propagation.py` `MeshNode` (L66–93): capabilities + version requirement, no observation timestamps. `chorais/cluster/registry.py` `ClusterCapabilities`/`ClusterMetadataExtension` (L27–58): runtime payload metadata with `metadata: dict` free-form fields — a plausible future carrier but no resource semantics today.
- `chorais/governance/dashboard.py` L171–176 reports `heartbeat_freshness: "< 5 seconds"` as a **hardcoded string** — cosmetic, not a freshness mechanism (Observed; useful as evidence that no freshness evaluation exists).
- Incidental `stale`/`freshness` hits (replay-seal warning X7R80; cache-coherence drift TTL/mtime checks in `runtime/drift_detection.py`/`distributed_consistency.py`; rate-limiter singleton) are integrity/cache-domain, not resource-domain — no conflict with the draft (Observed).

**Net estate assessment (Inferred):** no conflict requires the draft's architecture to change. The conflicts are vocabulary (§3.1), provenance (§3.2), and posture (§3.4) — all addressable by acknowledgement amendments, consistent with how the ADR-0101/0102 cycles handled estate seams.

---

# 4. Missing Decisions

## 4.1 Authority-alignment gaps (Topic 3 SU)

- **MD-1 (Observed gap; ratification-material).** No baseline-relationship section for ADR-0095–ADR-0100. ADR-0095 ratified four domains held distinct under VT-4 — capabilities ("interpreted by evaluators plus domain selection"), traits ("interpreted by the trust, precedence, federation, and lifecycle evaluators"), **constraints ("narrow and gate")**, identity ("addresses and freezes"). The draft's Resource Filtering "narrows candidate possibilities" (§12.1, §12.4) uses the Constraint domain's verb without relating itself to it. ADR-0102's accepted amendment A-1 established the mandatory pattern (ADR-0102 §14A "Relationship To ADR-0095 Through ADR-0100"). ADR-0103 must state: Resource as a new distinct dimension (not a fifth collapse of Constraint), the exact relationship of Resource Filtering to the Constraint domain and to ADR-0102 Capability Matching, the relationship to ADR-0096 determinism, ADR-0097 RegistryHub role, ADR-0098 participation, and ADR-0099 vocabulary (Resource is a **new** vocabulary addition — ADR-0099's canonical definitions #8 Capability/#9 Trait/#10 Constraint are untouched).
- **MD-2 (Observed gap; ratification-material).** SU §4.1/§4.3/§10.1/§16 hold shared understanding that Resources **should become a first-class RegistryHub registry category** (with Identity/Version/Namespace/Governance/Trust/Provenance via existing RegistryHub mechanisms, SU §4.2). The draft carries only OQ-1 "Deferred." — a silent demotion of a recorded SU leaning. Estate concurs the category does not exist (no RESOURCE member in `RegistryCategory`, `canonical_registry_contract.py` L39–50, per D2 3.2), so deferral may well be right — but per the ADR-0102 A-2/PD-1 precedent the SU position must be explicitly acknowledged and the deferral given a recorded rationale and destination.
- **MD-3 (Observed gap; ratification-material).** The SU evaluation-topology model is absent: local evaluation "Always Just-In-Time" (SU §8.1); federated evaluation "Use latest advertised observations" (SU §8.2); federated resource information = "Most Recently Known State rather than Guaranteed Current State", "considered fundamental to federated execution" (SU §7.3); staleness an expected property of a distributed mesh. §10's age-based freshness is a fair refinement of commission AP-4's Current/Recent/Unknown/Unavailable posture, but refinements of SU positions must be recorded as refinements, not silently substituted.
- **MD-4 (Observed gap).** Definition narrowing: SU §3.1 defines a resource as "A measurable, observable, **or externally reachable** thing", with external examples (RabbitMQ, Qdrant Endpoint, AWS Account, S3 Bucket, ImageMagick). Draft §5.1 "an observed characteristic of an execution environment" is environment-anchored; §8.2's Reachability/Runtime Availability categories only partially cover the externally-reachable class. Whether external endpoints/services/accounts are in-scope Resources should be stated, not implied.
- **MD-5 (Observed gap).** Measurement/availability surface duality: the SU's core determination is that "Resources expose: Measurement Surfaces and/or Availability Surfaces" (SU §2, §6.1–6.2; commission AP-6). The draft has Observation (§7) and Availability (§9) as concepts but never establishes the two-surface framing.
- **MD-6 (Observed gap).** SU §11A resolution trust hooks: the SU requires the plugin architecture to establish the participation surface for Trust/Governance/Admissibility evaluation in the future resolution pipeline (Query → Candidate Set → Trust → Governance → Outcome). The draft keeps filtering upstream of all evaluation (correctly) but never acknowledges §11A or states that filtering output is an input to that pipeline.
- **MD-7 (Observed gap, minor).** SU §11.1/§11.2: resource-sensitive registry objects vs plugins, and object-level runtime states (Available/Busy/Paused/Waiting/Backoff/Unavailable) explicitly deferred. The draft's §9.2 availability states are resource-observation states; without a guardrail note, successor work could conflate the two vocabularies.
- **MD-8 (Observed gap, minor).** SU §15 OQs not carried: OQ-1 (observations as first-class artefacts vs node-owned transient measurements) is distinct from draft OQ-5 (provenance relationship) and unrecorded; OQ-3 (what resource information is safe to expose across trust boundaries) is unrecorded; OQ-2 (federation freshness guarantees) is partially covered by draft OQ-2 (threshold governance).
- **MD-9 (Observed, acceptable).** Commission AQ-9 ("What observations are authoritative?") is only lightly answered: NR-3 makes observations source-attributable (SHOULD) and §11.3 deflects conflict resolution to a separate concern. Adequate for a foundation ADR, but the authority question is left implicit — a sentence in §7 or an OQ would close it cleanly.

## 4.2 Estate-derived gaps

- **MD-10 (Observed).** Chord/Scena declared `resources` block unacknowledged (§3.1 above) — declared-requirements vs observed-Resources distinction must be recorded to protect both the ADR-0106 grammar boundary and future wiring work.
- **MD-11 (Observed).** Estate resource-shaped gating (X7CP25/X7CP26) unacknowledged (§3.2 above) — migration posture unstated.
- **MD-12 (Inferred).** Determinism clause absent: D3 cross-cutting observation #4 recommends every ADR in this set carry an explicit "what enters the frozen selection" statement. §20's "participate only as observed inputs into future decision-making processes" is close but does not name the frozen-selection composition (ADR-0104 + ADR-0096 replay-evidence territory). With `RouteNode.composite_score` already blending dimensions in the estate, the explicit clause is cheap insurance.

---

# 5. Boundary Issues

All four commissioned boundaries validate clean (Observed); one seam needs tightening.

- **ADR-0102 — clean.** §13/§13.1 consume Capability/Trait/Capability Dependencies/Capability Matching without redefinition; §13.1 restates the triad exactly. ADR-0102's pre-anchored routing is honoured point-for-point: header `Blocks: ADR-0103…`; §4 ("Resources remain a separate dimension governed by ADR-0103"); §4A NR-3; §5.3 + BC-1 ("Probing or observing whether a resource exists is Resource Observation and remains owned by ADR-0103"); §16; §17A BC-1; §21 RA-9. Draft §7/§10 observe and age resources without touching capability probing. ADR-0102 §16's anticipation ("matching may eventually consume Resource information") is compatible with draft §12/§14.
- **ADR-0104 — clean, one seam.** §12.3's four-way negation and §14's ownership split are correct; Candidate Sets are assigned to ADR-0104. The seam: §12.1/§12.4 say filtering "narrows candidate possibilities" / "produces reduced candidate possibilities" without stating that candidate-set semantics are ADR-0104-owned. Read alone, ADR-0103 could be misread as defining a candidate concept. Tighten the language (Recommended amendment A-9).
- **ADR-0105 — clean.** NR-8, §11.4, §15 keep trust/integrity/governance-consequences out; §10.2's "freshness does not describe trustworthiness" is a well-placed second guard. Missing only the transport-integrity boundary note (A-10).
- **ADR-0106 — clean.** §16 introduces no syntax; §3A quarantines examples. The Scena `resources` block (estate) must not be claimed by either side — the A-6 distinction resolves this before it becomes a dispute.
- **ADR-0100 — clean.** NR-7 and RA-3 keep resources out of identity; no resolution mechanism is introduced (A5 honoured).
- **ADR-0006 — clean.** No compatibility claims anywhere; the SU's RegistryHub-versioning position (SU §10.3) is deferred consistently with OQ-1.
- **Header conventions — clean.** `**Blocks:**` convention, Depends On 0006–0102, Draft status, no Filed footer.

---

# 6. Recommended Amendments

Mandatory amendments are ratification-material; clarification amendments are additive and follow the accepted ADR-0102 A-3…A-12 pattern. None require architectural redesign.

## Mandatory

- **A-1 — Baseline relationship section.** Add a section (ADR-0102 §14A precedent) explicitly acknowledging the ADR-0095 ratified four-domain model (Capability / Trait / Constraint / Identity) and stating ADR-0103's posture: Resource is a distinct environmental dimension; Resource Filtering's narrowing is candidate reduction and is not the ADR-0095 Constraint domain's "narrow and gate" role, nor ADR-0102 Capability Matching; relationships to ADR-0096 (no frozen-selection composition), ADR-0097 (RegistryHub role; OQ-1 deferral), ADR-0098 (participation), and ADR-0099 (Resource as a new vocabulary addition; #8/#9/#10 untouched) recorded. Closes MD-1.
- **A-2 — Registry-category leaning acknowledgement.** Explicitly acknowledge the Topic 3 shared understanding that Resources should become a first-class RegistryHub registry category (SU §4.1/§4.3/§10.1/§16) and record OQ-1's deferral as a decision with rationale and destination (successor ADR / implementation work), noting the estate negative (no RESOURCE category member today). Explicit acknowledgement over silent divergence (ADR-0102 A-2 precedent). Closes MD-2.
- **A-3 — Evaluation-topology model.** Add the SU §8 evaluation model as architecture: local evaluation Just-In-Time wherever possible; federated evaluation consumes latest advertised observations; federated resource information is Most Recently Known State, never Guaranteed Current State; staleness is an expected property of distributed meshes. Map the model explicitly against commission AP-4's Current/Recent/Unknown/Unavailable posture (record the age-based refinement rather than silently substituting it). Closes MD-3.

## Accepted clarifications

- **A-4 — Externally-reachable resource class.** Acknowledge SU §3.1's "measurable, observable, or externally reachable thing" and §3.2's external examples; state whether external endpoints/services/accounts are in-scope Resources (recommended: yes, as observation subjects — reachability/capacity observations — keeping NR-2 intact for the class). Closes MD-4.
- **A-5 — Surface duality.** State that Resources expose Measurement Surfaces and/or Availability Surfaces (SU §2/§6), and that observation surfaces and availability surfaces are separate concerns (commission AP-6). Closes MD-5.
- **A-6 — Declared vs observed distinction.** Record that Chord/Scena already contains a declared `resources` grammar block (canonical categories compute/memory/gpu/npu/network/tokens/concurrency/time + `custom.*`; currently unwired at runtime) representing **declared requirements**, distinct from ADR-0103 **observed Resources**; grammar ownership remains ADR-0106; runtime consumption of declared resources is successor work. Closes MD-10.
- **A-7 — Estate gating acknowledgement + inventory guardrail.** Acknowledge `execution/evaluators/compatibility.py` X7CP25/X7CP26 as requirement-vs-environment gates aligned directionally with Resource Filtering but lacking observation provenance; record migration posture (future environment attributes feeding such gates become observed Resources with source/time attribution, or remain explicitly non-Resource compatibility inputs); add the ADR-0102-A-10-style guardrail that successor implementation work inventories existing environment-attribute surfaces before extending them. Closes MD-11.
- **A-8 — Resolution-pipeline acknowledgement.** Record that Resource Filtering output is an input to the future resolution pipeline (SU §11A: Query → Candidate Set → Trust → Governance → Outcome) and that trust/governance/admissibility evaluation ownership remains ADR-0104/ADR-0105; the SU's "Plugin Architecture should establish the surface" is satisfied by the filtering output and the candidate-set seam, not by resolution hooks defined here. Closes MD-6.
- **A-9 — Candidate-language tightening.** State in §12 that filtering consumes/reduces candidates whose set semantics are ADR-0104-owned; "candidate possibilities" shall not be read as ADR-0103 defining candidate sets. Closes the §5 seam.
- **A-10 — Observation-transport integrity boundary.** Record that Resource Federation owns observation exchange/visibility but not transport integrity, which remains ADR-0105; note the estate hazard that the registry-object sync engine's `verify_signatures=False` posture must not be inherited by observation federation (D2 3.6/D3 P10); add SU OQ-3 (cross-trust-boundary exposure of resource information) as an ADR-0103 OQ. Closes MD-8 (partially) and the §3.4 seam.
- **A-11 — Runtime-state guardrail.** Record that resource-observation availability states (§9.2) are distinct from resource-sensitive-registry-object runtime states (Available/Busy/Paused/Waiting/Backoff/Unavailable), whose management remains deferred (SU §11.2, Topic 5). Closes MD-7.
- **A-12 — Determinism clause.** Add an explicit statement that Resource observations participate only as observed inputs; what enters frozen selection composition and replay evidence remains owned by ADR-0104 with ADR-0096 byte-identity (D3 cross-cutting #4). Closes MD-12.
- **A-13 — Additional OQs.** Record SU OQ-1 (observations as first-class artefacts vs node-owned transient measurements) as an ADR-0103 OQ; relate SU OQ-2 (federation freshness guarantees) to draft OQ-2; optionally close AQ-9 with an explicit OQ or sentence on observation authority (§7/§11.3). Closes MD-8 (remainder) and MD-9.

---

# 7. Ratification Readiness Assessment

**Verdict: PASS WITH AMENDMENTS.**

Rationale (Observed/Inferred):

- The core architecture — Resource as observed environmental attribute, the Capability/Trait/Resource triad, observation-not-assumption, observation-federation, freshness/staleness, filtering-not-selection — faithfully captures the Topic 3 Shared Understanding and the commission's CD/AP/AR structure. All ten commission architectural questions are addressed (AQ-9 lightly — handled by A-13).
- Boundaries against ADR-0102 (including the pre-anchored BC-1/NR-3/§16 routing), ADR-0104, ADR-0105, ADR-0106, ADR-0100, and ADR-0006 are clean; no boundary leakage found; header conventions correct.
- Estate conflicts exist but none requires redesign: they are vocabulary (Scena resources block), provenance (unattributed `gpu_available` gating), and posture (federation transport integrity) — all resolvable through acknowledgement amendments A-6/A-7/A-10, mirroring how the ADR-0101/0102 cycles resolved estate seams.
- The three ratification-material gaps (A-1 baseline relationship, A-2 SU-leaning acknowledgement, A-3 evaluation topology) are traceability and alignment amendments, not architectural changes; each has direct precedent in the accepted ADR-0102 amendment package.

Upon application of A-1…A-13 (mandatory A-1…A-3), the ADR should proceed through the established amendment-review → ratification-package pipeline without rework.

---

*Review artefact only. No ADR text modified. No status change. No commit performed.*