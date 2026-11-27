# ECOS-F:8:9 D-1 — Understanding Artefact Implementation

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity
> (AUTHORITY-ECOS-F-8-9-COMMISSION-01 §5 D-1; UUC-1 → REAL-1).
> Status: **IMPLEMENTED — BEHAVIOURALLY DEMONSTRATED.**

## 1. Scope

D-1 delivers the implementation of `ecos/understanding/<name>@<version>`
— the ECOS-UNDERSTANDING record class — including canonical identity,
persistence and inspection support, upon the certified Registry
Architecture estate. This is the first ECOS-F:8 work unit authorised to
write code; the accepted specification corpus (SP-1..SP-7, INV-8-1..
INV-8-29) was consumed closed and governing, unchanged.

## 2. Layering (ADR-0140 D-5 discipline)

The implementation follows the certified assertion-path layering:

| Layer | Estate element | Role |
|---|---|---|
| Contract | `internal/contract/gen` — generated `Understanding` type (19 fields) | the only conformance authority |
| Provider | `internal/store` / `internal/store/fs` | storage, ET-1/ET-2 taxonomy, certified admission pipeline (Construct → Ingest → Validate → Arbitrate → Coerce, ADR-0154 D-2) consumed unchanged |
| Seam | `internal/registryseam` | designation resolution; FF-4 typed failures; consumed, never widened |
| Path | `internal/understanding` (this realisation) | class admission policies, provenance carriage, trust consumption, replay, boundary, provider framework, evidence |

No new pipeline stage, no new resolution pathway, no new failure class.
Every class check is a typed narrowing addition attached to the canonical
named stages.

## 3. Substrate amendment (additive, in-Revision-14)

| Amendment | Location | Class |
|---|---|---|
| `ECOS-` added to `familyPrefix` lists | `internal/registryseam/seam.go` L254–261; `internal/registergen/generate.go` L1978–1985 | additive, in-14 |
| Family contract file `contracts/families/f-ecos-understanding.yaml` | new (register authority already ratified at :8:1; file materialised at realisation) | additive, in-14 |
| Generated estate | `internal/contract/gen/latticecontracts_gen.go` (`Understanding` type; scheme `understanding`); `docs/contracts/generated/*`; `tests/fixtures/generated/ecos-understanding-*.yaml` (12 fixtures + index rows) | generated, verify-clean |

`go run ./cmd/registergen` → GENERATION OK; `-verify` → PASS (empty
diff); register revision remains **14**. Full detail:
`ECOS-F-8-9-cr9-delta-register.md`.

## 4. Realised capability surface (REAL-1)

| Capability | Realisation | Location |
|---|---|---|
| Namespace support | `NamespaceUnderstanding = "ecos/understanding"` fixed (SP-2 AD-7; INV-8-2) | `identity.go` |
| Identity tuple | `{namespace, name, version}`; canonical rendering `ecos/understanding/<name>@<version>`; V-1 admission policy `checkIdentity` (F-1, FF-8) | `identity.go` |
| Artefact type | generated `gen.Understanding` (19 canonical contract fields) | `internal/contract/gen` |
| Typed reference model | R-C1..R-C6 typed sets enforced per field at V-3 (`checkReferences`, F-4, FF-8); locator-free, discovery-expression-free (INV-8-19/8-20) | `admission.go` |
| Construction path | `Path.Admit` — full admission sequence (see D-2) | `artefact.go` |
| Persistence path | canonical envelope `{revision, type, object}` through `store.Store.Persist` → certified pipeline; nothing persists outside it (INV-8-11) | `artefact.go` |
| Inspection path | `Path.Retrieve` (decode + ET-1 on non-class payload), `Path.Exists` (presence without validation), absence = ET-2 explicit degradation | `artefact.go` |
| Consumption path | `Resolver` (seam), `EvaluateAtUse` (trust), `InteractionGate` (boundary), `Replay` — see D-3..D-6 | respective files |

## 5. Package composition

`internal/understanding/` — eleven files: `identity.go`, `provenance.go`,
`admission.go`, `artefact.go`, `trust.go`, `resolve.go`, `boundary.go`,
`provider.go`, `replay.go`, `evidence.go`, `understanding_test.go`;
demonstration CLI `cmd/understanding/main.go` (D-8/D-9 execution surface).

## 6. Success condition (commission §4 UUC-1)

**A valid Understanding Artefact can exist in the certified estate** —
demonstrated: `AC-8-9-1/AC-8-9-2` pass (create, persist, retrieve);
live artefact admitted through the certified pipeline in the D-9
demonstration (`cmd/understanding`) and in the package test suite.

*End of D-1.*
