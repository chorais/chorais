# IR-D4 — Rehydration Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the five rehydration paths RH-1..RH-5 (IR-4; IPD-PD-4) been realised as first-class, fail-closed capability — with the four rehydration states distinguished exactly as the accepted model requires?

## 2. Realisation of record

Rehydration is realised in `internal/iceberg/rehydrate.go` (338 lines) as `Service.Rehydrate(id, rh RehydrationClass, at ...store.RecordRef) RehydrationResult`, plus the separately governed `Service.Restore(id)`.

### 2.1 The outcome model (fail closed, fully typed)

Every rehydration returns exactly one of five explicit outcomes — **REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID** (the accepted IPD-D4 outcome model) — each carrying a reason string that cites the governing doctrine. There is no silent success, no partial-without-disclosure and no error-swallowing path.

### 2.2 The four states (IPD-D4 discipline)

Rehydration outcomes carry their `State` explicitly: **REFERENCE** (RH-4: evidence retrieved without operational state), **REPLAY** (RH-3: deterministic replay material), **RECONSTRUCT** (RH-2: point-in-time state rebuilt from the spine) and **RESTORE** (the governed return to operational liveness). The Reference→Replay→Reconstruct→Restore escalation discipline of the accepted model is structural, not narrative.

### 2.3 Entitlement and access gates (fail closed before any read)

1. **Entitlement gate:** the requested RH class must appear in the entry's catalogue entitlements (`Entry.Rehydration`); an entitled-class violation is INVALID before any store access.
2. **Access gate:** material at PL-3 (Dark Tier) or under HELD access requires the historical-access seam. The default seam is `DenyAllHistoricalAccess` (`hooks.go`), whose refusal cites ISR-4 — so pre-WS-S, all Dark-Tier and held rehydration is denied by construction. No permissive default exists (TSP-2; "a trust seam that cannot fail closed shall not exist").

### 2.4 RH-1 — Current state

Current-state rehydration first performs an **integrity precheck**: the stored bytes are retrieved and their SHA-256 digest compared against the admission-anchored `Entry.Digest`. A mismatch — or a store-level typed failure — returns **UNRECOVERABLE**: corruption is disclosed, never reconstructed around (`TestIRT13CorruptionDisclosedNotReconstructed`; RAT-B2-F-1 explicit corruption failure). If the artefact's chain resolves **RETIRED**, RH-1 returns **DENIED** with the doctrine reason: "retirement closes: a retired chain is disclosed as RETIRED, never served as current truth (DEL-3; PD-IPD-6a)" — historical truth is disclosed but never served as current truth (IR-D7). A retired chain is likewise never **restorable** (`Restore` denies on catalogue lifecycle *and* on registry chain posture — terminality holds whichever surface discloses it).

### 2.5 RH-2 — Historical state

Point-in-time rehydration requires **exactly one** `at` revision reference resolving inside the artefact's lineage; zero or multiple references, or a reference outside the spine, is INVALID. The returned material carries `State: RECONSTRUCT` — a reconstruction from chain disclosure, never a forked second history (IPD-D3 §5 posture 3).

### 2.6 RH-3 — Replay

Replay rehydration materialises the replay projection and verifies it through the accepted verifiers before returning: registry-backed artefacts through `VerifyRegistryReplay` (IR-D6), understanding artefacts through `VerifyUnderstandingReplay`. Replay material that cannot verify does not return as success.

### 2.7 RH-4 — Evidence

Evidence rehydration returns the admission-anchored content as `State: REFERENCE` — supporting evidence retrieved without recovering operational state (`TestIRT9EvidenceRehydration`).

### 2.8 RH-5 — Lineage

Lineage rehydration reconstructs the causality chain: for registry-backed artefacts a full lineage disclosure (identifier, verdict, state, superseded posture, derived-from chain, current tip, retired-by, tombstone binding, ordered lineage spine); for standalone artefacts a **PARTIAL** outcome whose omissions are enumerated per-item — partial results disclose per-omission lists, never silent elision (SP-5) (`TestIRT10LineageRehydration`).

## 3. Doctrine conformance

- IPD-PD-4: RH-1..RH-5 realised as the official model, each test-covered.
- IRT-6..IRT-10 acceptance tests: all passing against the realised paths.
- ISR-4 routed: historical access control exists as a fail-closed seam consumed at the access gate, not as an implemented authorisation engine (IR-D9).
- AG-4 / non-goals: rehydration is library functionality over the certified store and registry; no listeners, no service processes, no network.

## 4. Evidence

`internal/iceberg/rehydrate.go`; `internal/iceberg/hooks.go` (access seam); `internal/iceberg/catalogue.go` (entitlements, digest anchor); tests `TestIRT6CurrentStateRehydration`, `TestIRT7HistoricalStateRehydration`, `TestIRT8ReplayRehydrationRegistry`, `TestIRT9EvidenceRehydration`, `TestIRT10LineageRehydration`, `TestIRT13CorruptionDisclosedNotReconstructed`, `TestIRT16HooksFailClosed`. All passing; `go vet` clean.

## 5. Determination

The rehydration model is **REALISED**: five entitlement-gated, access-gated, integrity-checked paths with a fully typed five-outcome failure surface; the four rehydration states are structurally distinguished; corruption is disclosed rather than reconstructed; retired truth is denied as current truth at every path; and the default posture denies historical access until WS-S realises the trust seams. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
