# OA-D2 — Operational Transition Summary

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01 (§4, OA-D2)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10

---

## 1. Purpose

The transition chain of record (Assessment-01 §4 OA-D2):

LRV → WS-F → OUV-1 → OUV-2 → OUV-3 → OUV-4 → OUV-5 → OUV-6

For every step: **Capability Gained · Evidence Produced · Remaining Risks.**

## 2. Transition Chain

### LRV → WS-F

- **Capability gained:** Understanding can be distributed — service
  boundaries, stewardship model, knowledge-exchange model, distributed
  fabric model, operational governance defined (WSF-D1..D8 ACCEPTED).
- **Evidence produced:** WS-F opening deliverables of record (byte-exact);
  Model-1 Exchange Fabric implemented (`internal/exchange`,
  `cmd/lattice-exchange`) as Implementation Evidence before any OUV
  execution (Realisation Boundary: OUV-6 ADDENDUM-02 §3/§6, RB-1/RB-2).
- **Remaining risks:** Fabric models were design-stage; nothing had yet
  operated. Implementation existed but was unexercised.

### WS-F → OUV-1 (Persistent Knowledge)

- **Capability gained:** Understanding persists — live descriptor-driven
  understanding; postgres estate persistence; restart continuity chain;
  cross-provider AGREE. Estate of record
  `postgres://127.0.0.1:5432/lrv2_ouv1_estate` (register rev 18),
  descriptor EX-S11-LIVE-1 (`a0a47640…77d328`).
- **Evidence produced:** OUV-1 run-01 evidence root (Phases A/B/C,
  execution-gate, run record).
- **Remaining risks:** Single-perspective scope disclosed; fa-assertion://
  AM-4 seam finding (local-only, carried to OA-D4).

### OUV-1 → OUV-2 (Knowledge Evolution)

- **Capability gained:** Understanding evolves — succession claims
  explained, proposal → determination flow, foundation trigger events,
  export-eligibility boundary demonstrated.
- **Evidence produced:** OUV-2 run-01 EV-1..EV-5 evidence.
- **Remaining risks:** Evolution lifecycle foundation-trigger-only (full
  lifecycle deferred, ECOS-F:9); EV-5 lookup double-listing artifact
  disclosed; B-7 content-withheld governance records (honesty boundary).

### OUV-2 → OUV-3 (Provider Behaviour)

- **Capability gained:** Real provider behaviour classified — A
  (`gemma4:26b`), B (`gemma4:12b`), C (`gpt-oss:latest`) PV-2 Variant
  accepted; D (`llama3:latest`, outside closed set) PV-4 typed fail-closed
  refusal. Divergence begins exactly at the Understanding Result stage;
  5-conclusion common set, PV-3 = 0; replay 11/11 per journal.
- **Evidence produced:** Per-provider dirs (execution-manifest PEX-3,
  journals, fs-estate, provider-record, refusal evidence, variance ledger
  OUV3-D1, reports ouv3-d2..d9).
- **Remaining risks:** Accepted-with-disclosed-defects fidelity findings
  (substituted-class quote defects declared, never hidden); journal digest
  is an embedded self-declared digest convention, not file-byte sha256
  (documented in OUV3-D1).

### OUV-3 → OUV-4 (Cross-Service Understanding)

- **Capability gained:** Understanding moves — M1..M10 PASS. Governed
  export/import, integrity-gate refusal (byte-mutation caught pre-admission),
  governance refusal (FF-3/PR-1), extend-never-replace provenance (exactly
  four exchange keys appended), authorship/stewardship attribution from
  evidence alone, bi-directional return leg with collision fail-closed and
  byte-identical originals, provenance-chain replay.
- **Evidence produced:** OUV-4 run-01 (agreement estates, scenarios m1..m10,
  SA1/SA2 matrices, variance-ledger extension, reports ouv4-d1..d9).
  TD-LRV2-19/20/21 = 100%, TD-LRV2-22/23/24 = 0.
- **Remaining risks:** Model-1 boundary — no live service cooperation
  (exchange, not conversation); steward attribution explicitly not security
  (OUV-4 ADDENDUM-02 §11).

### OUV-4 → OUV-5 (Operational Recovery)

- **Capability gained:** Understanding recovers — R1..R5 PASS. SIGKILL
  interruption with byte-identical interrupted/recovered estates; typed
  fail-closed mutation refusals (ET-1 E-ENUM-MEMBERSHIP, ADR-0126 Stage-1)
  with governed FD admission and duplicate re-execution refused (IA-01);
  tampered-transfer refusal with governed recovery import; three typed
  provider-failure refusals with salted recovery chain and declared
  provider substitution (A→B); composite six-link chain reconstruction
  (6/6 anchors MATCH).
- **Evidence produced:** rec-1..5 + pf-1..4, `ouv5-rm1` matrix (5/5 rows),
  `rtm-lrv2-5` populated during execution, closure checklist COMPLETE,
  reports ouv5-d1..d7. TD-LRV2-25..35 supported.
- **Remaining risks:** Provider-side variance honestly recorded but not
  controllable (e.g. prompt_eval_count 2430 vs 2432, IC-class); recovery
  depends on retained evidence quality (write-once discipline).

### OUV-5 → OUV-6 (Governed Runtime Behaviour)

- **Capability gained:** Understanding remains governed through time —
  six-stage composite journey complete; governance ledger G-E01..E18 (each
  event exactly once: GOV-1 ×6, GOV-2 ×6, GOV-5 ×1, GOV-6 ×1, GOV-7 ×4);
  runtime behaviour matrix T-01..T-17 with 0 lineage-free transitions, 0
  orphan stewardship transitions, 0 governance bypasses; provider variance
  100% classified (PV-2 ×3, PV-4 ×1, PV-G5 substitution arc); scorecard
  100/100 (recommendation-only).
- **Evidence produced:** OUV-6 run-01 stage-1..6 records, reports
  (ouv6-g1, ouv6-r1, ouv6-d1..d8, ouv6-scorecard), `rtm-lrv2-6`
  materialised, RB-1/RB-2 separation statements verified.
- **Remaining risks:** Provider C and fourth-provider legs not executed in
  this run (A/B legs only); OUV-6 long-lived estate mutated by exactly two
  governed admissions (by design — controlled journey, not soak test).

### OUV-6 → Operationalisation boundary

- **Capability gained:** The ratified OUV-1..6 sequence accepted end to end;
  programme posture moves from operational validation to the Assessment
  bridge (this commission) and successor workstreams (WS-G, WS-S per
  GOVERNANCE-REALIGNMENT-01 boundaries).
- **Evidence produced:** OUV-6-DISPOSITION-01 PASS; OA-D1..D7 (this
  assessment, CANDIDATE).
- **Remaining risks:** See OA-D4 register — every item categorised and
  destinationed (WS-G / WS-S / Future LRV2).

## 3. Chain Closure Statement

The chain of record is continuous: each step consumed the accepted evidence
of the previous step, no step reopened an accepted foundation, and no
capability was counted as operationally validated on implementation evidence
alone (Realisation Boundary, OUV-6 ADDENDUM-02 §4).
