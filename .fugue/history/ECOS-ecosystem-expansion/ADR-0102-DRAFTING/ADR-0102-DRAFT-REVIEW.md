# ADR-0102 Draft Review

**Subject:** `docs/adr/ADR-0102-capability-trait-architecture.md` (1114 lines, Status: Draft, Date 2026-10-27)
**Commission:** Authority chat direction — ADR-0102 Draft Review (no AD- disposition ID minted; gap recorded per established handling)
**Date:** 2026-10-27
**Executor:** Current Fugue Executor
**Constraints honoured:** review only — no ADR text rewritten, no replacement sections drafted, no successor ADRs drafted, no implementation planning, no implementation work
**Primary comparison basis:** `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/CAPABILITY-VOCABULARY-AND-DEPENDENCIES-SHARED-UNDERSTANDING-01.md` (942 lines, Topic 2 Shared Understanding)

---

## Preconditions Findings

Recorded before proceeding, per commission mandate. All four conditions **satisfied** (Observed).

1. **Draft exists and is readable** — 1114 lines / 14,983 bytes; header verified (`# ADR-0102 · Capability & Trait Architecture`; Status: Draft; Date: 2026-10-27; Depends On ADR-0006, ADR-0095–0100, ADR-0101; Precedes ADR-0103–0106). **PASS**
2. **Draft was manually added** — the executor's 2026-10-27 commission-acceptance listing of `docs/adr/` did not contain ADR-0102; the file now exists untracked (`?? docs/adr/ADR-0102-capability-trait-architecture.md`), mtime Oct 27 12:11 — added between commission acceptance and this review, outside executor sessions. **PASS**
3. **Reviewed artefact is the live draft** — single untracked file at the commissioned path; the review was performed against the live working-tree copy. **PASS**
4. **Only one ADR-0102 exists** — repo-wide `**/ADR-0102*` returns exactly three paths: the phase directory, the commission record within it, and the single draft. No duplicate or numbering collision. (Precedent note: `docs/adr/` contains a historical ADR-0064 double-file; ADR-0102 is clean.) **PASS**

Observations: an unrelated untracked artefact `docs/adr/image.png` exists (not review scope); the draft uses `**Precedes:**` where ADR-0101's convention is `**Blocks:**` (cosmetic — folded into A-11).

---

## 1. Executive Summary

**Verdict: PASS WITH AMENDMENTS.**

ADR-0102 faithfully captures the core of the Topic 2 Shared Understanding: the Capability/Trait/Resource separation, the capability-preferred dependency model, and the formal Matching-vs-Selection/Resolution/Admission split are all present, normatively expressed (NR-1…NR-8), and guarded by an explicit rejection set (RA-1…RA-9) and boundary set (BC-1…BC-4). No commissioned-scope violation was found.

Three ratification-material findings require amendment before ratification:

1. **Unacknowledged relationship to the ratified four-domain model (B-1).** ADR-0095 (Decision 5) binds Capability, Trait, Constraint, and Identity as *canonical definitions carried into ADR-0099*; ADR-0095 (Decision 4) reserves any merge/rename/re-scope of those domains to "an authority act expressed in its own ADR." ADR-0102 redefines Trait's canonical question ("How does it do it?" vs ADR-0095's "What properties does this thing possess?"), never mentions the Constraint domain, and cites ADR-0095–0099 **only in the Depends On header** (grep-verified: zero body references; ADR-0100 appears exactly once, at RA-5). The draft never declares whether it is exercising ADR-0095's dedicated-ADR clause.
2. **Unacknowledged divergence from PD-1 (B-2).** SU §16 superseded its OQ-1 with **PD-1**: "Capabilities are expected to become a dedicated RegistryHub registry category… Final ratification remains an ADR concern." Draft §8 states flatly "Capabilities themselves are not Registry Objects" — reading as a silent rejection of the recorded authority direction — while the draft's own OQ-1 re-asks the question PD-1 already directed, without citing PD-1.
3. **ADR-0068 undispositioned (M-6).** The ECOS-E blast-radius review (D3, P5/P7 hidden coupling) records that ADR-0068 (Provider Capability Catalogue — Proposed, docs-layer) "must be dispositioned (consume/supersede) by ADR-B or a second capability register will proliferate." ADR-0102 never mentions ADR-0068.

None of the three requires architectural redesign; all are additive or clarifying amendments (§6). Estate alignment is strong at the architecture level but records substantial successor-migration work (§3) — including that the estate contains **no trait implementation at all** and **no manifest capability/dependency fields** (negative findings, grep-verified).

### Authority Alignment Summary (Topic 2 Shared Understanding)

| SU Topic 2 section | Draft treatment | Status |
|---|---|---|
| §2 Core Determination (Capability+Trait+Resource, no collapse) | §4, §4A NR-1..3, §6 | Faithful |
| §3 Capability definition (behavioural contract, multi-implementation) | §5.1, NR-1, NR-5 | Faithful |
| §3.2 Capabilities are not resolution | NR-6, §11.2–11.3, RA-3, RA-8 | Faithful |
| §4 Trait definition (qualifier; filters during matching) | §5.2, §9 | Partial — "used as filters during matching" not carried into §11 (M-1) |
| §4.2 Strong/weak traits (no final position) | OQ-6 | Faithful (deferred as SU did) |
| §5 Resource definition (deferred to Topic 3) | §5.3, §16, BC-1, RA-9 | Faithful |
| §6.1 Capabilities as candidates for dedicated registry object type (leaning, superseded by PD-1) | §8 + OQ-1 | **Divergent presentation** — PD-1 not acknowledged (B-2) |
| §6.2 Vocabulary control (not uncontrolled free-form strings) | §7.2 (non-normative) + OQ-3/OQ-4 | Partial (M-5) |
| §7.1 Capabilities belong primarily to Registry Objects; plugin-level advertisement hydrated | §7.3, §8, §13 | Faithful |
| §8.1/8.2 Unified query model; capability match → trait filter → candidate set | §11 (capability-only) | Missing (M-1) |
| §9 Matching vs Selection vs Resolution | §11.3, §12, §17 | Faithful |
| §11 Dependency ownership leaning (Registry Objects) | absent | Missing (M-2) |
| §12 No-candidate behaviour (lowering failure leaning) | absent | Missing (M-3) |
| §13 Capability versions (leaning, unresolved) | absent | Missing (M-4) |
| §14 Capability Engine concept (not adopted) | absent | Acceptable; record disposition recommended (M-7) |
| §15 Rejected positions R1–R4 | RA-1…RA-5, RA-6…RA-9 | Faithful and extended |

---

## 2. Strengths

All Observed.

- **S-1 — Separation model.** Capability ("What can it do?") / Trait ("How does it do it?") / Resource ("What environment exists?") preserved as distinct dimensions (NR-1..3, §5, §6, §23), matching AP-1 and SU §2. No collapse language anywhere in the draft.
- **S-2 — Normative spine.** NR-1…NR-8 use binding SHALL/SHOULD language and are individually testable at review time (e.g., NR-6's three prohibitions; NR-8's compatibility-ownership reservation).
- **S-3 — Matching/selection boundary drawn formally.** Requirement → Matching → Candidate Production (§11.3, §12) is explicitly separated from Selection → Resolution → Admission → Execution (§11.3, §17, BC-2); the candidate-set handoff to ADR-0104 is named ("Candidate Sets remain governed by ADR-0104", §12). RA-3 and RA-8 foreclose leakage.
- **S-4 — Rejection set exceeds commission.** RA-1…RA-5 map to commission AR-1…AR-5; RA-6 (capability identity ≠ plugin identity) and RA-7 (ownership ≠ identity) add CD-2-consistent identity separations; RA-5 cites ADR-0100, whose Amendment A5 reads: "This ADR does not define a generic Trait→Identity resolution mechanism. No such mechanism is ratified by this decision." (Observed, ADR-0100 Future Concerns #4) — the draft's matching-does-not-resolve posture (NR-6) + §10.3 (satisfaction ≠ selection) honour both ADR-0100 A5 and CD-4's "equivalent indirect identity resolution mechanism" extension.
- **S-5 — Open questions capture SU unknowns.** OQ-1/OQ-2 (registry categories), OQ-3/OQ-4 (governance/namespaces ≈ SU §6.2), OQ-5 (algorithms), OQ-6 (strong/weak traits = SU §4.2's "no final position").
- **S-6 — Compatibility ownership preserved.** NR-8 + §14 mirror the ADR-0101 Clar-1 pattern: ADR-0101 defines identity, ADR-0006 defines compatibility; §14's compatibility gloss is descriptive, not a compatibility model.
- **S-7 — Consumption principle with an escape valve.** §13.3 "Consumption Principle" prefers extending existing enforcement surfaces, requires explicit architectural justification for parallel subsystems, and uses SHOULD (implementation-guiding, not architecture-precluding) — faithful to AP-5.
- **S-8 — Explicit boundary constraints.** BC-1…BC-4 match the commission §5 mapping exactly and are restated positively (§16–§19).

---

## 3. Estate Conflicts

All Observed. All are **successor-migration class** (ECOS-E implementation work), not ratification blockers — consistent with the ADR-0101 C-set posture. They inform amendments A-7/A-10/A-12.

- **C-1 — Manifests carry no capability/dependency fields.** `PluginManifest`/`PluginMetadata` (`chorais/chorais/web/plugins/schema.py:102–137, 168–198`) hold only name/version/description/roles/ui/live/deprecated; `PluginMetadataService.dependency_graph` is an explicit stub ("For future use", `web/plugins/metadata.py:53`); no plugin manifest files exist anywhere in the repo. The draft's manifest→capability-declaration→hydration chain (§7.3, §8, §13) is substrate-less today. NR-4's "or equivalent future registration mechanisms" hedge partially mitigates.
- **C-2 — Capability data reaches registries via code payloads, not declarations.** `execution/discovery.py` reads `payload["capabilities"]` for pipes (:606–608) and scena (:669–671) with dedicated coercers (:2885–2899, :3034–3050) and `with_*_capabilities` builder methods (:913–966, :1252–1258). Registration reality is builder-first.
- **C-3 — Capability vocabulary fragmentation.** At least six gating spellings coexist: `required_tool_capabilities` (admissibility `runtime/admissibility.py:452–454, 1668–1670` — producers are test fixtures only), `required/provided_capabilities` (evaluator `execution/evaluators/compatibility.py:93–106`), `capabilities_required` (C.23 governance metadata, `runtime/orchestration_surface.py`), `required_capability_class`/`read/write_capability_class` (C.29/memory, `orchestration_surface.py:26648–26700, 25611–25613`), `required_provider_capabilities` (`runtime/orchestration/identity_governance.py:839`), persona-IR `required_capabilities` (`routing/persona_routing.py:49`). Two capability-ID conventions coexist: dotted verbs (`llm.generate`, `http.fetch` — `runtime/provider_binding_v1.py:9–25`) vs `capability.*`-prefixed IDs (catalogue schema, C.23). The draft's kebab-case examples (`vector-storage`) risk becoming a third convention.
- **C-4 — Capability shape fragmentation.** `ProviderCapabilities` is defined three times with different shapes (`providers/registry.py:29–33` alias; `runtime/provider_adapter.py:16–23`; `providers/version_negotiation.py:77–89`), plus `ProviderCapability` (`providers/governance_models.py:41–54`), `CapabilityDeclaration` (`x10/providers/schema.py:13–50`), `CapabilityCanonical` (`orchestration_surface.py:14637–14668`), `NodeCapability` (`web/mesh/models.py:63–70`), and a `ProviderAdapter.capabilities() -> list[str]` protocol (`runtime/runtime_classes.py:645–655`).
- **C-5 — The trait dimension is entirely greenfield.** Case-insensitive grep for "trait" across `chorais/chorais/` returns **zero** matches. Trait-shaped data is stored under capability names: `PersonaCapabilityDeclaration` carries `decision_styles`/`tool_affinities`/`interaction_modes` (`x10/personas/schema.py:13–47`) — the clearest capability/trait conflation in the estate — and hub scena-subject construction hardcodes `persona_capabilities=["multi_turn_memory"]` (`execution/hub.py:1020–1041`). ADR-0102's Trait architecture has no implementation substrate and must not inherit these conflations.
- **C-6 — The principal admissibility enforcement surface is test-only.** `ProviderCapabilityEnvelope`/`RuntimeGovernanceEnvelope` machinery (`runtime/admissibility.py:63–93, 147–169`) is constructed **only** in test fixtures (`tests/runtime/fixtures_x58/canonical_runtime_governance_fixtures.py:21–80`; `tests/runtime_validation/fixtures/runtime_governance_x588.py`); package code only audits/serialises it (`cli/runtime_cli.py:38–44`; replay/provenance modules). `runtime/governance_defaults.py` contains zero capability content. §13.3's "extend existing mechanisms" could accidentally extend machinery that never runs in production.
- **C-7 — Existing enforcement is partially vacuous or silently degrading.** The scena envelope sets `required_capabilities == provided_capabilities` (`execution/scena/execution_envelope.py:577–578`), making the evaluator's required⊆provided check tautological for every scena envelope; persona routing silently drops the capability intersection when empty (`routing/persona_routing.py:96–97`); the memory write gate defaults `supports_write` to True when absent (`memory/write_pipeline.py:216–224`); legacy shims and CLI backends hand out empty capability objects (`execution/compat/provider_registry_shim.py:91–93, 156–158, 189–191, 230–232, 273–275`; `cli/exec_scena.py:47–49`).
- **C-8 — Hardcoded capability literals.** `_TOOL_CAPABILITY_IDS` (`runtime/provider_binding_v1.py:9–25`); provider-adapter registry entries (`runtime/provider_backed_tools.py:678–703`); hub `_build_scena_subject` (`execution/hub.py:1020–1041`); seven provider backends constructing `ProviderBackendCapabilities(...)` inline (`providers/lmstudio_llm.py:21–32`, `ollama_llm.py:28–38`, `ollama_embeddings.py:22–32`, `openai_llm.py:21–31`, `openai_embeddings.py:22–32`, `vllm_llm.py:21–31`, `mock_provider.py:38–46`); release-manifest example data (`runtime/release_manifest.py:656–657`); C.23 semantics builder hardcoding every enforcement flag to True (`orchestration_surface.py:15188–15210`).

---

## 4. Missing Decisions

- **M-1 — Trait participation in matching (Observed gap; SU §4.1, §8.1–8.2, §17).** SU records traits as "expected to be used as filters during matching" and a unified query direction ("Capability + Trait + Resource = Unified Query Surface", SU §17) with the pipeline Capability Match → Trait Filter → Candidate Set (SU §8.2). Draft §11 defines capability-requirement matching only; whether trait filtering is a matching stage owned by ADR-0102 (syntax deferred to ADR-0106) or belongs to candidate production (ADR-0104) is undecided and unrecorded. Needed for ADR-0104's candidate-production work.
- **M-2 — Dependency declaration location (Observed gap; SU §11, OQ-3).** SU leaning: "Capabilities belong to Registry Objects. Dependencies therefore likely belong to Registry Objects" — unresolved. Draft §10 defines capability dependencies but never states where dependency declarations live. Not even an OQ exists.
- **M-3 — Zero-candidate / unsatisfied-dependency behaviour (Observed gap; SU §12).** SU leaning: no candidates → Scena Lowering Failure with a "Prerequisites Unsatisfied"-style error, explicitly rejecting late runtime discovery failure. Draft is silent. Requires at minimum an explicit deferral of satisfaction-outcome ownership to ADR-0104 — mirroring ADR-0101 §13.3's outcome-taxonomy posture.
- **M-4 — Capability versioning (Observed gap; SU §13).** SU leaning records `vector-storage@1.0` style versioning and holds capability versioning "conceptually different from plugin versioning," requiring further ADR discussion. Draft is silent; its interaction with ADR-0006 (compatibility owner) and ADR-0101 (version-as-identity) is unrecorded.
- **M-5 — Vocabulary control normativity (Observed gap; SU §6.2, R4).** SU: capability names "should not become uncontrolled free-form strings"; core + extensible direction. Draft §7.2 says capabilities "should be stable across implementations" — non-normative — and OQ-3/OQ-4 defer governance/namespaces without stating the controlled-vocabulary posture. Estate evidence (C-3) makes this material: six gating vocabularies and two ID conventions already exist.
- **M-6 — ADR-0068 disposition (Observed gap; D3 P5/P7).** D3's hidden-coupling record: "ADR-0068 (Proposed, docs-layer capability catalogue) must be dispositioned (consume/supersede) by ADR-B or a second capability register will proliferate." The draft never mentions ADR-0068. Ratification-material.
- **M-7 — Capability Engine disposition (Inferred; low).** SU §14 recorded an emerging "Capability Engine" concept (vocabulary, matching, filtering, selection, resolution, operator evaluation) without adoption. The draft distributes those responsibilities across ADR-0102 (matching/filtering) and ADR-0104 (selection/resolution) — consistent — but a one-line disposition note would prevent silent resurrection of the concept.
- **H-1 — Hidden assumption: naming/query conventions (Observed).** Draft examples (`vector-storage`, `Requires:` blocks, `uses:` query shapes) imply conventions never adopted; estate conventions differ (C-3). Risk of implicit convention adoption during implementation.
- **H-2 — Hidden assumption: manifest-declared capabilities exist (Observed).** §7.3/§13/NR-4 presume a manifest capability-declaration surface; estate C-1 shows none exists. The successor prerequisite is unrecorded.

---

## 5. Boundary Issues

- **B-1 — Unacknowledged relationship to the ratified four-domain model (Observed; ratification-material).** ADR-0095 formalises Capability/Trait/Constraint/Identity as independent domains; Decision 5 binds those terms as "the canonical definitions carried into ADR-0099"; Decision 4 reserves any merge/rename/re-scope of the domains to "an authority act expressed in its own ADR." ADR-0102: (a) restates Capability's question identically ("What can it do?" ≈ ADR-0095 "What can this thing do?") but restates Trait's question differently ("How does it do it?" vs ADR-0095 "What properties does this thing possess?"); (b) never mentions the Constraint domain, while its own "Capability requirement" concept (§11.1, §12) corresponds to ADR-0095's Constraint role ("What requirements are imposed? — narrows candidate space or gates"); (c) cites ADR-0095–0099 only in the Depends On header — grep-verified zero body references — and ADR-0100 only once (RA-5). The draft neither harmonises its definitions with the canonical vocabulary nor declares itself the exercising ADR under Decision 4.
- **B-2 — Unacknowledged PD-1 divergence (Observed; ratification-material).** SU §16 superseded its original OQ-1 with PD-1: "Capabilities are expected to become a dedicated RegistryHub registry category… Final ratification remains an ADR concern." Draft §8 ("Capabilities themselves are not Registry Objects. Capabilities describe Registry Objects.") reads as a decided position against PD-1's expected direction; the draft's OQ-1 then re-asks "Should Capabilities become a dedicated RegistryHub category? Deferred." without citing PD-1. A divergence from a recorded authority direction must be explicit for authority disposition — silent divergence is authority drift.
- **B-3 — §8 vs OQ-1 internal tension (Observed; minor; subset of B-2).** Even absent PD-1, §8's flat decided tone ("Capabilities themselves are not Registry Objects") forecloses the question OQ-1 defers. Harmonisation wording needed.
- **B-4 — Resource example leaks an observation verb (Observed; minor).** §5.3 lists `hasCmd(...)` among resource examples; probing whether a command exists is Resource Observation, which BC-1 assigns exclusively to ADR-0103. Examples-only severity; relabel or replace.
- **B-5 — Otherwise clean (Observed).** BC-1/BC-2/BC-3/BC-4 verified against the commission §5 mapping: no resource observation/collection/federation definitions; no selection/resolution/admission/scheduling definitions; no trust/integrity/governance-consequence definitions; no query syntax/grammar/operators/collection semantics (all illustrative blocks only). No boundary leakage found outside B-1/B-2/B-4.

---

## 6. Recommended Amendments

Review-only — not applied to the ADR. Severity: **[R]** ratification-material, [C] clarity/completeness.

- **A-1 [R] — Add a "Relationship to ADR-0095–0100" section.** Declare ADR-0102 the formalisation/extension of the ADR-0095 Capability and Trait domains, exercised under ADR-0095 Decision 4's dedicated-ADR clause; harmonise or explicitly re-scope the Trait question wording against the ADR-0095/0099 canonical definition; position "Capability requirement" against the Constraint domain (requirement expressions are consumer-imposed instruments that matching evaluates against capability declarations); bind the terms Capability/Trait into vocabulary via ADR-0099 (ADR-0101 A-13 precedent); note the ADR-0096 relationship (matching output precedes the ratified deterministic selection stage) and ADR-0097 (OQ-1/OQ-2 respect the hub's role).
- **A-2 [R] — Record PD-1 in §8/OQ-1.** Acknowledge the SU §16 PD-1 preliminary direction; reframe §8 as the current-architecture posture with PD-1's expectation recorded; OQ-1 cites PD-1 and notes final ratification remains with this ADR/authority act. If the authority intends to diverge from PD-1, state the divergence explicitly instead of leaving it silent.
- **A-3 [C] — Matching-stage clarification.** Record that trait filtering participates in matching as a filter stage (SU §8.2), with query syntax ownership deferred to ADR-0106 — or record as a new OQ if the authority prefers to leave stage ownership open.
- **A-4 [C] — Dependency-location OQ.** Add an OQ recording SU §11/OQ-3's leaning (dependencies belong to Registry Objects) as unresolved.
- **A-5 [C] — Outcome deferral.** Add a §11 (or §12) deferral sentence: satisfaction outcomes — including zero-candidate failure style (SU §12 leaning: lowering failure, "Prerequisites Unsatisfied", late-runtime failure rejected) — are owned by ADR-0104, mirroring ADR-0101 §13.3's posture.
- **A-6 [C] — Capability-versioning OQ.** Add an OQ recording SU §13's leaning (`vector-storage@1.0`; capability versioning conceptually distinct from plugin versioning) plus a note on the interaction with ADR-0006 (compatibility) and ADR-0101 (version-as-identity).
- **A-7 [C] — Vocabulary-control normativity.** Add a normative statement that capability names constitute controlled vocabulary (core + extensible; not uncontrolled free-form strings — SU §6.2/R4), with governance mechanics deferred to OQ-3/OQ-4. Estate evidence C-3 makes this material.
- **A-8 [R] — ADR-0068 disposition requirement.** Add a sentence (§13.3 or §20) requiring successor implementation work to disposition ADR-0068 (consume or supersede) before introducing capability registers, per D3 P5/P7 hidden-coupling evidence.
- **A-9 [C] — §5.3 example hygiene.** Relabel or replace `hasCmd(...)` (an observation probe) so resource examples remain declarative; observation belongs to ADR-0103.
- **A-10 [C] — Consumption-inventory guardrail.** Extend §13.3: successor implementation work shall inventory existing capability-enforcement surfaces — admissibility envelope path (currently test-only, C-6), evaluator X7CP10 contract (`execution/evaluators/compatibility.py:93–106`), C.23 principal/authority capability checks (`orchestration_surface.py:14980–15119`), persona routing gate (`routing/persona_routing.py:28–61`), tool/provider invocation gates — and record a per-surface disposition (consume/supersede) before extension. Prevents accidental extension of vacuous or test-only machinery.
- **A-11 [C] — Convention note + cosmetic.** State that draft example syntax is illustrative, not normative; the capability-ID naming convention decision belongs to OQ-4 (estate conventions differ, C-3). Align the header field `**Precedes:**` with ADR-0101's `**Blocks:**` convention.
- **A-12 [C] — Manifest prerequisite note.** Record that NR-4/§7.3/§13 depend on manifest capability-declaration fields that do not exist in the current estate (C-1); flag as a successor prerequisite, not an ADR defect.

---

## 7. Ratification Readiness Assessment

**Verdict: PASS WITH AMENDMENTS.**

**Why not PASS:** three ratification-material findings — B-1 (unacknowledged re-scope/extension of the ADR-0095/0099 canonical Capability and Trait definitions, plus the unpositioned Constraint domain), B-2 (silent divergence from PD-1), and M-6/A-8 (ADR-0068 undispositioned). B-1 in particular touches ADR-0095 Decision 4, which reserves domain re-scopes to explicit authority acts; ratifying ADR-0102 as drafted would ratify a vocabulary change without that acknowledgement.

**Why not REQUIRES REWORK:** the core architecture is faithful to the Topic 2 Shared Understanding and the commissioned scope; the boundary set (BC-1…BC-4) is clean; ADR-0100 A5 and CD-4 are honoured (NR-6, §10.3, §11.2, RA-5); ADR-0006 compatibility ownership is preserved (NR-8, §14). Every finding is addressable by additive or clarifying amendment — no structural redesign, no scope change, no re-drafting of the decision spine is required.

**Path to PASS:** apply A-1, A-2, and A-8 (ratification-material) plus the clarity amendments A-3…A-7, A-9…A-12; then re-validate the amended text against the ratified baseline (ADR-0006, ADR-0095–0101) using the ADR-0101 final-validation pattern.

**Estate note (Inferred):** estate conflicts C-1…C-8 are successor-migration work and do not block ratification of an architecture-only ADR; they should be carried into ECOS-E planning and the §13.3 consumption inventory (A-10).

---

**Review discipline record:** no ADR text was modified; no README changes; no implementation work. Estate evidence was gathered via a dedicated discovery pass (direct file reads with line-verified citations, including the 27,276-line `orchestration_surface.py` capability-authority subsystem) and cross-checked against D3 blast-radius records. All findings are labelled Observed / Inferred / Recommended per the established pattern.