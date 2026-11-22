# ECOS-F:4:1 — D-3 Register-to-Type Crosswalk Update

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Update to the ECOS-F:3:7 Register-to-Type Crosswalk for the register population affected by ECOS-F:4:1. Register Revision 7 is the authoritative revision; the seven FA cohort classes move from *Architectural / Derived Only* to *Realised*. The crosswalk below covers the full 43-class population at Revision 7 — realised classes are mapped in full; unrealised classes retain their recorded ECOS-F:3:7 state without restatement of their derivation detail.

## 2. Realised Population (Register Revision 7)

| Register item | Architectural state | Code representation | File(s) | Status |
|---------------|--------------------|--------------------|---------|--------|
| FA-ASSERTION | Accepted | Struct `Assertion` + registry entry + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/assertion-*.yaml`, `negative-*.yaml` | Realised (pre-existing; struct/entry byte-identical to Rev 6 baseline) |
| FA-RELATIONSHIP (CCR-STAGE-1) | Accepted | Struct `Relationship` + field contracts (16) + typed references + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fa-relationship-*.yaml` | Realised |
| FA-RELATIONSHIP-AGGREGATE (CCR-STAGE-2) | Accepted | Struct `RelationshipAggregate` + field contracts (6) + typed refs + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fa-relationship-aggregate-*.yaml` | Realised |
| FA-COLLECTION (CCR-STAGE-3) | Accepted | Struct `Collection` + field contracts (13) + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fa-collection-*.yaml` | Realised |
| FA-PERSPECTIVE (CCR-STAGE-4) | Accepted | Struct `Perspective` + field contracts (9) + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fa-perspective-*.yaml` | Realised |
| FA-LENS (CCR-STAGE-5) | Accepted | Struct `Lens` + field contracts (10) + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fa-lens-*.yaml` | Realised |
| FA-ENGRAM (CCR-STAGE-6) | Accepted | Struct `Engram` + field contracts (20) + typed refs + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fa-engram-*.yaml` | Realised |
| FA-UNDERSTANDING-EVENT (CCR-STAGE-7) | Accepted | Struct `UnderstandingEvent` + field contracts (19) + typed refs + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fa-understanding-event-*.yaml` | Realised |

Generated crosswalk corroboration: `docs/contracts/generated/crosswalk.md` records all eight FA classes with `generation: active` and staging refs; `docs/contracts/generated/manifest.md` records eight classes field-level implemented.

## 3. Unrealised Population (Unchanged from ECOS-F:3:7)

The remaining 35 register classes retain their ECOS-F:3:7 realisation state. None was modified by this work unit:

| Register items | Realisation state |
|----------------|-------------------|
| F-B governance/trust/bridge classes (CCR-STAGE-8..14, 7 classes) | Architectural only — derivation recorded; generation deferred |
| F-C lifecycle/preservation classes (CCR-STAGE-15..23, 9 classes) | Architectural only — derivation recorded; generation deferred |
| F-D discovery/exchange classes (CCR-STAGE-24..29, 6 classes) | Architectural only — derivation recorded; generation deferred |
| F-E observation/health classes (CCR-STAGE-30..32, 3 classes) | Architectural only — derivation recorded; generation deferred |
| F-F evolution/maturity/dissonance classes (CCR-STAGE-33..39, 7 classes) | Architectural only — derivation recorded; generation deferred |
| FABRIC-FF-A | Determined-no-derivation — generation guard active (4:0); verified absent |
| FABRIC-FF-B, FABRIC-FF-C | Architectural only — derivation recorded; generation deferred |

Distribution at Register Revision 7: **8 implemented · 34 derived · 1 determined · 0 staged · 43 total**.

## 4. Crosswalk-Adjacent Evidence

- Crosswalk and manifest are generator outputs; both regenerated and certification-verified (`INDEX: 81 entries — PASS — no orphans`; `REGENERATION: PASS — diff empty`).
- No crosswalk entry was hand-edited; label discipline (FABRIC- qualified forms on machine surfaces) is maintained.
- Certification register-linkage check confirms all 43 declared classes against Register Revision 7.

## 5. Boundary Statement

Realisation claims in §2 are limited to generated contract types, field/invariant mappings, fixtures, and validation surfaces. Runtime semantics, behaviour execution, discovery, and understanding capabilities are excluded by charter scope and remain unrealised — consistent with the ECOS-F:3:7 finding that architectural completion and implementation realisation are distinct concerns.
