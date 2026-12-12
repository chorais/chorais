# IR-D1 — Preservation Catalogue Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has the Preservation Catalogue — the authoritative preservation index of record (IR-1; IPD-D3 §6) — been realised as operational code, tracking class, policy level, trigger, transition history, rehydration entitlements and replay obligations for all preserved artefacts, with integrity and fail-closed admission?

## 2. Realisation of record

The Preservation Catalogue is realised in `internal/iceberg/catalogue.go` (282 lines) of the Lattice runtime (`github.com/chorais/lattice`), composed into the preservation service by `internal/iceberg/service.go`.

### 2.1 The catalogue entry (IR-1 field requirements)

Each `Entry` carries, with explicit JSON field tags (wire-grade portability, DR-5):

| Catalogue field (IR-1) | Realised as |
|---|---|
| Class | `Entry.Class` — the accepted IPD-D1 preservation class (A–F), derived from the artefact kind through the fail-closed profile map (`taxonomy.go ProfileOf`; unknown kind → typed ET1 refusal, never a guessed class) |
| Policy Level | `Entry.Level` — PL-0..PL-3 of record (IPD-D3 §3) |
| Trigger | `Entry.Transitions[].Winner` — the winning trigger type of each resolution, plus the **full input set** (`TriggerInputs`: type, instruction ID, directions, precedence) so every custody state is attributable to its governing instruction |
| Transition History | `Entry.Transitions` — ordered `TransitionRecord`s (below) |
| Rehydration Entitlements | `Entry.Rehydration` — the RH-class entitlement set from the accepted IPD-D4 profile map; rehydration requests outside entitlement are refused INVALID |
| Replay Obligations | `Entry.ReplayTier` — RP-1..RP-4 of record (IPD-D7) |
| Integrity anchor | `Entry.Digest` — SHA-256 hex of the admitted material (`Content` is deliberately excluded from the JSON view: the catalogue indexes and anchors content, it does not republish it) |

Custody postures (`Level`, `Access` OPEN/HELD, `Lifecycle` ACTIVE/SUPERSEDED/RETIRED/TOMBSTONED) are catalogued per artefact and recomputed deterministically.

### 2.2 Transition records (no information loss — IRT-32)

Every resolution — applied, denied or invalid — is recorded (`Catalogue.Record` appends unconditionally; `service.go ApplyTriggers` records before surfacing any typed failure). Each `TransitionRecord` captures:

- `Seq` (monotonic per-entry sequence), `From`/`To` policy levels, `AccessBefore`/`AccessAfter`, `LifecycleBefore`/`LifecycleAfter`;
- the complete `TriggerInputs` set that produced the decision;
- the `Winner` (empty for INVALID — ambiguity is never fabricated), the `Outcome` (APPLIED / DENIED / INVALID) and the full `Reason`.

This satisfies the addendum requirement that the catalogue record "All Trigger Inputs, Winning Trigger, Resulting State, Transition History … with no information loss" (IRT-32; `trigger_test.go TestIRT32CatalogueCapturesTriggerResolutionLineage`).

### 2.3 Admission (fail closed)

`Catalogue.Admit` refuses, as typed ET1 failures under `op = "iceberg"`, `rule = "IPD-D1"`: empty identity; empty content; unknown artefact kind (no profile, no class — an unclassifiable artefact cannot be preserved under a guessed class); and duplicate identity (a chain identity is admitted at most once — DR-1 single-custodian rule). Admission anchors the initial posture at PL-1/OPEN/ACTIVE with the content digest.

`Service.AdmitStore` admits store-resident material (Class D) by retrieving the stored bytes and anchoring their digest, so rehydration integrity checks verify against the *stored* estate rather than a private copy (IRT-13 coupling).

### 2.4 Catalogue integrity (IRT-14)

`Catalogue.RebuildCustody()` reconstructs every entry's custody state purely from the recorded transition history and **fails closed** on any divergence between the rebuilt posture and the recorded posture: "custody reconstruction … diverges from the recorded posture … catalogue integrity failure, fail closed (IRT-14)". The catalogue is itself preserve-forever under the accepted model (IPD-D3 §6); loss of divergence detection would be loss of the preservation model's own memory, so the check is unconditional, not opt-in (`iceberg_test.go TestIRT14CatalogueRebuildsFromTransitions`).

### 2.5 Wire-grade export (DR-5)

`Catalogue.ExportWireGrade()` renders the catalogue as canonical JSON: identity-sorted entries, fixed struct-field key order, deterministic transition arrays — byte-stable across invocations and expressible across the Chorais↔Lattice boundary without Go-runtime assumptions (OSSD-PD-2; SCD-PD-4). Live export byte counts are carried as DR-5 readiness evidence (`readiness.go`).

## 3. Doctrine conformance

- IPD-PD-1 (Iceberg stewardship DEFINED): the catalogue is the stewardship's memory of record.
- IPD-PD-2 (taxonomy accepted): classes and profiles are consumed, not redefined — `taxonomy.go` cites IPD-D1 and admits no kind outside the accepted profile map.
- IPD-PD-3 (trigger hierarchy accepted): transitions record the precedence winner exactly as `ResolveTriggers` resolved it (IR-D2).
- "Nothing is deleted" (IPD-D3 §3): the catalogue has no delete, no eviction and no elision path; transitions accumulate; PL-0 is a posture, not a purge.
- AG-4 / explicit non-goals: no listeners, no service processes, no transport; the catalogue is an in-process library type with a wire-grade export function.

## 4. Evidence

`internal/iceberg/catalogue.go`; `internal/iceberg/service.go`; `internal/iceberg/taxonomy.go`; tests `TestIRT1PreservationClassificationCompleteness`, `TestIRT14CatalogueRebuildsFromTransitions`, `TestIRT32CatalogueCapturesTriggerResolutionLineage`, `TestIRT13CorruptionDisclosedNotReconstructed` (digest anchoring), `TestIRT15ReadinessReport` (DR-5 export evidence). `go build ./...`, `go vet ./internal/iceberg/...`, `go test ./internal/iceberg/...` — clean.

## 5. Determination

The Preservation Catalogue is **REALISED**: every IR-1 required tracking dimension (class, policy level, trigger, transition history, rehydration entitlements, replay obligations) is carried per artefact; admission, recording and reconstruction are fail-closed; the full trigger-resolution lineage is preserved without information loss; and the catalogue exports at the wire-grade boundary for future WS-I consumption. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
