# F18-D1 — Opening Baseline and Governance Verification (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 required deliverables table)
- **Tranche:** ECOS-F:18 — Trust, Secure Service Exposure & Distributed Registry Foundations
- **Executor:** Zed (FM-M7 Fugue-Fast) — **Date:** 2026-12-24 — **Status:** COMPLETE (design-only)

## 1. Ancestry of record

| Generation | Tranche | Outcome of record |
|---|---|---|
| ECOS-F:15 | Understanding Realisation | COMPLETE · CLOSED → LATTICE REALISED (Proof Of Existence) |
| ECOS-F:16 | Operationalisation, Applications & Successor Validation | COMPLETE · CLOSED → UNDERSTANDING OPERATIONALISED (Proof Of Operational Utility) |
| ECOS-F:17 | Applications, Runtime Surfaces & Trust Foundations | CLOSED / GREEN WITH CARRIED SUCCESSOR OBLIGATIONS → USABILITY & TRUST (Proof Of Usability · Proof Of Trust) |
| ECOS-F:18 | Trust, Secure Service Exposure & Distributed Registry Foundations (this tranche) | OPEN · ACTIVE · F18-0 DESIGN IN PROGRESS |

## 2. Governing predecessor evidence (verified at receipt and at F18-0 execution)

| Record | Commit | Verification |
|---|---|---|
| F:17 resumption | `9bbb164c` | In git log |
| State-of-play assessment | `ed89851f` | In git log; Instrument B 8/8, Instrument C 12/12 |
| F:17 Authority review (F-A RATIFIED) | `c25269c4` | In git log; recorded ACCEPTED |
| WS-G final closure (WSG-CL-01..10 10/10 PASS) | `0a258bbe` | In git log; formally CLOSED — not inferred |
| F:17 final tranche closure (F17-CL-01..12 12/12 PASS) | `717120cd` | In git log; recorded |
| F:17 Authority review — both closures ACCEPTED GREEN | `16836734` | HEAD at opening receipt; basis for this execution |
| F:18 opening recording (this execution) | `71c160bc` | Opening commit of record; 21 paths; 2487 insertions |

## 3. Accepted F:17 Lattice baseline (preserved WITHOUT overstatement)

| Dimension | Status | F:18 treatment |
|---|---|---|
| Feature | READY | Accepted capability baseline; not extended by closure or by F18-0 |
| Service | GOVERNANCE-GATED | P5-R design only; realisation gated on the MSS contract |
| Security | GOVERNANCE-GATED | WS-S design only; realisation gated on F18-1+ release |
| Client integration | PARTIAL | No client implementation authorised; ECOS-G candidate |

Lattice preservation baseline: `d50c2f8` == tag `ecos-f17-wsg-accepted-preservation-baseline`. **No lattice write of any kind has been performed in this execution** (verified: lattice working tree untouched; only chorais governance records written).

## 4. Governance chain of the F:18 opening

1. Authority scope review (ECOS-F:18 opening scope) — recorded verbatim at `AUTHORITY-ECOS-F-18-OPENING-01/ISSUANCE-PACKAGE-RECEIPT-01.md` §1.
2. Consolidated issuance package — ISSUED / OPERATIVE upon receipt, subject to entry conditions — recorded verbatim: OPENING-01 + Security & Identity Addendum + Distributed Registry Addendum + Checklist + MSS Direction (six receipt files).
3. CLI-SEC binding supplement — recorded verbatim (seventh receipt file).
4. Opening act: ENT-01..ENT-10 verified 10/10; state-lane transition through dated supersession; Tranche-18-Trust-Service-Registry opened (commit `71c160bc`).
5. F18-0 design execution (this deliverable set D1..D9 + CLI-SEC-D1..D7) — the only released phase.

## 5. Entry-condition verification summary (ENT-01..ENT-10 — 10/10 MET)

Full evidence table of record at `active-tranche.md` §Entry Conditions and Tranche-18 session-log §1. Anchors: ENT-01 `717120cd` 12/12 PASS; ENT-02 `0a258bbe` 10/10 PASS; ENT-03 full chain `9bbb164c`→`16836734` present; ENT-04 lattice `d50c2f8` unchanged; ENT-05 WS-S/WS-I routing ratified and preserved; ENT-06 P5-D accepted / P5-R gated; ENT-07 DP/ISR/DR/CF-PFR intact (F18-D7 maps all); ENT-08 thirteen pauses UNLIFTED, pause #9 protects `docs/adr/`; ENT-09 HEAD `16836734` (main), tracked clean, 21 scratch preserved (re-verified after commit ①: still 21); ENT-10 no superseding conflict.

## 6. Governance verification findings

| # | Finding | Disposition |
|---|---|---|
| GV-1 | F:17 closure evidence and F:18 package are mutually consistent; no contradiction found | ENT-10 MET |
| GV-2 | SUCCESSOR_TRANCHE_CHARTER.md (DRAFT · NOT APPROVED) superseded where OPENING-01 differs — recorded lineage, draft not applied | No conflict; draft referenced only |
| GV-3 | F:17 session-log remains closed; §76 added as additive cross-reference only | Verified additive |
| GV-4 | Pre-issuance draft documents (Reserved Security Addendum; Proposed WS-I Amendment) incorporated into Instruments 2/3 — no text lost | ISSUANCE-PACKAGE-RECEIPT-01 §4 |
| GV-5 | The thirteen standing pauses and protected surfaces are untouched by opening and F18-0 | No pause lift; no protected write |
| GV-6 | WS-B-3, PS-3/PS-4, PB-2/PB-3, Layer-A (ADR-0157) contracts preserved as authoritative inputs | F18-D3/R-18-4 |

## 7. Posture

ECOS-F:18 OPEN · ACTIVE · F18-0 DESIGN IN PROGRESS. F18-D1 complete. No implementation released. STOP at Authority review applies after the combined F18-0 + CLI-SEC return.
