# F14-DS-D8 — Knowledge Evolution Demonstration Pack

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

This pack consolidates what the corpus demonstrates about **knowledge evolution**: version succession,
retained history, temporal truth, and retirement.

## 1. Succession without destruction (LS-2, LS-5)

```text
LS-2  ls2-org-design  v1 (centralised reporting)
        └─ SUPERSEDED → ls2-org-design-2 (federated reporting)      [UPS-2; predecessor retained]
LS-5  ls5-hypothesis  V1 (registry cache misconfiguration, conf 0.60)
        └─ SUPERSEDED → ls5-hypothesis-2   (admission-policy rollback, conf 0.72)
              └─ SUPERSEDED → ls5-hypothesis-2-2 (rollback + absent staleness detection, conf 0.84)
```

Demonstrated properties (Mode A asserted in `TestLS2CorporateReorganisation` /
`TestLS5KnowledgeEvolution`):

- Successors are **new records in a chain**; predecessors persist in the store (SP-2, SP-5 lineage
  plane).
- Only the chain tip is current (UPS-8 tip-only advance); retirement is terminal (DEL-3).
- Confidence evolves **with** the understanding (0.60 → 0.72 → 0.84) and is recorded, never inferred.
- Resolution explains itself: `lattice trace assertion://ls5-hypothesis` and
  `lattice explain assertion://ls5-hypothesis` render the identity-first procedure and the delivered
  terminal outcome.

## 2. Temporal truth and retirement (LS-2)

```text
$ lattice registry enumerate … -class FA-ASSERTION
ACTIVE    FA-ASSERTION/ls2-org-design-2
RETIRED   FA-ASSERTION/ls2-policy-escalation (by FA-ASSERTION/ls2-policy-escalation-tomb)
TOMBSTONE FA-ASSERTION/ls2-policy-escalation-tomb (for FA-ASSERTION/ls2-policy-escalation)
```

- Lookup lists **active tips only** with the honest note that retired chains are located by resolution,
  not listed (LS-2: `MATCHED 4 of 4` before retirement → `MATCHED 3 of 3` after).
- Retirement binds the chain identity via a tombstone record (DEL-4) — the fact that something was
  retired is itself first-class history.

## 3. Recorded gaps (Commission §9)

| Gap | Programme intent | Current reality | Evidence |
|---|---|---|---|
| G-3 retired content plane | Historical understanding retrievable | Retired record content withheld through the CLI plane (registry query discipline); discovery executed after retirement in the same estate fails closed ("estate inconsistency") | LS-2 transcript; `TestLS2CorporateReorganisation` |
| G-6 evolution beyond assertions | Perspectives/lenses/engrams evolve | UPS-9 typed refusal: FA-PERSPECTIVE declares no Supersedes binding | LS-5 transcript; Mode A |
| G-10 successor naming | Stable chain naming | Derive-from-tip yields `ls5-hypothesis-2-2`; pre-existing behaviour, disclosed, uncorrected | LS-5 transcript |
| Re-evaluation loop | Discovery triggers re-evaluation | `re_evaluation_executed: false`; FD-RE-EVALUATION-* classes declared, machinery dormant | F:14:4 d2 (carried forward) |

**Aha-moment status (LS-2):** "Lattice remembers what was true" holds at the lineage/state plane; the
historical content plane is not yet operator-retrievable.

**Aha-moment status (LS-5):** "Lattice explains why we changed our minds" holds for assertion chains
through successor lineage plus the explain/trace legends.
