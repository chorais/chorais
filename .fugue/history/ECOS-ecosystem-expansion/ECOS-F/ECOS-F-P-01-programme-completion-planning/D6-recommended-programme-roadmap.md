# ECOS-F:P-01
# D-6 Recommended Programme Roadmap

## Status

Deliverable of ECOS-F:P-01. NON-AUTHORITATIVE recommendation for Authority
approval. Opens nothing. Each milestone and tranche requires its own
authority act.

## Starting Position (recorded facts)

```text
Register Revision 6     43/43 dispositioned-or-better; 0 staged;
                        revisions 1..6 backward-compatible
Realisation             1/43 (FA-ASSERTION); 41 derived-deferred; 1 determined
Certified surface       Store seam + filesystem/sqlite/postgres providers,
                        conformance harness, certification matrix, restart
                        validation, registergen — FA-ASSERTION-only corpus
Gates                   regeneration / verification / build / vet / test /
                        certification all PASS at Revision 6
Programme state         ECOS-F OPEN · INTER-TRANCHE; ECOS-F:4 NOT OPENED
Standing pauses         13 recorded, all unlifted (see gating table)
IC-1                    DISCHARGED — residual concerns governed via R-1..R-7
```

## Roadmap

```text
M0  Programme-definition acceptance (this work unit)
    ECOS-F:P-01 accepted or amended by authority act.

G0  ECOS-F:4 charter approval + opening (authority acts)
    Preconditions: ECOS-F:4 charter approved (may amend the draft
    SUCCESSOR_TRANCHE_CHARTER.md); WP-08 dispositioned (G-1);
    IC-2 review scheduled or absorbed (G-2); estate policy pack
    decision recorded (X-12); TA-R3 trigger-complete exclusions
    dispositioned by the opening authority.

T1  ECOS-F:4   Domain Model Realisation
    Milestone M-2: "43/43 classes type-realised, corpus expanded,
    all gates PASS" — the architecture/software boundary re-verified
    by an ECOS-F:3:7-pattern repository-truth inspection.
    Certification point CP-1: certification matrix at expanded corpus;
    regeneration byte-stability at 43-class scale.

T2  ECOS-F:5   Behaviour & Invariants            (after G-7 posture amendment)
    Milestone M-3: "recorded semantics execute" — layer-2 invariant
    engine + family behaviours (fact status, relationships,
    collections, lifecycle states, trust, visibility).
    Certification point CP-2: behaviour suites PASS; corpus extended
    with behavioural fixtures.

T3  ECOS-F:6   Discovery & Query Engine          (may parallel T2 partially)
    Milestone M-4: "discoverable and queryable" — IA-04 conformance,
    discovery pipeline on realised records.
    Certification point CP-3: discovery/query conformance suite.

T4  ECOS-F:7   Knowledge Execution & Determinations  (G-3 record-status grant)
    Milestone M-5: "knowledge evolves under governance" — status
    evolution, evolution candidates, mesh re-evaluation foundations.

T5  ECOS-F:8   Understanding Services            (G-4 ADR-C01/C02 first)
    Milestone M-6: "understanding is a process with artefacts" —
    IA-05 AC1..AC16 conformance, deterministic replay, engram
    construction boundary proven.

T6  ECOS-F:9   Runtime & Lifecycle Services
    Milestone M-7: "the platform runs" — projections, stimulus,
    scheduling (as pause permits), distributed discovery execution.

T7  ECOS-F:10  Platform Surfaces
    Milestone M-8: "consumable" — CLI on the platform binary,
    configuration, deployment-form conformance (topology invariance).

P   ECOS-F:11  Advanced Repository Capabilities  (parallel option after T1)
    Milestone M-11: "the repository is manageable" — OP-1..OP-5
    certified; restart chain re-run per SD-1 on every store-semantics
    change (mandatory re-execution, never assumed).

C   ECOS-F:12  Deferred / Pause-Lifted           (conditional; any position
                                                  after its gates lift)
    Materialises only on recorded lift of TA-01 D-7 (sharding),
    ADR-0137 (snapshot/preservation runtime), IA-01 (concurrency),
    or an identity-issuance authority act (B-13). If no pause is
    lifted, ECOS-F completion is defined without this tranche — the
    deferrals remain recorded, legitimate, and governed by their
    owning authorities.

F   ECOS-F:13  Integration, Hardening & Certification
    Milestone M-9: "ECOS-F complete" — whole-register conformance,
    cross-family integration, final certification, ECOS-F:3:7-pattern
    final repository-truth verification, programme completion
    determination ready for authority disposition.
```

## Gating Conditions (pause dependencies)

| Gate | Blocks | Owning authority |
|---|---|---|
| TA-01 D-7 sharding pause | O-6; parts of R-6/R-7 | TA-01 D-7 deferral authority |
| ADR-0137 snapshot/preservation pause | O-4; FC-SNAPSHOT/RECOVERY/REHYDRATION runtime | ADR-0137 deferral authority |
| IA-01 concurrency deferral | O-3 | IA-01 (record-envelope programme) |
| IA-01 §15 issuance non-goal | B-13 | Identity issuance authority act |
| TA-R3 background processing exclusion | R-5 | Tranche-A ruling; trigger-complete, disposition owed at ECOS-F:4 opening |
| G-2 record-status grant (ACA-08) | B-11 (F-F artefact persistence) | ACA-08-required authority act |
| ADR-C01/ADR-C02 reconciliation | B-10, R-2 (understanding/engram surfaces) | ACA-08-required reconciliation |
| ADR-C11/AR-02 degradation scoping | D-4 weak-reference degradation behaviour | ACA-08-required reconciliation |
| ADR-C07 enhancement | engram lifecycle surfaces | ACA-08-required reconciliation |
| F11-OQ2 venue decision | cross-fabric exchange work (X-1) | Authority decision |
| PSU-001 open questions (core interface, error model, authn, access control, storage abstraction, service contract) | P-3, P-4, P-8 shipping | Subsequent platform decision records |
| Certified-surface authority requirement (AD-ECOS-D-5-CS-01) | any new certified surface | AD-ECOS-D-5 |
| Cluster execution/activation authority | multi-node activation | Separate authority per act |

## Certification Points

```text
CP-n  After every tranche: regeneration gate, build, vet, test,
      certification matrix, conformance corpus — all PASS at the then-
      current register revision; revision backward compatibility
      preserved; SD-1 restart chain re-run whenever store semantics
      change (never assumed).
CP-F  At ECOS-F:13: full-population conformance (every realised class),
      cross-provider equivalence, restart validation, and the
      ECOS-F:3:7-pattern repository-truth verification (complete
      non-sampled inspection; no architectural substitution; no test
      inflation).
```

## Major Milestones Summary

```text
M-2  43/43 type-realised            (end ECOS-F:4)
M-3  semantics executable           (end ECOS-F:5)
M-4  discoverable & queryable       (end ECOS-F:6)
M-5  knowledge evolves              (end ECOS-F:7)
M-6  understanding realised         (end ECOS-F:8)
M-7  platform runs                  (end ECOS-F:9)
M-8  platform consumable            (end ECOS-F:10)
M-11 repository manageable           (end ECOS-F:11)
M-9  ECOS-F complete                (end ECOS-F:13)
```

## Roadmap Risks (recorded, not invented)

```text
RK-1  ECOS-F:4 volume risk — first multi-class generation cohort;
      mitigated by register completeness and proven single-class pipeline.
RK-2  Gate risk — ACA-08 reconciliations (G-3..G-6) and IC-2 review are
      outstanding; if deferred too late they block T4/T5 mid-programme.
      Recommendation: discharge G-1/G-2 at ECOS-F:4 opening; G-3/G-4 at
      ECOS-F:5/6 execution at latest.
RK-3  Pause risk — three pauses (TA-01 D-7, ADR-0137, IA-01) gate
      ECOS-F:12 and parts of T6; their lift decisions are external.
RK-4  Scope risk — discovery/understanding were historically rated the
      highest scope-risk areas (post-closure assessment sequencing D);
      ECOS-F:6/:8 charters should enforce narrow acceptance boundaries.
RK-5  Platform-gap risk — authn/secrets/deployment remain the largest
      unmanaged surface (feasibility §10); ECOS-F:10 scope must not
      silently absorb them without authority acts.
```

## What Completes ECOS-F (completion definition, per AC-8)

ECOS-F is complete when the recorded ECOS-F charter objective — a
record-complete, knowledge-model-derived, realised Lattice platform — is
achieved to the depth the Authority ratifies at each tranche opening, and
ECOS-F:13's final certification and repository-truth verification PASS.
Deferred work (D-4 X-items) and unlifted pauses do not block completion;
they remain governed by their owning authorities, consistent with the IC-1
disposition principle that deferred implementation is distinct from
unresolved obligation.

## End Of D-6
