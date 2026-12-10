# OA-D5 — WS-G Readiness Assessment

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01 (§4 OA-D5, §8)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10

---

## 1. Purpose

Determine whether **Operational Surfaces → User-Facing Surfaces** is now
appropriate (Assessment-01 §8), per stewardship service of record
(GOVERNANCE-REALIGNMENT-01 ADDENDUM-02 §4): Lattice, Synaptic, Pathfinder,
Synthesis, Iceberg, RegistryHub, Governance Framework.

## 2. Readiness Basis

WS-G consumes the accepted runtime beneath the surfaces. The operational
validated substrate of record:

- Persistence, inspection, verification, tracing exercised across OUV-1..6
  (`go run ./cmd/lattice persist/enumerate/propose/determine/foundation/
  query/verify`; `go run ./cmd/lrv` descriptor cycles; `go run
  ./cmd/lattice-exchange`).
- Governance-gated exchange with provenance preservation validated
  operationally (OUV-4 M1..M10).
- Recovery operated and replayable (OUV-5 R1..R5; REC-1..5 evidence schema).
- Governance through time: ledger G-E01..E18, matrix T-01..T-17, 0 bypasses
  (OUV-6).

## 2a. Commission §4 Evaluation Items

The commission (§4, OA-D5) names eight evaluation items. Posture of each
against the validated substrate:

| Evaluation Item | Validated Substrate | Readiness for WS-G Layering |
|---|---|---|
| Operational CLI | Validation-use CLI of record (`cmd/lattice`, `cmd/lrv`, `cmd/lattice-exchange`) exercised in every OUV run | Substrate complete — production CLI is additive WS-G work |
| Service APIs | None exist; runtime reachable via CLI only | Substrate complete; API surfaces greenfield WS-G work |
| Knowledge Import | Realised + operationally validated (OUV-4 import path; OUV-5 R3 governed recovery import; production-surface authorisation AC-LRV2-43..47) | **High** |
| Knowledge Export | Realised + operationally validated (OUV-4 exports under EXC-1..8; FF/FB/FD export-ineligibility boundary of record) | **High** |
| Knowledge Query | Realised + operationally validated (`cmd/lattice query`/`verify` across OUV-1..6) | **High** |
| Governance Operations | GOV-1..7 events captured/classified/replayable/attributable (OUV-6 ledger); refusal/review/challenge records persisted | **Partial** — event substrate complete; interactive review/challenge/approval surfaces absent |
| Operational Replay | Validated across provider, exchange and recovery arcs (OUV-3 11/11 · OUV-4 16/16 + 17/17 · OUV-5 6/6 chain anchors · OUV-6 11/11 ×3) | **High** |
| Operational Recovery | Operated + replayable (OUV-5 R1..R5; REC-1..5 schema; 0 rewrites / 0 lineage losses) | **High** |

## 3. Per-Service Readiness

| Stewardship Service | Validated Substrate | Operational Surfaces Today | Readiness for WS-G Layering |
|---|---|---|---|
| **Lattice** (knowledge stewardship) | Persist, lifecycle admission, inspection, verification, tracing — exercised in every OUV run | Validation-use CLI only (`cmd/lattice`) | **High** — substrate complete; surfaces are additive |
| **Synaptic** (relationship stewardship) | Lineage before/after, lineage-continuation digests, relationship/derived-from linkage (OUV-4 M4/M8/M10; OUV-6 T-01..T-17) | Lineage/lookup surfaces via validation CLI; EV-5 lookup double-listing artifact disclosed (OA-G1) | **Partial** — layerable after OA-G1 remediation or with disclosed caveat |
| **Pathfinder** (discovery stewardship) | Enumeration surfaces exercised (OUV-1..6 enumerate paths) | Enumeration via validation CLI; no discovery-session tooling | **Partial** — discovery workflows unexercised |
| **Synthesis** (understanding stewardship) | Perspective execution runtime-only via `lrv` descriptor cycles (EX-S11-LIVE-1, OUV-1/3/5/6) | None operator-facing | **Partial** — runtime proven; operator surface absent |
| **Iceberg** (preservation stewardship) | Recovery, byte-identical restore, snapshot/posture capture (OUV-5 R1 ESTATES-BYTE-IDENTICAL; write-once evidence discipline) | Recovery validated; snapshot/archive/rehydration tooling partial | **Partial → High** — recovery substrate strongest evidence; rehydration surfaces to build |
| **RegistryHub** (registry stewardship) | Register rev 18 of record; closed-set trigger gate ET-1 E-ENUM-MEMBERSHIP; registration/definition management exercised (OUV-1/5/6) | Registry operations via validation CLI | **High** |
| **Governance Framework** (governance stewardship) | GOV-1..7 events captured, classified, replayable, attributable (OUV-6 ledger); refusal/review/challenge records persisted (OUV-4 M2/M3, OUV-5 R2/R3) | Governance records inspectable via validation CLI; no review/challenge/approval admin surface | **Partial** — event substrate complete; administrative surface absent |

## 4. Determination (CANDIDATE)

**Layering Operational Surfaces → User-Facing Surfaces is now appropriate.**
No stewardship service requires reopening architectural questions to expose
surfaces: lineage, governance, replay and stewardship continuity are
preserved properties of the accepted substrate (OUV-6 principal
determination), so surfaces inherit them rather than recreate them.

Readiness is uneven by design: substrate capabilities exercised in OUV-1..6
(Lattice, RegistryHub, Governance events, Iceberg recovery) are surface-ready;
capabilities only partially exercised (Synaptic tooling hygiene, Pathfinder
discovery, Synthesis operator surfaces, Governance administration) require
WS-G realisation work before acceptance under AC-WSG-1..6.

## 5. Binding Constraints Carried Forward

- `lrv` remains the **Permanent Reference Instrument** — no WS-G surface may
  invalidate the clean-room comparison baseline (relationship: Reference
  Runtime → Operational Runtime → Application Runtime; coexistence, not
  replacement).
- Every WS-G surface maps to a stewardship responsibility and traces
  Stewardship Service → Capability → Implementation → Evidence
  (AC-WSG-1..6).
- WS-G consumes WS-S for identity/authn/authz; it does not define security
  policy (GOVERNANCE-REALIGNMENT-01 ADDENDUM-01 §3).
- Per-command trace requirements of the production-surface authorisation
  (AC-LRV2-43..47: Origin · Design Source · Implementation · Scenario Usage
  · Evidence) apply to every surface WS-G realises.

## 6. Boundary

This assessment determines readiness posture only. WS-G work remains
unstarted (T16-W4 charter ACTIVE, no implementation); WS-G acceptance
belongs to WS-G's own commission cycle.
