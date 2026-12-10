# WSF-D7 — Reference Service Fabric Assessment

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P5 — Reference Service Fabric
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P5
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Implementation honesty (Execution Standards §1, §7, §9):** this assessment delivers the *validated reference fabric design* — composition, deployment, interactions, replay path — and assesses it against AC-WSF-15 and the fabric criteria. The **executable realisation is not performed in this session** and is recorded as an open decision (§7) with ECOS Authority as decision authority. No capability is claimed beyond this boundary (capability-boundary principle: a design is not a deployment).

## 1. Purpose

Answers the WSF-P5 core question — *Can the fabric operate while preserving understanding integrity?* — by defining the reference service fabric that WS-F leaves as the programme's operational foundation ("A Reference Fabric upon which LRV2, Applications, Services and Operational Platforms can be built" — commission §12).

## 2. Reference Fabric Composition

The minimal governed fabric that exercises every WSF-P1..P4 model of record without introducing any boundary R-16-5 does not justify:

| Element | Role in reference fabric | Justification source |
|---|---|---|
| Lattice runtime (Knowledge Stewardship + Synaptic + Pathfinder + Synthesis capabilities) | The realised Tranche-15 runtime, deployed as the fabric's knowledge node | DFM §4 Standalone Node; F:15 acceptance |
| Iceberg stewardship surface | Preservation operations (snapshot/backup/archive/restore) exposed as governed operations on the runtime | NOM §7; OPM §§6–9; WSF-D1 §4.5 |
| RegistryHub surface | Canonical definitions (perspectives/lenses/strategies) as consumed registry | NOM §8; WSF-D1 §4.6 |
| Governance Framework surface | Authority: classification, visibility, exchange alignment, destructive-operation approval | NOM §9; WSF-D1 §4.7 |
| Surarti mesh surface | Node/capability discovery and mesh connectivity for a second lattice participant | DFM §3; WSF-D3 §2 |
| Second Lattice participant (Model 1 intra-mesh) | Exercises cross-lattice exchange: import, subscription, shared reference at Level 1 governance equivalence | KEM §3 Model 1; WSF-D4 §3 |
| Canonical corpus estates CAN-1..12 | The captured estates of record — the replay substrate | `AUTHORITY-ECOS-F-15-LRV-S13-DISPOSITION-01.md` (CAN-1..12 canonical corpus of record) |

**Deliberately excluded** (R-16-5 / non-goal guard): Abyss and Chorais integration as active participants (interaction contracts recorded in WSF-D3 §3 but not exercised — no knowledge-flow requirement forces their presence at reference scale); microservice decomposition beyond the surfaces above; deployment automation and infrastructure tooling (commission §10).

## 3. Reference Deployment

- **Form:** two Lattice participants in one mesh sharing RegistryHub and Governance (KEM §3 Model 1), each advertising capabilities per DFM §4. Participant A hosts the full standalone capability set; Participant B may be specialised (e.g. Stewardship + Synaptic) to exercise capability independence (DFM §4 Capability Independence).
- **Deployment model of record:** service names establish responsibility boundaries but "do not prescribe deployment, implementation or scaling models" (NOM §14 Finding N:3) — the reference deployment therefore treats every stewardship surface in §2 as a *capability advertisement* on its hosting node, not a mandated separate process. Whether Iceberg/RegistryHub/Governance become separate deployables is open decision WSF-D1-OD2.
- **Persistence:** Tier-1/Tier-2 persistence per WSF-D5 §2; local operational storage per OPM §5 (never governance-authoritative).
- **Exchange:** governance-first on every pathway (KEM §4); Level 1 alignment between participants for the reference estate (WSF-D4 §4.1).

## 4. Reference Service Interactions

The exercised interaction set (subset of WSF-D3 §3 chosen to validate understanding integrity across boundaries):

1. **Knowledge → Understanding (intra-node):** Pathfinder discovery session over participant A's estate → Synthesis engram creation under perspective conditioning (F:15 machinery, unchanged).
2. **Export/Import (cross-node):** participant A exports a collection + engram; participant B imports under governance validation; provenance extends (KEM §10); imported engram is Known-As-At-Creation (KEM §9).
3. **Subscription (cross-node):** participant B subscribes to an A collection; event delivery level per trust (WSF-D4 §3); pull path re-validates governance (KEM §16).
4. **Mesh re-evaluation:** imported artefacts pass through re-evaluation outcomes Accepted/Enriched/Contradictory/Governance Review/Understanding Review (DFM §6); contradictions become contradiction relationships — never silent correction.
5. **Preservation:** Iceberg snapshot of participant A (manifest + layered snapshots, OPM §6); restore on a fresh node following the ordered sequence (OPM §9).
6. **Recovery audit:** each restored layer emits a recovery record (WSF-D6 §4.2).

## 5. Reference Replay Path

1. Estates of record CAN-1..12 remain the captured replay substrate (F:15 doctrine — validate captured estates, never regenerate; FRA-1).
2. The reference fabric replay validates: (a) intra-node understanding replay (F:15 machinery replayed unchanged); (b) the imported estate on participant B replays against its local copy + extended provenance, with no dependency on participant A availability (WSF-D6 §3.2.3); (c) the restored-from-snapshot node replays its captured estate (snapshot → ordered restore → replay); (d) governance decisions and contradiction records replay as captured (WSF-D6 §3.3).
3. Replay tooling: `lrv` build output and the 13 commands of record remain the executor (BUILD-REALISATION-01 accepted); fabric-level replay extension is open decision WSF-D6-OD3 — the reference path above is executable within current tooling where it operates on single-node estates.

## 6. Understanding-Integrity Assessment (core question answered)

| Integrity property | Fabric behaviour | Verdict |
|---|---|---|
| Understanding ≠ authority | Governance surface external to all stewardship (NOM §9) | Preserved |
| Perspective conditioning observable | Synthesis machinery unchanged; RegistryHub definitions consumed unchanged | Preserved |
| Contradiction preserved | Re-evaluation → contradiction relationships + escalation (DFM §6) | Preserved |
| Evidence lineage | Provenance extension + exchange records (WSF-D3 §4) | Preserved and *extended* across boundaries |
| Replay doctrine | Captured-estate validation with manifest ordering (WSF-D6 §3) | Preserved |
| Recovery | Ordered restoration + auditable records (WSF-D6 §4) | Preserved, auditable |

**Assessment (INFERRED, stated):** the fabric *can* operate while preserving understanding integrity, on the strength of the accepted models of record — every integrity property is already guaranteed by an accepted mechanism, none by new invention. This verdict is a design-level validation; it becomes demonstrated only through realisation and operational validation (AC-WSF-15 executor assessment below is correspondingly scoped).

## 7. Open Decisions

| ID | Decision | Options | Decision authority |
|---|---|---|---|
| WSF-D7-OD1 | Executable realisation of the reference fabric: (a) realise in `lattice/` as a dedicated work item with its own acceptance criteria; (b) fold realisation into LRV2's operational validation; (c) defer | ECOS Authority |
| WSF-D7-OD2 | Consumed at disposition: boundary-model scope (WSF-D3-OD1) and stewardship-deployment depth (WSF-D1-OD2) for the reference fabric | ECOS Authority |

## 8. AC-WSF-15 Assessment (executor, scoped)

**AC-WSF-15 — "Reference fabric preserves accepted Tranche‑15 foundations":** every mechanism the reference fabric uses is either (a) the realised F:15 runtime machinery unchanged (§2 row 1), or (b) an accepted shared-understanding model of record (NOM/DFM/KEM/OPM), or (c) a composition rule that adds governance/traceability without modifying any accepted foundation (R-16-1 honoured — foundations are inherited assumptions). No foundation is reopened. **Executor assessment: SATISFIED at design level** — subject to Authority disposition and, for demonstration-level proof, realisation per WSF-D7-OD1.

## 9. AC Traceability (contributions)

- AC-WSF-5/F5, AC-WSF-6/F6 — §3–§4 exercised interactions.
- AC-WSF-7/F7, AC-WSF-8/F8 — §5 replay path, §4.5–4.6 recovery.
- AC-WSF-9/F9 — §6 integrity table.
- AC-WSF-10 groundwork — §4 interaction walkthroughs are the reviewer's explanation path.
- AC-WSF-15 — §8.
