# SDK-D3 — Stewardship Surface Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§5 SA-3) · ADDENDUM-01 (§3 decision matrix, §7 strong acceptance criteria)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)
> Standing constraint (CF-WSG-4): stewardship domains are *responsibilities*, not runtime services. This matrix maps **Responsibility → Behaviour → Surface** only; no domain is presented as, or collapsed into, a runtime service.

## 1. Method

For each of the seven stewardship domains (WSG-S1–S7 of the WS-G Commission act §4) this matrix records: the developer need, the potential SDK surface (candidates only — realisation requires a future commission, R-17-4 serial commissioning), and the potential service API surface (OUTCOME-C posture). Every candidate is traceable to an SDK-M1 row (AC-SDK-3, AC-SDK-11).

## 2. Matrix

| Stewardship Domain | Developer Need | Potential SDK Surface (OUTCOME-B candidates) | Potential API Surface (OUTCOME-C posture) |
|---|---|---|---|
| **Lattice** (WSG-S1 — knowledge artefact stewardship) | Build tools that import, inspect, query and export assertions/relationships/engrams without shelling out to `lattice` | Query (M1 #1); inspection read-side (M1 #2); import via admission facade (M1 #3/#7); export (M1 #4); addressing resolution (M1 #27); confidence taxonomy (M1 #26); contract vocabulary (M1 #25) | None near-term — knowledge planes are store-local today; exchange import is the first cross-fabric candidate (M1 #9) |
| **Synaptic** (WSG-S2 — relationship stewardship) | Traverse relationships, inspect engram linkage, explore contradictions programmatically | Relationship inspection/traversal read-side via query + inspection executors (M1 #1/#2 over `internal/assertion`/`internal/perspective` facades) | None near-term; contradiction exploration is analysis-over-read, not a multi-consumer service |
| **Pathfinder** (WSG-S3 — discovery & navigation) | Run discovery, assessment and determination flows from build/tooling contexts and consume structured results | Discovery/assessment/determination/foundation executor pattern via Runtime seam (M1 #6) | Future multi-consumer discovery service only if discovery demand becomes cross-team (P5 posture; not assumed — M1 non-goals) |
| **Synthesis** (WSG-S4 — understanding generation) | Execute lens chains and perspective sets deterministically; compose and review understanding without CLI coupling | Deterministic formation execution (`understand` behaviour via formation facade, M1 #5); CF-WSG-5 invocation triangle preserved: lens conditioning (one formation) ≠ multi-perspective (N runs on lrv) ≠ perspective-set | Future Synthesis service (P5 posture behind AG-4); not assumed now |
| **Iceberg** (WSG-S5 — snapshot/archive/recovery) | Trigger and inspect snapshot/recovery states from operational tooling | **None** — snapshot/archive/recovery/rehydration are governed mechanisms; journal and restart machinery stay internal (M1 #22; SDK-X6) | Future operational recovery service is a WS-G/P5 candidate, not an SDK candidate |
| **RegistryHub** (WSG-S6 — registry stewardship) | Read registry meaning-plane (families, seams, validation) from tooling; steward acts remain human | Registry read-side (M1 #10); registryseam resolution *results* via facade (M1 #28) | Registry write services (create/update/remove/reconcile) — OUTCOME-A→OUTCOME-C transition (M1 #11, AG-4/P5) |
| **Governance Framework** (WSG-S7 — review/challenge/approval/decision/audit) | Observe governance state (audit trails) from tooling | **None for acts** — review/challenge/approval/decision are human-attributed stewardship acts and stay CLI (M1 #11/#12 logic); audit *reads* are already OUTCOME-B inspection (M1 #2/#10) | Future governance service API is a WS-S/P5 posture; trust decisions are never library calls (M1 #20) |

## 3. Domain representation check (AC-SDK-2, AC-SDK-8)

All seven domains are represented; every domain has an explicit Developer Need entry, and the two domains whose stewardship is deliberately *not* SDK-shaped (Iceberg mechanisms, Governance acts) carry explicit protection reasoning rather than omission:

- Iceberg: SDK surface = none, by SDK-X6 (evidence lineage + replay doctrine).
- Governance Framework: SDK surface = none for acts, by SDK-X6 (authority boundary); audit reads already flow through inspection.

## 4. Findings

1. **Every SDK candidate lands in Lattice, Synaptic, Pathfinder, Synthesis or RegistryHub read-side** — the deterministic, evidence-preserving half of the fabric. No SDK candidate exists for governance *acts*, trust decisions, or recovery mechanisms (AC-SDK-4).
2. **Service API posture concentrates in RegistryHub (writes), exchange (import), and possibly Synthesis** — exactly the multi-consumer, network-oriented surfaces named in SDK-M1 §2, and all deferred to P5 behind AG-4.
3. **Stewardship naming preserved (CF-WSG-4):** the matrix never proposes a "Synaptic Service" or "Pathfinder SDK"; surfaces are named by capability (query, inspection, formation execution), owned by domain responsibility.

**Confidence Score: 86 · Level: HIGH** — all seven domains mapped with per-row traceability to SDK-M1 decisions; no unjustified public-surface proposal (TD-SDK-7 basis).
