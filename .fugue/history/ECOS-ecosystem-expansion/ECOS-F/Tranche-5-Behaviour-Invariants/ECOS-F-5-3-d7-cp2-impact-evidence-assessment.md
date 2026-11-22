# ECOS-F:5:3 D-7 — CP-2 Impact & Evidence Assessment

Work unit ECOS-F:5:3 Trust & Visibility Behaviours. Deliverable D-7 per
the commission. Status: Submitted for Authority Disposition Review (no
self-acceptance).

## 1. CP-2 Components Progression

CP-2 (Behaviour & Semantics Certification) components as positioned by
ECOS-F:5:0 D-6 and progressed through 5:1/5:2; this work unit's impact:

| Component | Position entering 5:3 | 5:3 impact |
|---|---|---|
| C-1 Behaviour completeness | B-1..B-5 executable (5:1/5:2) | B-6, B-7 and X-12 consumption now executable — all nine chartered behaviour entries possess executable runtime surfaces; integration population now covers six behaviour classes |
| C-2 Semantic correctness | invariant corpus + family behaviours evidenced | trust doctrine (evaluation-at-use, non-inference, fail-closed) and visibility doctrine (evaluation-at-access, monotonic narrowing, uniform deny) implemented and directly tested |
| C-3 Evidence quality | 5:2 rule→code→test crosswalk | extended: 26 rule ids, 24 directly asserted, 2 shielded-branch disclosures (D-6 §4) |
| C-4 Corpus discipline | add-only, deterministic, 0 orphans | preserved — in-memory mutations only; no fixture file or index change (regen/behaviourgen empty diffs) |
| C-5 Determinism / byte stability | whole-run double-pass | preserved — 5:3 integration suite double-pass byte-identical; `TestEstatePolicyDeterminism` |
| C-6 No-cache / evaluation-at-access disciplines | CP-2 evidence obligations | first executable evidence: `TestTrustNoCache`, `TestVisibilityAssertionNoCache` (same-runtime posture flips both directions) |
| C-7 Governance separation | proposals only | preserved and extended — TRUST-USE-DECISION and VISIBILITY-ACCESS-DECISION proposals (`governance: true`); zero proposals on fail-closed branches; zero grants anywhere |
| C-8 Restart / provider equivalence | CP-1 battery obligations | floor re-verified: `certify` PASS (admission, retrieval, supersession, preservation; provider verdicts match validator verdicts; drift none) |

## 2. CP-1 Floor Preservation

The full CP-1 battery was re-executed fresh (2026-11-20) at the
behaviour advance:

```text
go run ./cmd/registergen -verify      REGENERATION GATE: PASS (empty diff)
go run ./cmd/certify                  CERTIFICATION: PASS
go run ./cmd/behaviourgen -verify     PASS (empty diff, 0 orphans)
```

Register Revision 11 byte-identical; error taxonomy, path and drift
checks PASS. The floor is held.

## 3. Evidence Destinations Established by 5:3

- Trust certification evidence → `trust/*` surfaces, rule ids `TR-*`,
  deterministic YAML evidence (116-test battery; integration double-pass).
- Visibility certification evidence → `visibility/*` surfaces, rule ids
  `VIS-*`, including ambiguity and Mesh fail-closed evidence.
- X-12 consumption evidence → `estate-policy/*` surfaces, rule ids
  `X12-*`, including no-obligation and unresolved-surface evidence.
- No-cache doctrine evidence → `TestTrustNoCache`,
  `TestVisibilityAssertionNoCache` (C-6 first executable evidence).
- Governance-separation evidence → proposal-only outputs across all
  governance-bound surfaces (C-7).

## 4. Certification Expectations Carried Forward

Nothing in 5:3 executes CP-2; the following remain future work-unit
destinations: conformance of trust/visibility outcomes against ADR-0134/
ADR-0133 acceptance criteria at certification time; restart-evidence
obligations for behaviour surfaces; provider-equivalence obligations
where corpus extension eventually touches fixtures (none did in 5:3);
and the CP-2 certification act itself, which remains Authority-owned.

## 5. Constraints Check (C-1..C-3)

- C-1 Register Revision 11 authoritative — untouched (empty regen diff).
- C-2 CP-1 certification floor — battery re-executed PASS.
- C-3 CP-2 certification target — progressed (8/8 components), not
  executed.
