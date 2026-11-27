# ECOS-F:8:9 D-7 — Provider Framework

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity
> (AUTHORITY-ECOS-F-8-9-COMMISSION-01 §5 D-7; UUC-5 → REAL-5; acceptance
> criterion **AC-8-9-9**). Date: 2026-11-27.
> Status: **IMPLEMENTED — REAL-5 REALISED; F9-FC6 RESOLVED WITHIN
> ECOS-F:8.**
>
> **IMPLEMENTATION record** — the first code-writing work unit of
> ECOS-F:8; it supersedes the zero-code posture of :8:2–:8:7, which was
> correct for those specification/integration commissions. The accepted
> corpus is consumed closed and governing, unchanged. Register stays
> **Revision 14** (additive in-14 only); no ADR or D-CON register edit;
> Authority stays Text; no trust persistence. **B-1..B-5 are canonical**
> per AUTHORITY-RC-8-6-1-DISPOSITION-01. Fail-closed throughout; no
> authority-granting semantics. **Explicit restriction honoured**: provider
> onboarding remains out of scope (commission §4); no onboarding, no
> discovery, no negotiation exists in the framework. This is record
> capability, not runtime capability (commission §4 clarification ruling).

## 1. What was realised

The provider framework — the provider interface model, provider
registration model and provider identity model of REAL-5 — realised in
`lattice/internal/understanding/provider.go`. The file's header scopes it
exactly as the commission does (provider.go L9–15):

> The Understanding Provider Framework (REAL-5; AUTHORITY-ECOS-F-8-9-
> COMMISSION-01 D-7): the provider interface model, provider registration
> model and provider identity model — the framework only. Provider
> onboarding remains out of scope (commission §4 explicit restriction):
> the framework supports provider-independence evidence generation (M6-9
> equivalence support; E-5) and disposes the F9-FC6 unowned-provider-
> framework concern within ECOS-F:8.

**F9-FC6 resolution.** F9-FC6 — the provider-framework concern carried
from ECOS-F:9 forecasting — is resolved **within ECOS-F:8** by this
deliverable: the framework is owned, realised and demonstrated here, so
the forecasting programme no longer carries an unowned provider-framework
concern. This is exactly the commission's D-7 mandate ("Implementation of
REAL-5. Shall resolve F9-FC6 within ECOS-F:8.", commission §5 D-7).

## 2. Provider identity model (`ProviderIdentity`)

| Element | Realisation | Locator |
|---|---|---|
| Identity type | `ProviderIdentity{Provider, ProviderVer, ModelVersion}` — the three pinned provider coordinates carried in replay pins (R-2; :8:0 D-7). Identity is **declared data**; it is never discovered, negotiated or minted | `provider.go` L21–25 |
| Completeness | `Complete()` — all three coordinates non-empty; an incomplete identity cannot pin replay inputs (FM-1 posture: an unpinable required input fails closed typed) | `provider.go` L30–32 |
| Registry key | `Key()` — canonical rendering `provider@providerVer/modelVersion` | `provider.go` L35–37 |

## 3. Pinned production input (`ProductionInput`) — the nine R-2 pins

`ProductionInput` (provider.go L42–50) carries every replay-required
input the producer consumes. "No unpinned ambient input exists
(INV-8-21): a producer consumes exactly what the pins declare"
(provider.go L40–41). The nine R-2 pins map into the typed struct as
follows:

| R-2 pin (pinned input key) | Struct field | Locator |
|---|---|---|
| knowledge-state | `KnowledgeState string` | `provider.go` L43 |
| perspective | `Perspective string` | `provider.go` L44 |
| lens-chain | `LensChain []string` (in order) | `provider.go` L45 |
| reasoning-goal | `ReasoningGoal string` | `provider.go` L46 |
| strategy | `Strategy string` | `provider.go` L47 |
| provider / provider-version / model-version | `Provider ProviderIdentity` (the three identity coordinates subsumed as one typed field) | `provider.go` L48 |
| context | `Context string` | `provider.go` L49 |

The same nine keys are enforced at replay P-1 pinning validation
(`pinnedInputKeys`, replay.go L73–76; INV-8-21), so the framework's input
model and the replay floor are one set, not two.

`ProductionOutput` (provider.go L56–60) is the deterministic production
result — Results, Candidates, Signals: descriptive content only, never
governance (B-2/B-3 posture; the descriptive-content block of ECOS-F:8:1
D-1 §3, consumed).

## 4. Provider interface model (`Producer`)

```go
type Producer interface {
    Identity() ProviderIdentity
    Produce(in ProductionInput) (ProductionOutput, error)
}
```

(provider.go L70–77.) Determinism is the binding posture, verbatim
(provider.go L66–69): "Produce must be deterministic: the same
ProductionInput yields the same ProductionOutput — replay equivalence
(RP-1..RP-3) depends on it, and a non-deterministic producer is a replay
mismatch (**FM-2**), never a fallback opportunity." Production failure is
fail closed typed; there is **no fallback producer** (provider.go L74–75;
enforced at replay P-2, replay.go L132–138). The framework consumes the
interface, never any provider-specific machinery (CP4-C6; R-3 provider
stability; INV-8-24 — provider.go L65–66).

## 5. Provider registration model (`Registry`)

`Registry` (provider.go L86–88) is an immutable-by-discipline registry of
registered producers keyed by declared provider identity. Its refusal
discipline, verbatim (provider.go L81–84): "the registry performs **no
onboarding, no discovery, no external loading and no negotiation**; it
refuses duplicates fail closed (identity conflicts are never silently
resolved) and refuses incomplete identities (an incomplete identity
cannot pin replay inputs)."

| Operation | Behaviour | Refusals (all ET-1, fail closed; nothing registered on denial) | Locator |
|---|---|---|---|
| `Register(p Producer)` | registers under the declared identity | nil producer (L101); incomplete identity (L104–106); duplicate identity (L108–110) | `provider.go` L99–113 |
| `Lookup(id ProviderIdentity)` | resolves by declared identity | unregistered provider — no implicit provider exists (L121) | `provider.go` L118–124 |
| `Registered()` | lists registered identity keys **in sorted order** — deterministic, evidence-surface support for M6-9 equivalence generation | — | `provider.go` L128–135 |

Duplicate refusal text (provider.go L109): "duplicate provider identity:
<key> — identity conflicts are never silently resolved" — ET-1, the
certified taxonomy, consumed not reclassified.

## 6. REAL-5 realisation map

| REAL-5 obligation (commission §4 UUC-5) | Realisation | Locator |
|---|---|---|
| provider interface model | `Producer` — deterministic, fail-closed, no-fallback | `provider.go` L70–77 |
| provider registration model | `Registry` / `Register` / `Lookup` / `Registered` | `provider.go` L86–135 |
| provider identity model | `ProviderIdentity` — three pinned coordinates, declared data | `provider.go` L21–37 |
| provider-independence evidence support | E-5 builder consumes per-provider digest outcomes; `Registered()` deterministic listing supports equivalence-generation evidence surfaces | `evidence.go` L179–202 (`ProviderEvidenceE5`); `provider.go` L126–127 |
| M6-9 equivalence support | Replay equivalence rests on producer determinism (RP-1..RP-3); E-5 evidences ride-independence (identical digests across provider rides; INV-8-24; M6-9 continuity) | `provider.go` L66–69; `evidence.go` L179–202; `replay.go` L83–182 |

## 7. Scope ruling (commission §4, honoured exactly)

The framework realises **record capability**, not runtime capability:
what is in scope is the recorded capability to declare, register, look up
and evidence providers against the pinned input model. What is out of
scope — and absent from the code by construction — is provider
**onboarding** (commission §4 explicit restriction), provider
**discovery** (identity is never discovered — provider.go L19–20), and
**negotiation** (provider.go L82–83). No external loading path exists in
the package.

## 8. Behavioural demonstration (test evidence)

| Demonstration | Test | Locator |
|---|---|---|
| Register succeeds; duplicate identity refused ET-1; lookup resolves; unregistered lookup refused; `Registered()` yields the sorted key `test-provider@1.0.0/1.0.0`; incomplete identity refused | `TestProviderRegistryRegisterLookupDuplicate` | `understanding_test.go` L571–593 |
| Deterministic producer over pinned inputs — replay digest match (the determinism E-5 and M6-9 rest on) | `TestReplayHappyPathDigestMatch` | `understanding_test.go` L409–431 |
| No-producer refusal is FM-1 (no implicit provider exists) | `TestReplayNoProducerIsFM1` | `understanding_test.go` L472–476 |
| E-5 provider-independence evidence assembled in the live demonstration | `evidencePackage` — filesystem-ride vs replay-ride digests | `cmd/understanding/main.go` L286–294 |

Package test suite: `go test ./internal/understanding/` → `ok`
(run 2026-11-27).

## 9. Explicit non-claims

- No provider onboarding, discovery, negotiation or runtime capability is
  delivered or claimed; the commission's explicit restriction stands.
- No M6-9 certification is claimed: the framework *supports* M6-9
  equivalence obligations (AC-8-9-9); certification finality remains
  reserved to ECOS-F:8:V-01 independent validation and Authority
  acceptance.
- No new failure class, no new pipeline stage, no Registry Architecture
  amendment: all refusals are ET-1/ET-2/FM-classified through the
  certified taxonomy, consumed unchanged.
- Evidence produced through this framework is conditions, not records;
  evidence, if persisted, enters through admission itself (IP-5).

*End of D-7.*
