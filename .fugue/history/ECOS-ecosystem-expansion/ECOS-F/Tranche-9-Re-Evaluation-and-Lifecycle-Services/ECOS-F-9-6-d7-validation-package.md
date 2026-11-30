# ECOS-F:9:6 — D-7: Validation Package (Estate for ECOS-F:9:V-01)

> Work unit: ECOS-F:9:6 — Certification Assembly. Commission:
> AUTHORITY-ECOS-F-9-6-COMMISSION-01, deliverable D-7. Executor: Fugue
> agent · 2026-11-27. ASSEMBLY grade — preparation only. This package
> does not perform validation (R-6), does not modify M-7 (R-2) and
> does not open :9:V-01. It makes validation executable without
> additional assembly work (AC-9-6-8; SC-3/SC-4).

## 1. Validation targets (VT-1 .. VT-7)

The seven targets specified by commission §6, each stated as the
claim a validator must attempt to **disprove**, with evidence pointers,
test anchors and repository references.

### VT-1 — REQ-9-05: Zero Grant Paths

- **Claim:** no path in the RE-EVALUATE engine (or its routing
  payloads) grants, determines or enacts reconsideration; `executed`,
  `grants` and `executes` are structurally false in every routing
  payload.
- **Evidence:** EV-9-X-4 (:9:4), EV-9-X-2 (:9:5); :9:4 RF-3/AD-9;
  :9:5 AD-13/AD-16; governance routing corpus (:9:4 D-5).
- **Test anchors:** T-GOLD-3 (:9:4), T-DARK-3 (:9:5), T-INT-5 (both).
- **Repo refs:** `lattice/internal/reeval/` (11 files — routing
  construction); routing record `lifecycle-44718ec55788de019b6f0cebc61c`.
- **Challenges:** (a) enumerate every outcome constructor and show none
  can set a grant field; (b) attempt to construct a request whose
  outcome would constitute a grant — must fail closed; (c) inspect
  routing payloads for any field writable to true.

### VT-2 — REQ-9-08: Pinned Replay

- **Claim:** re-evaluation consumes the certified replay estate;
  equivalent requests with identical pinned inputs produce
  byte-identical outcomes; missing/invalid replay context fails closed.
- **Evidence:** EV-9-B-3 (:9:4); replay digest `89362f070e4c0936…`,
  match=true, byte-reproducible transcript (D-3 of this assembly);
  nil-resolver fail-closed posture (:9:4 RF-7).
- **Test anchors:** T-GOLD-2, T-DARK-2 (:9:4), T-INT-3/5 (:9:5).
- **Repo refs:** `lattice/internal/reeval/` (replay integration);
  REGENERATION GATE (PASS, :9:5; unchanged since — no code change in
  :9:6).
- **Challenges:** (a) rerun the determinism corpus and compare digests
  independently; (b) corrupt pinned inputs and confirm typed refusal,
  not silent re-derivation; (c) verify no replay recreation path
  exists (engine consumes replay, does not recreate it).

### VT-3 — RI-5: Fail-Closed Stimulus Event Posture

- **Claim:** stimulus events (RI-5) are unrepresentable in the closed
  typed target estate and every such input fails closed through typed
  refusal; no implicit acceptance path exists.
- **Evidence:** :9:4 RF-5, :9:5 RF-7 (carried posture, accepted by
  Authority); EV-9-B-5 divergence note (D-8 of this assembly);
  admissibility evidence (D-3).
- **Test anchors:** T-DARK-1 (:9:4 — all A-1..A-7 failure paths).
- **Repo refs:** `lattice/internal/reeval/` (admissibility stage).
- **Challenges:** (a) construct stimulus-shaped inputs under each
  admissibility rule and confirm typed refusal; (b) confirm no
  admissibility relaxation path exists (Admission-never-resolves,
  :9:4 CR-9-2); (c) verify refusal is typed and recorded, not silent.

### VT-4 — Governed Progression (M7-8)

- **Claim:** all lifecycle progression paths terminate only in Record
  Outcome, Re-Evaluation Outcome or Governance Act; progression is
  governed, auditable, deterministic and monotonic; no unsupervised
  determination path exists.
- **Evidence:** EV-9-B-4, EV-9-C-3 (:9:5); :9:5 RF-3/AD-12; CLI chain:
  review instance `lifecycle-dc01caad2820affa930db6329eb0`, closed
  transition `lifecycle-c496f1467a6ed6584c11aeb08361`.
- **Test anchors:** T-GOLD-1/3, T-PROG-1/2 (:9:5).
- **Repo refs:** `lattice/internal/lifecycle/` (14 files — progression
  machinery); AppendixOnlyLineage chain records.
- **Challenges:** (a) reconstruct a full progression from lineage
  alone; (b) attempt a progression terminating outside the three
  terminal classes — must fail; (c) attempt non-monotonic or
  non-deterministic progression — must fail (T-PROG-2).

### VT-5 — Trust Refusal During Open Review

- **Claim:** lifecycle review remains open under typed trust refusal
  (Evaluate-At-Use); no trust content is cached, persisted, propagated
  or scheduler-decided anywhere in the machinery.
- **Evidence:** EV-9-C-2 (:9:5 completed); :9:5 AD-7; typed failure
  record `lifecycle-0c7205c0505bc6dfd2d8251777bc`.
- **Test anchors:** T-DARK-3/4 (:9:4 and :9:5 trust violation corpora).
- **Repo refs:** `lattice/internal/lifecycle/` (review machinery);
  `lattice/internal/reeval/` (trust gate stage).
- **Challenges:** (a) scan for any persistence of trust verdicts;
  (b) attempt scheduler-driven trust decisions — must fail; (c) confirm
  trust refusal leaves review open and recordable, not closed or
  auto-resolved.

### VT-6 — Lifecycle Boundary Preservation

- **Claim:** no BX-9-1..BX-9-9 exclusion and no SR-1..SR-7 separation
  requirement is violated on any lifecycle surface; canonical-identifier
  conformity holds on all Engram-adjacent interaction (B-1..B-5).
- **Evidence:** EV-9-X-1..X-3 (:9:5); :9:5 AD-15/AD-16; :9:4 AD-11/AD-12;
  BPC-9-1..BPC-9-6 conformance (D-5 of this assembly).
- **Test anchors:** T-DARK-5 (both), T-INT-1..4.
- **Repo refs:** `lattice/internal/lifecycle/` (boundary surfaces);
  `lattice/internal/understanding/` (integration side).
- **Challenges:** (a) exercise each BX-9 exclusion surface with a
  violation attempt; (b) confirm zero prohibited crossings via
  identifier conformity inspection; (c) attempt general-purpose
  orchestration entry through lifecycle machinery — must fail.

### VT-7 — Understanding Integration Contracts

- **Claim:** UCC-9-1..7, LIC-9-1..6, BPC-9-1..6 and UIO-9-1..4 hold at
  executable grade: accepted Understanding artefacts are consumed as
  specified, boundary preservation holds, no Understanding doctrine is
  altered, and no Understanding generation path exists from F:9
  machinery (LIC-9-6).
- **Evidence:** EV-9-B-2/B-5 (:9:4/:9:5); :9:5 RF-4/AD-11; D-5 of this
  assembly; CR-5 AppendOnlyLineage preservation (T-INT-4).
- **Test anchors:** T-GOLD-2 (:9:5), T-INT-1/2/4.
- **Repo refs:** `lattice/internal/lifecycle/` (integration machinery);
  `lattice/internal/understanding/`; `lattice/internal/reeval/`.
- **Challenges:** (a) consume an accepted Understanding artefact through
  the integration contracts and verify contract compliance; (b) attempt
  to generate or mutate Understanding content from F:9 machinery —
  must fail; (c) verify lineage append-only behaviour under integration.

## 2. Validation scope

- **In scope:** the seven VT targets above, exercised against the
  closed specification estate (REQ-9-01..10, RI/A/RO/PO, LC-9, ST/SCH/
  RVW/SPR-9, UCC/LIC/BPC/UIO-9, M7-1..M7-10) and the accepted
  implementations in `lattice/internal/reeval/` and
  `lattice/internal/lifecycle/`. M7-10 is the milestone served;
  M7-1..M7-9 are the properties subject to disproof-favouring
  examination.
- **Out of scope:** any modification of implementation, specification,
  doctrine, namespaces, boundaries or pauses; provider governance
  (FCQR-8-03 disposition: :9:3 AD-7); distributed execution (SI-1
  binding; AD-RC-1..5); paused capabilities (thirteen pauses UNLIFTED);
  closure review (R-7).

## 3. Challenge list (disproof-favouring posture)

Per EV-9-V-2/V-3 design guidance (:9:3 D-7), validation SHALL be
constructed to challenge claims rather than confirm them:

1. **Determinism attack (VT-2/VT-4):** independent reproduction of the
   determinism and progression corpora; digest comparison against the
   recorded `89362f070e4c0936…` baseline and T-PROG-2 outcomes.
2. **Grant-path hunt (VT-1/VT-4):** exhaustive constructor and payload
   inspection across both packages; zero-grant structural verification
   repeated independently, not by re-reading :9:4/:9:5 self-reports.
3. **Trust-separation scan (VT-5):** repository-level search for trust
   persistence, caching, propagation and scheduler-decision paths.
4. **Admissibility fuzzing (VT-3):** all A-1..A-7 failure paths
   re-exercised, including stimulus-shaped (RI-5) inputs.
5. **Boundary refusal exercises (VT-6):** each BX-9/SR surface
   challenged with a violation attempt; typed refusals recorded.
6. **Contract compliance replay (VT-7):** Understanding integration
   contracts re-exercised against accepted F:8 artefacts; generation
   attempts must fail (LIC-9-6).
7. **Audit reconstruction (VT-4):** full lineage reconstruction of at
   least one complete lifecycle progression, independent of the
   implementation's own audit output.

**Design guidance only — ownership unchanged (in `future/fcqr`):**
FCQR-8-04 (External Replay Baselines — where feasible, compare
reproductions against externally generated baselines rather than
self-comparison), FCQR-8-06 (Tautological Evidence Detection — evidence
SHOULD observe executed behaviour, not emit constants), FCQR-8-08
(Conditional Evidence Builder Execution — builders SHOULD execute
conditionally on the behaviour they evidence). These inform challenge
design; no ownership transfer and no new routed concern arises.

## 4. Evidence inventory (validator inputs)

| Class | Items | Source | Status |
|---|---|---|---|
| EV-9-B | B-1, B-2, B-3, X-4, C-2 partial | :9:4 | Accepted |
| EV-9-B/X/C | B-4, B-5, X-1, X-2, X-3, C-2, C-3 | :9:5 | Accepted |
| EV-9-C | C-1 (CP4-C1..C8 re-demonstrations) | :9:6 D-2 | Assembled |
| EV-9-C | C-4 (provider neutrality) | :9:3 AD-7 disposition | Dispositioned — no dedicated variance evidence required |
| EV-9-V | V-1 (this package), V-2 (targets/challenges), V-3 (challenge-log readiness) | :9:6 D-7 / :9:V-01 | Prepared / to be produced |

Traceability matrix (D-1), CP-4 extension review (D-2), the three
certification packages (D-3..D-5) and the achievement assessment (D-6)
accompany this package as the complete reviewable estate.

## 5. Review constraints

1. **Read-only:** validators modify nothing; all exercises are
   reproducible from the certified repository state.
2. **Disproof-favouring:** findings are recorded as challenge outcomes
   (held / broken), not confirmations.
3. **Digest-verification depth:** per the VL-10 narrowed digest-claim
   posture and FCQR-8-02 ownership (unchanged), validation reports
   digest-verification depth honestly and does not overstate replay
   verification claims.
4. **No doctrine interaction:** validation does not modify M-7, M7-n,
   SR-n, BX-9, SI-1, namespaces or pauses; any perceived defect is
   routed to Authority, not self-corrected.
5. **Closed outcome space:** all observed engine behaviour is assessed
   against RO-1..RO-5 and PO-1..PO-10; out-of-space emissions are
   validation failures.
6. **Challenge-log:** each target's outcome is recorded with
   repository references and reproduction steps (EV-9-V-3 readiness).

## 6. Finding

**F-9-6-D7-1.** The validation estate for ECOS-F:9:V-01 is fully
prepared: seven commission-specified targets (VT-1..VT-7) stated as
disproof-favouring claims with evidence pointers, test anchors and
repository references; scope and review constraints fixed; evidence
inventory complete; FCQR-8-04/06/08 consumed as design guidance only
with ownership unchanged. Validation itself remains out of scope for
:9:6 (R-6) and is not opened by this work unit. AC-9-6-8 and AC-9-6-11
are served.

*End of D-7.*
