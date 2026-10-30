# ADR-0105 Draft Review — Provenance, Trust & Integrity

**Reviewed:** 2026-10-27
**Reviewer:** Current Fugue Executor
**Artefact reviewed:** `docs/adr/ADR-0105-provenance-trust-integrity.md` (live draft, 777 lines)
**Review verdict:** **PASS WITH AMENDMENTS**
**Inputs:** Topic 4 SU (`PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md`), AUTHORITY-DISCUSSION-SUPPORT.md, ADR-0103 (Ratified), ADR-0104 (Ratified), ADR-0095–ADR-0100 (Ratified), ADR-0105 Commission Record, D1/D2 (Topic 4), estate code survey.

---

## 0. Preconditions (Observed)

- `docs/adr/ADR-0105-provenance-trust-integrity.md` exists and is readable. ✓
- The file is untracked in git (`?? docs/adr/ADR-0105-provenance-trust-integrity.md` at HEAD `4dfebf66` — the ADR-0104 ratification commit), confirming it was manually added after the last commit and is the live draft. ✓
- Exactly one ADR-0105 exists in the repository (`find_path **/*ADR-0105*` → the draft plus this phase directory's commission record; no duplicates, no stray copies). ✓
- The draft self-reports `Status: Draft` (L4, §1 L10–16). Not ratified, not approved. ✓

All preconditions pass. Review proceeds.

---

## 1. Executive Summary

ADR-0105 faithfully captures the Topic 4 Shared Understanding's core determination — Provenance = Historical Facts, Integrity = Evidence Of Consistency, Trust = Current Evaluation, Governance = Consequences — and correctly becomes the architectural destination for the concerns routed to it by ADR-0103 (§10: transport integrity, trust-boundary exposure, provenance relationship) and ADR-0104 (§11: trust/governance/admission participation, FB-3 implications). The four mandated separations (Observation ≠ Trust, Identity ≠ Trust, Trust ≠ Integrity, Governance Consequence ≠ Trust Evaluation) are all explicitly established and preserved throughout.

The draft is, however, **thinner than the commission and its predecessors in three structural respects**, each of which follows a pattern the amendment cycles of ADR-0102 through ADR-0104 repeatedly corrected:

1. **No estate/earlier-baseline relationship section.** The draft relates to ADR-0095–ADR-0100 (§18A) but is silent on the estate's existing ratified trust/provenance/security ADRs (ADR-0005, ADR-0010–0013, ADR-0019–0022, ADR-0048, ADR-0054, and the ADR-0007/0018 security gates). Every predecessor draft required a baseline-relationship and/or consumption-inventory amendment for exactly this reason (ADR-0102 A-1, ADR-0103 A-1/A-2, ADR-0104 A-1/A-13).
2. **The commission-mandated Forward Architectural Concerns section (§9/§10) is absent.** The commission requires org-specific governance policy, trust scoring schemes, reputation systems, human approval workflows, risk models, and the SU's deferred concerns (DQ-1…DQ-7) to be *recorded but not resolved* in a dedicated section. Only fragments appear as OQs.
3. **Several load-bearing SU determinations are not recorded**: provenance immutability / no-rewrite-by-trust-or-integrity, trust-revocation-versus-history and replay posture, integrity events as historical records, the change-tolerance principle (Integrity State → Governance Decision → Operational Consequence, never automatic execution failure), and the FA-1…FA-6 foundation-versus-policy boundary from commission §6.

None of these require architectural redesign. The core model is sound and correctly scoped. 5 ratification-material amendments and 8 clarifications are recommended below.

---

## 2. Strengths

- **Observed:** §2/§3 faithfully reproduce the SU §2 core determination. The four separations are stated as architectural requirements at §3 (L128–144) and carried as positions P-1…P-5, rejections RA-1…RA-8, and sections §6–§9. No collapse anywhere in the text.
- **Observed:** §10 accepts **all three** ADR-0103 routed concerns explicitly, with source citations (§10.1 → ADR-0103 §11.6; §10.2 → OQ-6; §10.3 → OQ-5). This is the handoff acceptance the review commission flags as a major focus, and it is present.
- **Observed:** §11 accepts the ADR-0104 handoffs with Participation ≠ Ownership preserved: §11.1 (resolution participation; ownership remains ADR-0104), §11.2 (admission participation; same), §11.3 (governance participation ownership belongs to ADR-0105 — consistent with ADR-0104 §14.2 "This ADR defines participation surfaces only").
- **Observed:** §11.4 FB-3 routing is exactly right: accepts Trust/Integrity/Governance implications, explicitly does **not** assume Failure Behaviour or Resolution Behaviour ownership (which remain ADR-0104 per its §11.5 disposition and the ratification act §8 AP-R6). This matches the commission-acceptance constraint verbatim in spirit.
- **Observed:** §18A establishes the ADR-0095–ADR-0100 baseline relationships in the established amendment pattern: trust is not a fifth semantic resolution domain (ADR-0095); no weakening of deterministic selection (ADR-0096); operates within the RegistryHub model (ADR-0097); participation through established mechanisms (ADR-0098); no duplicate vocabulary (ADR-0099); identity remains evidence with no identity-resolution mechanism introduced (ADR-0100 — honouring ADR-0100 A5).
- **Observed:** NR-6/NR-7 (trust and integrity consume evidence, never create/fabricate it) encode the "consumes observations, does not create observations" posture of §17 and the SU's observation≠trust determination at the normative level.
- **Observed:** §3A (illustrative examples are not normative syntax; language ownership remains ADR-0106) correctly guards the ADR-0106 boundary — no query syntax, grammar, operators, or collection semantics appear anywhere in the draft.
- **Observed:** §6.2/§6.3 (known origin provides evidence but does not establish trust; provenance participates in trust/integrity/governance evaluation while remaining distinct from all three) faithfully capture SU §12.1 ("Provenance informs Trust") and the RA-8 rejection mirrors SU's position set.
- **Observed:** OQ-1…OQ-7 deferrals are consistent with the SU's deferred concerns and the commission's participation-only posture: no trust model (OQ-1), no governance taxonomy (OQ-2), no provenance representation (OQ-3), no integrity-evidence standard (OQ-4) is adopted — matching SU §6.2 "No single integrity mechanism is selected" and §8.3 "No complete trust algorithm is defined".

---

## 3. Estate Conflicts

The estate survey confirms the D2 Topic 4 findings (D2 L80–91); the following are the review-material surfaces.

**E-1 (Observed — boundary hazard, accepted by the draft but posture unrecorded):** `chorais/execution/distributed_registry_sync_engine.py` L188–221 operates with `verify_signatures: bool = False` — signature verification disabled at federation transport. ADR-0103 §11.6 (L900–904) records this as "a recorded estate fact and a boundary hazard" and states: "Observation federation SHALL NOT inherit integrity-weakening transport postures without explicit ADR-0105 governance." The draft accepts transport-integrity ownership (§10.1) in one sentence but records no posture toward this hazard and no acknowledgement that the estate's live sync posture falls within its remit. See amendment A-5.

**E-2 (Observed — no conflict, alignment):** the estate already keeps the four concerns in separate mechanisms, exactly the SU's "never collapse" rule: provenance machinery (`chorais/runtime/provenance.py`, `provenance_chain.py`, `provenance_lifecycle.py`, `provenance_certification.py`, `chorais/execution/registry_provenance_contract.py`, `registry_provenance_attacher.py`, `chorais/providers/provenance*.py`, `chorais/distributed/schema/provenance.py`, `chorais/distributed/endpoints/provenance.py`, `chorais/routing/route_provenance.py`); trust in the federation/routing plane (`RouteNode.trust_rank` 0–1.0, `TrustScale` 0/1/2, `SecurityLevel` trusted/guest/untrusted — D2 4.8 citing `runtime_evaluator_invocation.py` L74–78; `chorais/distributed/schema/trust.py`); signature material (`RegistrySignature` ed25519/signer_id/signed_at — D2 4.5 citing `canonical_registry_contract.py` L100–108); governance consequence machinery (GOVERNANCE_FATAL_CODES and governance-block default-deny — D2 4.7 citing `admissibility.py` L693–697, L1668–1694). The draft's participation-only architecture does not require collapse of any of these. No conflict.

**E-3 (Observed — inherited gaps, not ADR-0105 defects):** plugin-origin provenance Does Not Exist (dropped at `registry_entry_boundary_adapter.py` L105–119 — D2 4.3/D1 T4); integrity events Do Not Exist (D2 4.6); replay-under-current-trust Does Not Exist (D2 4.9). These are estate gaps the ADR-0101/0104 dispositions already assign to successor implementation work. The draft correctly does not claim remediation of them; A-9 records the dependency.

**E-4 (Inferred — silent-divergence risk, the review's primary estate finding):** the estate contains ratified-domain ADRs directly in ADR-0105's subject area — ADR-0005 (registry provenance model), ADR-0010–0013 (provenance contract, invariants, serialization format, governance semantics), ADR-0019–0022 (registry trust model, signature verification model, tamper detection model, security governance semantics), ADR-0048 (federation trust model), ADR-0007 (registry security model), ADR-0018 (loader discovery security gate), ADR-0054 (canonical governance policy set). The draft's relationship sections (§15–§18, §18A) cover only ADR-0095–ADR-0104 and never mention any of these. Whether ADR-0105 formalises, extends, supersedes, or consumes them is unrecorded — precisely the silent-divergence pattern corrected by amendments A-1/A-2 (ADR-0103), A-1 (ADR-0102) and A-1/A-13 (ADR-0104). See amendment A-1.

**E-5 (Observed — vocabulary coupling, guardrail recommended):** existing trust vocabulary (`trust_rank`, `TrustScale`, `SecurityLevel`) and provenance vocabulary operate across routing/federation/runtime surfaces. ADR-0105 introduces no duplicate vocabulary (§18A, ADR-0099 entry) but also does not acknowledge the existing surfaces. A consumption-inventory guardrail (the ADR-0104 A-13 pattern) is recommended so estate surfaces are acknowledged, not silently redefined. Folded into A-1.

**E-6 (Observed — admission coupling):** ADR-0104 §10.4 distinguishes admission concern evaluation from "resolution-time evaluator surfaces (§9, §14)" and §21 prohibits collapsing the two estate surfaces. Trust and governance findings reach both. The draft defines no surface model at all (§7.3's "Governance Inputs" is the closest construct). See amendment A-6.

---

## 4. Missing Decisions

**MD-1 (Observed — commission-mandated section absent):** commission §9/§10 requires a dedicated **Forward Architectural Concerns** section recording, but not resolving: organisation-specific governance policy, admission policy frameworks, trust scoring schemes, reputation systems, federated governance models, cross-domain governance, risk models, operational exception models, human approval workflows. None of these appear anywhere in the draft — not even as deferred OQs (trust scoring, reputation, human approval, risk models, exception models are wholly absent). The commission explicitly warns against "silently embedding" future-GOV concerns; the draft's omission is silent non-recording. Additionally, the SU's deferred concerns (§17 DQ-1…DQ-7: frozen/in-flight Scena trust behaviour, revocation policy levels, governance override semantics, deterministic build guarantees, federated trust synchronisation, integrity-recovery workflows) and SU OQ-3/OQ-4 (GOV-architecture interaction with provenance depth; frozen/in-flight execution after trust changes) have no recorded destination. See amendment A-2.

**MD-2 (Observed — core SU determination unrecorded):** provenance immutability. SU §3.2: "Historical provenance is immutable. Historical provenance is not rewritten by future trust or governance decisions." SU §12.1: "Provenance informs Trust. Trust does not rewrite Provenance." SU rejections R1/R2 reject "Trust rewrites Provenance" and "Integrity rewrites Provenance". The draft's §6 and NR-1 record representability and participation but never record immutability or the no-rewrite rule. This is arguably the single most load-bearing provenance determination in the SU. See amendment A-3.

**MD-3 (Observed — SU §10/§11 unrecorded):** trust revocation and replay posture. SU: "Trust may change. Historical facts do not." (§11.3); trust revocation does not modify existing traces/logs/provenance (§11.1); **replay is a new execution request** that must satisfy current trust/governance/admissibility, so a previously valid execution may become non-replayable after trust revocation (§10.2/§10.3) — "equality of records ≠ right to re-execute" (D2 Topic 4 key risk (c) records that the SU holds this reconciliation with AF-6 replay equality). The draft records no revocation posture and no relationship between trust participation and ADR-0104's Deterministic Replay Inputs. See amendments A-3 (history) and A-10 (determinism composition).

**MD-4 (Observed — commission §6 structure unrecorded):** the FA-1…FA-6 foundation-versus-policy boundary. The draft gestures at it (§12/§13 "does not mandate implementation mechanisms"; §14 "does not mandate governance policy... defines ownership only") but never records the commission's explicit distinction — notably FA-4 (trust decisions are not established) and FA-6 (organisation-specific integrity rules are not established) appear nowhere. Related wording tension (Observed): §19 Negative characterises Trust Models / Governance Models / Integrity Verification / Provenance Representation as "implementation concerns" — under the commission's §9/§10 mechanism these are future *architectural* concerns to be recorded in a forward-concerns section, not dismissed as implementation detail. See amendment A-4.

**MD-5 (Observed — integrity events absent):** SU §6.4: integrity changes should be recorded (original hash / current hash / integrity status / failure reason) as historical records; "Integrity failure does not rewrite provenance". SU §15.2: future governance events should exist as independent records that do not mutate historical execution records. The draft's integrity section (§8, §13) defines inputs and findings only; no record/event posture. See amendment A-7.

**MD-6 (Observed — change-tolerance posture absent):** SU §7.3 records the principle Integrity State → Governance Decision → Operational Consequence, "rather than Integrity State → Automatic Execution Failure", with SU R5 explicitly rejecting "Hash failure must automatically prevent all execution". The draft's §9.2/P-4 capture consequence-follows-findings, and §9.3's illustrative outcomes are consistent, but the explicit anti-automatic-failure position is not recorded and has no RA entry. See amendment A-8.

**MD-7 (Observed — provenance evaluation inputs unspecified):** SU §3.3 minimum provenance chain (User/Role → Assembly → Scena → Registry Object → Plugin Distribution → Plugin Version → Namespace), §4.1 plugin-of-origin as architectural fact, §9 publisher identity as governance-relevant and historically preserved. The draft treats provenance evaluation abstractly. A foundational record of what provenance evaluation consumes is appropriate, with the dependency noted that Distribution/Version chain links cannot exist until ADR-0101 implementation lands (D2 4.2). See amendment A-9.

**MD-8 (Observed — auditability under-scoped):** commission AP-5 "Auditability is mandatory"; NR-5 makes only trust participation auditable. Integrity evaluation, provenance evaluation, and governance consequences carry no auditability requirement, despite SU §4.2's audit requirement (which plugins participated, at which version) and NR-4's "governance consequences SHALL be explicit". See amendment A-7.

**MD-9 (Observed — minor):** the `Depends On` header (L7) lists ADR-0006, but no relationship statement for compatibility exists (§18A covers ADR-0095–0100 only; §4's non-ownership list omits compatibility). Every predecessor ratification act §7 records "Compatibility — owned by ADR-0006". See amendment A-11.

**MD-10 (Observed — minor):** SU §8.2 records trust as a composite concern across Plugin (declares trust metadata) / Runtime (evaluates) / Engines (apply admissibility and policy) / Governance (determines consequences). The draft assigns evaluation ownership to ADR-0105 without recording the composite layering, which risks future ambiguity about whether declaration-side trust metadata is in scope. See amendment A-12.

---

## 5. Boundary Issues

No boundary violations found. Validation record:

- **ADR-0101 (Observed — clean):** §15 and P-2 consume identity evidence without redefining Identity/Manifest/Distribution/Registration. §18A ADR-0100 entry explicitly refuses identity-resolution mechanisms (ADR-0100 A5 honoured — commission-acceptance standing constraint).
- **ADR-0102 (Observed — clean):** §16 consumes outputs without redefining Capability/Trait/Matching. No capability or trait language appears elsewhere in the draft. RA-2 rejects Trust = Capability.
- **ADR-0103 (Observed — clean, handoffs accepted):** §17 consumes observations without creating them (NR-6); Observation/Federation/Filtering/Freshness are not redefined anywhere. The three routed concerns are accepted at §10.1–§10.3. The ADR-0103 §14.1 grant (pipeline trust and governance-consequence ownership → ADR-0105) is implicitly accepted via §11 but is not cited; recommended as a one-line addition within A-6 for traceability.
- **ADR-0104 (Observed — clean, handoffs accepted):** §11/§18 participate without assuming ownership of Selection/Resolution/Admission/Candidate Sets/Failure Behaviour/Outcome Production. NR-8 makes this normative. ADR-0104 §14.3 non-ownership list (Trust Evaluation / Governance Consequences / Integrity Scoring) is fully mirrored by §4/§7–§9 here.
- **ADR-0106 (Observed — clean):** §3A guard; no grammar, syntax, operators, or collection semantics anywhere.
- **ADR-0096 (Observed — clean at ownership level, one gap):** §18A states ADR-0105 "does not weaken deterministic selection". The gap is compositional: trust findings consumed by deterministic processes must be recordable as frozen decision inputs (ADR-0104 §13.2 "Replay shall operate from recorded decision inputs"), otherwise "current evaluation" undermines replay. One clarification records this (A-10) — the ADR-0103 A-12 pattern.

One ownership-expansion risk noted and **rejected as already correctly handled** (Observed): §11.3 assigns governance-participation ownership to ADR-0105 while ADR-0104 §10.3 keeps admission ownership external — consistent, no conflict.

---

## 6. Recommended Amendments

Ratification-material (architecture-faithful; no redesign):

- **A-1 — Estate & earlier-baseline relationship section.** Add a relationship section covering ADR-0005, ADR-0010–0013, ADR-0019–0022, ADR-0048, ADR-0007/ADR-0018 (security gates), and ADR-0054, stating for each whether ADR-0105 formalises, extends, clarifies, or supersedes — per the ADR-0102 A-1 / ADR-0103 A-1 pattern. Include a consumption-inventory guardrail (ADR-0104 A-13 pattern) acknowledging existing estate surfaces (`RegistrySignature`, `trust_rank`/`TrustScale`/`SecurityLevel`, provenance chain machinery, governance-fatal machinery, attestation) as consumed context, not redefined. (Responds to E-4, E-5, MD-1-adjacent.)
- **A-2 — Forward Architectural Concerns section.** Add the commission §9/§10 dedicated section recording but not resolving: organisation-specific governance policy; admission policy frameworks; trust scoring schemes; reputation systems; federated governance models; cross-domain governance; risk models; operational exception models; human approval workflows; plus the SU deferred concerns DQ-1…DQ-7 (frozen/in-flight Scena trust behaviour; trust-revocation policy levels; governance override semantics; deterministic build guarantees; federated trust synchronisation; integrity-recovery workflows) and SU OQ-3/OQ-4. Mark the section explicitly as recorded-not-adopted, non-blocking. (Responds to MD-1.)
- **A-3 — Provenance immutability and trust-revocation posture.** Add normative requirements: provenance records are historical facts and SHALL NOT be rewritten by trust, integrity, or governance outcomes (SU §3.2, §12.1, R1/R2); trust revocation SHALL NOT invalidate historical records (SU §11.1, R3); replay is a new execution subject to current trust/governance (SU §10.2–10.3) recorded as a participation posture with replay ownership remaining ADR-0104. (Responds to MD-2, MD-3.)
- **A-4 — Foundation-versus-policy record (FA-1…FA-6).** Add an explicit section (or NR block) recording the commission §6 boundary: ADR-0105 establishes governance participation, trust evaluation surfaces, and integrity evaluation surfaces; it does not establish governance policy, trust decisions, or organisation-specific integrity rules. Align §19 Negative wording to "future architectural concerns recorded in Forward Architectural Concerns" rather than "implementation concerns". (Responds to MD-4.)
- **A-5 — Transport-integrity posture.** Expand §10.1 to record: the `verify_signatures=False` estate sync posture (`distributed_registry_sync_engine.py` L188–221) is a recorded estate fact and boundary hazard within ADR-0105's governance remit (per ADR-0103 §11.6 L900–904); observation federation SHALL NOT inherit integrity-weakening transport postures without explicit ADR-0105 governance; signature verification remains an integrity-evaluation input (§8.2). (Responds to E-1.)

Clarifications:

- **A-6 — Governance/trust evaluation surfaces.** Record that trust and governance findings reach two distinct participation surfaces — resolution-time evaluation (ADR-0104 §14) and admission evaluation (ADR-0104 §10.4) — which shall not be collapsed (ADR-0104 §21); cite the ADR-0103 §14.1 grant for traceability. (Responds to E-6.)
- **A-7 — Auditability scope and integrity events.** Extend NR-5: trust participation, integrity evaluation, provenance evaluation, and governance consequences SHALL be auditable; add integrity events as historical records (original/current hash, status, failure reason — SU §6.4) and independent governance-event records (SU §15.2), neither rewriting provenance. (Responds to MD-5, MD-8.)
- **A-8 — Change-tolerance posture.** Record Integrity State → Governance Decision → Operational Consequence as the adopted principle and add RA-9: "Integrity failure automatically prevents execution — Rejected" (SU §7.3, R5). (Responds to MD-6.)
- **A-9 — Provenance evaluation inputs.** Record the minimum provenance chain (SU §3.3), plugin-of-origin as an architectural fact (SU §4.1), and publisher identity as governance-relevant and historically preserved (SU §9) as provenance-evaluation concerns, noting the dependency on ADR-0101 implementation for Distribution/Version links (D2 4.2). (Responds to MD-7.)
- **A-10 — Determinism composition clause.** Record (ADR-0103 A-12 pattern): trust and integrity findings consumed by deterministic processes participate as recorded decision inputs frozen at the point of consumption; ADR-0096 replay identity and ADR-0104 Frozen Selection Composition ownership are preserved; trust's "current evaluation" nature does not introduce alternate resolution logic. (Responds to MD-3/replay.)
- **A-11 — ADR-0006 relationship.** Add a compatibility non-ownership statement matching §18A style: compatibility remains owned by ADR-0006; ADR-0105 consumes it. (Responds to MD-9.)
- **A-12 — Composite trust layering.** Record SU §8.2's composite layering (plugin declares trust metadata; runtime evaluates — ADR-0105; engines/admission apply — ADR-0104; governance determines consequences — ADR-0105) as an ownership map, clarifying that declaration-side trust metadata participates as evidence. (Responds to MD-10.)
- **A-13 — Governance normative requirement.** Add NR-9: governance consequences SHALL follow findings; SHALL NOT produce findings (elevating §9.2/P-4 prose to the NR set, mirroring NR-6/NR-7 for trust/integrity). (Responds to §9 asymmetry, Observed.)

---

## 7. Ratification Readiness Assessment

**Verdict: PASS WITH AMENDMENTS.**

**Why (evidence-backed):**

1. The core architecture is faithful to the Topic 4 Shared Understanding (Observed): the four-concept determination, the four mandated separations, participation-not-ownership for trust/governance/integrity, and consume-evidence-never-create (NR-6/NR-7) are all present and correctly scoped. Commission §12's success criteria — Trust ≠ Resolution, Governance ≠ Admission, Integrity ≠ Identity — are met in the text as drafted.
2. Both predecessor handoff streams are accepted with evidence (Observed): ADR-0103 §11.6/OQ-5/OQ-6 at §10.1–§10.3; ADR-0104 §14/§10.3/§11.5 (FB-3 implications) at §11.1–§11.4 — with Failure Behaviour and Resolution Behaviour explicitly NOT assumed (§11.4), matching the commission-acceptance constraint.
3. No boundary violations against ADR-0101/0102/0103/0104/0106 or ADR-0096/ADR-0100 constraints were found (Observed, §5 above).
4. Ratification is blocked only by recordability gaps, not architectural defects: the absent Forward Architectural Concerns section is commission-mandated (MD-1); the absent estate-ADR relationships repeat a divergence class every predecessor amendment cycle corrected (E-4); and the unrecorded SU determinations (immutability, revocation/replay posture, integrity events, change tolerances, FA boundary) are ratification-material because they are load-bearing authority positions that would otherwise exist only in non-ratified artefacts (MD-2…MD-6).

With A-1 through A-5 applied and A-6 through A-13 incorporated, the ADR should be ready for the amendment-review and ratification-package stages under the established process. No REQUIRES REWORK conditions are present: no scope expansion, no ownership change, no successor-boundary modification, and no contradiction with the ratified baseline was identified.
