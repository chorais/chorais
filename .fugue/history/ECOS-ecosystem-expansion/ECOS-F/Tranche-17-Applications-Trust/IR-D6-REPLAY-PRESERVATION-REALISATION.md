# IR-D6 — Replay Preservation Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the RP-1..RP-4 replay preservation obligations (IR-6) been realised with acceptance proof that **Equivalent Inputs → Equivalent Replay Outputs** for all RP-1 artefacts, at variance NONE?

## 2. Realisation of record

Replay preservation is realised in `internal/iceberg/replay.go` (142 lines) plus the RH-3 rehydration path, and is test-anchored at the doctrine surface rather than re-implemented: the accepted registry and understandingevent replay machinery is consumed and *verified*, never duplicated.

### 2.1 RP-1 — Registry replay (perpetual)

`RegistryReplayFingerprint` renders a resolution result as canonical JSON and reduces it to a SHA-256 fingerprint. `VerifyRegistryReplay(reg, identifier)` resolves the identifier twice and requires fingerprint identity. Non-existence is itself a stable projection: a never-existed identifier produces identical NOT_FOUND fingerprints on repeated verification — dark identifiers replay with variance NONE too (`TestIRT11RegistryReplayVarianceNone`). Perpetuality follows from the accepted replay ladder (Registry Replay **Perpetual**, IPD-PD-6 disposition record) and the fact that fingerprints derive purely from resolution outputs — nothing decays with age.

### 2.2 RP-1 — Understanding replay (perpetual)

`VerifyUnderstandingReplay(st, eventID)` loads the completed Understanding Event through the accepted `understandingevent.ReplayLoad` and reconstructs it twice through `Reconstruct`, requiring `reflect.DeepEqual` identity between reconstructions. RH-3 replay rehydration of understanding material additionally requires DeepEqual identity between successive rehydration payloads (`TestIRT12UnderstandingReplayVarianceNone` — failure text names IRT-12/IRT-19 jointly). Understanding Replay is **Perpetual** per the accepted ladder.

### 2.3 RP-2 — Tension replay (preserved)

Tension artefacts carry the RP-2 tier in the catalogue (`taxonomy.go` profiles) with RH-1/RH-2/RH-5 entitlements. Tension doctrine remains advisory-only and untouched (P3-PD-5 preserved); its replay obligation is preserved as classification and entitlement, realisable through the same catalogue/rehydration machinery when tension material is admitted.

### 2.4 RP-3/RP-4 — Evidence and derived replay

Evidence (Class E) carries RP-3 with RH-4/RH-5 entitlements: evidence is reference-rehydratable and lineage-disclosable without operational restoration. Derived artefacts (Class F) carry RP-4 with lineage entitlement: the derived artefact's own replay identity rests on its preserved Class E inputs (the IPD-D3 §3 Class E/F split) — PL-0 expiry of a Class F output is lawful precisely because its inputs, provenance carriage and replay metadata survive (replay identity survives persistence, AC-B2-6; corruption fails explicitly, RAT-B2-F-1).

### 2.5 Variance NONE as an executable property

No wall clock, randomness or environment reads exist anywhere in the replay verification paths: fingerprints are pure functions of resolution outputs; reconstruction is a pure function of persisted event material. Variance NONE is therefore a structural property, demonstrated empirically by repeated verification and rehydration with DeepEqual/fingerprint comparison (IRT-8, IRT-11, IRT-12, IRT-19).

## 3. Doctrine conformance

- IPD-PD-6 disposition record: Registry Replay Perpetual; Understanding Replay Perpetual; Tension Replay Preserved — the realised tier assignment matches the accepted ladder verbatim (`taxonomy.go` profile map).
- DR-3 (perpetual replay floor travels): the local variance-NONE floor is proven before any cross-node participation; DR-10 readiness rows carry the live fingerprints as WS-I gate inputs (IR-D8).
- AG-4 / non-goals: replay verification is library functionality; no mesh, no federation, no transport.

## 4. Evidence

`internal/iceberg/replay.go`; `internal/iceberg/rehydrate.go` (RH-3); `internal/iceberg/taxonomy.go` (RP tier profiles); tests `TestIRT8ReplayRehydrationRegistry`, `TestIRT11RegistryReplayVarianceNone`, `TestIRT12UnderstandingReplayVarianceNone`; readiness live evidence `TestIRT15ReadinessReport` (DR-3/DR-10 fingerprint rows). All passing; `go vet` clean.

## 5. Determination

Replay preservation is **REALISED**: RP-1 registry and understanding replay verify at variance NONE through doctrine-surface verifiers; RP-2 tension obligations are preserved as realised classification and entitlement; RP-3/RP-4 evidence and derived replay rest on the accepted Class E/F split; and Equivalent Inputs → Equivalent Replay Outputs holds structurally, not merely empirically. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
