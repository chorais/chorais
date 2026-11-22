# ECOS-F:5:2 — D-1 Fact-Status Behaviour Implementation Report

## Status

Submitted for Authority Disposition Review (Commission S-1; AC-1..AC-4,
AC-9, AC-13..AC-20, AC-30..AC-32). Implementation deliverable. All claims
are grounded in executable code in the realised-model repository `lattice`
(`internal/behaviour/ladder.go`; uncommitted working tree; no commit made)
and in the verification battery recorded in D-5.

## 1. Implemented Surface

B-2 Fact-Status Ladder Evaluation over **FA-ASSERTION** is implemented as
executable runtime code in `lattice/internal/behaviour/ladder.go`
(247 lines), integrated with the Layer-2 foundation delivered by
ECOS-F:5:1 (`internal/semantic` corpus, outcome taxonomy and realised-record
view). Four actions are chartered and implemented:

```text
CHALLENGE       challenge admissibility (no ladder position exempts an
                assertion from review) -> PASS FS-CHALLENGE-ADMISSIBLE
                + governance proposal REVIEW-REQUIRED; at the apex
                position an additional OBSERVATION FS-CHALLENGE-THRESHOLD
                records the significantly higher (governance-configured)
                review threshold
PROMOTE         upward ladder move; Params: to, reason; Actor authority
DEMOTE          downward ladder move; Params: to, reason_class
REVIEW-OUTCOME  closed review-outcome set recording; Params: outcome
```

## 2. Ladder Model (register authority)

The ladder is transcribed from Register Revision 11 field authority
(`enum_authority: ADR-0115 F1-D5 (Fact Status ladder); ladder semantics
ADR-0117 D-2`):

```text
Supposed 0  <  Accepted 1  <  Evidenced 2  <  Authorised 3  <
Incontrovertible 4 (apex)
```

## 3. Rule Inventory (executable, each independently evidenced)

| Rule | Kind | Semantics |
|---|---|---|
| FS-CHALLENGE-ADMISSIBLE | PASS | challenge admissible at every rung; REVIEW-REQUIRED proposal (governance) |
| FS-CHALLENGE-THRESHOLD | OBSERVATION | apex challenges carry a significantly higher threshold; threshold is governance-configured, not computed |
| FS-LADDER-MEMBERSHIP | VIOLATION | target or recorded position outside the closed ladder set |
| FS-LADDER-APEX | VIOLATION | no promotion above the apex; apex holds absolute authority |
| FS-LADDER-MONOTONIC | VIOLATION | the ladder is monotonic: promotions only upward, demotions only downward |
| FS-RUNG-EXPECTATIONS | NOT-EVALUABLE | rung-skipping promotion withheld; rung-expectation discipline is governance-configured; proposal still emitted |
| FS-PROMOTION-AUTHORITY | VIOLATION | system processes never assign Authorised/Incontrovertible; synthesis products are recorded at Supposed only and never promote |
| FS-PROMOTION-REASON | VIOLATION | a promotion reason shall be recorded (ADR-0117) |
| FS-EVIDENCE-CRITERIA | NOT-EVALUABLE | promotion to Evidenced presupposes mechanical verifiability of evidence criteria under governance policy; withheld, proposal emitted |
| FS-PROMOTION-LAWFUL | PASS | adjacent upward move with recorded reason and admissible actor |
| FS-DEMOTION-FORBIDDEN-CLASS | VIOLATION | challenge-only / disagreement-only / alternative-interpretation-only may never alone ground a demotion (ADR-0117 D-6) |
| FS-DEMOTION-CLASS | NOT-EVALUABLE | demotion reason class outside the ratified set |
| FS-LADDER-BASE | VIOLATION | Supposed is the base rung; nothing lies below it |
| FS-DEMOTION-LAWFUL | PASS | lawful demotion with ratified reason class; LADDER-DEMOTION proposal (governance) |
| FS-REVIEW-OUTCOME-ENUM | VIOLATION | outcome outside the closed review-outcome set |
| FS-REVIEW-OUTCOME-LAWFUL | PASS | lawful review outcome; REVIEW-OUTCOME-RECORD proposal (governance): Lattice records the outcome, it does not assign it |
| FS-REVIEW-SPLIT / FS-REVIEW-ARCHIVED | OBSERVATION | split supersession and archived preservation semantics deferred to later behaviour work |

Closed review-outcome set (ADR-0117): `Status Maintained, Status Promoted,
Status Demoted, Status Split, Status Archived, Further Investigation
Required`.

Ratified demotion reason classes: `evidence-disproven,
authority-withdrawn, provenance-questionable, contradiction-emerged,
governance-error-correction`.

## 4. Governance Posture

Every promotion, demotion and review outcome is emitted as a Proposal with
`governance_decision: true` — the runtime never grants a governance
outcome (Engines Propose, Governance Decides; Schema ≠ Governance). The
top rungs (Authorised, Incontrovertible) are governance-assigned by
register authority; the runtime evaluates admissibility only.

## 5. Evidence Grounding (EBR-2)

Executable artefacts: `internal/behaviour/ladder.go` (compiled and
executed). Test artefacts: `behaviour_test.go` — 17 B-2 tests covering
T-1 positive execution (CHALLENGE, PROMOTE, DEMOTE, REVIEW-OUTCOME),
T-2 negative execution (membership, monotonic, apex, base, actor
authority, reason, forbidden class), T-3 fail-closed paths (via shared
gate tests), T-5 determinism (`TestLadderDeterminism`), T-6 corpus
verification (integration). Behavioural outcomes are evidenced through
`Evaluation.Evidence()` (deterministic YAML). Every claimed rule above is
exercised by at least one passing test; no documentation-only behaviour
claims exist (AC-30..AC-33).
