# SDK Realisation — All Deliverables (SDK-R1..R6)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 + ADDENDUM-01 (Rollback, Recovery, Acceptance Testing & Milestone Control)
> Workstream: T17-W1 WS-G · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Date: 2026-12-10
> Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01) · ACCEPTANCE SUITE GREEN (41/41) · ALL GATES SATISFIED
>
> This package consolidates the six SDK Realisation deliverables of record, concatenated unmodified:
>
> - SDK-R1 — Runtime Facade Design
> - SDK-R2 — SDK Capability Map
> - SDK-R3 — Facade Implementation (incl. Makefile statement)
> - SDK-R4 — SDK Traceability Matrix
> - SDK-R5 — SDK Replay Validation
> - SDK-R6 — SDK Determination Report
>
> Realisation of record: the approved SDK boundary (ten OUTCOME-B capabilities) realised
> as the additive library package `github.com/chorais/lattice/sdk` — a facade over the
> realised runtime, never a second runtime; zero governance bypasses, zero replay
> divergences, zero lineage losses; SDK Recovery Ledger empty; `lrv` untouched.
>
> Per-file deliverables reside alongside this aggregate; the concatenation below is
> byte-faithful to those files.

---


---

# SDK-R1 — Runtime Facade Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§7 SDK-R1) · ADDENDUM-01 (§4 acceptance testing, §11 authority observation)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Companion deliverables: SDK-R2 (capability map) · SDK-R3 (implementation) · SDK-R4 (traceability) · SDK-R5 (replay validation) · SDK-R6 (determination report).
> Evidence discipline: **Fact** = verified against the realised code or test run; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%).

## 1. Purpose of record

Design of the stable runtime facade layer (commission phase SDK-P1) over the realised
Lattice runtime, satisfying SDK-C1..C6 by construction and the ADDENDUM-01 §11
observation: **the SDK must remain a Surface over the Runtime, not a competing
implementation.**

## 2. Layering of record

```
Layer 3   External developer / automation / future services
            │  imports github.com/chorais/lattice/sdk only
Layer 2   SDK capability planes (pure-data facades)
            │  knowledge.go · write.go · exchange.go · registry.go
            │  understand.go · executors.go
Layer 1   SDK Session facade (sdk.go)
            │  Open(ProviderSpec) opens BOTH accepted runtime surfaces
Layer 0   Realised runtime (UNCHANGED)
            ├─ internal/invocation.Runtime  (behaviour plane: executors, persist,
            │   enumerate, query dispatch — CLI parity with the behaviour command)
            └─ internal/operator.Session    (lifecycle stewardship plane: status,
                verify, import, export, discovery, resolution — Registry Mode
                admission)
```

**Fact:** `sdk.Open` opens both Layer-0 surfaces over the same declared provider
estate (`internal/invocation.Open` + `internal/operator.Open`) and registers exactly
the executor set the CLI behaviour command hosts. `sdk/sdk.go:154–175`.

**Fact:** the SDK adds no third store, no second runtime, no re-implemented
semantics. `sdk/sdk.go:13–18, 148` (package and Session docstrings of record).

## 3. Facade rules of record

| Rule | Statement | Enforcement |
|---|---|---|
| FR-1 | No internal type appears in an exported signature | every exported type is an SDK-declared pure-data mirror (`sdk/sdk.go:39–41`); verified via `go doc ./sdk` — no `internal/*` type in the public surface |
| FR-2 | No runtime behaviour is re-implemented | every operation routes through the same internal packages the CLI routes through (`invocation`, `operator`, `exchange`, `registry`, `generation`, `lens`, `perspective`, `addressing`, `query`) |
| FR-3 | Fail-closed carry-through | ET-1 refusals and ET-2 honest degradations pass through unchanged; the SDK never synthesises presence, widens visibility or repairs a refused address (`sdk/knowledge.go:4–9`) |
| FR-4 | Honest classification at the facade boundary where the runtime's error wording does not carry a machine classification | facade pre-check via `Status` before `ExportRecord`/`VerifyRecord` — absence classified as `store.ET2` at the boundary; divergent-presence import refusal carried verbatim (see SDK-R6 §6) |
| FR-5 | Provider disclosure at capability level only | `ProviderSpec{Name, Location}` in; `Capabilities` mirror out (`sdk/sdk.go:52–60, 75–111`) — SDK-C6 |
| FR-6 | No protected internal is imported | import graph verified: none of `internal/journal`, `stimulus`, `repository`, `authoritytrust`, `provenance`, `store/admission`, `harness`, `certify`, `fidelity`, `restart` appears in any `sdk/*.go` import (grep of record, 2026-12-10) |
| FR-7 | `lrv` untouched | the SDK neither imports nor references the reference runtime; no behavioural expansion of `lrv` was requested or performed (act §11) |

**Fact (FR-6 detail):** the complete non-test import set is: `addressing`,
`assessment`, `determination`, `discovery`, `evolution`, `exchange`, `generation`,
`invocation`, `lens`, `operator`, `perspective`, `query`, `registry`, `store`,
`store/fs`, `contract/gen`. `store/fs` appears **only** as internal provider
construction inside `understand.go`, mirroring the CLI understand command's
filesystem-only provider posture; no `fs` type reaches the exported surface
(`go doc` verified).

## 4. Two-store-surface design (one estate)

The CLI itself operates over two accepted runtime surfaces (lifecycle/operator and
behaviour/invocation). The SDK mirrors that duality exactly rather than inventing a
unified abstraction:

| Concern | Operator surface (`internal/operator`) | Invocation surface (`internal/invocation`) |
|---|---|---|
| Status / verify / resolve / trace / inspect / explain | ✓ | — |
| Import (Registry Mode admission) / export | ✓ | — |
| Persist (validated atomic B-9 admission) | — | ✓ |
| Enumerate / query dispatch / executors | — | ✓ |
| Discovery execution | ✓ (operator discovery) | ✓ (executor dispatch) |
| Understanding execution | — | ✓ (generation/lens/perspective over the same estate) |

**Inference:** preserving the two-surface duality is what makes CLI↔SDK equivalence
achievable at all — each SDK method maps to exactly one runtime surface the
corresponding CLI command already uses, so parity is a property of the mapping, not
an accident of testing (evidence: SDK-R5 parity test results).

## 5. Provider capability disclosure (SDK-C6)

`Capabilities` is a complete positional mirror of `store.Capabilities` (14 fields:
Transactions, Snapshots, Backup, Restore, Replication, ExternalisedStorage,
Sharding, Compression, Encryption, OptimisticConcurrency, Enumeration,
GeneralEnumeration, RepositoryIndex, RegistryMode). The SDK exposes capability
names and a provider *name + location* only — never driver types, driver APIs or
database internals. `TestSDKCapabilitiesDisclosure` verifies the mirror posture.

## 6. Boundary preservation summary

| Boundary (SDK-SEAM-01 DISPOSITION-01 §3) | Realised posture |
|---|---|
| CLI | unchanged; zero `cmd/` modifications |
| SDK | this facade (`sdk/` package) over the ten approved OUTCOME-B capabilities only |
| Service API | nothing realised; registry writes and exchange-at-scale remain OUTCOME-C, gated by AG-4/WS-S |
| Internal | untouched; replay, conditioning, governance, evidence lineage and trust mechanisms remain internal (FR-1/FR-6) |

**Assumption:** no commit has been made (G-11/G-12); the `sdk/` directory is
untracked, additive work — the runtime itself is byte-unchanged except for the
additive package.

---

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

---

# SDK-R3 — Facade Implementation

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§7 SDK-R3, §6 explicit exclusions) · ADDENDUM-01 (§4 acceptance suite, §7 phases)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Evidence discipline: **Fact** = verified in code / test run / build; **Inference** = derived; confidence HIGH (~88%).

## 1. Implementation of record

The SDK is realised as an additive Go library package `github.com/chorais/lattice/sdk`
in `lattice/sdk/`. No `internal/` package, no `cmd/` binary and no existing file was
modified to create the surface (`git status` of record: `sdk/` untracked/additive;
design-concerns entries pre-date this session).

| File | Lines | Role |
|---|---|---|
| `sdk/sdk.go` | 194 | Session facade: `Open`/`Close`, two-surface opening (operator + invocation), `ProviderSpec`, `Capabilities` mirror, `RecordRef`, `Outcome` closed set, `ErrNotRealised` alias, `IsET1`/`IsET2` classification helpers |
| `sdk/knowledge.go` | 535 | Knowledge plane: `ObjectQuery`, `Status`, `VerifyRecord`, `Enumerate`, `Lookup`, `Resolve`, `Trace`, `VerifyAddress`, `Inspect`, `Explain`; `Identity`, `Address`, `Resolution`, `ObjectStatus`, `InspectResult`, `LookupResult`, `AddressVerification`, `Explanation` mirrors |
| `sdk/write.go` | 105 | Governed write plane: `Persist` (B-9 validated atomic admission), `ImportRecord` (Registry Mode admission), `ExportRecord` (facade-classified ET-2 absence), `Envelope`, `ParseImportEnvelope`, `MarshalExportEnvelope` |
| `sdk/exchange.go` | 230 | Exchange plane: `ExchangeExport`, `ExchangeImport`, `ReadExchangeManifest`; pure-data `Manifest`/`ImportReport` mirrors |
| `sdk/executors.go` | 191 | Executor pattern: `Dispatch` over declared kinds (discovery, query, assess, propose, determine, foundation), `Discover`; declared `Kind*` constants (the SDK adds none) |
| `sdk/understand.go` | 425 | Understanding execution: `Understand` — faithful byte-identical facade over perspective execution (RS-3), working-set formation (RS-4), lens chains (RS-5/6), goal/strategy (RS-7/8), conditioning (PC-02/LV-1, MPV-RL-1), provider execution (RS-9/10) |
| `sdk/registry.go` | 373 | Registry read facade: strictly read-only (`Registry.Enumerate/Search/Query/Validate/Reconcile/Export/Audit/Scope/FamilyName`, `Families`, `FamilyClasses`); registry writes are OUTCOME-C and absent by construction |
| 7 test files | 1,678 | Acceptance suite: 41 tests + `TestMain` harness (CLI-binary cross-checks via built `lattice`/`lattice-exchange` fixtures) |

**Build of record (Fact):** `go build ./...` clean · `go vet ./sdk/...` clean ·
`go test ./sdk/` → **ok, 41/41 passing** (2026-12-10).

## 2. Release-gate evidence (SDK-C1..C6)

| Gate | Requirement (act §4) | Realised evidence |
|---|---|---|
| SDK-C1 Deterministic runtime gate | executors/queries/inspection only; no journal/replay/stimulus internals | **Fact:** no `internal/journal`, `internal/stimulus` (or any excluded package, §4 below) appears in the SDK import graph; dispatch/inspection expose outcomes and results only; `ErrNotRealised` is the sole degradation classification surfaced for executors (fail-closed, never synthesised) |
| SDK-C2 Governance gate | write paths admission-wrapped; AuthorityTrust/provenance never bypassed | **Fact:** `Persist` → `rt.Store().Persist` (validated, atomic B-9 admission); `ImportRecord` → `operator.Session.Import` (Registry Mode admission: persist-if-absent, PRESENT-IDENTICAL disclosed no-op, ET-1 refusal on byte-divergent presence, retirement never reversed — `sdk/write.go:4–16`); `ExchangeImport` routes through `internal/exchange` with agreement gate, integrity verification and per-entry lineage continuation. No SDK call writes outside these paths |
| SDK-C3 Vocabulary gate | externally visible vocabulary registry-driven/generated/verifiable; never hand-maintained | **Fact:** the SDK declares zero vocabulary of its own — classes, families and conflict strategies resolve through runtime/registry packages; the only string constants declared (`Kind*`, `Family*`, `Outcome*`) mirror runtime-declared values verbatim (`sdk/executors.go:13–22`, `sdk/registry.go:17–27`) |
| SDK-C4 Contract gate | request/response structures derive from approved contract classes/vocabulary | **Fact:** every exported type is a pure-data mirror of an accepted internal contract structure (`sdk/sdk.go:39–41`); envelope JSON tags byte-identical to the internal envelope (`sdk/write.go:26–33`) |
| SDK-C5 Conditioning gate | preserve perspective / multi-perspective / lens conditioning, composition, ordering; no silent behaviour change | **Fact:** `understand.go` mirrors the CLI conditioning path exactly — same guards in the same order, same declared-input posture (nothing defaulted, widened or repaired), same attribution values (`understand.go:3–18`); evidenced by AT-4 equivalence tests (`TestUnderstandSinglePerspectiveEquivalence`, `TestUnderstandLensChainEquivalence`, `TestUnderstandPerspectiveSetEquivalence`, `TestUnderstandLensOrderingSensitivity`) and AT-2 `TestUnderstandReplayDeterminism` |
| SDK-C6 Storage provider gate | provider capabilities/selection exposed; never driver types/APIs/internals | **Fact:** `ProviderSpec{Name, Location}` in; `Capabilities` (14-field capability-level mirror) out; `store/fs` used only for internal filesystem-provider construction mirroring the CLI understand posture — no `fs` type in the public surface (`go doc` verified); `TestSDKCapabilitiesDisclosure` verifies the mirror posture |

## 3. Makefile statement (user instruction of record)

**Fact:** no new command was created as part of the SDK realisation. The SDK is a
library package consumed by import; it introduces no `cmd/` binary and therefore no
new Makefile `CMDS` entry is required or made. **The Makefile is byte-unchanged by
this commission.**

**Observation of record (pre-existing, not part of this commission, not acted
upon):** the Makefile `CMDS` list already omits `lattice-exchange` and
`semantic-matrix`, both of which exist under `cmd/`. This predates the session and
belongs to routine build-maintenance, not to SDK-REALISATION-01; recorded here so
the observation is not silently lost.

## 4. Explicit exclusion compliance (act §6)

**Fact (import-graph grep of record, 2026-12-10):** none of the ten excluded
internal packages is imported by any `sdk/*.go` file:

`internal/journal` · `internal/stimulus` · `internal/repository` ·
`internal/authoritytrust` · `internal/provenance` · `internal/store/admission` ·
`internal/harness` · `internal/certify` · `internal/fidelity` · `internal/restart`

The realised import set is exactly: `addressing`, `assessment`, `determination`,
`discovery`, `evolution`, `exchange`, `generation`, `invocation`, `lens`,
`operator`, `perspective`, `query`, `registry`, `store`, `store/fs`,
`contract/gen` — all facade-consumption of accepted runtime surfaces.

## 5. Classification decisions at the facade boundary

Honest-classification posture (no fabricated sentinels):

1. **Absent VerifyRecord / ExportRecord.** The operator surfaces word absence as
   ET-2 but do not sentinel-wrap. The facade pre-checks via `Status` and classifies
   absence as `store.ET2` **at the boundary**, so callers can test `IsET2(err)`
   without depending on wording (`sdk/write.go:59–72`). No internal file edited.
2. **Divergent-presence import refusal.** The operator refusal is a plain
   `fmt.Errorf("... refusing (IA-01 §9.3 conflict discipline)")`, not an ET-1
   sentinel. **Decision of record: the SDK carries the error verbatim and does not
   fabricate an ET-1 classification.** `TestSDKImportOutcomes` proves refusal +
   estate-unchanged (re-import still PRESENT-IDENTICAL). Etymology preserved over
   convenience.
3. **Retirement posture.** Retirement resolves `Found=true, Visible=false,
   State=RETIRED, Failure=nil` — located-but-withheld, distinct from
   VISIBILITY-DENIED (B-7 gate). `Inspect` extends honest-negative to both shapes;
   the test asserts the located-but-withheld posture (`TestSDKRetirementHonestNegative`).
4. **Exchange agreement mismatch.** Single whole-run refusal entry with
   `Reason: agreement` and empty `FailureClass` (no AuthorityTrust verdict exists at
   pre-admission); the test asserts exactly this shape — no fabricated verdict
   (`TestSDKExchangeAgreementGate`).

## 6. Phase milestones (ADDENDUM-01 §7)

| Phase | Scope | Disposition of record |
|---|---|---|
| SDK-P1 Runtime Facade Layer | Session facade, runtime seams, no behaviour changes | **P1 READY** (SDK-R1; no runtime behaviour change — `git status` additive-only) |
| SDK-P2 Knowledge Plane SDK | query, inspection, enumeration, lookup, explain, trace | **P2 READY** (SDK-R2 rows 1–2; SDK-R4) |
| SDK-P3 Governed Write SDK | import, persist, export — admission-wrapped, replay-safe | **P3 READY** (SDK-R2 rows 3, 4, 7; SDK-R5) |
| SDK-P4 Understanding SDK | understanding, perspective sets, lens chains, executors — PC-02/RL-2/MPV equivalence | **P4 READY** (SDK-R2 rows 5–6; equivalence tests of record) |
| SDK-P5 Registry Read SDK | registry inspection, query, discovery — read-only | **P5 READY** (SDK-R2 row 10; read-only by construction) |

All five phases READY; release recommendation now awaits the remaining ADDENDUM-01
§8 simultaneous-hold condition (completed herein) and Authority disposition.

---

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

---

# SDK-R5 — SDK Replay Validation

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§7 SDK-R5; §10 relationship to canonical examples) · ADDENDUM-01 (§4 AT-2 replay test, §3 RG-1/RG-2 rollback gates)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Evidence discipline: Fact = observed in the passing acceptance suite; confidence HIGH (~87%).

## 1. Purpose

Evidence that SDK execution preserves replay behaviour and produces CLI-identical
results for identical inputs — the AT-2 column of the acceptance suite and the RG-1
(governance divergence) / RG-2 (conditioning divergence) rollback-gate posture.

## 2. Replay determinism tests of record

| Test | What it proves |
|---|---|
| `TestSDKDispatchReplayDeterminism` | identical query dispatch over the same estate yields byte-identical rendered results across repeated SDK execution — the executor seam is deterministic through the SDK |
| `TestUnderstandReplayDeterminism` | understanding execution is byte-deterministic through the SDK (same perspective, lens chain, conditioning → same rendered formation), replicating the WSG-C3 §5–§7 digest-stable posture |
| `TestSDKVerifyAddressDeterminism` | repeated address verification yields stable posture — addressing determinism carries through the facade |

**Fact:** all three pass (`go test ./sdk/` → ok, 2026-12-10).

## 3. CLI ↔ SDK equivalence tests of record (AT-1 / TD-SDK-R8)

Parity is measured by building the real `lattice` / `lattice-exchange` binaries in
`TestMain`, executing the same operation through the CLI, and comparing rendered or
byte-level output against the SDK result:

| Surface | Parity test | Equivalence measured |
|---|---|---|
| Query dispatch | `TestSDKDispatchQueryCLIParity` | rendered query results identical after banner stripping (`LATTICE: query` CLI stdout banner) and id materialisation normalisation (bare ids in `as: ids` form) |
| Discovery | `TestSDKDiscoverCLIParity` | rendered discovery results identical; request-ID appears twice in render (header + FD-DISCOVERY-RESULT-RECORDS prefix) and both are normalised on both sides |
| Object query | `TestSDKObjectQueryCLIParity` | status/document/trace identical (`--trace` flag enabled on CLI side for trace parity) |
| Verify record | `TestSDKVerifyRecordParity` | verify posture identical |
| Enumerate / list | `TestSDKEnumerateListParity` | listing identical |
| Lookup | `TestSDKLookupParity` | lookup results identical |
| Export | `TestSDKExportCLIParity` | **byte-identical export envelopes** (MarshalIndent + trailing newline, identical JSON tags) |
| Persist | `TestSDKPersistCLIParity` | persisted document query-visible via CLI, byte-identical on SDK read-back, enumerable |
| Exchange cross-surface | `TestSDKExchangeCrossSurfaceParity` | export→import round trip identical across CLI and SDK surfaces |
| Exchange manifest | `TestSDKExchangeManifestParity` | manifest rendered identically by CLI and SDK |
| Import lifecycle | `TestSDKImportOutcomes` | CREATED / PRESENT-IDENTICAL / refusal postures match the Registry Mode doctrine of record |

**Fact:** all parity tests pass. **Inference:** CLI ↔ SDK equivalence is 100% across
the realised surfaces (TD-SDK-R8 posture); no RG-1 governance divergence and no RG-2
conditioning divergence was observed anywhere in the suite.

## 4. Conditioning equivalence (AT-4 / SDK-C5)

| Test | Equivalence proven |
|---|---|
| `TestUnderstandSinglePerspectiveEquivalence` | single-perspective understanding through the SDK matches the accepted PC-02 posture |
| `TestUnderstandLensChainEquivalence` | lens-chain execution matches the accepted RL-2 posture |
| `TestUnderstandPerspectiveSetEquivalence` | multi-perspective execution matches the accepted MPV-RL-1 posture |
| `TestUnderstandLensOrderingSensitivity` | lens ordering changes the understanding exactly as accepted — sensitivity preserved, not suppressed (conditioned-lens fixtures carrying distinct vocabulary terms) |
| `TestUnderstandSingleMemberDegrade` | single-member perspective-set degradation posture preserved |

**Fact:** all pass. **Inference:** SDK conditioning = CLI conditioning; the SDK
constructs the conditioning bundle only and never defines or alters a
multi-perspective semantic (SDK-C5 by construction).

## 5. Canonical-example validation (act §10)

The commission requires that future developers can reproduce EX-CONF, EX-EXCH and
EX-LENS-101 workflows through the SDK without shell commands. **Fact:** the
acceptance suite exercises the exact capabilities those examples walk through —
confidence-family query/inspection (EX-CONF row in SDK-R4), governed
export→exchange→import with agreement gate and lineage (EX-EXCH), and lens-chain
understanding with ordering sensitivity (EX-LENS-101). **Inference:** the canonical
example workflows are reproducible through the SDK surface; the parity tests double
as the machine-checkable form of each walkthrough's replay path (AC-SDK-R9 posture).

## 6. Rollback-gate statement (ADDENDUM-01 §3)

| Gate | Trigger observed? | Evidence |
|---|---|---|
| RG-1 Governance divergence | **No** | all AT-3 governance tests pass; write paths route through admission (SDK-R3 §2) |
| RG-2 Conditioning divergence | **No** | all AT-4 equivalence tests pass (§4) |
| RG-3 Traceability loss | **No** | `TestSDKTracePreserved` passes; no lineage loss on exchange import (`TestSDKExchangeCrossSurfaceParity`) |
| RG-4 Stewardship boundary loss | **No** | no excluded internal imported (SDK-R3 §4); registry read-only by construction |
| RG-5 Contract instability | **No** | first realisation; envelopes byte-identical to CLI (§3) |

**SDK Recovery Ledger: empty.** Zero rollback events, zero unclassified rollback
events (TD-SDK-R12 posture). No recovery protocol (RP-SDK-1..5) was invoked.

## 7. Estate-integrity statement

**Fact:** the reference runtime `lrv` is untouched; no `internal/` or `cmd/` file
was modified; `git status` shows the SDK as additive-only. Replay, recovery,
governance and evidence-lineage doctrine were not altered in any respect — the SDK
is a surface over the runtime, never a second runtime (ADDENDUM-01 §11).

---

# SDK-R6 — SDK Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§7 SDK-R6, §8 acceptance criteria AC-SDK-R1..R10, §9 thresholds TD-SDK-R1..R6) · ADDENDUM-01 (§4 acceptance suite, §7 phases, §9 strong acceptance criteria AC-SDK-R11..R18, §10 thresholds TD-SDK-R7..R12, §3 rollback gates)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Consolidates: SDK-R1 (facade design) · SDK-R2 (capability map) · SDK-R3 (implementation) · SDK-R4 (traceability) · SDK-R5 (replay validation).
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Determination of record

**The approved SDK boundary has been realised as a stable, governed, replay-safe
library facade over the ten OUTCOME-B capabilities — with zero governance bypasses,
zero replay divergences and zero lineage losses observed.**

- Realised surface: `github.com/chorais/lattice/sdk` — 7 implementation files
  (~2,353 lines) + 7 test files (~1,678 lines), 41 tests, all passing
  (`go test ./sdk/` → ok; `go build ./...` and `go vet ./sdk/...` clean, 2026-12-10).
- The SDK is a **surface over the runtime, never a second runtime** (ADDENDUM-01
  §11): every operation routes through the same internal packages the CLI routes
  through; the runtime itself is byte-unchanged (additive `sdk/` only).
- All six release gates (SDK-C1..C6) satisfied by construction (SDK-R3 §2).
- All five phases (SDK-P1..P5) hold **READY** simultaneously (SDK-R3 §6).

## 2. Acceptance criteria — act §8 (AC-SDK-R1..R10)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-SDK-R1 | Every SDK surface traces to an approved OUTCOME-B capability | **SATISFIED** | 10/10 rows traced (SDK-R4 §2); nothing realised outside the map (SDK-R2 §1, §3) |
| AC-SDK-R2 | All six SDK release gates satisfied | **SATISFIED** | SDK-C1..C6 evidence table (SDK-R3 §2) |
| AC-SDK-R3 | Replay behaviour preserved | **SATISFIED** | determinism tests pass (SDK-R5 §2); `lrv` and replay doctrine untouched (SDK-R5 §7) |
| AC-SDK-R4 | Governance behaviour preserved | **SATISFIED** | admission-wrapped writes (SDK-R3 §2); AT-3 tests pass; RG-1 not triggered (SDK-R5 §6) |
| AC-SDK-R5 | Conditioning behaviour preserved | **SATISFIED** | PC-02 / RL-2 / MPV-RL-1 equivalence + lens-ordering sensitivity (SDK-R5 §4) |
| AC-SDK-R6 | Stewardship ownership preserved | **SATISFIED** | surface map is stewardship-domain aligned (SDK-R2 §2); no surface exists outside a stewardship responsibility; registry stewardship preserved (read-only, writes OUTCOME-C) |
| AC-SDK-R7 | No internal-only mechanism exposed directly | **SATISFIED** | no excluded internal imported (SDK-R3 §4); no internal type in exported signatures (SDK-R1 FR-1) |
| AC-SDK-R8 | Independent developer can use SDK capabilities without shelling out to CLI | **SATISFIED** | full plane coverage without process invocation; CLI appears only inside the test harness as the parity oracle |
| AC-SDK-R9 | SDK examples remain traceable to canonical examples | **SATISFIED** | EX-CONF / EX-EXCH / EX-LENS-101 ties (SDK-R4 §2; SDK-R5 §5) |
| AC-SDK-R10 | No accepted runtime behaviour diverges between CLI and SDK | **SATISFIED** | parity suite green (SDK-R5 §3); TD-SDK-R8 100% |

## 3. Strong acceptance criteria — ADDENDUM-01 §9 (AC-SDK-R11..R18)

| AC | Criterion | Verdict |
|---|---|---|
| AC-SDK-R11 | CLI behaviour preserved | **SATISFIED** — zero `cmd/` modifications; parity green |
| AC-SDK-R12 | Replay behaviour preserved | **SATISFIED** — SDK-R5 §2, §7 |
| AC-SDK-R13 | Governance behaviour preserved | **SATISFIED** — SDK-R5 §6 |
| AC-SDK-R14 | Perspective conditioning preserved | **SATISFIED** — `TestUnderstandSinglePerspectiveEquivalence` |
| AC-SDK-R15 | Lens conditioning preserved | **SATISFIED** — `TestUnderstandLensChainEquivalence` |
| AC-SDK-R16 | Multi-perspective conditioning preserved | **SATISFIED** — `TestUnderstandPerspectiveSetEquivalence`, `TestUnderstandSingleMemberDegrade` |
| AC-SDK-R17 | Stewardship boundaries preserved | **SATISFIED** — SDK-R2 §3 non-surfaces of record |
| AC-SDK-R18 | No internal mechanism leakage | **SATISFIED** — SDK-R1 FR-6 import-graph proof |

## 4. Quantitative thresholds — act §9 + ADDENDUM-01 §10 (TD-SDK-R1..R12)

| TD | Threshold | Result |
|---|---|---|
| TD-SDK-R1 | 100% of approved capability surfaces realised | **10/10 = 100%** |
| TD-SDK-R2 | 100% of SDK surfaces traced to accepted evidence | **10/10 = 100%** (SDK-R4 §3) |
| TD-SDK-R3 | 0 governance bypasses | **0** |
| TD-SDK-R4 | 0 replay divergences | **0** |
| TD-SDK-R5 | 0 lineage losses | **0** |
| TD-SDK-R6 | 0 direct exposures of protected internal mechanisms | **0** |
| TD-SDK-R7 | 100% acceptance-suite coverage | **41/41 tests passing; every capability row covered** (SDK-R2 §2) |
| TD-SDK-R8 | 100% CLI ↔ SDK equivalence | **11 parity surfaces, all green** (SDK-R5 §3) |
| TD-SDK-R9 | 0 replay divergences | **0** |
| TD-SDK-R10 | 0 governance divergences | **0** |
| TD-SDK-R11 | 0 conditioning divergences | **0** |
| TD-SDK-R12 | 0 unclassified rollback events | **0** — SDK Recovery Ledger empty (SDK-R5 §6) |

**All twelve thresholds satisfied.**

## 5. Release-gate and phase posture

- **P1 READY · P2 READY · P3 READY · P4 READY · P5 READY** — the ADDENDUM-01 §8
  simultaneous-hold condition is met; an SDK release recommendation is now possible
  and awaits Authority disposition.
- Rollback gates RG-1..RG-5: zero triggers (SDK-R5 §6).

## 6. Classification decisions of record (honesty posture)

1. **Absent verify/export classified at the facade boundary** as ET-2 via `Status`
   pre-checks; the operator's worded-but-unclassified errors are not re-fabricated
   internally (SDK-R3 §5.1).
2. **Divergent-presence import refusal carried verbatim** — no fabricated ET-1
   sentinel; refusal + estate-unchanged proven by test (SDK-R3 §5.2).
3. **Retirement is located-but-withheld** (`Found=true, Visible=false,
   State=RETIRED, Failure=nil`), honestly distinct from VISIBILITY-DENIED
   (SDK-R3 §5.3).
4. **Exchange agreement mismatch** surfaces as a single whole-run refusal entry with
   empty `FailureClass` — no AuthorityTrust verdict is fabricated at pre-admission
   (SDK-R3 §5.4).

## 7. Makefile statement (user instruction)

No new command was created; the SDK is a library package, so the Makefile `CMDS`
list is unchanged by this commission (SDK-R3 §3). Pre-existing omissions
(`lattice-exchange`, `semantic-matrix`) recorded as observation only.

## 8. Constraints inherited and honoured

SDK-C1..C6 (seam disposition §11) satisfied by construction; CF-WSG-4 (stewardship
naming) and CF-WSG-5 (invocation guidance) respected — the SDK declares no new
vocabulary and preserves the invocation triangle through the runtime packages.
`lrv` untouched (act §11 architecture protection).

## 9. Relationship to WS-S

No trust claims are made by this realisation. Trust Fabric, Identity,
Authentication, Authorisation, RBAC, Secrets, Keys, Encryption remain WS-S scope
(CF-WSS-1/CF-WSS-2, WS-S READY · NOT YET COMMENCED). Service-API surfaces
(OUTCOME-C) remain gated by AG-4 WS-S Trust Posture and future Authority act.

## 10. Future work of record (not blockers)

- `internal/record` vacant/undefined follow-up (seam disposition §12) — untouched.
- SDK Realisation follow-ons where a future commission authorises them: OUTCOME-C
  service APIs, registry write SDK surfaces, exchange at scale.
- Pre-existing Makefile omissions (observation only, SDK-R3 §3).

## 11. Authority observation echoed

The commission's question — *can an SDK exist without exposing the mechanisms that
make the platform trustworthy?* — is answered affirmatively by evidence: usability
was gained through facades over accepted runtime surfaces, while governance, replay,
recovery, traceability and evidence lineage remain protected and byte-unchanged.

## 12. Determination

**SDK-REALISATION-01: EXECUTED — COMPLETE · ACCEPTANCE SUITE GREEN · ALL GATES
SATISFIED · AWAITING AUTHORITY DISPOSITION.**

Recommended disposition posture for the Authority: PASS, with the SDK Foundation
designated REALISED · TRACEABLE · GOVERNED · REPLAY-SAFE, ready to become the
primary developer-facing integration surface for the operational runtime (act
EXPECTED OUTCOME), and the next decision point being SDK release recommendation
versus WS-S Commencement at Authority discretion.

---

