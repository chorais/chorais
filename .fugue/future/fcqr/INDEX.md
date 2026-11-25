# Future Concerns & Open Questions Register (FCQR)

**Registry:** FCQR — single governance destination for concerns, deferred
risks, open authority questions, successor opportunities, and external
dependencies inherited from historical programmes.
**Status:** OPEN · ACTIVE · AUTHORITATIVE
**Opened:** 2026-11-25 by **AD-FCQR-OPEN-01** (verbatim receipt:
`AUTHORITY-AD-FCQR-OPEN-01.md`, this directory)
**Predecessor programmes:** ALPHA-DEMO (HISTORICAL) · DEMO-ALIGNMENT
(HISTORICAL) — both COMPLETE · CLOSED; successor work draws from this
register rather than reopening either programme.

> **This registry is a derived catalogue, never an authority grant.** Each
> row records ID, classification, origin, description, priority and the
> agreed *destination* (suggested consumption audience — not assigned
> ownership, an accepted transfer, or a commissioned programme). Disposition
> authority rests with the named successor authority for each item. The
> register owns the catalogue; successor authorities own disposition
> (opening act, Register Determination).

---

## Classification Model

| Class | Meaning |
|---|---|
| **FC** | Future Concern — a known issue, opportunity, dependency, or limitation with an agreed destination |
| **OQ** | Open Question — an authority decision that remains unresolved |
| **TD** | Technical Debt — known implementation debt |
| **EX** | External Dependency — items requiring independent programme or authority action |

## Ownership Determination (AD-FCQR-OPEN-01)

- ALPHA-DEMO owns **none** of these items.
- DEMO-ALIGNMENT owns **none** of these items.
- The register owns the catalogue.
- Successor authorities own disposition.

## Change Rules

1. The register is mutated only by authority acts that change register
   state (opening act, prioritisation reviews, disposition acts) — the
   R-2 discipline applied to programme registries extends here.
2. Item IDs are stable. New items enter by authority act; exits are
   recorded dispositions (DISPOSITIONED / SUPERSEDED / CONVERTED TO
   PROGRAMME WORK), never silent removal.
3. Priorities are the initial queue from the opening act; they may be
   restated only at prioritisation reviews (next: **FCQR-1**).
4. Contradiction rule: where a row's detail lives in an underlying
   record (risk register, debt register, DX record, ADR, authority act),
   the underlying record wins; this catalogue is by-reference.

---

## Stream A — Platform & Runtime

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-03 | FC | AL:4 | Distributed sutarti.cluster commission | Medium | Future Distributed Runtime Programme | `tests/results/DEMO-ALIGNMENT/DEMO-AL-4/` recovery register |
| DA-FC-04 | FC | AL:3 | MeshPropagation authority decision | Medium | Runtime Architecture Review | `AL3-WP3-MESHPROPAGATION-DISPOSITION.md` (dispositioned RETAIN; estate `sutarti/mesh/clustering.py`; DELETE prohibited) |
| DA-FC-05 | FC | AL:4 | Presence stability-route recovery | Low | Presence Recovery Stream | AD-AL4-WP2-REVIEW-01 R-8 (dormant presence stability routes) |
| DA-FC-06 | FC | AL:4 | Telemetry engine wiring | Low | Runtime Wiring Review | AL:4 recovery register (engine-side wiring beyond the recovered surface) |
| DA-FC-07 | FC | AL:4 | Node-detail producer | Low | Runtime Surface Review | AL:4 recovery register |

## Stream B — Demonstration & Validation

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-15 | FC | AL:5 | Networked demo scenario | Medium | Demonstration Programme | `AL5-WP1-RISK-REGISTER.md` (P1 queue) |
| R-11 | FC | AL:5 | Browser-level E2E validation | Medium | Networked Demonstration Package | `AL5-WP1-RISK-REGISTER.md`; AD-AL5-WP2-REVIEW-01 §6 (bounded, non-blocking) |
| R-12 | FC | AL:5 | External Ollama dependency validation | Medium | Networked Demonstration Package | `AL5-WP1-RISK-REGISTER.md`; AD-AL5-WP2-REVIEW-01 §6 |
| AD-FC-01 | FC | AL:4 | Chaos recovery exploration | Medium | DX Recovery Programme | **Detailed record: `../dx/DX-FC-CHAOS-01-chaos-capability-recovery.md`** (routed by AD-AL4-CLOSE-01 §4–§5) |
| AD-FC-02 | FC | AL:4 | Stress recovery exploration | Medium | DX Recovery Programme | **Detailed record: `../dx/DX-FC-STRESS-01-stress-capability-recovery.md`** (routed by AD-AL4-CLOSE-01 §4–§5) |

## Stream C — Governance & Authority Questions

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-09 | OQ | AL:2 | GV-04 mock-backend acceptability | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (pending authority call) |
| DA-FC-10 | OQ | AL:2 | SP-03/SP-04 disposition approvals | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 |
| DA-FC-11 | OQ | AL:2 | Default-value recalibration | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (F-1 recalibration) |
| DA-FC-12 | OQ | AL:2 | DS-01 defining-message disposition | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (DS-01 intake gap) |
| DA-FC-13 | OQ | AL:2 | OP-10 / US-04 closure confirmation | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 |

## Stream D — Technical Debt

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-14 | TD | AL:5 | `_error_payload` recursion defect | Medium | Runtime Hardening | **R-15 CARRIED RISK** (`sutarti/cli/client.py:35`); AD-AL5-WP2-REVIEW-01 §6. Handling rule: never trigger; never fix without authority |
| DA-FC-08 | TD | AL:2 | DV-07 removal execution | Low | Security Housekeeping | programme-debt-register; DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (DV-07 unexecuted) |
| DA-FC-16 | TD | AL:2 | Narrative/citation drift monitoring | Low | Governance Monitoring | programme-debt-register §A (A2/A3 adjacent — see Stream E) |

## Stream E — External Governance Dependencies

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-17 | EX | XM8 | Re-freeze authority event | **High** | XM8 Authority | XM8 re-freeze finding A4; P1 queue |
| DA-FC-18 | EX | AL:1 | CAND-0146 ADR promotion | Medium | Architecture Authority | AD-DA-01 (pre-promotion execution authority — promotion itself authority-reserved) |
| A2 | EX | Inherited | Cross-node stub disposition | Medium | Successor Architecture Review | programme-debt-register §A |
| A3 | EX | Inherited | Suite-green destination activity | Medium | Successor Architecture Review | programme-debt-register §A |
| §B-1..9 | EX | Debt Register | Standing constraints (B1–B9) | As Recorded | Independent Authority Acts | `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §B (AL:2 standing pauses, carried through AL:3/AL:5; reconciliation subsumed by CC-6 = SATISFIED at programme closure) |

## Stream F — ALPHA-DEMO Successor Concerns

| ID | Type | Description | Destination | Underlying record |
|---|---|---|---|---|
| FC-1 | FC | Lattice evolution | Future Lattice Programme | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 (FC-1…FC-9 adopted by AD-ALPHA-DEMO-PROGRAMME-REVIEW-01 §7/§11) |
| FC-2 | FC | External delivery pathway | Product Strategy | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-3 | FC | Presence expansion | Presence Roadmap | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-4 | FC | Developer experience maturation | DX Programme | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-5 | FC | ECOS reactivation planning | ECOS Authority | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 (ECOS remains OPEN · DORMANT; no DORMANT → ACTIVE edge) |
| FC-6 | FC | Deferred debt stream A | Future Concerns Review | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-7 | FC | Deferred debt stream B | Future Concerns Review | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-8 | FC | OI-2 hygiene items | Governance Review | ALPHA-DEMO-PROGRAMME-REVIEW.md (open-item register) |
| FC-9 | FC | OI-3 hygiene items | Governance Review | ALPHA-DEMO-PROGRAMME-REVIEW.md (open-item register) |

---

## Initial Priority Queue (AD-FCQR-OPEN-01)

| Priority | Items |
|---|---|
| **P1** | DA-FC-17 (XM8 re-freeze) · DA-FC-14 (runtime recursion defect) · DA-FC-15 (networked demonstration scenario) |
| **P2** | Distributed Runtime (DA-FC-03) · MeshPropagation (DA-FC-04) · Chaos (AD-FC-01) · Stress (AD-FC-02) · CAND-0146 (DA-FC-18) |
| **P3** | Authority Calls (Stream C OQs) · Housekeeping (DA-FC-08 + FC-8/FC-9) · Narrative Monitoring (DA-FC-16) |

## Register Summary

```text
Streams:        A–F (6)
Items:          31 numbered + §B-1..9 constraint family
Class mix:      FC 19 · OQ 5 · TD 3 · EX 4 (+ §B family)
Highest:        DA-FC-17 (XM8 re-freeze) — sole HIGH-priority item
Successor rule: successor programme work draws from this register;
                ALPHA-DEMO and DEMO-ALIGNMENT shall not be reopened
```

## Adjacent Records (not register items)

- **DX future concerns** (`.fugue/future/dx/`) — `DX-FC-CHAOS-01` and
  `DX-FC-STRESS-01` are the detailed records behind register items
  AD-FC-01/AD-FC-02; `DX-FC-ABYSS-001` remains an independent DX concern
  (ECOS-E lineage, not absorbed by this register).
- **Strategic-Review evidence registers** (`.fugue/future/README.md`,
  `future-concern-register.md`, ED-*) — conditional constitutional-evidence
  consumption guidance from the closed Strategic Review Programme; a
  separate record family, not superseded by the FCQR.

---

**NEXT AUTHORITY EVENT:** FCQR-1 Prioritisation Review

*End of register.*
