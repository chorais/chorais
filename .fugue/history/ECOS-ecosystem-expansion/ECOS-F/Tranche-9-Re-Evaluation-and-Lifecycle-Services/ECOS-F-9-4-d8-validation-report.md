# ECOS-F:9:4 — D-8: Realisation Validation Report

> Deliverable of ECOS-F:9:4 (commission §4 D-8). Executor: Fugue agent ·
> Date: 2026-11-27. Commission objectives served: §3 (executable
> demonstration of engine behaviour, test results, outcome coverage and
> compliance with SR-1..SR-7).
>
> **Status: REALISATION CANDIDATE** — not ratified.

## 0. Position in the estate

D-8 is the executable demonstration and compliance report for the
RE-EVALUATE engine realisation: the live CLI demonstration
(`go run ./cmd/reeval`), the outcome coverage summary and the
SR-1..SR-7 compliance table.

## 1. The live demonstration (AC-9-4-16; AC-9-4-17)

```
$ go run ./cmd/reeval
SEED:     01ARZ3NDEKTSV4RRFFQ69G5F0A admitted (prior)
SEED:     01ARZ3NDEKTSV4RRFFQ69G5F0M admitted (successor of 01ARZ3NDEKTSV4RRFFQ69G5F0A)
SEED:     01ARZ3NDEKTSV4RRFFQ69G5F0Y admitted (independent)
REFUSE:   trust denial at the use point; FF-10 typed refusal; nothing persisted
EVAL:     RO-1 successor outcome RO-1 record reeval-03f5a2521c7977a0652a57ee2c7b
EVAL:     RO-4 review-due outcome RO-4 record reeval-70fd61803b892bd70e2f3943bd79
EVAL:     RO-3 default outcome RO-3 record reeval-6f213723520b9304ec46b59ae58f
EVAL:     RO-5 deficiency outcome RO-5 record reeval-07b13fa2c487972fa9e7cbe54019 deficiency DEF-A-1-EXISTENCE
ROUTING:  kind=proposal destination=certified-governance-path grants=false executes=false executed=false
REPLAY:   ecos/reeval/re-evaluation-record@1.0.0 phases complete; carried=d7ada8f7f0cf5e40… recomputed=d7ada8f7f0cf5e40… match=true
EVIDENCE: 5 items (EV-9-B-1..B-3, EV-9-X-4, EV-9-C-2)
REEVAL: PASS
```

The transcript is byte-reproducible run over run (deterministic
identities; two consecutive runs produce identical output). The
evidence package renders to canonical YAML
(`-evidence-out` writes `evidence-package.yaml`).

## 2. Behaviour demonstrated

| Behaviour | Demonstrated by |
|---|---|
| Determinism | T-GOLD-2 byte-identical records across fresh roots; reproducible CLI transcript; identical re-evaluation refused ET-1 |
| Replayability | P-1..P-4 with digest match (carried = recomputed); nil-resolver valid; FM-1/FM-2/FM-4 corruption paths typed |
| Traceability | Every record carries trigger, ordered pinned inputs, scope, rule, rationale and CR-5 lineage (INV-9-7; M7-4) |
| Governance safety | Zero grant/reconsideration/authority-mutation paths (T-GOLD-3; T-INT-3; routing payload all-false) |
| Fail-closed behaviour | Grade-2 refusals persist nothing; grade-1 deficiencies are first-class RO-5 records; replay divergence is FM-2, never retried |

## 3. Outcome coverage (AC-9-4-3, AC-9-4-16)

All five outcome classes executed at :9:4: RO-1 (successor detection),
RO-2 (record carriage, admission grade), RO-3 (default finding),
RO-4 (review-due routing), RO-5 (typed deficiency) — ≥3 independent
examples each in T-GOLD-1. The live demonstration exercises RO-1,
RO-4, RO-3, RO-5 plus the FF-10 trust refusal and a digest-matched
replay.

## 4. SR-1..SR-7 compliance (AC-9-4-15)

| SR | Requirement | Compliance evidence |
|---|---|---|
| SR-1 | Re-evaluation never grants | Zero grant paths structural (D-5 §3); EV-9-X-4 over executed outcomes; routing grants/executes/executed false |
| SR-2 | Lifecycle surfaces traverse the certified path | All consumption and persistence through certified paths (INV-9-2, INV-9-17); no machinery built |
| SR-3 | Trust is use-time only | Trust gate at use (FF-10 posture); replay re-evaluates trust (P-3/FM-4); no trust carriage (INV-9-8, INV-9-13; T-DARK-3) |
| SR-4 | Provenance monotonicity (CR-5) | Append-only lineage; rewrite refused (T-DARK-4 SR-4; INV-9-7) |
| SR-5 | Boundary identifiers canonical | Closed typed target set; carriage scans clean; DP-6-5 remains source mapping only (T-DARK-4 SR-5) |
| SR-6 | Single-node | No distributed execution, federation, mesh or multi-node machinery created or assumed (INV-9-10; machinery scans; M7-9) |
| SR-7 | Doctrine contact discipline | No doctrine, ADR, D-CON, BX-9, SR, M-7 or SI-1 modification; Revision 14 additive in-14; `ecos/reeval` remains PROPOSED |

## 5. M-7 posture at :9:4 grade

M-7 (Governed Re-Evaluation Operational) remains **unachieved** — the
governing open obligation of ECOS-F:9. At :9:4 grade the realised
engine provides the S-1 half of the M-7 substrate: M7-1 (realised
RE-EVALUATE capability — engine realised), M7-2 (Understanding
consumed as inputs), M7-3 (determinism), M7-4 (provenance
traceability), M7-5 (no trust persistence), M7-6 (replay doctrine),
M7-7 (boundary doctrine), M7-9 (no distributed execution) each carry
available :9:4-grade behavioural evidence (D-7; EV-9-B-1..B-3,
EV-9-X-4, EV-9-C-2). M7-8 (governed lifecycle progression) and M7-10
(independent validation) await :9:5 realisation and :9:V-01 — the S-2
lifecycle machinery is deliberately not implemented at :9:4
(commission Explicit Non-Objectives).

## 6. Finding

**F-9-4-D8-1.** The engine realisation is executable, demonstrated,
gated and SR-compliant. The commissioned Realisation Objectives —
determinism, replayability, traceability, governance safety,
fail-closed behaviour — are each demonstrated at executable grade, and
the submission is ready for Authority review as the first
implementation-stage work unit of ECOS-F:9.
