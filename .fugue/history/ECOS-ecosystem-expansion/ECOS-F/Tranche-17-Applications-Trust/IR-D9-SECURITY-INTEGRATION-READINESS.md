# IR-D9 — Security Integration Readiness

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the WS-S security integration points (IR-10) been realised **as placeholders only** — Encryption Hooks, Protected Retention Hooks, Historical Access Hooks and Audit Hooks, all fail-closed, granting no permission and implementing no cryptography — such that ISR-1..ISR-5 are supported without being implemented?

## 2. Realisation of record

The four trust seams are realised in `internal/iceberg/hooks.go` (102 lines) as narrow interfaces with **fail-closed default implementations**, composed into every `Service` by `NewService` (there is no way to construct a Service without its four seams).

### 2.1 Historical access hook (ISR-4)

`AccessHook.AllowHistorical(subject, rh) (bool, reason)` is consulted at the rehydration access gate for PL-3 (Dark Tier) and HELD material. The default is `DenyAllHistoricalAccess`, whose refusal text cites ISR-4 and the WS-S routing: no historical access is granted pre-WS-S by anyone, for any rehydration class. No permissive default exists; a trust seam that cannot fail closed shall not exist.

### 2.2 Encryption hook (ISR-1/ISR-2)

`EncryptionHook.Protect` exists as a reserved seam. The default is `NoEncryptionHook`, which refuses as a typed ET1 citing ISR-1/ISR-2: **no cryptography, no keys, no key management** exists in this commission. The seam is wired where protected retention will consume it (WS-S realisation), and nothing else may reach it.

### 2.3 Retention hook (ISR-3)

`RetentionHook.PermitDowngrade` is the single lawful gate through which any preservation downgrade of protected material could ever pass. The default is `NoRetentionDowngrade`, refusing as typed ET1 citing ISR-3. The policy engine's de-escalation lawfulness (IR-D3) is independent of this hook — the hook is an *additional* gate reserved for WS-S protected-retention policy, not a bypass of the policy engine.

### 2.4 Audit hook (ISR-5)

`AuditSink.Record(AuditEvent{Op, ID, Detail})` receives events at every stewardship operation: admission, store admission, trigger resolution (with outcome and winner), rehydration and restore (with outcome and reason). The default `MemoryAuditSink` provides local evidence capability; governance integration of audit remains ISR-5 / WS-S scope — the sink contract reserves the integration point without realising any governance behaviour.

### 2.5 Why these are placeholders, not implementations

Each hook interface exposes the *minimum* surface its ISR requirement needs and nothing more: no credential types, no principal models, no policy languages, no cryptography. The defaults grant nothing and refuse with doctrine citations. WS-S can realise the seams by supplying hook implementations without any change to the preservation engine — the integration points exist; the trust does not.

### 2.6 Structural proof of non-realisation

IRT-17 scans every `.go` file's imports in the package for cipher/key material (`crypto/aes`, `crypto/cipher`, `crypto/rsa`, `crypto/ecdsa`, `crypto/ed25519`, `crypto/dsa`, `crypto/des`, `crypto/rc4`, `crypto/tls`, `crypto/x509`, `crypto/rand`, `crypto/md5`, `crypto/hmac`) and fails the battery on any presence. IRT-18 scans for network and federation surface (`net`, `net/http`, `net/rpc`, `crypto/tls`) with the same zero-tolerance posture. SHA-256 appears solely as an integrity digest over preserved content — an integrity anchor, not a confidentiality mechanism (defensible under IPD-D10: integrity is preservation scope; confidentiality is WS-S scope).

## 3. Doctrine conformance

- IPD-PD-8 / ISR-1..ISR-5: encryption, key management, protected retention, historical access control and auditability remain WS-S responsibilities — PRESERVED · ROUTED · NOT REALISED.
- TSP-1..TSP-3: every seam fails closed; no permissive defaults; no pass-through trust behaviour.
- IRT-16 (hooks present and fail-closed), IRT-17 (no cryptography), IRT-18 (no network/federation) all pass.
- AG-4 preserved: no trust enforcement, no listeners, no sockets.

## 4. Evidence

`internal/iceberg/hooks.go`; `internal/iceberg/service.go` (mandatory seam composition); `internal/iceberg/rehydrate.go` (access-gate consumption); `internal/iceberg/iceberg_test.go` (`TestIRT16HooksFailClosed`, `TestIRT17NoCryptography`, `TestIRT18NoNetworkNoFederation`); readiness DR-9 row (live seam probe). All passing; `go vet` clean.

## 5. Determination

Security integration readiness is **REALISED**: all four WS-S hooks exist as fail-closed placeholders composed into every service instance; the defaults grant nothing and refuse with ISR citations; no cryptography, keys, trust-fabric logic, network surface or federation exists anywhere in the package; and the seams are shaped so WS-S can realise ISR-1..ISR-5 without amending the preservation engine. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
