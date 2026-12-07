# E7-R-D5 — Review Questions & Specific Review Requirements (E7-RQ-1..10, VR-1..VR-5)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-7-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §2, §5 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/replay.go`; all WS-E-7 packs; test battery 34/34 PASS (fresh run 2026-12-07)

---

## 1. Review questions (act §2)

- **E7-RQ-1 — Can replay requests be represented safely? YES.** The request of record carries RL-1 lineage validated before any behaviour executes (F3, PASS — nothing recorded on refusal); closed target kinds; mandatory attribution (F4, PASS); runtime-derived identity (`TestWSER7GuardRequestIdentity`, PASS); CXL-1 context floor. Evidence: WS-E-7-D1 §1–3; rules `WS-E7-D1`, `WS-E7-R1`.
- **E7-RQ-2 — Can replay requests be executed lawfully? YES.** The request dispatches into F-8 as a ReplayRequested signal with Source forced to Replay (ADDENDUM-05 §10; `TestWSER7GuardReplaySourceCarriage`, PASS); the runtime handler of record re-validates carriage, target and declared identity before routing; duplicates collapse onto the outcome of record with a recorded `ReplaySuppressed` disposition (D1/D4, PASS) — never a silent drop; a dispatch producing no outcome is a loud X1 refusal (no silent replay loss, AC-E7-6).
- **E7-RQ-3 — Can replay outcomes be classified correctly? YES.** Assignment is deterministic per target path over the closed RO-1..RO-5 space (candidate: RO-1/2/3/4; execution: RO-1/4/5); an unclassified class refuses at the ledger (F6, PASS) and the closure guard refuses expansion and case variants (`TestWSER7ReplayOutcomeClosure`, PASS); the catalogue rows carry DG-10 meanings verbatim in posture (G6, PASS).
- **E7-RQ-4 — Can replay outcomes be replayed? YES.** The replay behaviour is deterministic — two independently constructed runtimes produce DeepEqual outcomes including execution chain digests (G7, PASS); duplicates collapse onto the outcome of record without alteration (D1/D5, PASS); the ledger is append-only with defensive-copy reads.
- **E7-RQ-5 — Can replay outcomes be audited? YES.** `AuditReplays` is a deterministic ten-point audit (G5 zero findings over a lawful estate, PASS; I4, PASS); postured outcomes (RO-4/RO-5) verify through their own evidence of record rather than by re-running their refusals (WS-E-7-D5 §2 — the escalated estate audits clean, `TestWSER7ExecutionReplayEscalated`, PASS).
- **E7-RQ-6 — Can replay identity be reconstructed? YES.** `deriveReplayIdentity` is a deterministic digest over target and lineage alone; identity is re-derived at record, at dispatch (a declared identity that does not reproduce refuses, RAT-E7-F6 posture) and at audit; a forged identity refuses at the ledger and the readiness gates demonstrate a forged chain digest blocking Gate D (`TestWSER7GuardRequestIdentity`, `TestWSER7ReadinessGates` — PASS).
- **E7-RQ-7 — Do replay requests preserve lineage? YES.** RL-1 is enforced at the request, at the handler carriage, at the ledger record and re-checked by the audit — four layers; a lineage-less request records nothing (F3); outcome records embed the request lineage verbatim.
- **E7-RQ-8 — Has replay remained subordinate to governance? YES.** Replay creates no governance decisions (F2/I6 — the decision ledger is untouched), never self-authorises authority (a refused chain is recorded RO-5 and escalates one bounded HR-8 hop — the DeadLettered disposition is the concern trigger of record; `TestWSER7ExecutionReplayEscalated`, PASS with audit clean), and the contract of record is Observer-class with an explicit non-governative escalation field. Gate E blocks on boundary-rule defects by construction.
- **E7-RQ-9 — Has replay remained side-effect controlled? YES.** The full mutation surface is exercised: candidate, decision and execution estates are DeepEqual across candidate and execution replay (F1, PASS), the replay carriage produces no Failed/DeadLettered record of its own (`TestWSER7GuardNoReplayMutation`, PASS), and the derived candidate exists only as a classification input — never written. Replay observes, classifies, records — nothing more (RI-1/RI-2).
- **E7-RQ-10 — Can replay reconstruct Candidate → Decision → Execution → Outcome without fabrication? YES.** Execution replay re-derives the chain in RSQ-1 order through the WS-E-6 `ReplayExecutionChain` (each link re-derives and cross-references — replay explains why the consequence exists), records RO-1 with the re-derived `ChainDigest`, and refuses on any chain lawfulness failure by recording RO-5 and escalating rather than fabricating a reproduction (I7, G7 — PASS). Identity, digest and lineage are all re-derived, never asserted; every fabrication class attempted in the battery refuses by name.

## 2. Specific review requirements (act §5)

### VR-1 — Do Replay Requests remain distinct from Replay Outcomes? — **YES (distinct, by type, retention and ledger)**

Three separations compose:

1. **Type separation**: `ReplayRequest` (the transient demand) and `ReplayOutcomeRecord` (the historical result) are distinct types; a request is never persisted as a replay-ledger record — its only carriage is the RET-1 transient dispatch record.
2. **Retention separation**: the request carriage is RET-1 Transient; the outcome record is RET-3 Historical and immutable of record — the outcome, not the request, bears the F-8 replay guarantee (RL-2). Asserted by I5/G4 (PASS).
3. **Lifecycle separation**: a refused request records **nothing** (F3 — the refusal leaves zero replay-ledger entries); only an assigned outcome reaches the ledger, and duplicates collapse onto the outcome rather than re-recording the request (D1/D5, PASS).

The doctrine alignment is exact: replay explains execution; the request is the explanation demand, the outcome is the explanation of record — and the two are never conflated.

### VR-2 — Do RO-2 Equivalent and RO-3 Diverged remain correct classifications for candidate replay? — **YES (boundary of record reviewed and held)**

The boundary of record (WS-E-7-D3 §2): RO-3 is reserved for divergence that would change the candidacy's existence or governance significance — handler abstention where recorded candidacy exists, a refused replayed proposal (including governance-metadata carriage), a WS-E-4/WS-E-5 nomination-floor refusal, or a derived candidate identity that does not reproduce the recorded identity. RO-2 covers everything else: the derivation reproduces the candidacy's identity and structure while a named field differs — semantically equivalent output over different runtime artefacts, with the first differing field disclosed and never corrected.

Determination: **correct**. The RO-3 set is exactly the set where replay would otherwise fabricate candidacy or admit governance material (the RO-3 tests exercise governance-metadata carriage — `TestWSER7CandidateReplayDiverged`, PASS); the RO-2 posture discloses rather than corrects, so no equivalence is ever silently accepted. Both classes are unreachable for execution targets (chain replay is identity-derived — it reproduces or refuses; finding F-2), which is the disclosed reachability posture, not a gap. Classification is deterministic (field-by-field in fixed order — `classifyCandidateReplay`).

### VR-3 — Does RO-5 Escalated provide sufficient separation between Replay and Governance? — **YES (sufficient)**

The separation is structural, in order:

1. **Recording before escalation**: the concern is recorded RO-5 as a replay outcome of record first; only then does the refusal propagate through the existing bounded HR-8 machinery to the dead-letter sink — the DeadLettered disposition is the concern trigger of record. Replay never resolves the concern and never constructs the governance response.
2. **One bounded hop**: the escalation reuses the estate's existing HR-8 bound rather than introducing a new authority path; the runtime gains no decision-creation capability (F2/I6 — the decision ledger is untouched by replay).
3. **Auditable separation**: the audit verifies the RO-5 posture through its DeadLettered pairing (WS-E7-A1) — an RO-5 outcome without its concern trigger defects; the escalated estate audits clean (`TestWSER7ExecutionReplayEscalated`, PASS).

The doctrine holds: replay explains execution and may *raise* a governance concern; it may never *be* the governance response.

### VR-4 — Is Replay Outcome Assignment exhaustive? — **YES (exhaustive over the closed space, with disclosed per-target reachability)**

The union of assignment paths is the full closed space: candidate targets assign {RO-1, RO-2, RO-3, RO-4} and execution targets assign {RO-1, RO-4, RO-5} — every class RO-1..RO-5 is assigned by a real path, no class is unassignable, and no class outside the space can be recorded (F6; closure guard). Per-target reachability is disclosed rather than assumed: RO-2/RO-3 are unreachable for execution targets because chain replay is identity-derived — it reproduces or refuses, with no partial-equivalence posture over a chain of record (WS-E-7-D7 §2; the audit defects any such observation as unreachable X1, so the disclosure is enforced, not decorative). Finding F-2.

### VR-5 — Were Capability-Map Inputs CP-1..CP-4 treated appropriately and without scope inflation? — **YES (appropriate, no scope inflation)**

Commission §14 requires the WS-E-5 capability-map observations to be *explicitly consumed and their treatment documented* — not implemented. The treatment of record (WS-E-7-D7 §3; the `VerifyReplays` CP disclosure finding):

- **CP-1 Retention & Replay Conformance Surveillance — consumed partially**: the audit/verification estate *is* the conformance surveillance over the F-8 replay family (ten-point audit, X1/R1 floors, retention findings); surveillance beyond the replay estate was not commissioned and was not built.
- **CP-2 Escalation & Dead-Letter Evolution Behaviour — boundary-observed**: the RO-5 record-then-escalate posture consumes the existing HR-8 machinery as the concern trigger of record and auto-registers the replay handler after dead-letter, without extending dead-letter evolution behaviour itself (estate unchanged).
- **CP-3 Family & Contract Lifecycle Behaviour — future WS-E concern**: consumed as the `replayBehaviourContract()` registration posture (the contract of record conforms to the F-8 matrix); no lifecycle behaviour implemented.
- **CP-4 Suppression & De-duplication Aggregate Lifecycle — future WS-E concern**: consumed as the HR-6 collapse and `DispositionReplaySuppressed` disposition; no aggregate lifecycle implemented.

No surveillance, evolution or lifecycle capability was built beyond the commission's scope — the treatment is documented, boundary-marked and scope-preserving. No scope inflation.

*End of E7-R-D5.*
