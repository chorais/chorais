# SDK-R2 — SDK Capability Map

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§3 approved scope, §7 SDK-R2) · ADDENDUM-01 (§6 acceptance suite)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Traceability: each row cites its SDK-M1 OUTCOME-B capability row and its acceptance-suite coverage (ADDENDUM-01 §6).
> Evidence discipline: **Fact** = verified against realised code; confidence HIGH (~90%).

## 1. Approved scope of record

Commission §3 restricts realisation to exactly ten approved OUTCOME-B capabilities
"and no others". **Fact:** the realised public surface contains nothing outside this
map — every exported symbol of `github.com/chorais/lattice/sdk` (verified via
`go doc -all ./sdk`) belongs to one of the ten rows below or to shared facade
infrastructure (Session/Open/Close/Revision/Capabilities, ProviderSpec, RecordRef,
Outcome, ErrNotRealised, IsET1/IsET2, Envelope parse/marshal helpers,
DefaultDiscoveryScope, classification families).

## 2. Capability → SDK surface map

| # | Approved capability (SDK-M1 row) | Stewardship domain | SDK surface | SDK-M1 row | Acceptance coverage |
|---|---|---|---|---|---|
| 1 | Knowledge Query | Lattice | `Session.Dispatch("query", payload)` · `Session.Query(payload)` | SDK-M1 #1 | AT-1 `TestSDKDispatchQueryCLIParity`; AT-2 `TestSDKDispatchReplayDeterminism`; fail-closed `TestSDKDispatchUnknownKindFailClosed`, `TestSDKDispatchMalformedPayloadFailClosed` |
| 2 | Knowledge Inspection | Lattice | `Session.ObjectQuery / Status / VerifyRecord / Enumerate / Lookup / Resolve / Trace / VerifyAddress / Inspect / Explain` | SDK-M1 #2 | AT-1 `TestSDKObjectQueryCLIParity`, `TestSDKVerifyRecordParity`, `TestSDKEnumerateListParity`, `TestSDKLookupParity`; honest absence `TestSDKObjectQueryAbsence`; retirement posture `TestSDKRetirementHonestNegative`; determinism `TestSDKVerifyAddressDeterminism`; trace `TestSDKTracePreserved`; explain `TestSDKExplainAlwaysSucceeds` |
| 3 | Knowledge Import | Lattice | `Session.ImportRecord(class, doc)` · `sdk.ParseImportEnvelope(data)` | SDK-M1 #3 | AT-1/AT-3 `TestSDKImportOutcomes` (CREATED / PRESENT-IDENTICAL / ET-1 refusal, estate-unchanged proof) |
| 4 | Knowledge Export | Lattice | `Session.ExportRecord(class, id)` · `sdk.MarshalExportEnvelope(env)` | SDK-M1 #4 | AT-1 `TestSDKExportCLIParity` (byte-identical envelopes); absence ET-2 classified at facade |
| 5 | Understanding Execution | Synthesis | `Session.Understand(req)` | SDK-M1 #5 | AT-1/AT-4 `TestUnderstandSinglePerspectiveEquivalence`, `TestUnderstandLensChainEquivalence`, `TestUnderstandPerspectiveSetEquivalence`, `TestUnderstandLensOrderingSensitivity`, `TestUnderstandSingleMemberDegrade`; AT-2 `TestUnderstandReplayDeterminism`; guards `TestUnderstandDeclaredInputGuards`, `TestUnderstandRequiredFieldErrorShape` |
| 6 | Executor Pattern (discovery/assess/propose/determine/foundation + query) | Pathfinder · Synthesis | `Session.Dispatch(kind, payload)` over declared kinds `KindDiscovery/KindQuery/KindAssess/KindPropose/KindDetermine/KindFoundation` · `Session.Discover(req)` | SDK-M1 #6 | AT-1 `TestSDKDiscoverCLIParity`, `TestSDKDiscoverDefaultsAndStructure`, `TestSDKDiscoverCollectionNarrowing`; agreement `TestSDKDispatchDiscoveryAgreement`; `ErrNotRealised` fail-closed classification |
| 7 | Record Persist (facade-bound) | Lattice | `Session.Persist(document)` | SDK-M1 #7 | AT-1 `TestSDKPersistCLIParity` (query-visible, byte-identical, enumerable); identity collision ET-1 fail-closed `TestSDKPersistIdentityCollisionFailClosed` |
| 8 | Exchange Export | Lattice | `Session.ExchangeExport(opts)` · `sdk.ReadExchangeManifest(point)` | SDK-M1 #8 | AT-1 `TestSDKExchangeCrossSurfaceParity`, `TestSDKExchangeManifestParity` |
| 9 | Exchange Import (B→C at scale) | Lattice | `Session.ExchangeImport(opts)` | SDK-M1 #9 | AT-1/AT-3 `TestSDKExchangeAgreementGate` (mismatched agreement = single whole-run refusal entry, no failure class — no fabricated verdict) |
| 10 | Registry Read | RegistryHub | `Session.Registry(family)` → `Registry.Enumerate / Search / Query / Validate / Reconcile / Export / Audit / Scope / FamilyName` · `sdk.Families()` · `sdk.FamilyClasses(family)` | SDK-M1 #10 | AT-1/AT-3 `TestSDKRegistryAuditPosture`, `TestSDKRegistryFamiliesAndScope`, `TestSDKRegistryEnumerateQuery`, `TestSDKRegistryScopeRefusals`, `TestSDKRegistrySearch`, `TestSDKRegistryValidateReconcileExport`; AT-6 `TestSDKRegistryReadOnlyByConstruction` |

**Coverage total: 41 tests, all passing** (`go test ./sdk/` → ok, 2026-12-10). Every
one of the ten rows carries at least one acceptance-suite test; every AT column of
the ADDENDUM-01 §6 matrix is exercised per SDK-R5/SDK-R6 evidence.

## 3. Deliberate non-surfaces of record

| Withheld | Reason of record |
|---|---|
| Registry write surfaces (Create/Update/Remove) | OUTCOME-C, deferred behind AG-4/WS-S (commission §2; `registry.go` header) |
| Journal / replay / stimulus internals | SDK-C1; not importable (FR-6, SDK-R1) |
| AuthorityTrust / provenance / admission internals | SDK-C2; all write paths route through the runtime's admission paths |
| Driver types, driver APIs, database internals | SDK-C6; `ProviderSpec` carries name + location only |
| Any OUTCOME-C service API | commission §2 explicit exclusion |

## 4. Families and class scope of record

**Fact:** registry families AUTHORITY, IDENTITY, TOPOLOGY, CAPABILITY, ROUTING are
declared constants; `FamilyClasses(family)` exposes the declared class scope;
family-scoped registries constrain classes, never the read operation set
(`sdk/registry.go:17–46`). Scope violations refuse with F14-1-FAMILY /
F14-1-SCOPE classification carried through (`TestSDKRegistryScopeRefusals`).

**Fact:** `DefaultDiscoveryScope` = FA-ASSERTION, FA-COLLECTION, FA-ENGRAM,
FA-RELATIONSHIP (accepted discovery posture).
