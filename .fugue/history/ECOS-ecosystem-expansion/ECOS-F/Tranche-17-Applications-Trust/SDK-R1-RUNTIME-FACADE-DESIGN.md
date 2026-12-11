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
