# IR-D5 — Historical Reconstruction Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have reconstruction capabilities for Registry, Relationship, Understanding and Governance state (IR-5; consistent with PD-IPD-6a..e) been realised without forking a second history mechanism beside the spine?

## 2. Realisation of record

Historical reconstruction is realised through **chain disclosure rather than duplication** — the authoritative pattern determined by IPD-D3 §5: Iceberg never reconstructs what Registry Resolve already discloses deterministically. The realisation consumes the certified registry machinery (`internal/registry` spine, `Resolve`, lineage disclosure) and the understanding replay machinery (`internal/understandingevent` ReplayLoad/Reconstruct).

### 2.1 Registry state

Past registry state reconstructs through the resolution spine. `Rehydrate(id, RHHistoricalState, at)` rebuilds a point-in-time posture from exactly one lineage reference; `Rehydrate(id, RHLineage)` discloses the full causality chain — ordered lineage spine, superseded postures, derived-from chain, current tip, retired-by and tombstone binding — as a typed disclosure structure, complete with per-revision addressing. Every disclosure is a *reconstruction from the chain*, never a stored copy of history (chain-disclosure posture 3 of record).

### 2.2 Relationship state

Relationship records are Class D runtime records admitted through the same catalogue path; their historical state reconstructs through the same spine machinery and RH-2/RH-5 entitlements. Relationship stewardship doctrine is consumed, not redefined: provenance and lineage visibility arrive through the chain disclosure, and contradiction visibility remains the Synaptic surface's responsibility (P3-PD-4 preserved).

### 2.3 Understanding state

Understanding state reconstructs through the accepted replay machinery: `VerifyUnderstandingReplay` (IR-D6) loads the completed event via ReplayLoad and reconstructs it twice, requiring DeepEqual identity — so RH-3 replay rehydration of understanding material returns only verified, deterministically reproducible state. Replay metadata carriage and provenance completeness arrive from the accepted understandingevent doctrine (AC-B2-6), not re-implemented.

### 2.4 Governance state

Governance posture reconstructs as disclosure, not re-execution: custody transitions in the Preservation Catalogue record the full trigger-input → winner → outcome lineage (IR-D1 §2.2), so any past preservation decision is reconstructable — its inputs, its governing act, its outcome and its reason — by catalogue replay (`RebuildCustody`, IRT-14). Governance state is therefore historically reconstructable *as evidence*, while governance *decisions* remain WS-S ownership (NG-5 honoured: nothing here modifies governance stewardship, routing or decisions).

### 2.5 Terminality in reconstruction

Reconstruction obeys terminality: retired chains disclose as RETIRED (RH-1 denied as current truth; RH-2/RH-5 lineage disclosure still serves the historical truth — disclosed, not served as current). "Retirement deletes nothing. Retirement closes." is preserved at the reconstruction layer: the closed chain remains fully addressable and disclosable, permanently.

## 3. Doctrine conformance

- PD-IPD-6a..e: current truth served only through the active posture; historical truth disclosed through RH-2/RH-5; superseded and retired truth disclosed with their posture labels (the disclosure structure carries verdict, state and superseded flags verbatim).
- IPD-D3 §5: posture 3 (chain disclosure) is the authoritative pattern — no second history mechanism, no duplicated estate.
- IPD-PD-5 (historical reconstruction model accepted): RH-2 and RH-5 realise the model's two reconstruction paths; IRT-7 and IRT-10 verify them.
- NG-1..NG-6: no listeners, no service processes, no discovery or governance behaviour touched.

## 4. Evidence

`internal/iceberg/rehydrate.go` (RH-2/RH-5 paths, lineage disclosure); `internal/iceberg/replay.go`; `internal/iceberg/catalogue.go` (governance-lineage replay); `internal/registry` resolve machinery consumed as-is; tests `TestIRT7HistoricalStateRehydration`, `TestIRT10LineageRehydration`, `TestIRT4CurrentTruthProtection`, `TestIRT5RetiredChainPreservation`, `TestIRT12UnderstandingReplayVarianceNone`. All passing; `go vet` clean.

## 5. Determination

Historical reconstruction is **REALISED** for Registry, Relationship, Understanding and Governance state through the accepted chain-disclosure pattern: point-in-time and lineage reconstruction are entitlement-gated and fully disclosed; terminality is honoured at every reconstruction surface; and no second history mechanism exists beside the spine. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
