# Capability Assessment — DEMO-AL:3 Runtime Alignment

**Record class:** Programme record — closure input (fugue-tranche-closure Phase 7)
**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Compiled:** 2026-11-24
**Compiled by:** Zed (Executor) — recording act; consumes evidence, promotes nothing

Classification ladder (binding): Planned → Implemented → Demonstrated →
Operational → Production Proven. Capabilities may not be silently promoted;
every classification cites its evidence.

---

## Capabilities Achieved

| Capability | Classification | Evidence |
|---|---|---|
| Runtime Path Inventory instrument (68 demonstrated capabilities mapped Surface → API → Runtime → Evidence, with RA-C1..C10 checklists) | **Demonstrated** | `AL3-WP1-CAPABILITY-INVENTORY.md`; `AL3-WP1-RUNTIME-MAP.md`; read-verified by AD-AL3-WP1-REVIEW-01 AC-1..AC-3 PASS |
| Runtime-alignment risk register (27 risks, RTA-1..RTA-9 taxonomy, heatmap: 41 ALIGNED / 17 PARTIAL / 8 MISALIGNED / 2 UNKNOWN) | **Demonstrated** | `AL3-WP1-RISK-REGISTER.md`; AD-AL3-WP1-REVIEW-01 AC-4 PASS |
| Identity-plane governance (`/auth/me` classified; WebSocket estate archived under AL3-P7/P13; cluster-proxy authority path corrected) | **Operational** (governance context) | `AL3-WP2-IDENTITY-ALIGNMENT.md`; `AL3-WP2-ARCHIVE-REGISTER.md`; AD-AL3-WP2-REVIEW-01 F-01/F-02/F-05 SATISFIED, AC-1/AC-2/AC-10 PASS |
| Runtime truthfulness corrections (presence runtime-value-or-unknown; mutation-on-read removed; registry convergence evidence-aligned; error fidelity preserved) | **Operational** | `AL3-WP2-TRUTHFULNESS-CORRECTIONS.md`; AD-AL3-WP2-REVIEW-01 F-03/F-04 SATISFIED, AC-3/AC-8 PASS |
| Narrative-inflation corrections (ghost commands, dead flags, visualisation docs, CLI auth guidance, join/shutdown semantics, echo-only wording) | **Operational** (governance context) | `AL3-WP2-NARRATIVE-CORRECTIONS.md`; AD-AL3-WP2-REVIEW-01 F-06 SATISFIED, AC-4 PASS |
| Preservation-governed archive practice (AL3-P7/P13 compliant register: original/archive location, ownership, authority chain, rationale, restoration, capability impact) | **Operational** (governance context) | `AL3-WP2-ARCHIVE-REGISTER.md`; AD-AL3-WP2-REVIEW-01 F-07/F-08/F-10 SATISFIED, AC-5/AC-6/AC-7 PASS |
| Governed CLI token mechanism (Sutarti CLI authenticates through an approved authority pathway; no bypass, no WS-3 exception, no RBAC weakening) | **Demonstrated** | `AL3-WP3-TOKEN-MECHANISM.md`; 17 unit tests green; AD-AL3-WP3-REVIEW-01 F-13 SATISFIED, AC-2 PASS |
| Chord run evidence parity (DPI-aligned execution evidence on the Chord path; docs de-ghosted) | **Demonstrated** | `AL3-WP3-CHORD-EVIDENCE-PARITY.md`; 10 unit tests + 7 fastlane green; AD-AL3-WP3-REVIEW-01 F-14 SATISFIED, AC-3 PASS |
| AL4 presentation consumers (operator-facing telemetry + performance surfaces against READ-governed runtime APIs) | **Demonstrated** | `AL3-WP3-PRESENTATION-CONSUMERS.md`; AD-AL3-WP3-REVIEW-01 F-15 SATISFIED, AC-4 PASS — classified Capability Expansion, not Correction (Q7) |
| Capability non-regression ledger discipline (AL3-P12) | **Operational** (governance context) | `AL3-WP2-CAPABILITY-LEDGER.md` (11 IMPROVED / 5 UNCHANGED / 0 REDUCED); `AL3-WP3-CAPABILITY-LEDGER.md` (3 IMPROVED / 2 UNCHANGED / 0 REDUCED); both reviews AC PASS with zero escalations |

## Capabilities Partially Achieved

| Capability | Classification | Evidence |
|---|---|---|
| Estate-wide runtime alignment | **Implemented** (corrections complete on reviewed scope) | 41 ALIGNED / 17 PARTIAL / 8 MISALIGNED / 2 UNKNOWN at WP-1; WP-2 corrected the commissioned defect set (R-01/02/03/08/11/12/13/17 + Q1..Q5 rulings); residual PARTIAL/UNKNOWN items are carried as AL:5 validation inputs, not silently closed (SI-1) |

## Capabilities Dispositioned by Authority (not by failure)

| Capability | Disposition | Evidence |
|---|---|---|
| MeshPropagation estate (`sutarti/mesh/clustering.py`) | **RETAIN** — wire/archive/retire remain future-authority options; DELETE prohibited | `AL3-WP3-MESHPROPAGATION-DISPOSITION.md`; AD-AL3-WP3-REVIEW-01 F-16 SATISFIED, AC-5 PASS |
| HITL-2 WebSocket channels (`/ws/presence`, `/ws/observability`, `/ws/registry`, `/ws/cluster`) | ARCHIVED under AL3-P7/P13 (classify-or-archive ruling; recovery possible) | `AL3-WP2-ARCHIVE-REGISTER.md`; AD-AL3-WP2-REVIEW-01 AC-1 PASS |
| Chaos / Stress recovery | Future concerns `DX-FC-CHAOS-01` / `DX-FC-STRESS-01` — excluded from AL:3 (AD-DEMO-AL3-OPEN-01 §9) and not reopened | AD-AL4-CLOSE-01 §3–§6; AD-AL3-CLOSE-01 Part I |

## Production Proven

None — no claim made or permitted. Nothing in this tranche constitutes CAND-0146
promotion or production-readiness evidence. CAND-0146 remains DRAFT; promotion
DEFERRED (authority-reserved, unchanged).

## Deferred Capability Work (owned by successors)

- Demonstration validation of the corrected estate → DEMO-AL:5 / AL5-WP1
  (Streams A–E; the AL:3 baseline is the validation entry inventory).
- MeshPropagation wire/archive/retire decision → future authority commission.
- Residual recorded items (`distributed_routing_endpoints.py`; dormant presence
  stability routes) → future-authority disposition (not AL:3 failures).
- Chaos/Stress → DX future concerns (future programme intake only).

No capability was silently promoted; every classification cites its evidence.
End of Assessment.
