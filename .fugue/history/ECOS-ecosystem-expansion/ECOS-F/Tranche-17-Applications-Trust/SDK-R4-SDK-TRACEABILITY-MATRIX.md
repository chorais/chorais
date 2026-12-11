# SDK-R4 — SDK Traceability Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§7 SDK-R4: every SDK surface traces to an approved OUTCOME-B capability and to accepted evidence)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Evidence discipline: Fact = verified; confidence HIGH (~88%).

## 1. Traceability chain of record

Every realised SDK surface traces through the chain:

```
Accepted evidence (RTM/CEM/acceptance acts/canonical examples)
  → SDK-M1 OUTCOME-B capability row (SDK-SEAM-01, accepted)
    → SDK-R2 map row (capability → SDK methods)
      → Realised SDK method (sdk/*.go, verified via go doc)
        → Acceptance-suite test (41/41 passing)
```

## 2. Matrix

| SDK surface (method) | SDK-M1 row | Accepted evidence base | Canonical example tie | Acceptance test(s) |
|---|---|---|---|---|
| `Dispatch("query", …)` / `Query` | #1 Knowledge query | `internal/query`; ECOS-F:6:3; WSG-C1 §4 | EX-CONF (confidence query walkthrough) | `TestSDKDispatchQueryCLIParity`, `TestSDKDispatchReplayDeterminism`, `TestSDKDispatchUnknownKindFailClosed`, `TestSDKDispatchMalformedPayloadFailClosed` |
| `ObjectQuery` / `Status` | #2 Knowledge inspection | IA-01/F14-2-D2 | EX-CONF §4 (confidence inspection) | `TestSDKObjectQueryCLIParity`, `TestSDKObjectQueryAbsence` |
| `VerifyRecord` / `VerifyAddress` | #2 | IA-01; addressing core SDK-M1 #27 | EX-CONF | `TestSDKVerifyRecordParity`, `TestSDKVerifyAddressDeterminism` |
| `Enumerate` / `Lookup` | #2 | IA-01/F14-2-D2 | EX-CONF | `TestSDKEnumerateListParity`, `TestSDKLookupParity` |
| `Resolve` / `Trace` / `Inspect` / `Explain` | #2 | IA-01; F14-1 addressing/resolution | EX-CONF; retirement posture of record | `TestSDKTracePreserved`, `TestSDKExplainAlwaysSucceeds`, `TestSDKRetirementHonestNegative` |
| `ImportRecord` / `ParseImportEnvelope` | #3 Knowledge import | ADDENDUM-05 certified admission | EX-EXCH §5 (governed import) | `TestSDKImportOutcomes` |
| `ExportRecord` / `MarshalExportEnvelope` | #4 Knowledge export | pairs #3; deterministic materialisation | EX-EXCH §4 (export walkthrough) | `TestSDKExportCLIParity` |
| `Understand` | #5 Understanding execution | RS-3..RS-10; PC-02; MPV-RL-1; WSG-C3 §5–§7 digests stable | EX-LENS-101 (lens chains, ordering) | `TestUnderstand*` ×8 (equivalence, determinism, guards) |
| `Dispatch` (kinds) / `Discover` | #6 Executor pattern | ECOS-F:6:2, 7:1–7:3 (B-8/B-11) | EX-LENS-101 discovery walkthrough | `TestSDKDiscover*` ×3, `TestSDKDispatchDiscoveryAgreement` |
| `Persist` | #7 Record persist (facade-bound) | IA-01; `internal/store` validated atomic admission | EX-CONF (persist then inspect) | `TestSDKPersistCLIParity`, `TestSDKPersistIdentityCollisionFailClosed` |
| `ExchangeExport` / `ReadExchangeManifest` | #8 Exchange export | OUV-4 Model-1 Exchange Fabric; write-once in code | EX-EXCH (full export path) | `TestSDKExchangeCrossSurfaceParity`, `TestSDKExchangeManifestParity` |
| `ExchangeImport` | #9 Exchange import (B→C at scale) | OUV-4; WSF-D4 §4.2 agreement gate | EX-EXCH (governance walkthrough) | `TestSDKExchangeAgreementGate` |
| `Registry(family).*` / `Families` / `FamilyClasses` | #10 Registry read-side | ECOS-F:14:1; F14-1 family scoping | — (stewardship: RegistryHub) | `TestSDKRegistry*` ×7 incl. `TestSDKRegistryReadOnlyByConstruction` |
| Session infrastructure (`Open`/`Close`/`Revision`/`Capabilities`) | facade substrate | SDK-M1 #25 (contract vocabulary, generated) | — | `TestSDKCapabilitiesDisclosure`, `TestSDKClassificationSentinels` |

## 3. Traceability totals (TD-SDK-R2 posture)

**Fact:** 10/10 approved OUTCOME-B capabilities realised and traced = 100%
(TD-SDK-R2). **Fact:** 0 realised surfaces lack an SDK-M1 row, an evidence base and
at least one passing test (TD-SDK-R1 posture). **Fact:** 0 unjustified public-surface
proposals (TD-SDK-R7 posture) — nothing was realised outside the ten rows; the
deliberate non-surfaces are enumerated in SDK-R2 §3.

**Inference:** an independent reviewer can walk any SDK method from its accepted
evidence base to its passing test using only this document, SDK-R2 and SDK-M1 —
satisfying AC-SDK-R1 and the commission's independent-reviewer criterion (§9
AC-SDK-R6).
