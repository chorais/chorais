# ECOS-F:4:3 — D-1 FB + FABRIC Cohort Realisation Report

## Status

Submitted for Authority Acceptance Review.

## 1. Commission

ECOS-F:4:3 FB + FABRIC Cohort Realisation was commissioned under ECOS-F:4 Domain Model Realisation (OPEN), following acceptance and closure of ECOS-F:4:0, ECOS-F:4:1 and ECOS-F:4:2.

Purpose: realise the FB family (CCR-STAGE-8..14, Governance, Trust & Bridge) and the two authorised derivable FABRIC classes (CCR-STAGE-41 FABRIC-FF-B, CCR-STAGE-42 FABRIC-FF-C) as executable artefacts, preserving the ratified FABRIC naming determinations (D-FAB-1..5), qualified-label discipline, register fidelity, repository truth and certification posture. CCR-STAGE-40 (FABRIC-FF-A) is determined-no-derivation, excluded from realisation and generation-prohibited.

This work unit constitutes the first practical verification of qualified-label discipline, FABRIC identifier generation, FF-A exclusion enforcement and FABRIC typed-target generation pathways.

## 2. Executive Summary

All nine commissioned classes (7 FB + 2 FABRIC) are realised as generated Go types with validator surfaces, fixtures, tests, crosswalk entries, manifest entries and class documentation pages. The register advanced from Revision 8 to Revision 9. The full gate battery passed:

| Gate | Result |
|------|--------|
| Build | PASS |
| Vet | PASS |
| Tests (all packages) | PASS |
| Regeneration verification (empty diff) | PASS |
| Determinism double-run (byte-identical) | PASS |
| Certification (full battery, 235 fixtures) | PASS |
| SD-1 restart — filesystem provider (two-phase, separate processes) | PASS |
| SD-1 restart — sqlite provider (two-phase, separate processes) | PASS |
| Provider equivalence (filesystem ↔ sqlite) | PASS — agree |

Unlike ECOS-F:4:2, this work unit required **two generator corrections** (both disclosed as observations and detailed in §8): register-driven identity extraction (OBS-4:3-A) and enum-anchor scoping for Sequence-of-ClosedEnumValue fields (OBS-4:3-B). Both were byte-neutral for every previously realised class apart from mandated identity-line emission and one FF-B fixture rule reclassification. No engine, store or test-source modification was required.

FABRIC governance outcomes: qualified-label discipline holds on all machine surfaces; FABRIC-FF-A is absent from every generation surface (verified by repository search, D-7 §4); FF-A exclusion is actively tested (`generate_test.go`); no rename occurred; the two derivable FABRIC classes generated with valid qualified identifiers.

## 3. Independent Surface Verification

The commission recorded FB: 7 classes / 74 fields / 59 invariants; FABRIC: 2 derivable classes; combined: 9 executable classes / 74+ fields / 59+ invariants. Independent verification against `contracts/families/fb-governance-trust-bridge.yaml` and `contracts/families/post-ratification-fabric.yaml`:

| Class | Staging ref | Owning ADR | Fields | Invariants |
|-------|-------------|------------|--------|------------|
| FB-GOVERNANCE-RECORDS | CCR-STAGE-8 | ADR-0124 (Governance) | 9 | 6 |
| FB-TRUST-POSTURE-RECORD | CCR-STAGE-9 | ADR-0134 | 9 | 6 |
| FB-ALIGNMENT-RECORD | CCR-STAGE-10 | ADR-0134 | 9 | 6 |
| FB-TRUST-EVENT-RECORDS | CCR-STAGE-11 | ADR-0134 | 8 | 6 |
| FB-BRIDGE-LATTICE-AGREEMENT | CCR-STAGE-12 | ADR-0135 | 8 | 7 |
| FB-BRIDGE-PER-LEG-POSTURE-RECORDS | CCR-STAGE-13 | ADR-0135 | 9 | 7 |
| FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | CCR-STAGE-14 | ADR-0135 | 8 | 7 |
| FABRIC-FF-B | CCR-STAGE-41 | ADR-0142 (Capability Advertisement) | 7 | 6 |
| FABRIC-FF-C | CCR-STAGE-42 | ADR-0143 (Membership) | 7 | 8 |
| **FB total** | | | **60** | **45** |
| **FABRIC total** | | | **14** | **14** |
| **Combined cohort total** | | | **74** | **59** |

The commission's **combined** figures (74 fields / 59 invariants) are confirmed exactly. Reconciliation note: the commission's FB line recorded 74/59, which corresponds to the combined FB+FABRIC surface; FB alone verifies at 60/45. Register truth governs; no contradiction with the commission's combined statement arises.

## 4. Register Amendment

- `contracts/register.yaml`: revision advanced `8 → 9`; `supported_revisions: [1..9]`; revision-9 provenance comment added, recording the realisation of CCR-STAGE-8..14 and CCR-STAGE-41..42, that no derivation content changed, that CCR-STAGE-40 (FABRIC-FF-A) remains determined-no-derivation and generation-prohibited, and that revisions 1–8 remain supported.
- `contracts/families/fb-governance-trust-bridge.yaml`: seven FB classes promoted to `field-level-implemented` / `active`.
- `contracts/families/post-ratification-fabric.yaml`: FF-B and FF-C promoted to `field-level-implemented` / `active`. **FABRIC-FF-A was not touched** — verified by direct diff against the pre-execution baseline; its status, generation, determination text and guard remain exactly as recorded.
- Register distribution after amendment: **26 implemented · 16 derived · 1 determined · 0 staged** across **43 classes** (see OBS-4:3-E for the 25-vs-26 reconciliation of the ECOS-F:4:2 act's derived figure).
- No derivation content (fields, types, cardinalities, enums, value rules, invariants, determination text) was altered. Stale family-header prose left untouched (see execution record §AC-37, OBS-4:3-D).

## 5. Cohort Realisation Content

Generated (not hand-written), in `internal/contract/gen/latticecontracts_gen.go` (1187 lines):

- Seven FB Go contract types: `GovernanceRecords`, `TrustPostureRecord`, `AlignmentRecord`, `TrustEventRecords`, `BridgeLatticeAgreement`, `BridgePerLegPostureRecords`, `BridgeGovernanceAndLifecycleRecords`.
- Two FABRIC Go contract types with qualified identifiers: `FFB`, `FFC` (machine surfaces carry the qualified `FABRIC-FF-B` / `FABRIC-FF-C` class IDs throughout; D-FAB-2).
- Per-class registry entries: 74 field contracts with names, types, cardinality, requiredness, enum member sets and typed-reference targets — counts match the register exactly per class.
- Per-class identity fields, emitted register-driven (OBS-4:3-A): every FB class `Id`; FF-B `Advertisement Id`; FF-C `Membership Record Id` — the first register-marked non-`Id` identities in the realised population.
- Engine validator behaviour exercised through the full ten-rule taxonomy.

Field-type coverage exercised by this cohort: `Identifier`, `ConfidenceValue` (first — Trust Posture `Trust Confidence`), `RecordReference` (singular), `RecordReferenceSet`, `ClosedEnumValue` (13 closed enum fields across the cohort), `Sequence` with both `Identifier` elements (Parties, Party Estates) and `ClosedEnumValue` elements (Roles, Advertised Capabilities — first Sequence-of-ClosedEnumValue surfaces), `StructuredRecord`, `TemporalInstant`, `Metadata`. All cohort fields `required: true`; cardinalities `exactly-one`.

Closed enum members are transcribed verbatim from the register (e.g. the ADR-0124 authority-class six-member set, the ADR-0134 alignment-level four-member set, the ADR-0143 seven-state membership lifecycle, the ADR-0142 five-member capability set and two-state advertisement set).

## 6. Typed-Reference Realisation

Six typed-reference fields resolved and emitted as recorded:

| Field | Class | Typed targets | Form |
|-------|-------|---------------|------|
| Subject Posture | FB-TRUST-EVENT-RECORDS | FB-TRUST-POSTURE-RECORD | singular, exactly-one |
| Leg Alignment Record | FB-BRIDGE-PER-LEG-POSTURE-RECORDS | FB-ALIGNMENT-RECORD | singular, exactly-one |
| Leg Trust Posture Record | FB-BRIDGE-PER-LEG-POSTURE-RECORDS | FB-TRUST-POSTURE-RECORD | singular, exactly-one |
| Leg Agreement Anchor | FB-BRIDGE-PER-LEG-POSTURE-RECORDS | FB-BRIDGE-LATTICE-AGREEMENT | singular, exactly-one |
| Per-Leg Event Reference | FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | FB-TRUST-EVENT-RECORDS | set, exactly-one |
| Advertisement Reference | FABRIC-FF-C | FABRIC-FF-B | singular, exactly-one |

Firsts for the generator, all handled through the 4:0-hardened pathways: **first FABRIC typed target** (FF-C → FABRIC-FF-B, the register-recorded dependency ordering), **first intra-FB reference web** (five FB-internal references forming the trust/bridge record graph), and **first reference set targeting a record-set class** (Per-Leg Event Reference → FB-TRUST-EVENT-RECORDS).

## 7. Fixture Population

78 FB/FABRIC fixtures (9 accepted / 69 rejected) in `tests/fixtures/generated/`; corpus total 235 fixtures + index (235 entries, complete, no orphans).

| Class | Fixtures | Distinct negative kinds |
|-------|----------|-------------------------|
| FB-GOVERNANCE-RECORDS | 8 | unknown-field, missing-required, cardinality, enum-violation, malformed-value, yaml-profile-alias, version-violation |
| FB-TRUST-POSTURE-RECORD | 8 | as above |
| FB-ALIGNMENT-RECORD | 8 | as above |
| FB-TRUST-EVENT-RECORDS | 9 | above + ref-null (singular Subject Posture) |
| FB-BRIDGE-LATTICE-AGREEMENT | 8 | base 7 |
| FB-BRIDGE-PER-LEG-POSTURE-RECORDS | 9 | base 7 + ref-null (three singular references) |
| FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | 11 | base 7 + ref-untyped, ref-wrong-type, ref-embedding (set-form Per-Leg Event Reference) |
| FABRIC-FF-B | 8 | base 7 (enum anchored on Advertisement State — OBS-4:3-B) |
| FABRIC-FF-C | 9 | base 7 + ref-null (singular Advertisement Reference) |

The generator's reference-negative discipline held exactly: singular typed references produce `ref-null` negatives; reference sets produce `ref-untyped` / `ref-wrong-type` / `ref-embedding`. Qualified FABRIC fixtures carry `type: FABRIC-FF-B` / `type: FABRIC-FF-C` on machine surfaces only.

## 8. Scope-Relevant Corrections

Unlike ECOS-F:4:2 (zero corrections), this work unit required two generator corrections, both disclosed as observations with full detail in D-8 §7:

1. **OBS-4:3-A — Register-driven identity extraction.** Identity extraction became register-driven: register-marked identity fields (IR-1 notes) are consumed first, with a unique-`Identifier` fallback. `IdentityField` is emitted into every registry entry. Corrective in nature (mirrors OBS-4:1-A); required for FF-B/FF-C whose canonical identities are not `Id`. Side effect: the FA-ASSERTION registry entry gains `IdentityField: "Id"` and five FA classes gain `IdentityField: ""` — behaviour-neutral emission, disclosed.
2. **OBS-4:3-B — Enum-anchor scoping.** The fixture enum anchor previously could land on a Sequence-of-ClosedEnumValue field, classifying the FF-B enum negative as E-CARDINALITY. The anchor now requires scalar-shaped fields; FF-B anchors on `Advertisement State` and its negative correctly expects E-ENUM-MEMBERSHIP. Verified byte-neutral for all other classes.

Neither correction touched derivation evidence, register derivation content, store behaviour or engine semantics.

## 9. Acceptance Boundary Status

All strong acceptance criteria AC-1..AC-42 are reported satisfied; the evidence matrix E-1..E-21 is complete. Full dispositions are recorded in D-8 Execution Record. The completion statement is reported demonstrably true (D-8 §5).

## 10. Posture

- ECOS-F:4 remains OPEN. ECOS-F:4:3 is submitted, not self-accepted.
- ECOS-F:4:4..4:6 remain uncommissioned. Serial commissioning remains in force.
- All thirteen standing pauses remain unlifted. FABRIC determinations D-FAB-1..5 preserved unchanged.
- CP-1 and M-2 remain tranche-level targets; this work unit contributes toward both. Realised population: 26 implemented + 16 derived = 42 executable-track classes; FF-A determined and verified absent.
