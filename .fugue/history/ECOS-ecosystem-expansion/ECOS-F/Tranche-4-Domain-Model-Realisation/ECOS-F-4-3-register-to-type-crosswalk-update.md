# ECOS-F:4:3 — D-3 Register-to-Type Crosswalk Update

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Update to the ECOS-F:3:7 / ECOS-F:4:1 / ECOS-F:4:2 Register-to-Type Crosswalk for the register population affected by ECOS-F:4:3. Register Revision 9 is the authoritative revision; the seven FB cohort classes and two FABRIC classes move from *Architectural / Derived Only* to *Realised*. This crosswalk covers the full 43-class population at Revision 9.

## 2. Realised Population (Register Revision 9)

| Register item | Architectural state | Code representation | File(s) | Status |
|---------------|--------------------|--------------------|---------|--------|
| FB-GOVERNANCE-RECORDS (CCR-STAGE-8) | Accepted | Struct `GovernanceRecords` + 9 field contracts + 4 closed enums (authority class, governing instrument, roles, audit tier) + Sequence[ClosedEnumValue] + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fb-governance-records-*.yaml` | Realised |
| FB-TRUST-POSTURE-RECORD (CCR-STAGE-9) | Accepted | Struct `TrustPostureRecord` + 9 field contracts + 2 closed enums (trust level, posture status) + ConfidenceValue + validator + fixtures | same; `fb-trust-posture-record-*.yaml` | Realised |
| FB-ALIGNMENT-RECORD (CCR-STAGE-10) | Accepted | Struct `AlignmentRecord` + 9 field contracts + 3 closed enums + Sequence[Identifier] + validator + fixtures | same; `fb-alignment-record-*.yaml` | Realised |
| FB-TRUST-EVENT-RECORDS (CCR-STAGE-11) | Accepted | Struct `TrustEventRecords` + 8 field contracts + closed Event Class enum + typed ref (Subject Posture → FB-TRUST-POSTURE-RECORD) + validator + fixtures | same; `fb-trust-event-records-*.yaml` | Realised |
| FB-BRIDGE-LATTICE-AGREEMENT (CCR-STAGE-12) | Accepted | Struct `BridgeLatticeAgreement` + 8 field contracts + closed ownership/status enums + Sequence[Identifier] + validator + fixtures | same; `fb-bridge-lattice-agreement-*.yaml` | Realised |
| FB-BRIDGE-PER-LEG-POSTURE-RECORDS (CCR-STAGE-13) | Accepted | Struct `BridgePerLegPostureRecords` + 9 field contracts + 3 typed refs (Leg Alignment → FB-ALIGNMENT-RECORD; Leg Trust Posture → FB-TRUST-POSTURE-RECORD; Leg Agreement Anchor → FB-BRIDGE-LATTICE-AGREEMENT) + validator + fixtures | same; `fb-bridge-per-leg-posture-records-*.yaml` | Realised |
| FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS (CCR-STAGE-14) | Accepted | Struct `BridgeGovernanceAndLifecycleRecords` + 8 field contracts + closed Lifecycle Stage enum + typed ref set (Per-Leg Event Reference → FB-TRUST-EVENT-RECORDS) + validator + fixtures | same; `fb-bridge-governance-and-lifecycle-records-*.yaml` | Realised |
| FABRIC-FF-B (CCR-STAGE-41) | Accepted | Struct `FFB` + 7 field contracts + capability/advertisement enums + Sequence[ClosedEnumValue] + validator + fixtures; identity `Advertisement Id` | same; `fabric-ff-b-*.yaml` | Realised |
| FABRIC-FF-C (CCR-STAGE-42) | Accepted | Struct `FFC` + 7 field contracts + seven-state membership enum + typed ref (Advertisement Reference → FABRIC-FF-B) + validator + fixtures; identity `Membership Record Id` | same; `fabric-ff-c-*.yaml` | Realised |

Together with the FA population realised in ECOS-F:4:1 (FA-ASSERTION + CCR-STAGE-1..7) and the FC population realised in ECOS-F:4:2 (CCR-STAGE-15..23), the realised register population is now **26 classes**.

Generated crosswalk corroboration: `docs/contracts/generated/crosswalk.md` records all 26 realised classes with `generation: active` and staging refs; `docs/contracts/generated/manifest.md` records 26 classes field-level implemented. Certification INDEX gate: 235 entries, complete, no orphans.

## 3. Unrealised Population (Unchanged from ECOS-F:3:7)

The remaining 17 register classes retain their recorded realisation state. None was modified by this work unit:

| Register items | Realisation state |
|----------------|-------------------|
| F-D discovery/exchange classes (CCR-STAGE-24..29, 6 classes) | Architectural only — generation deferred (ECOS-F:4:4 scope) |
| F-E observation/health classes (CCR-STAGE-30..32, 3 classes) | Architectural only — generation deferred (ECOS-F:4:4 scope) |
| F-F evolution/maturity/dissonance classes (CCR-STAGE-33..39, 7 classes) | Architectural only — generation deferred (ECOS-F:4:5 scope) |
| FABRIC-FF-A (CCR-STAGE-40) | Determined-no-derivation — generation guard active; verified absent from all generation surfaces |

Distribution at Register Revision 9: **26 implemented · 16 derived · 1 determined · 0 staged · 43 total**.

### Reconciliation note (OBS-4:3-E)

The ECOS-F:4:2 acceptance act recorded the post-4:2 distribution as "17 implemented · 26 derived · 1 determined" (total 44, which does not reconcile). Repository truth at Revision 8 records **25 derived**: the pre-execution generator header states `17 class(es) field-level implemented; 25 class(es) field-level derived; 1 class(es) determined`, and the baseline crosswalk records `Total derived classes: 25`. The ECOS-F:4:2 act's "26" was a transcription slip (26 was the unrealised count: 25 derived + 1 determined). Register truth governs; the historical act is not mutated.

## 4. Crosswalk-Adjacent Evidence

- Crosswalk and manifest are generator outputs; both regenerated and certification-verified (`INDEX: 235 entries — PASS — no orphans`; `REGENERATION: PASS — diff empty`).
- Crosswalk reduced 94 → 85 lines: the nine promoted classes left the deferred listing; 26 active rows remain.
- Qualified-label discipline maintained; no crosswalk entry hand-edited; FABRIC rows use qualified `FABRIC-FF-B` / `FABRIC-FF-C` identifiers with FF-A recorded as determined-no-derivation.
- Register-linkage check confirms all 43 declared classes against Register Revision 9.

## 5. Boundary Statement

Realisation claims cover generated contract types, field/invariant mappings, fixtures and validation surfaces only. Runtime governance behaviour (authority-act evaluation, trust assessment, alignment negotiation, bridge lifecycle operation) and mesh/federation behaviour (capability advertisement, membership operation) remain excluded by charter scope and standing pauses (TA-01 D-7 governance-runtime and mesh/federation exclusions) — the realised records *observe and record*; they do not act. This distinction is preserved in the generated artefacts themselves.
