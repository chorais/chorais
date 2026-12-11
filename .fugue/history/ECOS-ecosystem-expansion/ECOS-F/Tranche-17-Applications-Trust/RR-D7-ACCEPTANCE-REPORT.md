# RR-D7 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Scope of record

Registry Resolve implemented as the final outstanding RegistryHub Phase-1 capability: `internal/registry/resolve.go` (core), `internal/repository/chains.go` (`SpineOf`, additive), `internal/registry/family.go` (scoped resolution), `internal/registry/registry.go` (`RegistryView` surface), `sdk/registry.go` (SDK contract), `cmd/lattice/registry.go` (`registry resolve`). No modification to Pathfinder, Synaptic, Synthesis, Tension, Governance, Trust model or LRV.

## 2. Release gates — RR-G1..G8

| Gate | Determination | Evidence |
|---|---|---|
| RR-G1 Resolve implemented | PASS | `internal/registry/resolve.go`; verdict model + grammar per RR-D1 |
| RR-G2 Spine resolution implemented | PASS | `SpineOf` additive in `internal/repository/chains.go`; RR-D3 |
| RR-G3 Revision disclosure implemented | PASS | `RegisterRevision` on every verdict; rrv1-01..rrv4-03 banners |
| RR-G4 Replay validated | PASS | rrv5-01 byte-identical replay; RR-D5 |
| RR-G5 Read-plane purity verified | PASS | rrv6-01..03 zero-mutation manifests |
| RR-G6 Discovery separation verified | PASS | rrv7-01..08; RR-D4 |
| RR-G7 SDK integration complete | PASS | `Resolve`/`ResolveRevision`/`ResolveLineage`; rrv8-01 3/3 PASS |
| RR-G8 Acceptance battery passing | PASS | RRT-1..10 below; in-repo tests green |

## 3. Acceptance tests — RRT-1..10

| Test | Determination | Evidence |
|---|---|---|
| RRT-1 Canonical definition resolves correctly | PASS | rrv1-01/02, rrv3-02/03, TestResolveQualifiedFound, TestResolveBareFound |
| RRT-2 Unknown identifier fails closed | PASS | rrv2-01/02, rrv7-06, TestResolveNotFoundIsDefinitiveVerdict |
| RRT-3 Invalid identifier fails closed | PASS | rrv2-03/04/05/06, TestResolveInvalidIdentifiersFailTyped |
| RRT-4 Ambiguous identifier disclosed correctly | PASS | rrv3-01/04, rrv7-04, TestResolveAmbiguousDisclosesSortedCandidates, TestRegistryResolveAmbiguousCommand |
| RRT-5 Revision lineage disclosed | PASS | rrv4-01/02/03, TestResolveSupersededDisclosesLineage, TestResolveRetiredChainAndTombstone, TestResolveDerivedFromDisclosed |
| RRT-6 Resolution is deterministic | PASS | rrv5-01, TestResolveDeterministicAcrossExecutions |
| RRT-7 Registry remains unchanged | PASS | rrv6-01..03, estate-unchanged test assertions, read-plane audit in CLI tests |
| RRT-8 SDK parity established | PASS | rrv8-01, TestSDKRegistryResolveCLIParity |
| RRT-9 Discovery influence not introduced | PASS | rrv7-01..08 (RR-D4); no resolve path writes discovery records or consults governance |
| RRT-10 SP-1..SP-6 remain satisfied | PASS | §4 below |

## 4. RegistryHub pattern dispositions (RRT-10)

| Pattern | Determination | Basis |
|---|---|---|
| SP-1 Stewardship Derivation | SATISFIED | All estate records admitted exclusively through the governed CLI write plane (registry create/update/remove, perspective import — 00-estate-build); resolve derives posture from stewardship-produced truth only |
| SP-2 Stateless Read Plane | SATISFIED | No mutable state in the resolve path; zero-mutation proven by digest manifests (rrv6) |
| SP-3 Governed Write Plane | SATISFIED | Resolve contains no write path; all admissions in the evidence programme ran through the governed plane |
| SP-4 Revision-Disclosed Dissemination | SATISFIED | `RegisterRevision` disclosed on every verdict including NOT_FOUND and AMBIGUOUS; spine and retirement posture disclosed on FOUND |
| SP-5 Fail Closed | SATISFIED | Invalid → typed ET-1; NOT_FOUND and AMBIGUOUS exit 1 with loud, distinguished banners; no silent fallback or inferred target anywhere |
| SP-6 Hybrid Surface Maturity | SATISFIED | SDK and CLI parity proven (rrv8-01, TestSDKRegistryResolveCLIParity); CLI golden-output discipline asserted |

## 5. Structural findings of record

1. **Scope boundary (rrv7-03/04)**: discovery's realised scope excludes FA-PERSPECTIVE; resolve discloses the full cross-class AMBIGUOUS verdict. Resolve discloses register truth across declared classes; discovery operates within its declared realised scope. Genuine semantic boundary, not a defect.
2. **Chain boundary (rrv7-07/08)**: discovery fail-closes on interior chain candidates ("resolution did not deliver content — estate inconsistency; fail closed"); resolve delivers current-truth posture with supersession disclosure. Neither behaviour is a defect of the other; chain-aware consumption goes through resolve.
3. **Verdict/error divergence from Query**: NOT_FOUND/AMBIGUOUS are verdicts (Resolve classifies); invalid identifiers are ET-1 refusals. Documented in the package header of record; behaviour, not doctrine amendment.

## 6. Cross-mapping — earlier REALISATION-01 framing

The earlier instrument (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-REALISATION-01) framed deliverables RR-D1..D7, evidence RRV-1..6 and acceptance AC-RR-1..7. The IMPLEMENTATION-01 set is authoritative; the mapping:

| REALISATION-01 framing | IMPLEMENTATION-01 realisation |
|---|---|
| RR-D1 Resolution Design | RR-D1 (this corpus) |
| RR-D2 Contract Specification | RR-D2 |
| RR-D3 Boundary Analysis | RR-D4 (Discovery Boundary Assessment) |
| RR-D4 Replay Assessment | RR-D5 |
| RR-D5 Pattern Compliance Review | RR-D7 §4 (SP-1..SP-6 dispositions) |
| RR-D6 Evidence Corpus | RR-D6 |
| RR-D7 Acceptance Report | RR-D7 (this document) |
| RRV-1..6 evidence families | preserved verbatim; extended with RRV-7 (discovery separation) and RRV-8 (SDK parity) per IMPLEMENTATION-01 |
| AC-RR-1 targets resolvable | RRT-1 PASS |
| AC-RR-2 explicit failures | RRT-2/3 PASS |
| AC-RR-3 revision disclosures preserved | RRT-5 PASS |
| AC-RR-4 replay reproducible | RRT-6 PASS |
| AC-RR-5 discovery excluded | RRT-9 PASS |
| AC-RR-6 patterns satisfied | RRT-10 PASS (§4) |
| AC-RR-7 Phase-1 scope complete | §7 below |

## 7. Closure objective

Upon Authority disposition, the programme may state:

```text
RegistryHub
  DEFINED · ACCEPTED · REALISED · ACCEPTED
  Phase-1 Scope: COMPLETE
```

Registry Resolve is removed from the WS-G execution backlog. This commission completes RegistryHub Phase-1 only; WS-S Trust Fabric, Governance Stewardship, P5 Service Interfaces (AG-4-blocked) and Iceberg Preservation remain separate programme activities per TRANCHE-BOUNDARY-DISPOSITION-01.

## 8. Residual obligations

None within commission scope. Delivered artefacts awaiting disposition: RR-D1..D7 (this corpus) and the aggregate `WSG-RR01-ALL_DELIVERABLES.md`.

## 9. Determination

```text
Registry Resolve: EXECUTED — evidence complete, all gates and tests PASS.
Awaiting: AUTHORITY DISPOSITION on AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01.
```
