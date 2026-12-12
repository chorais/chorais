# IR-D8 — Distributed Registry Readiness Evidence

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does the implementation produce preservation outputs sufficient for DR-1..DR-10 consumption (IR-9), proving Distributed Registry readiness **through local evidence** — without realising any distributed behaviour?

## 2. Realisation of record

WS-I readiness is realised in `internal/iceberg/readiness.go` (256 lines) as `Service.ReadinessReport() []ReadinessRow`: a **read-only, live** assessment executing no custody transition, admitting nothing and mutating nothing. Each row carries the DR identifier and title of record (IPD-D9 §3), a posture (READY / DEFERRED / BLOCKED) and grounded evidence combining the doctrine statement with live local demonstration.

### 2.1 The DR-1..DR-10 evidence floor

| Requirement | Live local evidence |
|---|---|
| **DR-1** Node-authoritative custody | All chains admitted under exactly one node custodian (DEL-4 tombstone binding); catalogue custody of every artefact reconstructs purely from recorded transitions with zero divergence; duplicate admission refused ET1 |
| **DR-2** Chain-identity invariance | Every catalogued chain identity resolves to itself — identity, never re-chained, re-keyed or re-ordered (RR-PD-3) |
| **DR-3** Perpetual replay floor travels | RP-1 tiers carried per artefact; live registry replay verification with fingerprints and variance NONE |
| **DR-4** Addressability survives preservation | Resolution locates active, superseded **and retired (tombstoned)** chains today; future addressability schemes (`lattice://node/identifier` — PRESERVED, UNDEFINED, NOT AUTHORISED FOR IMPLEMENTATION) inherit the duty to address archived and dark-tier material as readily as active material |
| **DR-5** Catalogue portability | Wire-grade canonical JSON export (byte count reported): sorted identity order, fixed key order, deterministic transitions — cross-runtime without Go-runtime assumptions (OSSD-PD-2; SCD-PD-4) |
| **DR-6** Truth-kind framing travels | Live RH-1 denial on retired chains ("historical truth is disclosed but never served as current truth", PD-IPD-6a) — no federated read may merge historical truth into current truth at any hop |
| **DR-7** Terminality is global | Live Restore denial on retired chains (DEL-3 terminality); retirement closes, nothing deletes — no future federation mechanism may soften this lifecycle invariant |
| **DR-8** Fail closed across the boundary | The fully typed five-outcome rehydration model, with the catalogue's recorded DENIED/INVALID refusals counted as evidence; partial results disclose per-omission lists, never silent elision (SP-5) |
| **DR-9** Trust seams at every preservation boundary | All four seams named, fail-closed and live-probed (Access/Encryption/Retention/Audit); cross-node preservation access out of scope by AG-4 pre-WS-S, not merely unimplemented |
| **DR-10** Cross-node replay equivalence as WS-I gate input | Local replay equivalence verified with variance NONE before any WS-I gate consumes it; WS-I must consume this doctrine rather than invent a weaker one (ratified charter) |

### 2.2 Readiness is computed, not asserted

The report's evidence strings are generated from live probes at report time: custody reconstruction is actually executed (DR-1), resolutions actually performed (DR-2/DR-4), replay verifiers actually run with fingerprints returned (DR-3/DR-10), retired-chain denials actually exercised (DR-6/DR-7), the export actually rendered (DR-5), and the access seam actually probed with its refusal captured (DR-9). A `BLOCKED` posture is emitted whenever any probe diverges or fails — the report cannot claim readiness it did not observe (`TestIRT15ReadinessReport` asserts completeness of DR-1..DR-10 and the presence of live DENIED evidence on DR-6/DR-7).

### 2.3 Scope discipline

The report defines **no** mesh behaviour, no cross-node semantics and no addressability syntax (IR-9's explicit boundary). It produces exactly what the ratification records require: the local preservation floor that future WS-I commissions must consume (`WSG-IPD01-ALL_DELIVERABLES.md` IPD-PD-7; WS-I charter "design in Lattice, validate in Chorais, refine in both"). Mesh Topology, Federation and family-aware addressing remain PRESERVED · UNDEFINED · NOT AUTHORISED FOR IMPLEMENTATION.

## 3. Doctrine conformance

- DR-1..DR-10 (IPD-D9 §3) consumed verbatim as the requirement set.
- IPD-PD-7: WS-I shall consume these requirements — the report is the consumption interface, realised as data.
- IRT-15 passes; IRT-20 (preservation follows consequence) separately guards scope classification.
- AG-4: a read-only report method over in-process state; no listener, endpoint or service process.

## 4. Evidence

`internal/iceberg/readiness.go`; `internal/iceberg/catalogue.go` (wire-grade export); `internal/iceberg/replay.go`; tests `TestIRT15ReadinessReport`, `TestIRT11RegistryReplayVarianceNone`, `TestIRT4CurrentTruthProtection`, `TestIRT5RetiredChainPreservation`. All passing; `go vet` clean.

## 5. Determination

Distributed Registry readiness evidence is **REALISED**: DR-1..DR-10 are each answered with live, computed local evidence through a read-only readiness report; retired-chain truth-kind and terminality denials are demonstrated, not described; and no mesh, federation or addressability behaviour was realised. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
