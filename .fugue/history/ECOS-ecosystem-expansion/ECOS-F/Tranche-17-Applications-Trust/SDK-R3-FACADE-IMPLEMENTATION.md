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
