# AUTHORITY-ECOS-F-15-WS-C-M-C1-2-DISPOSITION-01

**Initial Working Set Formation**

- **Authority:** ECOS Authority
- **Act ID:** AUTHORITY-ECOS-F-15-WS-C-M-C1-2-DISPOSITION-01
- **Parent Workstream:** AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01
- **Milestone:** M-C1-2 Initial Working Set Formation
- **Status:** DISPOSITION ISSUED

---

## 1. Disposition

**PASS**

The Authority accepts the milestone evidence and determines:

**M-C1-2 — COMPLETE · ACCEPTED**

## 2. Acceptance Assessment

**WS-C-M2-D1 — Initial Working Set Construction Model — PASS**

The Authority accepts implementation of the Initial Working Set as a first-class runtime construct.

The working set is demonstrated to be:

- Perspective Influenced
- Replayable
- Attributable
- Explainable

while remaining bounded by visibility and runtime constraints.

**WS-C-M2-D2 — Working Set Attribution — PASS**

Working-set selection remains attributable to:

- Perspective
- Runtime Context
- Selection Rules

without introducing governance or confidence mutation.

**WS-C-M2-D3 — Working Set Replay — PASS**

Working-set construction survives replay and reproduces equivalent selection outcomes from persisted inputs.

**WS-C-M2-D4 — Selection Explanation Matrix — PASS**

The Authority accepts the implementation of a replayable explanation surface capable of answering:

- Why was this item selected?
- Why was this item excluded?

from persisted runtime data.

**WS-C-M2-D5 — Perspective Selection Verification — PASS**

The evidence demonstrates observable behavioural change arising from differing Perspectives.

This is the first accepted F:15 milestone demonstrating:

**Different Perspective = Different Runtime Outcome**

within the same underlying corpus.

## 3. Acceptance Criteria

**AC-C1-2-1 — SATISFIED** — Different Perspectives may produce different working sets.

**AC-C1-2-2 — SATISFIED** — Selection differences are explainable.

**AC-C1-2-3 — SATISFIED** — Selection differences are replayable.

**AC-C1-2-4 — SATISFIED** — Selection differences remain attributable.

**AC-C1-2-5 — SATISFIED** — Visibility boundaries honoured.

**AC-C1-2-6 — SATISFIED** — Governance boundaries honoured.

**AC-C1-2-7 — SATISFIED** — Canonical confidence remains unchanged.

**AC-C1-2-8 — SATISFIED** — Perspective execution creates no knowledge.

**AC-C1-2-9 — SATISFIED** — Perspective execution does not bypass DG-09 visibility rules.

**AC-C1-2-10 — SATISFIED** — Perspective execution does not bypass DG-10 runtime boundaries.

## 4. Acceptance Test Assessment

### Golden Suite

**RAT-C1-2-G1 — PASS** — Distinct Perspectives produce distinct valid working sets.

**RAT-C1-2-G2 — PASS** — All inclusions are explainable.

**RAT-C1-2-G3 — PASS** — Replay reproduces selection outcomes.

**RAT-C1-2-G4 — PASS** — Working-set attribution preserved.

**RAT-C1-2-G5 — PASS** — Selection explanation matrix reconstructs decisions.

### Dark-Path Suite

**RAT-C1-2-D1 — PASS** — Explicit-None Perspective handled honestly.

**RAT-C1-2-D2 — PASS** — Competing Perspectives remain distinguishable.

**RAT-C1-2-D3 — PASS** — Empty working-set posture handled without fabrication.

**RAT-C1-2-D4 — PASS** — Weighting absent posture preserved.

**RAT-C1-2-D5 — PASS** — Historical Perspective replay remains faithful.

### Failure Suite

**RAT-C1-2-F1 through RAT-C1-2-F5 — PASS**

Perspective execution correctly refuses:

- Visibility expansion
- Confidence mutation
- Record creation
- Knowledge creation
- Governance bypass

### Integration Suite

**RAT-C1-2-I1 through RAT-C1-2-I5 — PASS**

Perspective lineage, replay, attribution and provenance remain intact through the working-set lifecycle.

## 5. Findings Assessment

**MC12-F1 — Explicit None Disposition — ACCEPTED**

The runtime honestly records the Explicit-None posture and does not substitute alternative Perspectives.

**MC12-F2 — Weighting Deferral — ACCEPTED**

Perspective weighting remains intentionally absent until:

**M-C1-3 — Perspective Confidence Application.**

No premature confidence behaviour entered the runtime.

**MC12-F3 — Working Set As Condition — ACCEPTED**

The Initial Working Set remains a runtime condition and not a persisted record.

This remains consistent with DG-10.

## 6. Runtime Determination

The Authority records:

- Perspective Runtime = Operational
- Initial Working Set Formation = Operational
- Selection Explanation = Operational
- Perspective Replay = Operational

within the Understanding Runtime.

## 7. Workstream Position

The Authority records:

**M-C1-1 — COMPLETE · ACCEPTED**

**M-C1-2 — COMPLETE · ACCEPTED**

within:

**WS-C — Perspective Execution Realisation.**

## 8. Authority Observation

M-C1-1 demonstrated:

**Perspective can execute.**

M-C1-2 demonstrates:

**Perspective influences execution.**

This is the first accepted behavioural milestone in ECOS-F:15 where:

**Two Perspectives** produce **Two Different Outcomes**

over the same underlying corpus.

That outcome is explainable, replayable and attributable.

## 9. Authorisation

The Authority authorises progression to:

**M-C1-3 — Perspective Confidence Application**

where Perspective-weighted evaluation will be introduced under the limits established by DG-06 and D13.

## 10. Preservation Alignment

This disposition shall be included within the future:

**WS-C Perspective Execution Preservation Package**

alongside:

- M-C1-1
- M-C1-2

runtime evidence, replay evidence, selection matrices and verification artefacts.

## 11. Authority Determination

The Authority records:

- Perspective Runtime = Realised
- Initial Working Set Formation = Realised
- Selection Explanation = Realised

for the Understanding Runtime.

Accordingly:

**M-C1-2 — Initial Working Set Formation — COMPLETE · ACCEPTED.**
