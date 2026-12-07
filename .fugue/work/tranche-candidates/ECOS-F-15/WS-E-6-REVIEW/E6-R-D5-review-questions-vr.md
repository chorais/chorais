# E6-R-D5 — Review Questions & Specific Review Requirements (E6-RQ-1..10, VR-1..VR-5)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-6-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §2, §5 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/execution.go`; all WS-E-6 packs; test battery 45/45 PASS (fresh run 2026-12-07)

---

## 1. Core review questions (act §2)

- **E6-RQ-1 — Can governance decisions be represented safely? YES.** Closed GD-1..GD-5 vocabulary (refuses expansion — `TestWSER6DecisionModelClosure`, PASS); identity-derived decisions (asserted identities refuse — F5 posture); mandatory provenance (`TestWSER6DecisionProvenance`, PASS — intake and replay floors); Candidate ≠ Decision enforced at the metadata boundary (`TestWSER6GuardMetadataExecutionKeys`, PASS — every reserved execution key refused). Evidence: WS-E-6-D3 §1–3; rules `WS-E6-D1`, `WS-E6-R1`.
- **E6-RQ-2 — Can governance decisions produce lawful consequences? YES.** Only GD-1 executes; the consequence class is derived from the candidate's structural carriers, never asserted (`consequenceForCandidate` — refusal paths WS-E6-E1); promotion classification of record gates every execution (F4/D5, PASS). Evidence: G1/G2/G3 (lawful consequence per branch); I1/I4/I5/I6 (full chains per branch) — all PASS.
- **E6-RQ-3 — Can execution replay? YES.** `ReplayDecision`/`ReplayExecution` re-derive identities, provenance, classes and the promotion-vs-doctrine floor; the returned record is an equivalent reconstruction. Evidence: G4, G9, G12, D4, I2 (PASS); fabrication refusals F5/F6/F10/F11 (PASS).
- **E6-RQ-4 — Can execution audit? YES.** `AuditExecutions` produces deterministic decision/execution findings — replay of every record, duplicate identities, decision-of-record, candidate-of-record (RL-1), compensation obligations, concurrency counts. Evidence: G5, I3 (PASS); defect classes exercised by F1/F2/F3/F7/F9 (PASS).
- **E6-RQ-5 — Can execution compensate? YES.** Every durable consequence class generates its governance-bound compensation candidate **before** the execution record (bypass refuses — F9, PASS); the candidate is an ordinary F-4 Review candidacy deriving exactly as WS-E-3 candidacy (replayable, collapsible — D8, PASS); pending compensation satisfies the obligation without duplication. Evidence: G11, D8, I6 (PASS). VR-1: §2.1 below.
- **E6-RQ-6 — Can duplicate execution be detected and suppressed? YES.** Identity derivation collapses same-decision attempts (recorded operational suppression — G10/D6/F7, PASS); cross-decision attempts classify by the CM matrix (CM-2 collapse — G9; CM-3/CM-1 classified refusal — D9; PASS); duplicate decision replay preserves the execution of record (D7, PASS); the audit independently defects any duplicate identity that reaches the ledgers (D6 §2.5/§2.9).
- **E6-RQ-7 — Does replay preserve causality? YES.** RSQ-1 order is structural: the chain begins at the candidate, requires the decision of record citing that candidate's intake, requires the execution's provenance to equal the decision of record's, and closes over the compensation outcome — replay explains *why the consequence exists*, never begins from Outcome Only or Execution Only (RSQ-2; F1/F6/F11 refusals, PASS). Evidence: G6, I1, D4 (PASS).
- **E6-RQ-8 — Has governance remained outside the runtime? YES.** No decision-creation path exists (source inspection: the only non-test `GovernanceDecision` constructions are zero-value refusals in replay); candidate records are never mutated by execution (status remains `GovernanceIntake` — I7, PASS); PP-C Human Review is the classification of record for every type (the recorded accepted decision IS the governance act). Evidence: `TestWSER6PromotionDefaultSafetyRule`, `TestWSER6ReadinessGates` (PASS — governance-bypass defects block gates B/E rather than being ignored).
- **E6-RQ-9 — Can execution be reconstructed as Candidate → Decision → Execution → Outcome? YES.** `ReplayExecutionChain` steps 1–4 in RSQ-1 order; every link re-derives and cross-references. Evidence: G6, I1, D4, I2 (PASS).
- **E6-RQ-10 — Do rollback and compensation remain consistent with MUT-1..8? YES.** No direct rollback of durable knowledge is authorised (`TestWSER6GuardNoDurableRollback` asserts `RollbackAllowed=false` on every durable row, PASS; F8 exercises the boundary, PASS); compensation operates through governance-bound candidacy — the runtime proposes a counteracting candidacy and governance decides, so execution never mutates the knowledge plane directly (RC-3/RC-4 posture; I7, PASS). RB-1 is confined to transient lifecycle state. The doctrine Understanding Proposes · Governance Decides · Execution Realises holds across the execution layer.

## 2. Specific review requirements (act §5)

### VR-1 — Is lawful compensation generation before execution recording sufficient to satisfy the compensation doctrine? — **SATISFIED (sufficient, with disclosed posture)**

Three properties compose to close the doctrine:

1. **Ordering**: `generateCompensation` runs before `RecordExecution`; a generation failure refuses the execution — an execution of record without its governance-bound compensation candidacy cannot exist (WS-E6-D4 §1.7; F9, PASS).
2. **Independence**: the audit re-derives the obligation from the ledgers (`compensation-of == ExecutionID` scan) — an execution that somehow reached the ledger without its candidacy defects loudly (WS-E-6-D6 §2.8), so the ordering guarantee is not the sole enforcement layer.
3. **Governance-boundness**: the compensation candidacy is an ordinary F-4 Review candidacy at governance intake — it compensates nothing by itself; only its own future governance decision can execute the counteracting consequence (RC-3/RC-4 preserved). This is exactly the RB-2 doctrine: durable knowledge compensates through governance, not through runtime mutation.

Disclosed posture (finding F-6): candidacy is generated for every durable class, Knowledge included — a conservative superset of the ADDENDUM-02 §3 examples.

### VR-2 — Does replay validate lawfulness or collection equality for execution chains? — **LAWFULNESS (recorded determination)**

`ReplayExecutionChain` validates each link's *lawfulness of record* — derivation floors, cross-references, provenance equality, closed vocabularies — and collects the compensation outcome by `compensation-of` reference. It does **not** require collection equality against a recorded chain snapshot: the reconstruction is a re-derivation, and a lawfully-derived link is accepted even if the surrounding collection has grown (e.g. a later compensation added to a completed execution is discovered and replayed, not treated as divergence).

Classification: **implementation behaviour, not architecture-determined** (WS-E-5 D3-F1 precedent posture). The behaviour strengthens replay utility; the tightening path, should the Authority require it, is to compare the presented chain against the recorded chain surfaces at replay. Recorded as finding F-5.

### VR-3 — Are PP-A / PP-B / PP-C implemented separately from the selected policy outcome? — **YES**

The three behaviours are implemented in `checkPromotionGate` as independent mechanisms: PP-A refuses outright (guard-tested — F4, PASS), PP-B proceeds only against a pre-declared policy of record and lawfully withholds otherwise (`preDeclaredExecutionPolicies()` — D5, PASS), PP-C proceeds under the recorded governance act. The **selected outcome** lives entirely in the doctrine matrix (`PromotionClassificationMatrix` — all PP-C) and the policy input (`preDeclaredExecutionPolicies` — empty). Mechanism and outcome are separable: a future Authority act can authorise PP-A for a class (after APS-1..5) or declare a PP-B policy without touching `checkPromotionGate`.

### VR-4 — Is PP-C everywhere an acceptable programme posture or a temporary implementation convenience? — **ACCEPTABLE PROGRAMME POSTURE (recorded determination)**

Three grounds:

1. **Doctrine-grounded**: ADDENDUM-01 §6 makes PP-C the default until positively justified; no APS-1..5 justification for any candidate class exists in the estate — PP-C-everywhere *is* the commissioned posture, not a shortcut around it.
2. **Structurally enforced, not convenient**: the posture is enforced at execution (promotion gate), at replay (promotion-vs-doctrine floor), at audit (duplicate/promotion findings) and by guard test (`TestWSER6PromotionDefaultSafetyRule` asserts every row PP-C and doctrine-sourced); the runtime cannot widen it by configuration (VR-3 separation).
3. **Risk-proportionate**: WS-E-6 is the highest-mutability milestone to date (Authority scrutiny directive, commission ADDENDUM-02 §1); defaulting every automatic path to Human Review until the Authority positively justifies one is the conservative posture the directive demands.

Disclosure (finding F-4): any future widening of any class to PP-A/PP-B is an Authority act through the doctrine matrix and policy registry — the mechanism awaits it without enabling it.

### VR-5 — Can Execution Identity, Decision Identity, Compensation Identity be fabricated? — **NO (verified)**

All three identities are deterministic derivations re-derived at every consumption point:

- **Execution Identity** — `deriveExecutionID(DecisionID, ConsequenceClass)`; re-derived at ledger record, replay and audit; forged or divergent identities refuse (F10/F11, PASS).
- **Decision Identity** — `deriveDecisionID(IntakeID, Class, DecidedBy)`; re-derived at intake, ledger record and replay; asserted identities refuse (F5 posture, PASS); the intake reference itself must derive from the decision's own candidate (`deriveIntakeID(CandidateID)` floor).
- **Compensation Identity** — `deriveCandidateID(FamilyReview, deriveTriggerDigest("ExecutionCompensation:<Code>", EventID, Subjects))`; derived exactly as WS-E-3 candidacy, re-derived at collapse (pending compensation — D8, PASS) and at replay (chain Step 4 `ReplayCandidate`). A caller cannot mint a lawful compensation identity for an execution that does not exist: the `compensation-of` carriage must cite an execution of record (WS-E6-E1 refusal; F5 posture).

No fabrication path was found; every attempted fabrication class in the battery refuses by name.

*End of E6-R-D5.*
