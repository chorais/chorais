# P3-D1 — RegistryHub Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the RegistryHub operator surfaces of record (Resolve, Query, Enumerate, Validate, Audit, Reconcile, Export) constitute a complete, fail-closed, traceable operator surface set (P3-1), and do any visibility gaps require closure under this commission?

## 2. Surfaces assessed

Assessed against `cmd/lattice/registry.go` (command surface) and `sdk/registry.go` (SDK facade), both realisations of the RegistryHub doctrine of record (RegistryHub Phase-1 COMPLETE per AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01).

| P3-1 surface | Command surface | SDK surface | Visibility posture |
|---|---|---|---|
| Resolve | `registry resolve` — FOUND / NOT_FOUND / AMBIGUOUS fail-closed outcome model | `Registry.Resolve()` (mirror) | Full revision disclosure, lineage, deterministic |
| Query | `registry query` | `Registry.Query()` | Explicit contract failure for invalid queries (accepted RR-D2 divergence) |
| Enumerate | `registry enumerate` | `Registry.Enumerate()` | Deterministic listing |
| Validate | `registry validate` | `Registry.Validate()` | Contract validation report, no write |
| Audit | `registry audit` | `Registry.Audit()` | Audit posture of record |
| Reconcile | `registry reconcile` | `Registry.Reconcile()` | Reconciliation report |
| Export | `registry export` | `Registry.Export()` | Registry-scoped export |
| Families | `registry families` | `Families()` + `Registry.FamilyName()` / `Registry.Scope()` | Family disclosure |

Additional read/revision surfaces of record: `Registry.ResolveRevision()`, `Registry.ResolveLineage()` (RR-8 SDK contract realised); `Registry.Search()` (declared search spec, distinct from discovery).

## 3. Findings

- **F1.1** Every P3-1 named surface exists on both surfaces of record. No missing RegistryHub operator surface was found.
- **F1.2** The Registry Resolve SDK closure and its CLI parity acceptance (`TestSDKRegistryResolveCLIParity` and companion battery) were realised and accepted under the Registry Resolve commission; this assessment re-confirms the surfaces unchanged.
- **F1.3** The SDK Registry facade is strictly read-plane plus validation/reconciliation reporting. The governed write plane (`registry create/update/remove` through `registryMutate`) remains CLI stewardship surface only — consistent with the SDK-C2 governance gate and AC-SDK-R7. This is a doctrinal posture, not a parity gap.
- **F1.4** Resolve outcome transparency (FOUND / NOT_FOUND / AMBIGUOUS / INVALID-as-contract-failure) is preserved verbatim through both surfaces; no silent fallback exists (RR-1, SP-5).

## 4. Gaps requiring closure

None. P3-1 is complete as realised. No new RegistryHub surface is created by this commission (architectural constraint: RegistryHub semantics unmodified).

## 5. Determination

RegistryHub operator surfaces: **COMPLETE — no gaps requiring closure.**
