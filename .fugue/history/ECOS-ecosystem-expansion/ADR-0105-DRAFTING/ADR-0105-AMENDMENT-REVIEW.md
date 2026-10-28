# ADR-0105 Amendment Review

**Reviewed:** 2026-10-27
**Reviewer:** Current Fugue Executor
**Artefact:** `docs/adr/ADR-0105-provenance-trust-integrity.md` (post-amendment, 1,157 lines; was 777)
**Amendment basis:** ADR-0105-DRAFTING/ADR-0105-DRAFT-REVIEW.md (PASS WITH AMENDMENTS), A-1…A-13 accepted by authority direction

---

## 1. Executive Summary

All thirteen accepted amendments have been applied to the live draft using the established lettered-insertion convention (4B, 6A/6B, 7A, 8A, 9A, 11A, 18B/18C/18D, 21A, NR-9/NR-10, RA-9). The architecture was not redesigned: every amendment records authority-determined positions already held by the Topic 4 Shared Understanding, the ADR-0105 commission, or the ratified baseline. No ownership changed, no scope expanded, no successor boundary moved, and no new architectural concept was introduced. The ADR remains `Status: Draft`; no ratification, README, or commit actions were performed.

Verification found zero partially applied amendments, zero duplicate sections, and zero contradictory remnants (the draft-review's "implementation concerns" wording is fully replaced; no other conflicts exist).

---

## 2. Amendments Applied

| Amendment | Disposition | Location (post-amendment) |
|---|---|---|
| **A-1** Estate & earlier-baseline relationships + consumption guardrail | Applied — Present | §18C (L859–935): ADR-0005/0010/0011/0012/0013 (Consumed), ADR-0019/0048 (Clarified), ADR-0020/0021/0022/0007/0018/0054 (Consumed); guardrail acknowledging RegistrySignature, trust_rank, TrustScale, SecurityLevel, provenance chain machinery, governance-fatal machinery, attestation surfaces |
| **A-2** Forward Architectural Concerns | Applied — Present | §21A (L1078–1123): nine commission §10 concern classes; DQ-1…DQ-7; SU OQ-3/OQ-4; explicit recorded-not-adopted marking; Open Questions Review linkage (commission §11) |
| **A-3** Provenance immutability, revocation, replay posture | Applied — Present | NR-10 (L256–260: immutability, no-rewrite by trust/integrity/governance); §6A.1–6A.3 (L355–399: immutable provenance; revocation preserves traces/logs/provenance; replay is new execution under current trust/governance; ADR-0104 ownership preserved) |
| **A-4** FA-1…FA-6 foundation-vs-policy + §19 alignment | Applied — Present | §4B (L262–290: surfaces established; trust decisions, governance policy, org-specific integrity rules NOT established); §19 Negative reworded to "future architectural concerns… recorded, not resolved, in §21A" (L974–976) |
| **A-5** Transport-integrity posture | Applied — Present | §10.1 (L608–618): `verify_signatures=False` estate fact and recorded boundary hazard; ADR-0103 §11.6 routing; explicit ADR-0105 governance responsibility; signature verification remains integrity input (§8.2) |
| **A-6** Participation surfaces | Applied — Present | §11A (L692–706): resolution-time (ADR-0104 §14) vs admission (ADR-0104 §10.4) surfaces distinguished, not collapsed (ADR-0104 §21); ADR-0103 §14.1 grant cited; ADR-0104 ownership preserved |
| **A-7** Auditability + integrity/governance events | Applied — Present | NR-5 expanded (L200–202: trust participation, integrity evaluation, provenance evaluation, governance consequences auditable); §8A (L517–534: original/current hash, integrity status, failure reason; governance events as independent records; neither rewrites provenance) |
| **A-8** Change tolerance + RA-9 | Applied — Present | §9A (L576–588: Integrity State → Governance Decision → Operational Consequence); RA-9 (L1027–1033: automatic-execution-failure rejected) |
| **A-9** Provenance evaluation inputs | Applied — Present | §6B (L401–423): full minimum chain (User/Role → Assembly → Scena → Registry Object → Plugin Distribution → Plugin Version → Namespace); plugin-of-origin as architectural fact; publisher identity preserved; ADR-0101 implementation dependency recorded |
| **A-10** Determinism composition | Applied — Present | §18B (L843–857): trust/integrity findings as recorded inputs, frozen at point of consumption; ADR-0096 replay identity and ADR-0104 frozen-selection ownership preserved; no alternate replay logic |
| **A-11** ADR-0006 relationship | Applied — Present | §18D (L937–943): compatibility owned by ADR-0006, consumed, not redefined |
| **A-12** Composite trust layering | Applied — Present | §7A (L470–484): plugin declares / runtime evaluates / engines apply / governance determines; declaration is evidence, not evaluation; ownership map stated |
| **A-13** NR-9 | Applied — Present | NR-9 (L250–254): governance consequences SHALL follow findings, SHALL NOT produce findings |

---

## 3. Review Objectives Validation (Phase 2)

**Amendments present:** all 13 — verified by structural grep (section headers at L250–L1078 as tabled above). Zero missing, zero partial.

**No contradictory text remains:** the single contradiction flagged at draft review (§19 "implementation concerns") is replaced; grep confirms no residual occurrences. No amendment contradicts another: NR-10/§6A (immutability) is consistent with §8A (events are *additive* records, not rewrites); §9A/RA-9 (governance-determined consequences) is consistent with §9.2/NR-9; §18B (recorded inputs) is consistent with §6A.3 (replay under current trust) because replay is a *new* execution whose inputs are recorded at consumption time; §18C (estate consumed/clarified) is consistent with §18A and the guardrail.

**Structural integrity:** no duplicate sections created (all insertions used unique anchors); lettered-insertion convention (3A/4A/4B/6A/6B/7A/8A/9A/11A/18A/18B/18C/18D/21A) preserves valid section ordering and matches the ADR-0102–0104 precedent; cross-references added by amendments (§4B via §18C, §8.2 via §10.1, §9A via RA-9, §21A via §19/§18C) resolve to existing sections; Open Questions remain coherent and untouched (OQ-1…OQ-7) with new deferral destinations correctly pointing at §21A rather than mutating the OQ set.

---

## 4. Remaining Concerns

- **Inferred (non-blocking):** §6B records the provenance chain and plugin-of-origin as provenance-evaluation concerns while the estate cannot yet materialise Distribution/Version links (dependency note recorded; D2 4.2). This is correctly a record, not a remediation claim — implementation belongs to successor work under ADR-0101.
- **Inferred (non-blocking):** §18C marks ADR-0013 and ADR-0022 as Consumed "estate machinery" without a successor disposition for their governance semantics; this is deliberate — governance-policy architecture is a Forward Architectural Concern (§21A), not ADR-0105 scope.
- **Observed (non-blocking):** the estate estate trust vocabulary (`trust_rank`/`TrustScale`/`SecurityLevel`) predates the ADR-0099 vocabulary regime; the §18C guardrail acknowledges rather than harmonises it. Any harmonisation is future alignment work, correctly not attempted here.
- **Observed (non-blocking):** SU DQ-5 (deterministic build guarantees) is recorded in §21A; no determinism claim is made anywhere in the ADR that would conflict with ADR-0096.

None of these are ratification blockers; all are recorded postures consistent with the commission's participation-only, foundation-not-policy direction.

---

## 5. Boundary Confirmation

- **ADR-0101:** preserved — identity/manifest/distribution/registration consumed, not redefined (§15, P-2); §6B's dependency note does not assign ADR-0101 implementation work to ADR-0105.
- **ADR-0102:** preserved — capability/trait/matching untouched (§16); no amendment introduces capability or trait language.
- **ADR-0103:** preserved — observation/federation/filtering/freshness untouched; §10.1 expansion explicitly states transport-integrity ownership does not transfer observation ownership ("Observation remains ADR‑0103"); §10.2/§10.3 acceptances unchanged.
- **ADR-0104:** preserved — §11A explicitly preserves resolution/admission/candidate-set ownership; §18B preserves frozen-selection composition; §6A.3 preserves Deterministic Replay Inputs ownership; failure behaviour untouched (§11.4 unchanged).
- **ADR-0106:** preserved — §3A guard unchanged; no grammar/syntax/operator/collection language added by any amendment.
- **ADR-0096:** composition preserved — §18B adds a compositional clause without weakening deterministic selection; §18A's ADR-0096 entry unchanged.
- **ADR-0006:** preserved — §18D records compatibility non-ownership.
- **ADR-0100 A5:** preserved — no identity-resolution mechanism introduced by any amendment; §18A ADR-0100 entry unchanged.

---

## 6. Ratification Readiness Assessment

**Verdict: PASS.**

All accepted amendments (A-1…A-13) are fully applied with zero missing, zero partial applications, and zero contradictions. The draft-review's ratification-material findings (estate relationships, forward concerns, immutability/revocation/replay, FA boundary, transport posture) are all resolved as recorded positions, and every clarification is incorporated. Boundaries against ADR-0101–0106, ADR-0096, ADR-0100 and ADR-0006 are confirmed intact. The architecture remains faithful to the Topic 4 Shared Understanding and to the commission's foundation-vs-policy direction.

No ratification activity was performed: the ADR remains `Status: Draft`; no README changes; no commits. The established next steps under the programme lifecycle are final validation and ratification-package preparation when commissioned.