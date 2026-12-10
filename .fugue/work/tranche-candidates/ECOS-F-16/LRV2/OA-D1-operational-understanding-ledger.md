# OA-D1 — Operational Understanding Ledger

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01
**Deliverable:** OA-D1 (Assessment-01 §4)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10

---

## 1. Purpose & Authority Basis

This ledger maps **every accepted LRV2 capability** to its OUV scenario,
evidence pack and coverage classification, per Assessment-01 §4 (OA-D1) and
§5 (Coverage Classification). Inputs are accepted dispositions only
(Assessment-01 §3): OUV-1..6 run evidence, RTM-LRV2-1..6, LRV2-D1/D2/D9,
WSF-D1..D8, Tranche-15 RTM-1..6, CEM-D1..D3, the Canonical Corpus and the
Tranche-15 foundations. LRV2-D3..D8 are not yet materialised — the ratified
order places the implementation ledger → D3..D6 → D9 → D7 → D8 sequence
after this assessment — so LRV2 inputs are consumed as available-of-record
(D1, D2, D9 seed).

Coverage classification vocabulary (Assessment-01 §5 — no other categories
permitted): **Operationally Proven · Operationally Extended · Operationally
Unproven · Deferred To WS-G · Deferred To WS-S · Deferred To Future LRV2.**

## 2. Capability Ledger

| Capability | OUV Scenario | Evidence Pack | Status |
|---|---|---|---|
| Persistent knowledge (estate persistence, restart continuity, cross-provider AGREE) | OUV-1 run-01 (Phases A/B/C) | `lattice/.../LRV2/OUV-1/run-01/` (phase-a-live-understanding · phase-b-postgres-restart-chain · phase-c-continuity · execution-gate.yaml · ouv1-run-01-record.yaml) | Operationally Proven |
| Knowledge evolution (succession, proposal → determination, foundation trigger) | OUV-2 run-01 (EV-1..EV-5) | `LRV2/OUV-2/run-01/` (per-EV scenario evidence, reports) | Operationally Proven |
| Provider behaviour & variance classification | OUV-3 run-01 (A/B/C/D serial legs) | `LRV2/OUV-3/run-01/` (provider dirs, `variance-ledger/ouv3-d1-provider-variance-ledger.yaml`, reports ouv3-d2..d9) | Operationally Proven (PV-4 refusal class Operationally Extended) |
| Cross-service governed exchange (Model-1 Exchange Fabric) | OUV-4 run-01 (M1..M10) | `LRV2/OUV-4/run-01/` (agreement estates S1→S2 / S2→S1 + refusal-receiver · scenarios/m1..m10 · SA1/SA2 matrices · variance-ledger extension · reports ouv4-d1..d9) | Operationally Proven (within Model-1 boundary — exchange, not conversation) |
| Operational recovery (failure → detection → governance → recovery → replay → explanation) | OUV-5 run-01 (R1..R5) | `LRV2/OUV-5/run-01/` (rec-1..5 + pf-1..4 · `ouv5-rm1-recovery-replay-matrix.yaml` · `rtm-lrv2-5-operational-recovery.yaml` · closure checklist · reports ouv5-d1..d7) | Operationally Extended (Recovery Doctrine → operated recovery; RDV-1..4 validated) |
| Governed runtime behaviour (governance through time) | OUV-6 run-01 (six-stage composite journey) | `LRV2/OUV-6/run-01/` (stage-1..6 records · `reports/` ouv6-g1, ouv6-r1, ouv6-d1..d8, ouv6-scorecard · `rtm-lrv2-6-governed-runtime-behaviour.yaml` materialised · RB-1/RB-2 in execution-gate.yaml) | Operationally Extended (Governance-from-doctrine → Governance-as-property-of-operation) |

Supporting arithmetic of record (from accepted dispositions; CANDIDATE
restatement only): TD-LRV2-8..18 (OUV-3), TD-LRV2-19..24 (OUV-4), TD-LRV2-25..35
(OUV-5 incl. R4-scoped), TD-LRV2-36..44 (OUV-6) all supported at their
recorded values (100% rows / 0-counter rows). OUV-6 scorecard: 100/100,
STRONG PASS band, recommendation-only.

## 3. Foundation Continuity Ledger (Tranche-15 → operational)

| Foundation | Exercised In | Status |
|---|---|---|
| Perspective Conditioning | OUV-1 Phase A (single-perspective scope disclosed); OUV-3 descriptor stages | Operationally Proven (single-perspective scope; multi-perspective conditioning not exercised) |
| Confidence Families | OUV-1..6 (journal determinism; Fringe/Candidate admission posture) | Operationally Proven |
| Interpretation Vocabulary | OUV-3 (typed TPR-3 gate refusals); OUV-5 R2/R4 (ET-1 fail-closed classes); OUV-6 Stage 6 (wrong-scheme refusals) | Operationally Extended |
| Knowledge Evolution | OUV-2 (EV-1..5); OUV-6 Stages 2 & 6 | Operationally Extended (succession + foundation trigger exercised under operational conditions) |
| Replay | OUV-3 (11/11), OUV-4 (16/16, 17/17), OUV-5 (chain anchors 6/6), OUV-6 (11/11 Reproduced ×3 journals) | Operationally Extended (provider/recovery/exchange arcs added) |
| Recovery | OUV-5 R1..R5; OUV-6 Stage 5 | Operationally Extended |
| Governance | OUV-2..6; OUV-6 ledger G-E01..E18 | Operationally Extended (GOV-1..7 event classes of record) |
| Traceability | RTM-LRV2-1..6; OUV-6: 0 lineage-free transitions, 0 orphan stewardship transitions | Operationally Proven (0 lineage breaks across OUV-1..6) |

## 4. Deferred Capability Ledger

| Capability | Destination | Basis |
|---|---|---|
| Live service cooperation, discovery, RPC, mesh routing, dynamic federation, consensus | Deferred To Future LRV2 (fabric evolution) | OUV-4 ADDENDUM-01 §1/§3 — Model-1 is Governed Knowledge Transfer; "Exchange not Conversation" |
| Evolution lifecycle beyond foundation trigger | Deferred To Future LRV2 (ECOS-F:9 lifecycle) | OUV-2 honesty boundary — foundation trigger-only of record |
| Operator / developer / user-facing stewardship surfaces (Lattice, Synaptic, Pathfinder, Synthesis, Iceberg, RegistryHub, Governance) | Deferred To WS-G | GOVERNANCE-REALIGNMENT-01 + WS-G-CHARTER-01; OA-D5 |
| Identity, authentication, authorisation, RBAC, trust fabric, secrets, keys | Deferred To WS-S | GOVERNANCE-REALIGNMENT-01; OUV-4 ADDENDUM-02 §11 (steward attribution ≠ security); OA-D6 |

## 5. Ledger Closure Statement

- Every accepted OUV capability appears exactly once in §2 or §4.
- No capability is recorded as operationally validated merely because it is
  implemented (Realisation Boundary Note, OUV-6 ADDENDUM-02 §4).
- No accepted LRV2 capability is classified **Operationally Unproven**;
  unproven territory is captured as deferred or gap items (§4; OA-D4), not as
  ledger capabilities.
- No criterion is self-ACCEPTED; acceptance belongs to the Authority.

## 6. Traceability

Artefact lineage: AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01 → OA-D1 ← OUV-1..6
accepted dispositions ← RTM-LRV2-1..6 ← WSF-D1..D8 / LRV2-D1·D2·D9 ←
Tranche-15 Foundations. Inputs consumed by reference; no input artefact
modified.
