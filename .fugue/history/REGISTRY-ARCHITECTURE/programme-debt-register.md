# REGISTRY-ARCHITECTURE — Programme Debt Register

> Authoritative programme record. Created by `programme-open` Phase 8 on
> 2026-11-25. Includes the Amendment A6 clarification verbatim (§1).

---

## 1. A6 Clarification — FCQR Concerns Are Not Inherited Debt

Verbatim from AD-REGISTRY-ARCHITECTURE-A1 §7:

```text
FCQR concerns are not
inherited debt.

FCQR concerns remain
FCQR concerns.

Disposition authority
remains with FCQR
and successor authorities.
```

## 2. Inherited Debt

**None recorded.** Discovery (`.fugue/state/REGISTRY-ARCHITECTURE/programme-inputs.md`
§1) found no debt item in the recorded corpus explicitly routed to
REGISTRY-ARCHITECTURE. The FCQR ownership determination records that
ALPHA-DEMO and DEMO-ALIGNMENT own none of the register items; the register
owns the catalogue and successor authorities own disposition
(`.fugue/future/fcqr/INDEX.md` §Ownership Determination).

## 3. Adjacent Items (by reference — destinations unchanged)

Catalogued for awareness; owned by their recorded destinations, not by this
programme. Re-routing any item requires its own authority act.

| Item | Description | Recorded destination | Underlying record |
|---|---|---|---|
| A1 | Cross-node stubs incl. canned `/api/registry/merge` (`sutarti/web/api.py:226–236`) | §6-controlled implementation / future activation | `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §A |
| A2 | Suite-green concern (18,929 tests, recorded drift) | Batch-M legacy (R2) / verification-suite authority (R3) | same, §A |
| DA-FC-18 | CAND-0146 ADR promotion | Architecture Authority (separate act) | `.fugue/future/fcqr/INDEX.md` Stream E |
| GOV-DEBT-1 / DA-FC-14 | Queued P1 concerns (governance debt review; `_error_payload` recursion) | FCQR queue — not this programme | `.fugue/future/fcqr/INDEX.md` §Adjacent Records |

## 4. Standing Constraints In Force (corpus-level)

The B1–B9 family recorded at `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md`
§B and carried in FCQR Stream E §B-1..9 remains in force unless explicitly
lifted by recorded authority. Binding relevance to this programme:

| # | Constraint | Relevance |
|---|---|---|
| B1 | ADR-RX-01 standing pause — no implementation; lift is its own authority act | Consistent with programme non-goals (specification only) |
| B3 | O-R10 consensus-before-arbitration | Binds any arbitration wiring in contract design |
| B5 | XM8 freeze discipline — authoritative digest `c9561e06…93` | Pinned changes break loudly; re-freeze is authority-owned |
| B6 | HITL-3 reference corpus sentinels | Loud intended signals |
| B7 | Protected areas — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-gated; `archive/` always protected | Directly binds where specification records land in protected areas |
| B8 | Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C uncommissioned (ADR-0142 AD-05) | Relevant to SAC-4 Lattice foundation review |
| B9 | AP-6 additive baseline discipline; historical records never edited | Binds all programme records |

Items B2 and B4 are recorded in force and adjacent (runtime activation,
provider-claim content). Full definitions: the underlying register §B.
Applicability of any item to specific tranche work is determined at
tranche open.

## 5. Routing Model and Debt Ownership Expectations

- Debt discovered during execution is recorded per tranche (tranche DECOR
  and debt records) and consolidated here at reconciliation.
- Debt dispositioned for deferred routing is recorded with an explicit
  destination (FCQR register, successor programme, or recorded authority
  act) — never silently absorbed or dropped.
- At programme determination, CC-4 requires no undispositioned obligation
  attributable to REGISTRY-ARCHITECTURE. FCQR concerns are excluded from
  CC-4 scope per §1.

*End of debt register.*
