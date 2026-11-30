# ECOS-F:9:4 — D-4: Outcome Realisation

> Deliverable of ECOS-F:9:4 (commission §4 D-4). Executor: Fugue agent ·
> Date: 2026-11-27. Commission objectives served: §3 (AC-9-4-3, AC-9-4-4;
> RO-1..RO-5 realised, PO-1..PO-10 prohibited).
>
> **Status: REALISATION CANDIDATE** — executable, committed, gated; not
> ratified.

## 0. Position in the estate

D-4 realises the accepted :9:2 outcome model (RO-1..RO-5, PO-1..PO-10)
as executable behaviour: the engine never emits an outcome outside the
closed outcome space (INV-9-12), every evaluated request resolves to
exactly one outcome (INV-9-11), and the prohibited-outcome posture is
carried as data (REQ-9-05; SR-1).

## 1. The closed outcome space (INV-9-12)

| Outcome | Derivation rule | Meaning | Routing kind |
|---|---|---|---|
| **RO-1** | E1 — successor detection | A successor of a pinned input was detected; governance is asked to review the successor | `proposal` |
| **RO-2** | Record carriage | The durable re-evaluation record itself — the :9:4 realisation of the record outcome | `record` |
| **RO-3** | E3 — default | The deterministic no-reconsideration finding: no estate-grounded rule fired | `record` |
| **RO-4** | E2 — review-due | The requested scope carries a review-due element; governance is asked to review that surface | `lifecycle-review` |
| **RO-5** | Grade-1 deficiency | The typed evaluation failure as a first-class outcome (`DEF-A-1-EXISTENCE`, `DEF-A-7-PAUSE`) | `failure-report` |

Rule order is deterministic and fixed: grade-2 refusals first, then
grade-1 A-1/A-7 (→ RO-5), then E1 → E2 → E3. The outcome space is
closed: any other Outcome Class value is inadmissible at admission
(verified by T-DARK-5 — a hand-mutated `RO-9` outcome class is refused
with the INV-9-12 typed violation).

## 2. RO-2 as record carriage (CR-9 delta register)

**Decision.** The RO-2 token remains a member of the closed outcome
space, and its :9:4 realisation is the **record carriage itself**: the
admitted ECOS-REEVAL record is the record outcome. RO-2 is demonstrated
at admission grade — records classed RO-2 are constructed and admitted
directly through the certified pipeline (T-GOLD-1, three examples), and
the engine's own outcomes are the RO-1/RO-3/RO-4/RO-5 realisations
whose records carry the carriage. No separate RO-2 emission path exists
at :9:4; the durable record is the outcome of record (INV-9-12: exactly
one RO-2 record outcome per evaluated request — satisfied by the
admitted record itself).

## 3. Derivation rules (the estate-grounded estate)

- **E1 — successor detection.** For each pinned input in order, the
  input's class estate is enumerated in canonical order and the first
  record other than the input whose Supersedes lineage names the input
  is the detected successor. FB-GOVERNANCE-RECORDS and
  FF-EVOLUTION-CANDIDATE carry no Supersedes surface and are skipped
  (they fall through). The evaluation basis names the successor as
  `class:identifier` of the successor record itself.
- **E2 — review-due.** The requested scope carries a non-empty `review`
  element naming a review-due surface; the basis carries the review
  element verbatim.
- **E3 — default.** No estate-grounded rule fired: the deterministic
  no-reconsideration finding (REQ-9-10).

Every basis carries trigger, ordered inputs, scope and rule, plus the
rule-specific element and a rationale — the full deterministic
derivation story is inside the record (traceability; M7-4).

## 4. Prohibited outcomes (PO-1..PO-10; AC-9-4-4)

The prohibited-outcome posture is carried as data in the routing and
evidence surfaces (`prohibitedOutcomePosture()`): no outcome grants
(PO-1), determines (PO-2), authorises (PO-3), enacts reconsideration
(PO-4), mutates governance state (PO-5), constructs artefacts (PO-6),
transitions lifecycle state (PO-7), persists trust (PO-8), elevates
authority (PO-9) or widens its own scope (PO-10). Structurally: no
exported method mutates state; every routing payload is descriptive
with `grants`/`executes`/`executed` false (D-5); T-DARK-4 demonstrates
refusal under attempted SR-1/SR-3/SR-4/SR-5 violations and T-DARK-5
under attempted out-of-space outcomes.

## 5. Outcome coverage (AC-9-4-16)

T-GOLD-1 produces ≥3 independent examples per outcome class: RO-1
(three Understanding successor scenarios + one assertion successor),
RO-2 (three direct admits at admission grade), RO-3 (three: FB, FF and
Understanding-input surfaces), RO-4 (three review-due surfaces), RO-5
(three: dangling trigger, dangling input, pause-gated scope). Every
executed outcome admitted exactly one durable record.

## 6. Finding

**F-9-4-D4-1.** The closed outcome space is fully realised: RO-1..RO-5
are executable, PO-1..PO-10 are structurally prohibited and carried as
data, silence is impossible (INV-9-11), and the RO-2 record-carriage
realisation is demonstrated at admission grade — with the Outcome Class
token decision recorded for Authority disposition (CR-9).
