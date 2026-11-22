# ECOS-F:P-01
# D-3 Register-to-Capability Mapping

## Status

Deliverable of ECOS-F:P-01. Planning record; creates no authority.

## Method

Every Register Revision 6 class is mapped to its owning capability family
(D-1 classification) and realisation state. Realisation state is repository
truth (ECOS-F:3:7 crosswalk pattern, re-verified by the repository-truth pass
of this work unit):

```text
REALISED    executable types + validation + persistence + tests exist
UNREALISED  complete ratified field-level contract exists (register data);
            no Go types, validators, persistence mappings or tests
DETERMINED  explicit no-derivation determination (FABRIC-FF-A, ADR-0142 D-8)
```

## Register Population (43 classes)

### F-A Knowledge (realisation prerequisite for all knowledge engines)

| Class | Staging Ref | Capability Family | State |
|---|---|---|---|
| FA-ASSERTION | — | C-02 Records; C-07 (status fields) | **REALISED** (`internal/contract/gen`, `internal/assertion`, 11-fixture corpus) |
| FA-RELATIONSHIP | CCR-STAGE-1 | C-06 Relationships | UNREALISED |
| FA-RELATIONSHIP-AGGREGATE | CCR-STAGE-2 | C-06 Relationships | UNREALISED |
| FA-COLLECTION | CCR-STAGE-3 | C-08 Registry / C-14 | UNREALISED |
| FA-PERSPECTIVE | CCR-STAGE-4 | C-08 Registry / C-18 | UNREALISED |
| FA-LENS | CCR-STAGE-5 | C-08 Registry / C-18 | UNREALISED |
| FA-ENGRAM | CCR-STAGE-6 | C-14 Knowledge / C-18 | UNREALISED |
| FA-UNDERSTANDING-EVENT | CCR-STAGE-7 | C-18 Understanding | UNREALISED |

### F-B Governance, Trust, Bridge

| Class | Staging Ref | Capability Family | State |
|---|---|---|---|
| FB-GOVERNANCE-RECORDS | CCR-STAGE-8 | C-21 Governance | UNREALISED |
| FB-TRUST-POSTURE-RECORD | CCR-STAGE-9 | C-21 Trust | UNREALISED |
| FB-ALIGNMENT-RECORD | CCR-STAGE-10 | C-21 Trust | UNREALISED |
| FB-TRUST-EVENT-RECORDS | CCR-STAGE-11 | C-21 Trust | UNREALISED |
| FB-BRIDGE-LATTICE-AGREEMENT | CCR-STAGE-12 | C-22 Bridge | UNREALISED |
| FB-BRIDGE-PER-LEG-POSTURE-RECORDS | CCR-STAGE-13 | C-22 Bridge | UNREALISED |
| FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | CCR-STAGE-14 | C-22 Bridge | UNREALISED |

### F-C Lifecycle & Preservation

| Class | Staging Ref | Capability Family | State |
|---|---|---|---|
| FC-LIFECYCLE-STATE-RECORDS | CCR-STAGE-15 | C-20 Lifecycle | UNREALISED |
| FC-DARK-TIER-DELETION-RECORDS | CCR-STAGE-16 | C-20 / C-12 | UNREALISED |
| FC-SNAPSHOT-MANIFEST | CCR-STAGE-17 | C-12 Recovery [runtime paused: ADR-0137] | UNREALISED |
| FC-SNAPSHOT-LAYER-RECORDS | CCR-STAGE-18 | C-12 [paused: ADR-0137] | UNREALISED |
| FC-VERIFICATION-GATE-RECORDS | CCR-STAGE-19 | C-12 / C-25 | UNREALISED |
| FC-RECOVERY-OUTCOME-RECORDS | CCR-STAGE-20 | C-12 [paused: ADR-0137] | UNREALISED |
| FC-REHYDRATION-RECORDS | CCR-STAGE-21 | C-12 [paused: ADR-0137] | UNREALISED |
| FC-DRIFT-OBSERVATION-RECORDS | CCR-STAGE-22 | C-12 / C-14 health | UNREALISED |
| FC-RETENTION-ENFORCEMENT-RECORDS | CCR-STAGE-23 | C-12 / C-20 | UNREALISED |

### F-D Discovery & Exchange

| Class | Staging Ref | Capability Family | State |
|---|---|---|---|
| FD-DISCOVERY-RESULT-RECORDS | CCR-STAGE-24 | C-16 Discovery | UNREALISED |
| FD-DISCOVERY-CONTEXT-RECORDS | CCR-STAGE-25 | C-16 | UNREALISED |
| FD-RANKING-SELECTION-RECORDS | CCR-STAGE-26 | C-16 | UNREALISED |
| FD-DISTRIBUTED-DISCOVERY-RECORDS | CCR-STAGE-27 | C-16 / C-13 | UNREALISED |
| FD-EXCHANGE-RECORDS | CCR-STAGE-28 | C-22 Exchange | UNREALISED |
| FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | CCR-STAGE-29 | C-15 / C-13 | UNREALISED |

### F-E Observation & Health

| Class | Staging Ref | Capability Family | State |
|---|---|---|---|
| FE-ANALYTICS-OBSERVATION-RECORDS | CCR-STAGE-30 | C-16 analytics | UNREALISED |
| FE-AGGREGATE-OBSERVATION-RECORDS | CCR-STAGE-31 | C-16 / C-14 health | UNREALISED |
| FE-HEALTH-RECORDS | CCR-STAGE-32 | C-14 health / C-21 | UNREALISED |

### F-F Evolution, Maturity & Dissonance

| Class | Staging Ref | Capability Family | State |
|---|---|---|---|
| FF-EVOLUTION-STATE | CCR-STAGE-33 | C-14 evolution | UNREALISED |
| FF-EVOLUTION-EVIDENCE | CCR-STAGE-34 | C-14 / C-04 | UNREALISED |
| FF-EVOLUTION-CANDIDATE | CCR-STAGE-35 | C-14 | UNREALISED |
| FF-MATURITY-EVIDENCE | CCR-STAGE-36 | C-18 maturity [gated: G-2 record-status grant] | UNREALISED |
| FF-MATURITY-CANDIDATE | CCR-STAGE-37 | C-18 [gated: G-2] | UNREALISED |
| FF-DISSONANCE-EVIDENCE | CCR-STAGE-38 | C-18 | UNREALISED |
| FF-DISSONANCE-CANDIDATE | CCR-STAGE-39 | C-18 [gated: G-2] | UNREALISED |

### FABRIC

| Class | Staging Ref | Capability Family | State |
|---|---|---|---|
| FABRIC-FF-A (Fabric Identity) | CCR-STAGE-40 | C-13 | **DETERMINED** — No-Derivation-Owed (ADR-0142 D-8); nothing owed |
| FABRIC-FF-B (Capability Advertisement) | CCR-STAGE-41 | C-13 | UNREALISED |
| FABRIC-FF-C (Membership Record) | CCR-STAGE-42 | C-13 | UNREALISED |

## Distribution

```text
REALISED     1  (FA-ASSERTION)
UNREALISED  41  (contracts complete; generation: deferred per class)
DETERMINED   1  (FABRIC-FF-A)
TOTAL       43
```

## Bridge to System Behaviour (per commission D-3)

The mapping above bridges the architectural register to system behaviour as
follows. For each unrealised class, the register supplies the complete
contract (fields, invariants, enumerations, typed references — 411 fields and
255 invariants register-wide) but the capability exists only as:

```text
schema-only          register YAML + generated documentation
documentation-only   generated class docs, crosswalk, manifest
```

No unrealised class possesses executable types, executable behaviour,
persistence mappings or tests. Platform-level capabilities that DO exist
(Store seam, three providers, harness, certify, restart, registergen,
identity validation, layer-1 validation) are recorded in D-1 as implemented
and are the substrate upon which class realisation composes.

Partially-realised capabilities (specification exists, behaviour does not):
Query contract (IA-04 — full spec, no engine), Core error model (ET-1/ET-2
implemented at the seam only), Concurrency contract (PSU-002 — preferred
model recorded, no implementation), Governance execution model (ADR-0141 —
form ratified, no runtime).

## End Of D-3
