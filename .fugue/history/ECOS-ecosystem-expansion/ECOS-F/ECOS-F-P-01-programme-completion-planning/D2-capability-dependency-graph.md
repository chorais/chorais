# ECOS-F:P-01
# D-2 Capability Dependency Graph

## Status

Deliverable of ECOS-F:P-01. Planning record; creates no authority.

## Basis

Family-level dependencies are derived from three recorded evidence classes:
(1) the register's typed-reference dependency edges (register families YAML,
crystallised through ECOS-F:3:6, baseline map cycle-free per
`Tranche-3-Register-Completion-Knowledge-Model-Derivation/ECOS-F-3-1-dependency-map.md`);
(2) doctrine layering (PSU-001 Core Principle — all capability services consume
the core substrate; ADR-0142 AD-04 ratified layering order); (3) part2
implementation-readiness dependency ordering (§3). Inference from these
sources is marked where no direct edge is recorded.

## Family Dependency Table

Notation: `-> depends on` = consuming family requires the consumed family's
capability to exist; `-> enables` = capabilities this family unblocks.

| Family | Depends On | Enables |
|---|---|---|
| C-01 Core Model | — (root) | every family |
| C-02 Records & Fields | C-01 | C-03..C-25 (all record-bearing work) |
| C-03 Types & Schemas | C-01, C-02 | C-09 (contract enforcement), C-25 (conformance), all realisation |
| C-04 Provenance & Evidence | C-02 | C-07 (fact status), C-14 (evolution evidence), C-21 (governance audit) |
| C-05 Identity | C-01, C-02 | C-04 (attribution), C-21 (trust identity), C-13 (node identity) |
| C-06 Relationships | C-02, C-04, C-05 | C-16 (discovery participation), C-15 (inference), C-17 (traversal), C-14 (lineage) |
| C-07 Determinations | C-02, C-04, C-21 (status authority) | C-14 (evolution candidates), C-16 (confidence-weighted ranking) |
| C-08 Repository/Registry | C-02, C-05 | C-18 (perspectives/lenses), C-16 (registry discovery), C-20 (lens lifecycle) |
| C-09 Persistence & Providers | C-02, C-03 | every persisted family; C-12 (recovery), C-25 (conformance) |
| C-10 Transactions & Concurrency | C-09 | C-13 (distributed coordination), C-20 (lifecycle automation) |
| C-11 Versioning | C-09 | C-12 (historical integrity), C-18 (replay), C-06 (relationship history) |
| C-12 Snapshot/Backup/Recovery | C-09, C-11, C-20 (lifecycle) | operational durability; C-13 (replication recovery) |
| C-13 Distribution (FABRIC/Mesh) | C-01, C-05 (node identity), C-10, C-21 (trust) | C-16 (distributed discovery), C-15 (mesh re-evaluation) |
| C-14 Knowledge Model & Derivation | C-02, C-04, C-06, C-08, C-20 | C-15, C-16 (candidate supply), C-18 (engram substrate) |
| C-15 Inference & Semantic Relationships | C-06, C-14, C-13 (re-evaluation) | C-16 (emergent candidates), C-14 (evolution) |
| C-16 Discovery | C-06, C-14, C-08, C-21 (visibility) | C-17 (query surfaces), C-18 (candidate states), C-22 (exchange) |
| C-17 Query | C-16, C-09 (enumeration OP-3) | external API surfaces (C-23), agent integration (C-24) |
| C-18 Understanding | C-08 (perspectives/lenses), C-14 (engrams), C-16 (candidate states) | C-15 (understanding-derived candidates), C-24 (agent consumption) |
| C-19 Runtime & Execution | C-01..C-09 (substrate), C-20 | C-23 (platform surfaces), C-24 (future execution) |
| C-20 Lifecycle Services | C-02, C-09 | C-12 (preservation triggers), C-19 (scheduling), C-14 (tiering) |
| C-21 Governance & Trust | C-02, C-04, C-05, C-13 (fabric) | C-07 (status authority), C-16 (visibility gating), C-12 (recovery approval), C-22 (exchange trust) |
| C-22 Bridge & Interoperability | C-16, C-21 (trust/alignment), C-13 (federation) | cross-fabric exchange |
| C-23 Platform | C-19 (capabilities to expose), C-17 | external consumption; deployment forms |
| C-24 Future Execution | C-18, C-23 | (terminal) |
| C-25 Certification & Conformance | C-03, C-09 | gates every tranche (cross-cutting) |

## Critical Dependency Chains (implementation-order drivers)

```text
Chain 1 (substrate — complete to layer-1):
  Core Model -> Records -> Schema -> Persistence -> Validation -> Certification
  [REALISED for FA-ASSERTION only; the single realised chain instance]

Chain 2 (record family realisation — ECOS-F:4 scope):
  Schema/Generation pipeline -> 41 derived classes (register dependency
  order S1,S2 -> S6,S7 -> S4,S5 -> S3 -> S15,S16 -> S17..S23 -> S8 ->
  S41,S42 -> S9..S14 -> S24..S29 -> S30..S32 -> S33..S39)

Chain 3 (semantic behaviour):
  Chain 2 -> Invariant evaluation -> family behaviours (fact status,
  relationship lifecycle, collection membership, lifecycle states,
  trust evaluation, visibility)

Chain 4 (engines):
  Chain 3 -> Discovery -> Query -> Understanding (consumes discovery
  candidate states) -> Evolution/Maturity/Dissonance (consumes engrams
  + lifecycle) -> Mesh re-evaluation

Chain 5 (platform):
  Chains 2-4 -> Runtime services -> Platform surfaces (CLI/API) ->
  Future execution

Chain 6 (operations, partially pause-gated):
  Persistence -> extended repository surfaces (OP-1..OP-5, un-paused)
  -> transactions OP-6 -> concurrency OP-7 [IA-01 pause]
  -> snapshot/backup OP-8/OP-9 [ADR-0137 pause]
  -> sharding OP-11 [TA-01 D-7 pause] -> replication OP-10 [fabric]
```

## Recorded Intra-Register Edges (evidence)

Key cross-family typed-reference edges from the register (full extraction in
the repository-truth pass; register families YAML):

```text
FA-RELATIONSHIP -> FA-ASSERTION, FA-ENGRAM, FA-PERSPECTIVE
FA-ENGRAM       -> FA-ASSERTION, FA-RELATIONSHIP, FA-PERSPECTIVE, FA-UNDERSTANDING-EVENT
FB-TRUST-EVENT-RECORDS -> FB-TRUST-POSTURE-RECORD
FC-LIFECYCLE-STATE-RECORDS (and F-C cohort) -> FA-ASSERTION, FA-RELATIONSHIP,
                                   FA-COLLECTION, FA-ENGRAM
FE-HEALTH-RECORDS -> FB-GOVERNANCE + F-C cohort + FD-DISCOVERY-RESULT + FD-EXCHANGE
FF-EVOLUTION/MATURITY/DISSONANCE cohort -> FA core 4 + own-family chains
FABRIC-FF-C -> FABRIC-FF-B
```

## Cycle Analysis

The register baseline dependency map (ECOS-F:3:1 D-3, twelve edges, extended
by crystallised edges through 3:6) is cycle-free — recorded finding, not
re-derived here. No new cycle was introduced by any edge extracted in the
repository-truth pass. The family-level graph above is likewise acyclic:
every chain terminates at C-01.

## Graph

```mermaid
graph TD
    C01[C-01 Core Model] --> C02[C-02 Records & Fields]
    C02 --> C03[C-03 Types & Schemas]
    C03 --> C09[C-09 Persistence & Providers]
    C09 --> C10[C-10 Transactions]
    C09 --> C11[C-11 Versioning]
    C02 --> C05[C-05 Identity]
    C05 --> C04[C-04 Provenance]
    C02 --> C06[C-06 Relationships]
    C02 --> C07[C-07 Determinations]
    C02 --> C08[C-08 Registry]
    C08 --> C18[C-18 Understanding]
    C06 --> C14[C-14 Knowledge Model]
    C14 --> C15[C-15 Inference]
    C14 --> C16[C-16 Discovery]
    C16 --> C17[C-17 Query]
    C16 --> C18
    C18 --> C24[C-24 Future Execution]
    C02 --> C20[C-20 Lifecycle]
    C20 --> C12[C-12 Recovery]
    C20 --> C19[C-19 Runtime]
    C19 --> C23[C-23 Platform]
    C23 --> C24
    C02 --> C21[C-21 Governance & Trust]
    C21 --> C13[C-13 FABRIC/Mesh]
    C13 --> C22[C-22 Bridge & Exchange]
    C16 --> C22
    C21 --> C22
    C03 --> C25[C-25 Certification]
    C09 --> C25
```

## End Of D-2
