# WS-E-4-D3 — Eligibility Determination Rules

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D3; §5 candidate eligibility; invariants REI-1..REI-4 §8 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-1 family outcome matrices; WS-E-3-D3 (governance boundary of record) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — eligibility evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` — `validateNominatedTrigger`, `commissionedTrigger`, `outcomePermittedBy`; gate integration in `candidate.go` `produceCandidates`
- **Boundary of record:** a re-evaluation candidate may only be generated when the signal family permits Candidate outcomes **AND** eligibility rules pass **AND** the governance boundary is preserved (commission §5)

---

## 1. The rule set

A nominated proposal (`CandidateProposal.ReEvaluation != nil`) is lawful only when every rule below passes. Rules are evaluated in a fixed order; the first failure refuses production with a typed ET-1 error — every refusal is loud, never a silent drop (AC-E3-10; AC-E4-6).

| # | Rule | Subject | Determination |
|---|---|---|---|
| 1 | `WS-E4-T1` | Trigger | The nomination kind is a **commissioned permitted trigger of record** — one of the doctrine determinations (D1 pack) whose status is `Permitted`. Uncommissioned kinds (RE-5, RE-6, proposed-not-commissioned stimuli, unknown kinds) are refused, never silently re-authorised. |
| 2 | `WS-E4-T1` | Trigger | The delivered `env.SignalType` matches the trigger's signal type of record — a nomination cannot be grafted onto an unrelated signal. |
| 3 | `WS-E4-P1` | Family | **Doctrine** routes the trigger's signal type into a family whose Permitted space contains `Candidate`. (Re-checked at eligibility so the gate never depends solely on package-level state.) |
| 4 | `WS-E4-T1` | Routing | The **runtime** registry routes the signal type to the same family as doctrine. A custom registry cannot re-authorise doctrine routing (AC-E4-9, no authority leakage). |
| 5 | `WS-E4-P1` | Family | The runtime routing family permits Candidate outcomes — deployment may not undershoot the doctrine permission of record (RL-2 posture at the outcome dimension). |
| 6 | `WS-E4-C1` | Confidence | `ConfidenceObserved` is carried by RE-3 nominations only. Non-nil confidence on any other kind is refused. |

## 2. Check order in `validateNominatedTrigger`

```
commissionedTrigger(n.Kind)              → ET1 WS-E4-T1 "not a commissioned permitted trigger"
env.SignalType != det.SignalType         → ET1 WS-E4-T1 "does not match signal type"
doctrine routing + Candidate permission  → ET1 WS-E4-P1 "cannot lawfully carry nominations"
runtime routing divergence               → ET1 WS-E4-T1 "cannot re-authorise doctrine routing"
runtime permission undershoot            → ET1 WS-E4-P1 "deployment may not undershoot doctrine"
ConfidenceObserved on non-RE-3           → ET1 WS-E4-C1 "confidence carriage lawful only on RE-3"
```

## 3. Gate integration in `produceCandidates`

The WS-E-3 production gate is extended additively; a nil nomination retains exactly the WS-E-3 behaviour (F-4 Review-scope refusal, rule `WS-E3-E1`, original message — why the 26-test WS-E-3 battery passes unmodified):

```go
fam, routed := rt.reg.FamilyForType(env.SignalType)
if proposal.ReEvaluation == nil {
    if !routed || fam.ID != FamilyReview { … RuleWSER3E1 … }   // WS-E-3, unchanged
} else if err := validateNominatedTrigger(rt.reg, env, proposal.ReEvaluation); err != nil {
    return err                                                  // WS-E-4 gate, rules above
}
```

Only `Candidate`-class handlers are consulted at all (RC-1, unchanged from WS-E-3), and foreign-handler deliveries retain the WS-E-2 F-1 fallback (no contract of record → no lawful production path).

## 4. Eligibility preserves the branch, not the boundary

| Invariant | How eligibility preserves it |
|---|---|
| REI-1 (Candidates, never decisions) | Eligibility decides **whether a candidate may exist**; the produced artefact is still a `ReviewCandidate` at `GovernanceIntake` with a derived `Recorded` intake. No eligibility rule records anything beyond candidacy. |
| REI-2 (no direct mutation) | Eligibility reads doctrine and runtime registries; it writes nothing to knowledge, assertion, engram or confidence estates. `ConfidenceObserved` is validated carriage, not mutation (D2 pack §5). |
| REI-3 (replayable/attributable/auditable) | Eligibility never bypasses the lineage/attribution floors — RL-1 validation and `HR-5` attribution still run downstream at ledger and replay (RAT-E4-F1/F2, PASS). |
| REI-4 (RL-1, RL-2) | Rules 3–5 enforce the family permission floor (RL-2 posture); durable witness identifiers are enforced structurally at the ledger (RL-1), untouched by nomination. |

## 5. Test evidence (D3-relevant)

| Test | Rule exercised | Result |
|---|---|---|
| `TestRATE4G1NewEvidenceProducesCandidate` | rule set passes end-to-end (RE-1) | PASS |
| `TestRATE4GuardProposedNotCommissionedRefused` | rule 1 — proposed-not-commissioned kinds refused `WS-E4-T1` (DissonanceDetected, MaturityEvidenceObserved) | PASS |
| `TestRATE4GuardGovernanceActNeverSelfCandidated` | rules 1+3 — RE-5 refused; candidate-class handler cannot even be registered against F-6 | PASS |
| `TestRATE4DriftRoutingReauthorisationRefused` | rule 4 — drift registry refuses production, records architecture defect at verification | PASS |
| `TestRATE4DriftPermissionUndershootRefused` | rule 5 — permission undershoot refused at contract registration and recorded at verification | PASS |
| `TestRATE4F6ReplayFabricatesNomination` | `WS-E4-C1` — confidence carriage violation refused (also at replay, D4 pack) | PASS |
| `TestRATE4GuardPlainWSER3CandidacyCoexists` | gate additivity — nil nomination unaffected | PASS |

*End of WS-E-4-D3.*
