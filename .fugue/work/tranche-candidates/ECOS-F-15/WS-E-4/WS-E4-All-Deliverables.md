# WS-E-4-D1 — Re-Evaluation Trigger Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D1 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-RETENTION-DISPOSITION-01; WS-E-3-REVIEW-DISPOSITION-01; WS-E-1 frozen family estate -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` (`TriggerDetermination`, `ReEvaluationTriggers`, `reEvaluationDeterminations`), doctrine-only source `lattice/internal/stimulus/family/family.go` (frozen WS-E-1 estate)
- **Architectural basis:** the governing universal law Stimulus → Signal → Handler → Classified Outcome (ADOPTION-01 §2) with the specialised branch Candidate → Governance → Evolution realised here for the first commissioned triggers

---

## 1. Determination method

The commission (§6) directs the implementation to evaluate six stimuli RE-1..RE-6 "at minimum" and forbids self-authorisation of additional stimuli. Each stimulus is evaluated **against the frozen WS-E-1 family matrices** — never against runtime configuration. Determinations are computed at package level from `family.AdoptedRegistry()` (the doctrine registry), so **a custom runtime registry cannot self-authorise a trigger, re-route a trigger's signal type, or undershoot a doctrine family permission** (AC-E4-9, no authority leakage).

Determination rule: a stimulus is **Permitted** only when its signal type routes (doctrine) to a family whose Permitted outcome space includes `Candidate`; **NotPermitted** when the routing family prohibits `Candidate`; **NotRoutable** when no code-level signal type label exists.

## 2. The trigger catalogue of record

| Trigger | Stimulus | Signal type | Doctrine route | Determination | Basis |
|---|---|---|---|---|---|
| RE-1 | New Evidence Observed | `DerivedAssertionProduced` | **F-2** Interpretation | **Permitted** | F-2 Permitted = {Observational, Candidate} |
| RE-2 | Evidence Contradicted | `EvidenceContradicted` | **F-4** Review | **Permitted** | F-4 Permitted = {Candidate, Observational}; Required = {Candidate} |
| RE-3 | Confidence Shift | `ConfidenceShifted` | **F-4** Review | **Permitted** | as RE-2 |
| RE-4 | Relationship Changed | `RelationshipChanged` | **F-4** Review | **Permitted** | as RE-2 |
| RE-5 | Governance Act Observed | `GovernanceActObserved` | **F-6** Governance | **NotPermitted** | F-6 Prohibited = {Operational, Candidate} — governance acts are observed and recorded, **never self-candidated** |
| RE-6 | Lifecycle Transition Observed | — (none) | **F-3** Lifecycle | **NotRoutable** | F-3 machinery is SIF-9-1..6-typed; no code-level signal type labels exist at WS-E-1 (WS-E-1 review condition C-2 routing disclosure, RETAINED AS DISCLOSURE) |

Executable evidence: `TestRATE4TriggerCatalogue` (PASS) — asserts all six determinations, family routes, statuses, non-empty bases, and determinism (two calls `reflect.DeepEqual`).

## 3. Proposed, not commissioned (commission §6 — no self-authorisation)

The implementation proposes the following additional stimuli for Authority consideration and **never gates production on them**; nominations over these signal types are refused (`WS-E4-T1`):

| Proposed stimulus | Doctrine route | Why proposed | Status |
|---|---|---|---|
| `DissonanceDetected` | F-2 | interpretive dissonance is a natural re-evaluation trigger; family permits Candidate | proposed — refused in production |
| `KnowledgeStaleObserved` | F-4 | decay observation; family permits Candidate | proposed — refused in production |
| `MaturityEvidenceObserved` | F-4 | ADR-0136 maturity evidence | proposed — refused in production |
| `RelationshipEstablished` | F-4 | relationship formation | proposed — refused in production |
| `RelationshipDecayed` | F-4 | relationship decay | proposed — refused in production |

Evidence: `TestRATE4GuardProposedNotCommissionedRefused` (PASS — `MaturityEvidenceObserved` with an RE-2 nomination and `DissonanceDetected` with an RE-1 nomination are both refused `WS-E4-T1`; zero candidacy produced). The refusal rule is deliberately the **trigger-of-record** rule: an uncommissioned kind over a routing family is an authorisation failure, not an eligibility failure.

## 4. Routing note for RE-1 (F-2 deliveries)

RE-1 is the only commissioned trigger whose signal type routes **outside F-4**. Its deliveries carry nominations lawfully under `WS-E4-T1/P1` (D3 pack); the resulting candidate still belongs to **F-4** (candidacy is a Review-family artefact regardless of the trigger's routing family) and its retention raises to RET-4 via the durable floor (`F-2.RetentionFor(Candidate)` → `DurableFloor`). This is the exact mechanism by which *generated understanding* (an F-2 carriage fact) becomes re-evaluation candidacy without mutating the understanding estate it derives from (REI-2; `TestRATE4I5GeneratedUnderstandingCandidate`, PASS).

## 5. Candidate identity invariance

The nomination does **not** participate in candidate identity: `CandidateID = deriveCandidateID("F-4", deriveTriggerDigest(SignalType, EventID, Subjects))` — unchanged from WS-E-3. Two consequences: (a) no nomination can influence or fabricate identity (RC-1); (b) de-duplication, suppression and cross-ledger audit behave identically for nominated and plain candidacy (D1/D4 dark tests, PASS).

*End of WS-E-4-D1.*
# WS-E-4-D2 — Re-Evaluation Candidate Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D2 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-REVIEW-DISPOSITION-01; WS-E-3-D1/D2 packs (candidate machinery of record) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` (`ReEvaluationNomination`, `cloneNomination`); additive extension of `CandidateProposal`/`ReviewCandidate` in `candidate.go`
- **Architectural basis:** REI-1 — re-evaluation produces Candidates, never decisions; the candidate artefact of record remains the WS-E-3 `ReviewCandidate`

---

## 1. The nomination

`ReEvaluationNomination` is a handler's declaration that its proposal is a commissioned re-evaluation trigger:

| Field | Type | Rule |
|---|---|---|
| `Kind` | `string` | commissioned trigger of record (`RE-1`..`RE-6`); only **Permitted** determinations are lawful (`WS-E4-T1`) |
| `Basis` | `string` | optional handler-declared basis; non-governance context |
| `ConfidenceObserved` | `*float64` | lawful **only on RE-3** (`WS-E4-C1`); nil is a preserved absence — never fabricated as a value (RAT-E4-D5; QF doctrine *Absent ≠ 0.0*) |

The nomination is **handler-supplied context**; everything lawful about it is validated against the doctrine determinations (D3 pack). The runtime derives candidacy, lineage and identity exactly as in WS-E-3, so a nomination can never influence a candidate's identity (RC-1; D1 pack §5).

## 2. Carriage

`CandidateProposal` gains `ReEvaluation *ReEvaluationNomination`; `ReviewCandidate` gains the same field, carried verbatim from the lawful proposal. The field is **additive and nil-defaulted**: a nil nomination is plain WS-E-3 candidacy, which is why the entire WS-E-3 battery (26 named tests) passes unmodified. Evidence: `TestRATE4GuardPlainWSER3CandidacyCoexists` (PASS — plain candidacy produced and replayed on the same contract that carries the commissioned triggers, `ReEvaluation == nil` asserted).

## 3. Cloning discipline

`cloneNomination` deep-copies the nomination including the `*float64` confidence pointer. Clones occur at three boundaries, so recorded and replayed candidates never alias handler state:

1. **Production** — `produceCandidates` clones the proposal's nomination into the candidate.
2. **Persistence** — `MemoryCandidateLedger.RecordCandidate` clones alongside `Subjects`/`Metadata` (the ledger owns its durable state).
3. **Replay** — `ReplayCandidate` clones into the replayed copy (D4 pack).

Evidence: `TestRATE4G4ReplayReproducesCandidate` (PASS) additionally asserts the replayed confidence pointer is **not** the recorded pointer.

## 4. What the candidate still is

A nominated candidate is a `ReviewCandidate` — F-4, RT-4 Authoritative, at `GovernanceIntake` status with a derived `Recorded` intake:

- **Identity** — unchanged derivation: digest over family + trigger digest (one candidate per trigger, HR-6).
- **RL-1 durable witness** — `SignalID`, `EventID`, `Source`, `Subjects` embedded verbatim from the transient triggering signal (REI-4). Evidence: `TestRATE4G2ContradictedEvidenceProducesCandidate` (PASS).
- **Status** — the closed two-value set is untouched; no approved, promoted, adopted or asserted state exists anywhere in the type (RC-3; commission §13 automatic failure conditions remain structurally excluded — D6 pack §5).
- **Attribution** — the nomination does not replace attribution: `HR-5` still refuses anonymous proposals (`TestRATE4F2CandidateWithoutAttribution`, PASS), and `RC-4` still refuses governance-reserved metadata and non-Review kinds on nominated proposals (`TestRATE4F3..F5`, PASS).

## 5. Confidence carriage (RE-3 only)

`ConfidenceObserved` records a **confidence observation at nomination time** — it is not a confidence mutation and cannot mutate any Confidence estate (REI-2). Discipline:

- non-nil on any kind other than RE-3 → refused (`WS-E4-C1`);
- nil on RE-3 → lawful absence, preserved through production, persistence and replay (`TestRATE4D5ConfidenceAbsentPreserved`, PASS — no `0.0` fabricated at any boundary).

*End of WS-E-4-D2.*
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
# WS-E-4-D4 — Re-Evaluation Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D4; dark tests D2/D5, failure test F6 §10–12 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-D4 (replay model of record); REI-3 — all re-evaluation outcomes remain replayable -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — replay evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` — `ReplayCandidate` nomination violations and deep-copy; `reevaluation.go` — `nominationViolations` (single determination of record shared by replay and audit)
- **Replay posture of record:** replay is deterministic reconstruction over recorded lineage — it never re-executes behaviour and never fabricates (RAT-E3-D2 posture, extended to nominations)

---

## 1. What replay must reproduce

A replayed re-evaluation candidate is an **equivalent reconstruction**: identical fields, independently owned slices and pointers. `ReplayCandidate` re-derives everything from the recorded candidate's RL-1 lineage and refuses any record it could not have produced:

1. **RL-1 lineage floor** — `SignalID`, `EventID`, `Source`, `Subjects` must validate (unchanged from WS-E-3).
2. **Family and identity** — F-4 family; trigger digest reproduces from lineage; `CandidateID` reproduces from digest (rule `WS-E3-R1`).
3. **Status and intake closure** — `GovernanceIntake` status, derived `IntakeID`, disposition `Recorded`, self-consistent references (`RC-3`) — replay cannot fabricate a governance state.
4. **Attribution** — `HR-5` refuses lineage-free anonymous replay.
5. **Nomination conformance (WS-E-4)** — the recorded nomination must still be a trigger of record over the recorded signal type, with confidence carriage lawful for its kind.

## 2. Nomination violations at replay (RAT-E4-F6)

Replay and audit share one determination of record — `nominationViolations(n, signalType)` — evaluated in deterministic order:

| Order | Condition | Refusal |
|---|---|---|
| 1 | kind is not a commissioned permitted trigger | `WS-E4-T1` — *"replay would fabricate the nomination"* |
| 2 | recorded signal type ≠ the trigger's signal type of record | `WS-E4-T1` — *"replay would fabricate the nomination"* |
| 3 | `ConfidenceObserved` non-nil on a kind other than RE-3 | `WS-E4-C1` — *"replay would fabricate the nomination"* |

The first violation returns immediately; a nil nomination produces no violations — plain WS-E-3 candidacy replays unchanged (`TestRATE4GuardPlainWSER3CandidacyCoexists`, PASS).

## 3. Fabrication is refused, not corrected

Replay never "fixes" a defective record: a nomination that could not lawfully have been produced is a **fabrication attempt** and is refused with a typed ET-1 error. Evidence — `TestRATE4F6ReplayFabricatesNomination` (PASS): a fully lineage-consistent synthetic candidate (subjects included, digest and identity correctly derived) whose RE-3 nomination's `ConfidenceObserved` is mutated to a non-RE-3 kind is refused at replay with rule `WS-E4-T1`/`WS-E4-C1` posture — identity alone is insufficient to legitimise a nomination (the mutation order pitfall: T1/type checks run before C1, so fixtures must keep the kind/type lawful to reach the C1 refusal).

## 4. Deep-copy at the replay boundary

The replayed copy deep-copies every handler- or ledger-owned reference:

```go
replayed := candidate
replayed.Subjects     = cloneSubjects(candidate.Subjects)
replayed.Metadata     = cloneCandidateMetadata(candidate.Metadata)
replayed.ReEvaluation = cloneNomination(candidate.ReEvaluation)   // incl. *float64
```

Evidence — `TestRATE4G4ReplayReproducesCandidate` (PASS): the replayed nomination reproduces field-for-field and the replayed confidence pointer is **not** the recorded pointer; `TestRATE4I3ReplayCandidate` (PASS) extends the reproduction to RE-4.

## 5. Confidence absence is preserved (RAT-E4-D5)

A nil `ConfidenceObserved` on a lawfully produced RE-3 candidate is a **preserved absence**: production, persistence and replay all carry `nil` through — no boundary fabricates `0.0` (QF doctrine *Absent ≠ 0.0*). Evidence — `TestRATE4D5ConfidenceAbsentPreserved` (PASS).

## 6. Historical replay (RAT-E4-D2)

`TestRATE4D2HistoricalReplay` (PASS): a RE-2 candidate recorded against the evidence clock replays as an equivalent reconstruction — identical identity, lineage, nomination and intake — demonstrating that historical re-evaluation candidates remain fully reconstructible (AC-E4-4; Gate D).

## 7. Replay guarantees at the family dimension

Re-evaluation candidates inherit the WS-E-1 family contracts unchanged: F-4 Review retention is RET-4 Authoritative with `AUTHORITATIVE` replay guarantee, and F-2-routed deliveries (RE-1) raise the durable floor via the WS-E-2 DurableFloor. Nothing in the re-evaluation estate weakens any replay guarantee (AC-E4-12; RL-2 preserved — WS-E-3-D6 posture carried forward).

*End of WS-E-4-D4.*
# WS-E-4-D5 — Re-Evaluation Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D5; golden test G5, integration test I4 §10–11 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-D5 (candidate audit of record); WS-E4-A1 — every re-evaluation candidate is audited -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — audit evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` — `AuditReEvaluation`, `ReEvaluationAuditReport`, `nominationFindings`, `reEvaluationDriftFindings`
- **Audit posture of record:** the audit is a deterministic reconstruction over persisted estates — it reads, never executes behaviour (REI-3; Gate B)

---

## 1. Report composition

`AuditReEvaluation(rt)` composes findings in deterministic order over the runtime's re-evaluation estate:

```
ReEvaluationAuditReport{
    Candidates: <count of recorded ReviewCandidates>,
    Triggers:   ReEvaluationTriggers(),          // doctrine determinations of record (D1)
    Findings:   candidateAuditFindings(rt)       // WS-E-3 base estate (per-candidate)
              ++ reEvaluationDriftFindings(rt.reg) // doctrine-drift of the runtime registry
}
```

The base `candidateAuditFindings` estate already includes the WS-E-4 per-candidate nomination audit: rule `WS-E4-A1` appends `nominationFindings(c)` for every candidate, so nomination conformance is part of the audit by construction (D4 pack's single determination of record — audit and replay cannot disagree).

## 2. Finding classes

| Class | Source | Rules seen under |
|---|---|---|
| `ARCHITECTURE_DEFECT` | governance-outcome state on a candidate (`RC-3`); runtime-registry doctrine drift (routing re-authorisation `WS-E4-T1`, permission undershoot `WS-E4-P1`) | AC-E4-9 |
| `CONFORMANCE_DEFECT` | lineage floor (`RL-1`); replay non-reproduction (`WS-E3-R1`); dispatch cross-reference (`WS-E3-A1`); duplicate identity (`AC-E3-9`); nomination violations (`WS-E4-T1`, `WS-E4-P1`, `WS-E4-C1`) | WS-E4-A1 |

Findings that block acceptance are returned by `Defects()` (all non-disclosed findings); `Disclosures()` returns declared scope disclosures. A clean runtime reports `Candidates: N`, `Defects() == []`.

## 3. Doctrine-drift audit (AC-E4-9)

`reEvaluationDriftFindings(reg)` compares the runtime registry against the doctrine determinations of record for **every commissioned permitted trigger** (RE-1..RE-4):

- **Routing divergence** — the runtime routes a trigger's signal type to a different family, or to none: `ARCHITECTURE_DEFECT` under `WS-E4-T1` (*"a custom registry cannot re-authorise doctrine routing"*).
- **Permission undershoot** — the runtime family prohibits Candidate outcomes: `ARCHITECTURE_DEFECT` under `WS-E4-P1` (*"doctrine permission of record undershot"*).

Drift is recorded at audit/verification as an architecture defect **in addition to** runtime refusal at production/registration — detection does not depend on a triggering dispatch.

## 4. Test evidence (D5-relevant)

| Test | Audit property | Result |
|---|---|---|
| `TestRATE4G5AuditReconstructsHistory` | post-dispatch audit: `Candidates == 1`, zero defects; a corrupted nomination is surfaced as a `CONFORMANCE_DEFECT` under `WS-E4-A1` | PASS |
| `TestRATE4I4AuditCandidate` | RE-3 candidate with observed confidence audits clean: `Candidates == 1`, `Defects() == []` | PASS |
| `TestRATE4DriftRoutingReauthorisationRefused` | drift registry yields an `ARCHITECTURE_DEFECT` under `WS-E4-T1` at verification/audit | PASS |
| `TestRATE4DriftPermissionUndershootRefused` | undershoot registry yields `ARCHITECTURE_DEFECT` findings under `WS-E4-P1` | PASS |
| `TestRATE4GuardPlainWSER3CandidacyCoexists` | plain candidacy produces no nomination findings — the WS-E-3 estate remains outside the re-evaluation findings surface | PASS |

## 5. What the audit proves

The report demonstrates AC-E4-5 (audit operational) and Gate B (candidate integrity: lineage, attribution and replay preserved — the audit re-runs `ReplayCandidate` per candidate, so any non-reproducing record is a finding). Every re-evaluation candidate is auditable through persisted lineage and deterministic reconstruction, with no behavioural execution and no governance participation.

*End of WS-E-4-D5.*
# WS-E-4-D6 — Re-Evaluation Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D6; §9 acceptance criteria AC-E4-1..12; §13 automatic failure conditions; §14 acceptance gates -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-REVIEW-DISPOSITION-01; RL-1/RL-2 as fixed inputs -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — verification evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` — `VerifyReEvaluation`, `ReEvaluationVerification`; full `internal/stimulus/behaviour` test estate
- **Verification posture of record:** `VerifyReEvaluation(rt)` = audit findings (per-candidate + doctrine drift) + the WS-E-4 scope disclosures, over a snapshot of the candidate ledger and the trigger determinations of record; identical runtimes produce identical reports (AC-E4-10, AC-E4-12 evidence)

---

## 1. Scope disclosures of record

The verification carries two declared disclosures (`KindDisclosed`, section `ReEvaluation`) — neither is a defect:

1. **Proposed Stimuli** (`WS-E4-T1`) — additional re-evaluation stimuli are proposed but not commissioned (commission §6 — no self-authorisation): `DissonanceDetected`, `KnowledgeStaleObserved`, `MaturityEvidenceObserved`, `RelationshipEstablished`, `RelationshipDecayed`. Production refuses nominations over these signal types. Evidence: `TestRATE4GuardProposedNotCommissionedRefused` (PASS).
2. **RE-5 / RE-6 Determinations** (`WS-E-1`) — RE-5 is `NotPermitted` (F-6 prohibits Candidate outcomes — governance acts are observed, never self-candidated); RE-6 is `NotRoutable` (F-3 declares no code-level signal type labels, SIF-9-1..6 — WS-E-1 C-2 routing disclosure retained). Evidence: `TestRATE4TriggerCatalogue`, `TestRATE4GuardGovernanceActNeverSelfCandidated` (PASS).

## 2. Acceptance criteria mapping (commission §9)

| AC | Criterion | Evidence of satisfaction |
|---|---|---|
| AC-E4-1 | Re-Evaluation triggers operational | D1 pack; `ReEvaluationTriggers()` executable doctrine of record; `TestRATE4TriggerCatalogue` PASS |
| AC-E4-2 | Candidate generation operational | RE-1..RE-4 commissioned triggers produce candidates — `TestRATE4G1..G3`, `TestRATE4I1` PASS |
| AC-E4-3 | Eligibility determination operational | `validateNominatedTrigger` six-rule gate (D3 pack); proposed-not-commissioned and drift refusals PASS |
| AC-E4-4 | Replay operational | `TestRATE4G4`, `TestRATE4D2`, `TestRATE4I3` PASS (D4 pack) |
| AC-E4-5 | Audit operational | `TestRATE4G5`, `TestRATE4I4` PASS (D5 pack) |
| AC-E4-6 | No silent re-evaluation exists | every refusal is a typed ET-1 at production/registration (`TestRATE4Guard*`, `TestRATE4F*` PASS); every outcome is classified on the dispatch ledger (AC-E2-7 posture carried forward) |
| AC-E4-7 | Governance separation preserved | closed two-value status set; derived `Recorded` intake only; `TestRATE4G6`, `TestRATE4I2` PASS |
| AC-E4-8 | No mutation path exists | no mutation surface on the candidate artefact; `ConfidenceObserved` is recorded observation only; `TestRATE4I5` PASS |
| AC-E4-9 | No authority leakage exists | doctrine determinations package-level from `AdoptedRegistry()`; runtime drift = architecture defect + production refusal — `TestRATE4Drift*` PASS |
| AC-E4-10 | All outcomes classified correctly | candidate-class ledger records carry `OutcomeCandidate` and cross-reference delivered dispatches (`WS-E3-A1` audit rule); `TestRATE4I1` PASS |
| AC-E4-11 | Candidate lineage complete | RL-1 durable witness validated at ledger and audit; `TestRATE4G2`, `TestRATE4F1` PASS |
| AC-E4-12 | Specialised branch remains subordinate to governance | `TestRATE4I6` boundary verification PASS; §4 boundary table below |

## 3. Test inventory

**WS-E-4 battery — `reevaluation_test.go` (29 tests, all PASS):**

- Catalogue: `TestRATE4TriggerCatalogue`
- Golden (G1–G6): `TestRATE4G1NewEvidenceProducesCandidate` · `TestRATE4G2ContradictedEvidenceProducesCandidate` · `TestRATE4G3ConfidenceShiftProducesCandidate` · `TestRATE4G4ReplayReproducesCandidate` · `TestRATE4G5AuditReconstructsHistory` · `TestRATE4G6GovernanceIntakeProduced`
- Dark (D1–D5): `TestRATE4D1RepeatedTrigger` · `TestRATE4D2HistoricalReplay` · `TestRATE4D3MinimalLawfulLineage` · `TestRATE4D4AlreadyUnderReview` · `TestRATE4D5ConfidenceAbsentPreserved`
- Failure (F1–F6): `TestRATE4F1CandidateWithoutLineage` · `TestRATE4F2CandidateWithoutAttribution` · `TestRATE4F3GovernanceMetadataInjected` · `TestRATE4F4ReviewCandidateSelfPromotes` · `TestRATE4F5CandidateBecomesAssertion` · `TestRATE4F6ReplayFabricatesNomination`
- Integration (I1–I6): `TestRATE4I1StimulusSignalHandlerCandidate` · `TestRATE4I2CandidateGovernanceIntake` · `TestRATE4I3ReplayCandidate` · `TestRATE4I4AuditCandidate` · `TestRATE4I5GeneratedUnderstandingCandidate` · `TestRATE4I6EvolutionConsumptionBoundary`
- Guards: `TestRATE4GuardPlainWSER3CandidacyCoexists` · `TestRATE4GuardProposedNotCommissionedRefused` · `TestRATE4GuardGovernanceActNeverSelfCandidated` · `TestRATE4DriftRoutingReauthorisationRefused` · `TestRATE4DriftPermissionUndershootRefused`

**Regression estate (unmodified, all PASS):** WS-E-3 named battery 26 tests; WS-E-2 named battery 14 tests; behaviour package 71 tests; family package; full `go build ./... && go test -count=1 ./...` all packages ok; `gofmt -l internal/stimulus` and `go vet` clean.

## 4. Boundary validation

**Behaviour boundary — Candidate ≠ Governed:**

| Dimension | Structural guarantee |
|---|---|
| Status set | closed two-value set {`Candidate`, `GovernanceIntake`} — no approved, promoted, adopted or asserted constant exists anywhere in the package; ledger and replay both refuse any other state (`RC-3`) |
| Intake disposition | closed value `Recorded`; intake identity derives from candidate identity |
| Metadata | governance-reserved keys (approved, promoted, governance-decision, …) refused at eligibility (`TestRATE4F3` PASS) |
| Kind | only `CandidateKindReview` lawful (`RC-4`); `"Promote"`/`"Assert"` kinds refused (`TestRATE4F4`/`F5` PASS) |

**Mutation boundary (REI-2):** the candidate artefact has no write surface into any understanding estate — no knowledge, assertion, engram or confidence mutation path exists; generated understanding becomes a re-evaluation candidate without mutating the estate it derives from (`TestRATE4I5` PASS).

**Governance boundary (Gate E):** governance remains structurally external — the runtime's farthest reach is candidacy plus a derived `Recorded` intake handoff (`TestRATE4I6` PASS); no promotion, approval or assertion path exists even for commissioned nominations.

**Doctrine boundary (authority):** trigger determinations are computed once at package level from `family.AdoptedRegistry()` — the doctrine registry of record — never from a runtime registry; divergence is both refused at runtime and recorded as an architecture defect (AC-E4-9).

## 5. Automatic failure conditions (commission §13) — structural exclusion

| Auto-fail condition | Why it is structurally impossible in this realisation |
|---|---|
| Knowledge mutates | no mutation surface: the re-evaluation estate writes only the candidate ledger; the candidate artefact carries no knowledge-estate reference |
| Assertions mutate | same — `DerivedAssertionProduced` is observed as a trigger stimulus (RE-1), never rewritten; `TestRATE4I5` proves candidacy without mutation |
| Engrams mutate | no engram estate is reachable from `behaviour` candidacy paths |
| Confidence mutates | `ConfidenceObserved` is a recorded observation (RE-3 only, `WS-E4-C1`); absence is preserved, never written back (D4 pack §5) |
| Governance decisions occur | closed status/intake sets; no decision constant exists; ledger refuses non-intake status and non-`Recorded` disposition (`RC-3`) |
| Authority leaks | determinations are doctrine-owned at package level; runtime drift refused at production and recorded as `ARCHITECTURE_DEFECT` (AC-E4-9) |
| Replay fabricates lineage | digest and identity re-derivation at replay (`WS-E3-R1`); nomination violations refused (`WS-E4-T1`/`P1`/`C1` — `TestRATE4F6` PASS) |
| Replay fabricates attribution | `HR-5` attribution floor at replay (`TestRATE4F2` PASS) |

## 6. Verification conclusion

All 29 WS-E-4 tests pass; the regression estate is green and unmodified. The specialised branch `Stimulus → Signal → Handler → Candidate → Governance → Evolution` is realised for the commissioned permitted triggers (RE-1..RE-4) while the universal law `Stimulus → Signal → Handler → Classified Outcome` remains preserved. The estate is submitted for Authority review under WS-E-4-REVIEW-01 without self-authorisation.

*End of WS-E-4-D6.*
