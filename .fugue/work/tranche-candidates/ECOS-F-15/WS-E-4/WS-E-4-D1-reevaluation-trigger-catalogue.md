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
