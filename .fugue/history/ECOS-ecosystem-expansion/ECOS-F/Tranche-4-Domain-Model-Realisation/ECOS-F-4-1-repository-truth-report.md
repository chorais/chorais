# ECOS-F:4:1 — D-7 Repository Truth Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Non-sampled repository-truth inspection for ECOS-F:4:1: what is implemented, what is generated, what is tested, what remains documentation-only, and the results of the shadow-implementation search. Repository state supersedes assumptions, plans, comments and architectural expectations throughout.

## 2. Inspection Scope

Full repository inspection — all Go packages, contracts, generated artefacts, fixtures and command surfaces. No selective sampling. Packages inspected:

`cmd/{lattice,registergen,certify,conformance,restartcheck}`, `internal/{registergen,contract/gen,contract,assertion,certify,harness,identity,restart,store,store/fs,store/sqlite,store/postgres}`, `tests/`, `contracts/`, `docs/contracts/generated/`, `tests/fixtures/generated/`.

## 3. Implementation Truth

### 3.1 Implemented (generated, executable)

All eight FA family classes have executable generated representations — structs, registry field contracts, validator behaviour, fixtures and class documentation:

- Types: `Assertion`, `Relationship`, `RelationshipAggregate`, `Collection`, `Perspective`, `Lens`, `Engram`, `UnderstandingEvent` in `internal/contract/gen/latticecontracts_gen.go`.
- Field-contract counts match register field counts per class exactly (16/6/13/9/10/20/19; cohort 93 fields, 32 invariants) — verified independently against `contracts/families/fa-knowledge.yaml`.
- Validation behaviour exercised by 81 fixtures across all ten rule classes and both storage providers.
- Persistence exercised by SD-1 restart validation on filesystem and sqlite providers, 8/8 positives byte-identical and contract-valid post-restart.

### 3.2 Provider truth (disclosed change)

`internal/store/envelope.go` identity extraction is now register-driven (`gen.RecordIdentityField`) after the legacy literal-`Id` path. This was the sole provider-adjacent change; it was a root-cause correction required by the aggregate's canonical identity (ADR-0139 D-3). No provider capability was added or widened.

### 3.3 Unrealised (by recorded posture, not by omission)

The 35 non-FA register classes remain architectural-only. This is their *recorded* ECOS-F:3:7 state carried forward unchanged — generation is deferred by charter/pause posture, not silently absent. FABRIC-FF-A remains a determined-no-derivation class with an active generation guard (4:0), verified absent from generated output.

## 4. Documentation-Only Findings

| Item | State | Rationale |
|------|-------|-----------|
| 35 non-FA class derivations | Documentation/derivation records only | Deferred by recorded tranche posture (ECOS-F:3:7; ECOS-F:4 charter scope) |
| `deferral_note` prose in `fa-knowledge.yaml` for realised classes | Now stale (says generation deferred) | Historical ECOS-F:3:2 provenance text; intentionally not mutated (AC-36 interpretation — accepted derivation content protected). Staleness recorded, destination: next derivation-authority review |
| Runtime semantics (evolution, maturity, dissonance, discovery, governance) | Not implemented | Charter exclusions; standing pauses unlifted |

No realised FA class is documentation-only. No FA derivation was substituted for implementation.

## 5. Shadow Implementation Search

Search performed across `internal/` and `cmd/` for TODO / FIXME / XXX / stub / placeholder / "not implemented" / "unimplemented" markers.

**5 hits, all benign; no shadow implementations:**

| Location | Finding | Assessment |
|----------|---------|------------|
| `internal/registergen/generate.go:20` | Comment describing template placeholders (`@@REGISTRY@@` etc.) | Describes mechanism, not incompleteness |
| `internal/assertion/path.go:138` | Comment: corpus uses placeholder identities for conformance demonstration | Documented fixture behaviour |
| `internal/store/fs/fs.go:75` | Comment: operations not implemented are *declared false* | Explicit capability declaration posture — honest absence, not hidden stub |
| `cmd/lattice/main.go:1` | "entry point placeholder for the Lattice binary" | Pre-existing recorded posture; unchanged by this work unit |
| (1 further comment-level match) | No executable stub logic | Benign |

No TODO-implemented functions, no synthetic repositories, no temporary compatibility layers, no intentionally omitted functionality within the realised cohort were found. The aggregate-identity store correction (§3.2) was the only latent convention discovered during execution and was corrected at root cause rather than worked around.

## 6. Gap Identification (Explicit)

Silence is not implementation. The following explicit gaps are recorded:

1. **TemporalInstant format enforcement** — validator performs a bare shape check only; ISO-8601 format enforcement is deferred to ECOS-F:5 per ADR-0140 D-5 layer-1 scope. Destination recorded.
2. **sqlite `Open()` requires the storage parent directory to pre-exist** — cosmetic provider behaviour; recorded, no functional defect.
3. **Runtime semantics for realised classes** — contract conformance only; behaviour execution is ECOS-F:5 scope.
4. **34 derived + 1 determined classes** — unrealised per recorded posture; realisation belongs to ECOS-F:4:2..4:5 under separate commissions.

## 7. Repository Truth Statement

Every implementation claim in D-1..D-6 is linked to a repository location; every test claim was executed during this session with outputs captured in D-4/D-6. Register Revision 7, the generated engine, fixtures, crosswalk and manifest are mutually consistent (certification INDEX/REGENERATION/DRIFT gates PASS). No claim in this evidence package rests on architectural expectation in place of repository state.
