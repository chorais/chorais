# ECOS-F:4:3 — D-7 Repository Truth Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Non-sampled repository-truth inspection for ECOS-F:4:3. Repository state supersedes assumptions, plans, comments and architectural expectations throughout.

## 2. Inspection Scope

Full repository inspection — all Go packages, contracts, generated artefacts, fixtures and command surfaces. No selective sampling. Packages inspected: `cmd/{lattice,registergen,certify,conformance,restartcheck}`, `internal/{registergen,contract/gen,contract,assertion,certify,harness,identity,restart,store,store/fs,store/sqlite,store/postgres}`, `tests/`, `contracts/`, `docs/contracts/generated/`, `tests/fixtures/generated/`.

## 3. Implementation Truth

### 3.1 Implemented (generated, executable)

All 26 realised classes (8 FA + 7 FB + 9 FC + 2 FABRIC) have executable generated representations:

- **FB types**: `GovernanceRecords`, `TrustPostureRecord`, `AlignmentRecord`, `TrustEventRecords`, `BridgeLatticeAgreement`, `BridgePerLegPostureRecords`, `BridgeGovernanceAndLifecycleRecords` in `internal/contract/gen/latticecontracts_gen.go` (1187 lines).
- **FABRIC types**: `FFB`, `FFC` — first FABRIC machine surfaces, qualified-label discipline throughout (D-FAB-1..3).
- **Field fidelity**: 74/74 cohort field contracts generated (FB 60: 9/9/9/8/8/9/8; FABRIC 14: 7/7); per-class counts identical between register YAML and generated contract entries, verified independently.
- **Invariant fidelity**: 59/59 cohort invariants recorded per class (FB 45: 6/6/6/6/7/7/7; FABRIC 14: 6/8); invariant-bearing behaviour exercised through the negative fixture population (enum membership, reference typing, cardinality, requiredness, unknown-field, version, YAML profile, malformed value).
- **Typed references**: 6/6 cohort typed-reference fields with targets resolved and enforced — the first FABRIC typed target (FF-C → FABRIC-FF-B), the first intra-FB reference web (five references) and the first reference set targeting a record-set class (Per-Leg Event Reference → FB-TRUST-EVENT-RECORDS).
- **Identities**: register-driven identity extraction (OBS-4:3-A) — FB `Id`; FF-B `Advertisement Id`; FF-C `Membership Record Id`.
- **Persistence**: SD-1 restart validation PASS on filesystem and sqlite providers, 26/26 positives byte-identical and contract-valid post-restart; provider equivalence PASS.

### 3.2 Generator truth (disclosed corrections)

Two generator source changes were made in this work unit, both corrective and disclosed:

1. `internal/registergen/model.go` + `generate.go` — register-driven identity extraction (`RecordIdentityField` consumes register IR-1 identity notes first, falls back to unique-`Identifier` scan; `IdentityField` emitted per registry entry). Mirrors the corrective pattern accepted at OBS-4:1-A. No new store capability, no architectural boundary crossed.
2. `internal/registergen/generate.go` — enum-anchor scoping (`fixtureAnchorsFor` requires scalar-shaped fields; Sequence-of-ClosedEnumValue no longer anchors), correcting FF-B's enum-negative classification from E-CARDINALITY to E-ENUM-MEMBERSHIP (OBS-4:3-B). Verified byte-neutral for all other classes.

**No provider code was modified in this work unit.** No store, harness, restart or certify source change.

### 3.3 Unrealised (by recorded posture, not by omission)

The remaining 16 derived classes (FD 6, FE 3, FF 7) retain their ECOS-F:3:7 state, carried forward unchanged. FABRIC-FF-A remains determined-no-derivation with an active generation guard.

## 4. FABRIC-FF-A Absence Proof

Search across every generation surface — `internal/contract/gen/latticecontracts_gen.go`, `tests/fixtures/generated/`, `internal/store/`, `internal/harness/`, `internal/certify/`, `cmd/` — for `FF-A` / `FFA` machine-surface identifiers: **zero hits in any generation surface**. FF-A appears only in crosswalk/manifest register-status rows (determined-no-derivation / deferred) and in ADR-verbatim provenance prose — the correct CC-4/IC2-1 discipline. The FF-A no-generation guard test in `internal/registergen/generate_test.go` (established at ECOS-F:4:0) was exercised unchanged against the realised FABRIC population and passes. FABRIC-FF-A cannot generate through any generation path.

Qualified-label corroboration: zero unqualified `FF-B`/`FF-C` machine-surface identifiers in generated code or fixtures; unqualified `FF-A`/`FF-C` forms appear only in ADR-verbatim provenance prose, per the ratified IC2-1 qualified-label discipline.

## 5. Documentation-Only Findings

| Item | State | Rationale |
|------|-------|-----------|
| 16 non-realised class derivations | Documentation/derivation records only | Deferred by recorded posture (ECOS-F:3:7; charter cohort sequencing) |
| `fb-governance-trust-bridge.yaml` family header ("Generation: all classes deferred…") | Stale | Historical ECOS-F:3:4 provenance prose; intentionally not mutated (AC-37 discipline). Recorded — OBS-4:3-D, destination: derivation-authority review |
| `post-ratification-fabric.yaml` family header ("Generation: all classes deferred — federation and mesh operation are standing pauses (TA-01 D-7)") | Stale | Same provenance posture; not mutated. Recorded — OBS-4:3-D |
| Runtime governance/trust/bridge/FABRIC behaviour | Not implemented | Charter exclusions; TA-01 D-7 standing pauses preserved in the generated records themselves (they observe and record; they never act) |

No realised FB/FABRIC class is documentation-only. No FB/FABRIC derivation was substituted for implementation.

## 6. Shadow Implementation Search

Search across `internal/` and `cmd/` for TODO / FIXME / XXX / stub / placeholder / "not implemented" / "unimplemented" markers: **4 comment-level hits, all benign and identical to the ECOS-F:4:1/4:2 finding** (`generate.go` template-placeholder comment; `assertion/path.go` fixture-identity comment; `store/fs/fs.go` declared-false capability posture; `cmd/lattice/main.go` entry-point placeholder). No executable stub logic, no synthetic repositories, no compatibility layers, no hidden omissions. No new hits introduced by this work unit.

## 7. Gap Identification (Explicit)

Silence is not implementation. Explicit gaps:

1. **Runtime governance/trust/bridge/mesh semantics** — the records observe and record (TA-01 D-7 exclusions); authority-act evaluation, trust assessment, alignment negotiation, bridge lifecycle operation, capability advertisement and membership operation remain ECOS-F:5+ scope.
2. **Element-enum membership for Sequence-of-ClosedEnumValue** — layer-1 validation does not enforce enum membership on individual Sequence elements (Governance Roles, FF-B Advertised Capabilities); recorded as OBS-4:3-C, destination ECOS-F:5.
3. **TemporalInstant format enforcement** — bare shape check only (deferred to ECOS-F:5, ADR-0140 D-5 layer-1 scope; carried from 4:1).
4. **sqlite `Open()` parent-directory prerequisite** — cosmetic; recorded (carried from 4:1).
5. **16 derived + 1 determined classes** — unrealised per recorded posture; realisation belongs to ECOS-F:4:4..4:5 under separate commissions.

## 8. Repository Truth Statement

Every implementation claim is linked to a repository location; every test claim was executed this session with outputs captured. Register Revision 9, the generated engine, fixtures, crosswalk and manifest are mutually consistent (certification INDEX/REGENERATION/DRIFT PASS). The complete source-change surface is: three register YAML files, two generator source files (both disclosed corrections), and generator output verified empty-diff — everything else unchanged.
