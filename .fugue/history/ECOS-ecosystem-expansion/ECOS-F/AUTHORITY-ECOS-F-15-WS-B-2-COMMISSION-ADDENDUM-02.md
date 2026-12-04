# AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01 · ADDENDUM-02
## M-B2-2 Attribution Capture Complete

**Authority:** ECOS Authority
**Parent Workstream:** WS-B-2 Identity & Attribution Realisation
**Milestone:** M-B2-2 Attribution Capture Complete
**Status:** ACTIVE ADDENDUM

---

## 1. Purpose

M-B2-2 exists to realise the attribution surfaces defined by:

DP-ID-E

- Requested By
- Executed By
- Reviewed By
- Approved By
- Provider Identity
- Determinism Profile

and make them:

Persisted
Validated
Replayable
Auditable

throughout the Understanding Layer.

The objective is:

- No anonymous execution.
- No anonymous replay.
- No anonymous promotion.
- No anonymous governance interaction.

## 2. Milestone Scope

This milestone covers:

- Attribution Capture
- Attribution Persistence
- Attribution Validation
- Attribution Replay
- Provider Provenance
- Determinism Provenance

This milestone does not cover:

- Role Evaluation
- Permission Evaluation
- Authority Decisions
- Governance Decisions

which remain outside attribution ownership.

## 3. Implementation Checklist

### Attribution Contract

- [ ] RequestedBy implemented
- [ ] ExecutedBy implemented
- [ ] ReviewedBy implemented
- [ ] ApprovedBy implemented
- [ ] ProviderIdentity implemented
- [ ] DeterminismProfile implemented

### Attribution Persistence

- [ ] Persist attribution fields
- [ ] Reload attribution fields
- [ ] Query attribution fields
- [ ] Replay attribution fields

### Provider Provenance

- [ ] Provider identity captured
- [ ] Provider identity replayable
- [ ] Provider identity immutable
- [ ] Provider identity never elevated to authority

### Determinism Provenance

- [ ] Determinism profile persisted
- [ ] Determinism profile replayable
- [ ] Determinism profile preserved across persistence
- [ ] Profile available during replay analysis

### Attribution Integrity

- [ ] No anonymous creation
- [ ] No anonymous execution
- [ ] No anonymous completion
- [ ] No anonymous replay

### Attribution Continuity

- [ ] Perspective attribution preserved
- [ ] Lens attribution preserved
- [ ] Event attribution preserved
- [ ] Candidate attribution preserved
- [ ] Engram attribution preserved

## 4. Deliverables

- **WS-B-2-M2-D1** — Attribution Data Model
- **WS-B-2-M2-D2** — Attribution Persistence Layer
- **WS-B-2-M2-D3** — Provider Provenance Layer
- **WS-B-2-M2-D4** — Determinism Profile Implementation
- **WS-B-2-M2-D5** — Replay Attribution Validation
- **WS-B-2-M2-D6** — Attribution Audit Report

## 5. Evidence Requirements

**ER-A1** — Attribution persistence proof.
Evidence: Persist · Reload · Replay for all mandatory fields.

**ER-A2** — Provider provenance proof.
Evidence: Identity preserved · Identity replayable · Identity immutable.

**ER-A3** — Determinism profile proof.
Evidence: Profile survives Persist · Reload · Replay.

**ER-A4** — Attribution refusal proof.
Evidence: Anonymous execution · Missing attribution · Invalid attribution — all refused.

**ER-A5** — Attribution continuity proof.
Evidence: Event → Candidate → Engram lineage retains attribution.

## 6. Acceptance Tests

- **RAT-B2-2-1** — RequestedBy persists.
- **RAT-B2-2-2** — ExecutedBy persists.
- **RAT-B2-2-3** — ReviewedBy persists.
- **RAT-B2-2-4** — ApprovedBy persists.
- **RAT-B2-2-5** — ProviderIdentity persists.
- **RAT-B2-2-6** — DeterminismProfile persists.
- **RAT-B2-2-7** — Provider identity survives replay.
- **RAT-B2-2-8** — Determinism profile survives replay.
- **RAT-B2-2-9** — Anonymous execution refused.
- **RAT-B2-2-10** — Attribution continuity preserved.
- **RAT-B2-2-11** — Event attribution equals replay attribution.
- **RAT-B2-2-12** — Candidate attribution inherits correctly.
- **RAT-B2-2-13** — Engram attribution preserved.

## 7. Milestone Risks

**R-B2-M2-1 — Attribution Loss.** Risk: fields persist incompletely. Mitigation: replay validation, round-trip tests.

**R-B2-M2-2 — Provider Authority Leakage.** Risk: provider identity treated as authority. Mitigation: provenance-only validation.

**R-B2-M2-3 — Determinism Drift.** Risk: replay without original profile. Mitigation: mandatory persistence.

**R-B2-M2-4 — Attribution Fragmentation.** Risk: Event/Candidate/Engram carry inconsistent attribution. Mitigation: continuity verification.

## 8. Sign-Off Criteria

Technical
- [ ] All RAT-B2-2-* tests pass
- [ ] Persistence proof complete
- [ ] Replay proof complete
- [ ] Provider provenance proven

Runtime
- [ ] No anonymous paths exist
- [ ] Replay attribution correct
- [ ] Determinism profile preserved

Governance
- [ ] Provider not treated as authority
- [ ] Attribution complete
- [ ] Audit trail complete

## 9. Authority Acceptance Gate

M-B2-2 may only be marked COMPLETE · ACCEPTED when all deliverables complete, all evidence collected, all RAT-B2-2-* tests pass and all sign-offs complete — with no unresolved attribution-loss findings.

## 10. Authority Intent

Identity answers: Who is this?

Attribution answers: Who did this?

M-B2-2 is the first milestone that makes that distinction operational throughout the Understanding Layer.

The Authority expects that after completion, every Understanding Event, Derived Assertion Candidate and Engram can answer:

- Who requested this?
- Who executed this?
- Which provider participated?
- What runtime posture existed?

through persisted, replayable evidence.
