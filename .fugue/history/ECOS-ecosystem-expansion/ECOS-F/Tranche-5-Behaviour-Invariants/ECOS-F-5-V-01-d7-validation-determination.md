# ECOS-F:5:V-01 D-7 — Validation Determination

Work unit ECOS-F:5:V-01. Deliverable D-7: consolidated validation
determination (AC-1..AC-11). Status: Submitted for Authority Acceptance
Determination (no self-acceptance).

## 1. Validation verdict by scope

| Scope | Challenge | Verdict |
|---|---|---|
| VV-1 Semantic execution (M-3) | fresh battery + independent `semantic-matrix` classification (259 invariants / 43 classes / revision 11 reproduced by a different tool) | M-3 DEFENSIBLE (AC-1) |
| VV-1/AC-2 CP-2 outcomes | CP-1, register and corpus gates re-executed fresh; provider/restart estate independently reproduced (D-4) | CP-2 DEFENSIBLE |
| VV-2 Behaviour reality | dispatch census: 23 kinds, all exercised; no dead behaviour; production-surface observation recorded (OBS-V01-A) | SURVIVES (AC-3) |
| VV-3 Governance boundaries | grant-path search (all prohibitions), write-path search (zero), layer-1 mtimes (0 touched), register drift (none) | PRESERVED (AC-5) |
| VV-4 Provider & restart | fresh conformance ×3 (401/42/359/0 each), equivalence PASS, full SD-1 cycle on new storage roots, three-way restart equivalence PASS | REPRODUCED (AC-6, AC-7) |
| VV-5 Repository truth | zero shadow markers; no documentation-as-implementation; kind-coverage distribution recorded (OBS-V01-B) | ESTABLISHED (AC-4) |
| VV-6 Closure risk | zero blockers; risks R-1..R-3 carried; observations OBS-V01-A/B/C recorded | CLEAR FOR CLOSURE (AC-8) |

## 2. Authority-mode compliance

- AC-9 No implementation performed — zero code changes (validated by
  gate empty diffs and file-time census).
- AC-10 No remediation performed — observations recorded with
  destinations, nothing repaired.
- AC-11 Independent findings produced — OBS-V01-A/B/C are findings this
  review surfaced that prior units did not hold.

## 3. Determination

The principal achievement claims of ECOS-F:5 — CP-2 ACHIEVED and M-3
ACHIEVED — **remain defensible when challenged independently**. The
validation execution team's recommendation: the Authority possesses
sufficient evidence to proceed to **ECOS-F:5 Closure Determination**;
no corrective commissioning is indicated. The determination itself
remains the Authority's.
