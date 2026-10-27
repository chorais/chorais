# ADR-0103 Amendment Review — Resource Architecture

**Review of:** amended `docs/adr/ADR-0103-resource-architecture.md` (Status: Draft — unchanged; not ratified, not approved, not implementation authority)
**Review date:** 2026-10-27
**Reviewer:** Current Fugue Executor (amendment application + validation)
**Commission:** ADR-0103 Amendment Commission — apply review amendments A-1…A-13, verify, produce amendment review
**Inputs used:** `ADR-0103-DRAFTING/ADR-0103-DRAFT-REVIEW.md` (PASS WITH AMENDMENTS); amended ADR; `RESOURCES-AND-EXPOSURE-SHARED-UNDERSTANDING-01.md`; ADR-0101, ADR-0102 (ratified); ADR-0103 Commission Record; Plugin Architecture Programme Record
**Constraints honoured:** no ownership revision, no scope expansion, no new architectural concepts, no successor boundary changes, no ratification, no README change, no commit.

---

## Executive Summary

**Verdict: PASS.**

All thirteen amendments (A-1…A-13) from the accepted draft review were applied to `docs/adr/ADR-0103-resource-architecture.md`. The core architecture is unchanged: Resource as observed environmental attribute, the Capability ≠ Trait ≠ Resource separation, observation-not-assumption, filtering-not-selection, and freshness/staleness all stand exactly as drafted and as reviewed.

Application was performed exclusively by insertion and localised extension:

- Pre-amendment state (Observed): 1,016 lines, Status Draft, untracked (`??`), mtime 2026-10-27 13:34.
- Post-amendment state (Observed): 1,491 lines (+475 lines of amendment content), Status Draft, untracked, header and §1 untouched.
- No existing section was renumbered, rewritten, or deleted. All new content lands as appended subsections (§5.4, §7.4, §8.4, §9.3, §11.5, §11.6, §12.5, §13A, §14.1, §14.2, OQ-6…OQ-8) plus three localised extensions (§10.3, §11.3, §12.1) and two Open-Question rewrites (OQ-1, OQ-2) that preserve their deferrals.

No contradiction with the ratified baseline was introduced. No boundary leakage was created. The ADR is ready for ratification-package preparation per the established pipeline.

---

## Amendments Applied

Application evidence per amendment, against the commission checklist (Observed unless labelled).

### Ratification-material

**A-1 — Baseline relationship section. APPLIED.** New §13A "Relationship To ADR-0095 Through ADR-0100" (mirrors the ratified ADR-0102 §14A precedent; A-suffix placement avoids renumbering, matching the ADR-0102 pattern). Checklist items verified present:

- Capability / Trait / Constraint / Identity relationship — §13A "Domain Definitions" reproduces the ADR-0095 four-domain table and states the Resource question ("What environment exists?") is answered by none of them.
- Resource as distinct architectural dimension — §13A "Posture": Resource is "a new dimension additional to the four ratified ADR-0095 domains… not a fifth collapse into any of them", and ADR-0103 is not a ratifying ADR of an ADR-0095 domain (it establishes the dimension ADR-0102 carried as separate and pre-anchored).
- Resource Filtering relationship to Constraint domain — §13A "Constraint Relationship": narrowing ≠ "narrow and gate"; requirements correspond instrument-wise to the Constraint role but evaluate against observations; Constraint remains ADR-0095-owned; Capability Matching and Resource Filtering remain separate narrowing concerns.
- ADR-0096 relationship — "Resource observations participate only as observed inputs. What enters frozen selection composition is owned by ADR-0104 (§14). This ADR defines no frozen-selection composition and no replay-evidence contribution."
- ADR-0097 relationship — OQ-1 would operate within ADR-0097's role model if adopted; no registry category introduced.
- ADR-0098 relationship — participation proceeds through existing machinery; no redefinition.
- ADR-0099 vocabulary relationship — Resource is a new vocabulary addition; canonical definitions #8 Capability, #9 Trait, #10 Constraint remain untouched (canonical numbering verified against `docs/adr/ADR-0099-common-resolution-vocabulary.md`).

**A-2 — RegistryHub category acknowledgement. APPLIED.** OQ-1 rewritten: explicitly acknowledges the Topic 3 shared understanding that Resources should become a first-class RegistryHub registry category (SU §4.1, §4.3, §10.1, §16); records the estate negative (no RESOURCE member in the RegistryCategory contract today); preserves the deferral as "a decision, not an omission" with destination (successor work within the ADR-0097 role model; compatibility ownership remains ADR-0006). Explicit acknowledgement replaces silent divergence, per the ADR-0102 A-2 precedent.

**A-3 — Evaluation-topology model. APPLIED.** New §11.5 "Evaluation Topology": local evaluation Always Just-In-Time; federated evaluation uses latest advertised observations; federated resource information is Most Recently Known State, never Guaranteed Current State ("considered fundamental to federated execution"); staleness an expected property of distributed meshes. The model is related to freshness states via a Current/Recent/Unknown/Unavailable mapping (Current ← local JIT; Recent ← latest advertised/MRKS; Unknown ← §7.3; Unavailable ← §7.3, §9.2) — carrying commission AP-4's posture as a recorded mapping rather than a silent substitution. §10.3 gains the cross-link sentence ("In distributed topologies, staleness is an expected property… (§11.5)").

### Clarifications

**A-4 — Externally-reachable Resources. APPLIED.** New §5.4: adopts the SU §3.1 breadth ("measurable, observable, or externally reachable thing"); services, endpoints, accounts, and remote systems are in scope as observation subjects; SU §3.2 examples recorded (RabbitMQ, Qdrant Endpoint, AWS Account, S3 Bucket, ImageMagick); NR-2 explicitly applies to the class; external Resources are not Capabilities/Traits/Identity.

**A-5 — Surface duality. APPLIED.** New §7.4: Resources expose Measurement Surfaces and/or Availability Surfaces (SU §2/§6 examples recorded); the two classes explicitly distinguished (measurement = what the environment exhibits; availability = whether something can currently be reached or used); observation surfaces and availability surfaces remain separate concerns (§7, §9) per commission AP-6.

**A-6 — Declared vs observed. APPLIED.** New §8.4: the Chord/Scena declared `resources` grammar block represents declared requirements, not observed Resources; canonical estate categories recorded (compute, memory, gpu, npu, network, tokens, concurrency, time); block noted as currently decorative at runtime; grammar ownership preserved with ADR-0106 (§16); runtime consumption is successor work; future wiring shall preserve the distinction.

**A-7 — Estate gating posture. APPLIED.** New §12.5 "Estate Alignment Posture": X7CP25/X7CP26 (`chorais/execution/evaluators/compatibility.py`) acknowledged as requirement-versus-environment gating directionally aligned with Resource Filtering but consuming unattributed environment attributes (violating NR-2/NR-3 if read as Resources); migration posture recorded (future attributes become observed Resources with source/time attribution, or remain explicitly non-Resource compatibility inputs); inventory guardrail recorded — successor implementation work shall inventory existing environment-attribute and resource-like estate surfaces before extending them (architectural governance only).

**A-8 — Resolution-pipeline acknowledgement. APPLIED.** New §14.1: SU §11A pipeline reproduced; Resource Filtering output is an input to it; the SU's "Plugin Architecture should establish the surface" is satisfied by the filtering output and candidate-set seam; trust/governance/admissibility evaluation ownership preserved with ADR-0104 (pipeline) and ADR-0105 (trust and governance consequences); no resolution hooks or outcomes defined here.

**A-9 — Candidate-language tightening. APPLIED.** §12.1 gains "Candidates whose set semantics are consumed here are owned by ADR-0104 (§14). This ADR does not define candidate sets (§12.4)." §12.4 gains: candidate-set semantics (unrealised sets, realised sets, rehydration, collection semantics) remain ADR-0104-owned; "reduced candidate possibilities" shall not be read as ADR-0103 defining candidate sets. Closes the §5-seam finding from the draft review.

**A-10 — Observation-transport integrity boundary. APPLIED.** New §11.6: Federation owns observation exchange/visibility (§11.4) but not transport integrity — signature verification, message authentication, tamper evidence remain ADR-0105; the estate hazard is recorded as a boundary consideration (`verify_signatures=False` in the current registry-object sync engine — observed at `chorais/runtime/distributed_registry_sync_engine.py` L184–224 during the draft review); observation federation SHALL NOT inherit integrity-weakening transport postures without explicit ADR-0105 governance; cross-trust-boundary exposure recorded as OQ-6.

**A-11 — Runtime-state guardrail. APPLIED.** New §9.3: Resource availability states (§9.2) distinguished from resource-sensitive Registry Object runtime states (Available/Busy/Paused/Waiting/Backoff/Unavailable, SU §11.2); runtime state management remains deferred (Topic 5); the two vocabularies shall not be conflated.

**A-12 — Determinism clause. APPLIED.** New §14.2 "Determinism Posture": Resource observations participate only as observed inputs; frozen-selection composition and replay evidence remain owned by ADR-0104, with replay identity owned by ADR-0096. Implements the draft-review D3 cross-cutting #4 recommendation.

**A-13 — Additional OQs. APPLIED.**

- OQ-7 — observations as first-class artefacts vs node-owned transient measurements (SU OQ-1), interacting with OQ-5.
- OQ-2 — related SU OQ-2 (federation freshness guarantees) linked; §11.5 recorded as answering the structural part; threshold/guarantee governance remains open.
- OQ-8 — observation authority when observations conflict (closes commission AQ-9); §11.3 gains the pointer sentence.
- OQ-6 — trust-boundary exposure (SU OQ-3) raised under A-10.

---

## Review Objectives Validation

### Phase 2 checks (Observed)

**Amendments present — PASS.** All of A-1…A-13 verified in the amended file by content search and structural heading scan: §13A, §5.4, §7.4, §8.4, §9.3, §10.3 extension, §11.3 extension, §11.5, §11.6, §12.1 extension, §12.4 extension, §12.5, §14.1, §14.2, OQ-1 rewrite, OQ-2 rewrite, OQ-6, OQ-7, OQ-8.

**No partial applications — PASS.** Each checklist sub-item traced (A-1: 7/7; A-2: 4/4; A-3: 5/5; A-4…A-13: all sub-items). No amendment was dropped or truncated.

**No contradictory text remains — PASS.**

- Original §12.3 boundary (four-way negation, ADR-0104 assignment) untouched and consistent with the new A-9 language.
- OQ-1/OQ-2 rewrites preserve their deferral posture — acknowledgement does not reverse the deferral.
- §11.6's SHALL NOT (transport posture) is a boundary constraint referencing ADR-0105 ownership; it does not define trust behaviour (NR-8 intact).
- §13A's Constraint-relationship framing states separation; it does not redefine the ADR-0095 Constraint domain or ADR-0102 Capability Matching.
- No duplicate section headings exist; the heading scan shows a strictly consistent hierarchy (H1 §1–§20 with §3A/§4A/§13A letter-suffixed per precedent; H2 subsections; OQ/RA/NR series complete and ordered).

### Structural verification

- No duplicate sections created — PASS.
- Section numbering remains valid — PASS (all new content uses next-free subsection numbers or the letter-suffix precedent; no renumbering was performed, so every pre-existing cross-reference remains valid).
- Cross-references remain valid — PASS. New internal references checked: §10.3→§11.5; §11.3→OQ-8; §11.6→§11.4/§14/§15/OQ-6; §12.1→§14/§12.4; §12.4→ADR-0104; §13A→§12/§13/§14/§19 OQ-1; §14.1→SU §11A; OQ-2→§11.5; OQ-1→ADR-0097/ADR-0006. All targets exist.
- Open Questions remain coherent — PASS. OQ-1…OQ-8 now record: registry category (acknowledged + deferred), freshness thresholds (+ SU linkage), taxonomy governance, conflict surfacing, provenance relationship, trust-boundary exposure, observation artefacts, observation authority. Each defers explicitly; none silently decides.

### Boundary verification

- **ADR-0102 — preserved.** §13 unchanged (consumes Capability/Trait/Capability Dependencies/Capability Matching without redefinition); §13A adds the baseline framing and states Capability Matching and Resource Filtering remain separate narrowing concerns; ADR-0102's pre-anchored routing (§4, NR-3, BC-1, §16) remains honoured — §7/§10/§11.5 observe and age Resources without touching capability probing.
- **ADR-0104 — preserved.** §12.3 untouched; §12.1/§12.4 now explicitly assign candidate-set semantics to ADR-0104; §14.1 defers pipeline evaluation outcomes; §14.2 defers frozen-selection composition and replay evidence.
- **ADR-0105 — preserved.** §15 unchanged; §11.6 explicitly assigns transport integrity to ADR-0105 and defers cross-boundary exposure to OQ-6; NR-8 untouched.
- **ADR-0106 — preserved.** §16 unchanged; §8.4 records the declared/observed distinction while leaving grammar ownership with ADR-0106; no syntax introduced (§3A quarantine intact — estate categories and SU examples are recorded as observations, not adopted naming conventions).
- **ADR-0006 / ADR-0095 / ADR-0096 / ADR-0097 / ADR-0098 / ADR-0099 / ADR-0100 — preserved.** §13A adds relationships only; OQ-1 notes compatibility ownership remains ADR-0006; no identity mechanism introduced (ADR-0100 A5 posture intact); ADR-0099 canonical definitions untouched.

---

## Remaining Concerns

None ratification-material. Three notes for the record (Inferred/Recommended):

1. **Filed footer content (Recommended).** At ratification, the Filed footer should record the amendment trail per the ADR-0101/0102 convention — e.g. "Ratified following draft review (PASS WITH AMENDMENTS; A-1…A-13 applied) and amendment review (PASS)". §1 Status remains untouched during Draft; ratification will update it.
2. **§13A subsection style (Observed).** §13A uses unnumbered H2 subsections (Posture, Domain Definitions, …) mirroring ADR-0102 §14A exactly. This is intentional precedent-consistency, not a numbering defect.
3. **Estate references are recorded facts (Observed).** §12.5 and §11.6 cite estate surfaces (X7CP25/X7CP26, sync-engine posture) as recorded observations feeding future work, per the draft review's A-7/A-10 intent. They define no implementation and commit no successor to specific code.

---

## Boundary Confirmation

Confirmed clean against all planned successor boundaries and the ratified baseline (detail above): ADR-0102, ADR-0103 scope, ADR-0104, ADR-0105, ADR-0106, ADR-0006, ADR-0095–ADR-0100. No boundary leakage introduced by the amendment set. The ADR remains within its commissioned scope: Resource, Resource Observation, Resource Measurement, Availability Surfaces, Resource Federation, Resource Freshness, Resource Filtering.

---

## Ratification Readiness Assessment

**Verdict: PASS.**

Rationale:

- All thirteen accepted amendments are applied completely and verified against the commission checklist.
- The core architecture is unchanged from the reviewed draft; the amendments are acknowledgements, boundaries, guardrails, and open-question discipline — the same character as the accepted ADR-0101/0102 amendment sets.
- No contradiction exists with ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, or ADR-0102.
- Boundaries with ADR-0102/0104/0105/0106 remain clean; ADR-0104 receives a suitably constrained input (filtering output + explicitly ADR-0104-owned candidate semantics).
- No ratification was performed; no README change; no commit. Status remains Draft.

ADR-0103 is suitable for ratification-package preparation (ratification record + checklist, ADR-0101/0102 precedent), to be followed by the separate authority ratification act.