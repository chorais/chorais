# WSF-D6 — Cross-Service Replay & Recovery Analysis

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P4 (analysis output supporting P5)
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §7 WSF-D6
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** OPM (F:12) §6–§9; DFM (F:10) §6, §11, §15; KEM (F:11) §7, §9, §12; F:15 replay doctrine of record; WSF-D3..D5 (same directory).

## 1. Purpose

Analyse whether the two doctrinal guarantees of Tranche-15 — **replay** and **recovery** — survive transition from a single runtime to a service fabric. Directly serves AC-WSF-7 (operational replay remains possible), AC-WSF-8 (cross-service recovery remains auditable) and AC-WSF-5/AC-WSF-F7/F8.

## 2. Replay Doctrine of Record (F:15 baseline)

The accepted doctrine: replay **validates captured estates rather than regenerating them** (`LRV-S13-FRA-D6-final-realisation-report.md` FRA-1: "replay doctrine that validates captured estates rather than regenerating them"). F:15 realised replay as evidence: replay 148 / VOCAB50 / S6A replay 144 executions cited in the S13 ledger §A1..A7 (`.fugue/work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D1-final-realisation-ledger.md`). Deterministic recovery without unattributable variance (quote-fidelity gate → declared salt → bounded recovery → accepted estate) is a headline proof of record (FRA-3).

## 3. Cross-Service Replay Analysis

### 3.1 What must remain replayable when understanding crosses services

| Replay surface | Single-runtime (F:15) | Fabric (WS-F) | Requirement carried |
|---|---|---|---|
| Canonical corpus estates (CAN-1..12) | Replayed inside the runtime via `lrv` build output, 13 commands of record | Replayed against a *reference fabric estate* — same captured estates, fabric deployment | Estates remain captured artefacts, not regenerated fabric state |
| Understanding (engrams) | Per-perspective journals; comparative replay | Engrams persist per OPM §4 Tier 2 with derivation instructions, so a fabric replay can re-derive *or* validate captured understanding — validation of captured estates remains primary | Known-As-At-Creation: imported engrams replay against local copies + provenance (KEM §9), never against live remotes |
| Exchange events | n/a | Subscription/exchange events are lifecycle signals (WSF-D4 §5.4) → replayable event stream with governance validation on any pull (KEM §16) | Governance decisions replay with the events |
| Governance decisions | WS-E decision machinery of record | Decisions are Tier-1 persisted (OPM §4) and re-evaluation escalations are recorded outcomes (DFM §6) | Governance replay = decision records, not re-decision |

### 3.2 Replay invariants across service boundaries

1. **Captured-estate primacy** — replay validates what was captured; regeneration (e.g. engram refresh) is explicitly *not identical* (OPM §4 Tier 2 Principle) and is therefore recorded as drift, never presented as replay.
2. **Dependency ordering travels with the estate** — snapshot manifests carry dependency ordering and archive references (OPM §6 Snapshot Manifest), so multi-layer restoration and replay reconstruct in the order of record (OPM §9 restoration sequence).
3. **Lineage survives crossing** — provenance extension (WSF-D3 §4.1.2) means a replayed cross-lattice understanding can always show its origin chain; no remote dependency means replay never requires the source lattice to be alive (KEM §9 Benefits: resilience, offline operation).
4. **Contradiction replay** — disagreements are captured as contradiction relationships and escalations (DFM §6); replay re-presents the disagreement without resolving it (F:15 foundation: Contradiction Preservation; "without silent correction" — FRA-3).

### 3.3 Replay failure modes considered (dark analysis)

| Failure | Doctrinal answer |
|---|---|
| Source lattice lost after import | Replay unaffected — no remote runtime dependencies (KEM §9) |
| Regenerated engram differs from captured | Disclosed as drift; drift comparison is an open question of record (F12-OQ5) — not silently absorbed |
| Partial mesh during replay | Replay scoped to captured estate; mesh availability is not a replay precondition (graceful degradation, DFM §11) |
| Governance policy changed since capture | Replay validates against captured governance decisions (Tier-1 persisted, OPM §4); policy change is itself a replayable governance event |

## 4. Cross-Service Recovery Analysis

### 4.1 Recovery is hierarchical and ordered (OPM §9)

The restoration sequence of record (Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational) extends cross-service without modification:

- Each specialised node recovers its stewardship layer in sequence order (Stewardship Node first — it owns Tier-1; Understanding Node last — it depends on Tier-1 + Tier-2).
- The snapshot manifest's dependency ordering (OPM §6) is the cross-service recovery scheduler of record.

### 4.2 Auditability requirements (AC-WSF-8)

Every recovery step is a governed operation class (WSF-D5 §3: preservation operations and fabric operations are governed independently from knowledge activities — OPM §14). Therefore cross-service recovery is auditable when:

1. Each restored layer emits a recovery record citing: backup reference, manifest locator, layer restored, steward that performed it, governance authority under which it ran.
2. Rehydration from archive records provenance extension (archive → active fabric, OPM §7 Rehydration), so a recovered artefact's lineage shows it was recovered, and from where.
3. Failures fail loudly (Execution Standards §3): a failed layer restoration halts dependent layers rather than silently skipping (ordered restoration, OPM §9).
4. Node lifecycle events (suspend/disconnect/reconnect, DFM §15) are recorded; reconnection re-advertises capabilities (DFM §15 Reconnection Activities) so the mesh's recovery view is auditable.

### 4.3 Recovery boundaries of record

- Lattice is the authoritative backup boundary; meshes coordinate but do not own (OPM §8 Multi-Lattice Environments).
- Replication provides availability; snapshots provide preservation; archives provide retention; backups provide recovery (OPM §8 Principle) — these four roles must not be conflated in cross-service recovery design.

## 5. Findings

- **F-WSF-D6-1 (INFERRED, stated):** the F:15 replay doctrine extends to a service fabric *unchanged in principle* — because the doctrine's object is the captured estate, not the runtime topology. What changes is the number of persisted surfaces an estate spans; the manifest + dependency-ordering mechanism (OPM §6) already carries multi-layer structure.
- **F-WSF-D6-2 (KNOWN):** cross-service recovery auditability is achievable with the governance-operation classes of record (OPM §14) plus recovery records per restored layer; no new governance category is required.
- **F-WSF-D6-3 (UNKNOWN → open decision):** whether replay tooling of record (`lrv`, 13 commands) is extended to fabric-level replay in WSF-P5 realisation, or deferred to LRV2 operational validation (X-1..X-4 persisted-knowledge lifecycle validation is already routed to LRV2 — DECOR X-1..X-4). Decision authority: ECOS Authority.

## 6. AC Traceability

- AC-WSF-7 / AC-WSF-F7 — §3.
- AC-WSF-8 / AC-WSF-F8 — §4.
- AC-WSF-5 — §3.2.3 (exchange event replay).
- AC-WSF-9 — §3.2.3–4 (understanding and disagreement survive boundaries).
