# IR-D7 — Current vs Historical Truth Verification

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has policy enforcement preventing **historical truth** from being served as **current truth** (IR-7) been realised, with acceptance exercised over Superseded / Retired / Tombstoned / Active chains?

## 2. Realisation of record

The current-truth boundary is enforced structurally across the registry resolve surface, the rehydration paths and the restore path — three independent enforcement points, so the boundary does not depend on any single surface behaving correctly.

### 2.1 Chain-posture enforcement at resolution

Registry resolution materialises `Document` bytes only for the **active tip** (and tombstone posture where bound): interior (superseded) revisions resolve with `Current` = tip and disclose their historical posture, but the served document is the current truth. Historical truth is *disclosed* (verdict, state, lineage, superseded flags) and never substituted for the current document at the resolution surface.

### 2.2 Enforcement at rehydration (PD-IPD-6a executable)

RH-1 current-state rehydration of an artefact whose chain resolves RETIRED is **DENIED** with the doctrine reason verbatim: "retirement closes: a retired chain is disclosed as RETIRED, never served as current truth (DEL-3; PD-IPD-6a)" (`rehydrate.go`; `TestIRT4CurrentTruthProtection` passes on a seeded superseded-then-retired chain). No federated read can merge historical truth into current truth at this node because the denial is posture-based, not access-based: no hook configuration, no credential and no future federation flag can flip it — only the chain posture itself determines it.

### 2.3 Enforcement at restore (DEL-3 terminality)

`Restore` — the only path that returns material as operationally live (`State: RESTORE`) — is denied for retired chains at both possible disclosures: the catalogue lifecycle (a T3 custody act) and the registry chain posture (DEL-4 tombstone binding). Whichever surface knows the chain is terminal, restore is doctrine-denied: "a retired chain can never be restored (DEL-3 terminality, IPD-D4 §3); retirement closes". Restore otherwise requires a recorded governing act (an applied T1/T2 transition) in the catalogue — there is no ungoverned restore path.

### 2.4 The four chain postures (acceptance coverage)

| Chain posture | Current truth | Historical truth | Enforcement |
|---|---|---|---|
| Active | Served (tip document; RH-1 rehydratable) | Disclosed via lineage spine | Resolution surface |
| Superseded | Served as the *successor's* tip (interior resolve discloses `Current` = tip) | Disclosed with superseded posture; RH-2 point-in-time reconstruction available | Resolution surface + RH-2 |
| Retired | **Never served** — RH-1 DENIED (PD-IPD-6a) | Disclosed as RETIRED; RH-2/RH-5 available; restore DENIED (DEL-3) | Rehydrate + Restore, dual-surface |
| Tombstoned | Addressable, never current | Disclosed with tombstone binding | Registry resolve + lineage disclosure |

### 2.5 Catalogue-side reinforcement

Custody transitions record lifecycle postures (ACTIVE/SUPERSEDED/RETIRED/TOMBSTONED) with their governing triggers, and the retired floor (IR-D3 §2.3) prevents any preservation downgrade of retired material — so the truth boundary cannot be eroded by a preservation-side posture change either.

## 3. Doctrine conformance

- IPD-PD-6: "Retirement deletes nothing. Retirement closes." and "historical truth shall be disclosed but shall not be served as current truth" — both are executable denials with doctrine-cited reasons, not comments.
- PD-IPD-6a..e: the enforcement map above realises each determination's posture discipline.
- IRT-4 / IRT-5 acceptance tests pass against seeded superseded and retired chains.
- Registry Resolve doctrine (RR-PD-1..PD-10) consumed unamended; RegistryHub semantics untouched.

## 4. Evidence

`internal/iceberg/rehydrate.go` (RH-1 retired denial; dual-surface Restore denial); `internal/iceberg/policy.go` (retired floor); `internal/registry` resolve surface (tip-only document materialisation, consumed unamended); tests `TestIRT4CurrentTruthProtection`, `TestIRT5RetiredChainPreservation`, `TestIRT15ReadinessReport` (DR-6/DR-7 live retired-chain denial evidence). All passing; `go vet` clean.

## 5. Determination

Current-vs-historical truth enforcement is **REALISED**: historical truth is disclosed but never served as current truth, at resolution, at rehydration and at restore; retirement and tombstone terminality are enforced on both the catalogue and registry surfaces; and the Superseded/Retired/Tombstoned/Active posture matrix is acceptance-covered. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
