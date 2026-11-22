# ECOS-F:6
# Successor Inputs
# Discovery & Query

## Status

Closure Output — successor-planning evidence. Opens nothing,
commissions nothing, grants no authority. Every item carries source,
explanation, destination and rationale so successor work does not
need to rediscover known information.

---

## SI-1 Trust Consumption Posture (proposal-detected, never cached)

```text
Source:       ECOS-F:6:3 S-8 implementation; OBS-6:2-A closed by 6:3;
              validated at V-01 (VD-1/VD-4; TR-EVAL-AT-USE).
Explanation:  Trust consumption resolves positive posture exclusively
              through proposal outcomes (TRUST-USE-DECISION from the
              behaviour runtime ASSESS surface); divergent postures
              fail closed to None; resolution is computed per call
              and never stored. Successor behaviour that evaluates
              computed fields or query semantics must preserve this
              posture (Trust Never Cached, ADR-0134 D-4).
Destination:  Any successor consuming trust (ECOS-F:7 Knowledge
              Execution and beyond).
Rationale:    Doctrine-preserving inheritance; deviation would be a
              governance-boundary violation, not a refactor.
```

## SI-2 Discovery Scope vs Query FROM Architecture

```text
Source:       OBS-V01-B (V-01; dispositioned "historical
              architecture note" by the closure act).
Explanation:  Discovery scope is the register-declared typed-target
              set of FD-DISCOVERY-RESULT-RECORDS Result References
              (FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM,
              FA-COLLECTION); query FROM spans all 42 register
              classes under the visibility gate. Both derive from
              register authority — never hardcoded. Widening
              discovery scope is a register change (typed_targets),
              not a code change.
Destination:  Any successor expanding discovery reach (e.g. across
              FB/FC families) or consuming discovery outputs.
Rationale:    Recorded-not-corrected discipline; scope authority
              lives in the register (Schema ≠ Governance).
```

## SI-3 Registry-Mode Fail-Closed Surface (IA-04 §16)

```text
Source:       OBS-6:3-A (6:3; 6:4; re-verified live at V-01;
              dispositioned "retain as architectural record" by the
              closure act).
Explanation:  Registry-scheme FROM targets (chorais://…,
              plugins://…) are recognised and fail closed
              (E-REGISTRY-SURFACE); no registry capability is
              advertised (§18.3). Intentionally unrealised within
              ECOS-F:6 authority boundaries.
Destination:  Registry-capability successors and ECOS-F:11 scope
              routing.
Rationale:    The fail-closed posture is the ratified boundary; a
              successor realising §16 requires explicit charter
              authority.
```

## SI-4 Certification Evidence Reuse

```text
Source:       ECOS-F:6:4 corpus/traceability estate; ECOS-F:6:5
              CP3-C1..C-8 evidence; ECOS-F:6:V-01 adversarial
              validation package.
Explanation:  28 discovery + 62 query fixtures with full
              clause→code→test→fixture→outcome→CP-3 traceability,
              dark-path coverage, provider-conformance estate and
              the adversarial probe methodology (production-CLI
              battery, fresh-root SD-1 chains, static/dynamic
              doctrine probes) are reusable during CP-3 execution
              and successor certification.
Destination:  CP-3 execution activity; successor certification
              planning.
Rationale:    Evidence produced once under authority should not be
              rediscovered or regenerated without cause.
```

## SI-5 Operational Disciplines for Provider Revalidation

```text
Source:       R-1 standing directive; OBS-V01-C (dispositioned
              "operational record" by the closure act).
Explanation:  PostgreSQL availability must be verified before
              restart validation (R-1); the postgres verify phase
              disposes the certification database and must run LAST
              in any chain; sqlite requires the storage parent
              directory to pre-exist. Post-verify postgres probes
              correctly fail (SQLSTATE 3D000) after disposal.
Destination:  Any successor executing SD-1 chains or provider
              certification.
Rationale:    Operational sequencing discipline observed across
              three root sets; ignoring it produces false
              divergences or evidence gaps.
```

## SI-6 Standing Estate Note

```text
Source:       TRANCHE_CLOSURE_REPORT.md working-tree pin (ECOS-F:5
              R-2 pattern).
Explanation:  The complete implementation estate in `lattice` and
              the governance records in `chorais` remain
              uncommitted at closure. Recorded, not fixed; commit
              authority rests with the Authority.
Destination:  Authority; any successor requiring commit-tracked
              evidence.
Rationale:    No tranche evidence depends on commit state
              (repository truth is verified against the working
              tree), but successor activities assuming committed
              history should account for the pin.
```

## Not Carried Forward (resolved within ECOS-F:6)

- **OBS-6:2-A (trust consumption observation)** — closed by
  ECOS-F:6:3 through executable implementation and evidentiary
  testing (6:3-F-5).
- **OBS-V01-A (probe-sequencing artefact)** — RESOLVED at the V-01
  acceptance determination; superseded by doctrine-positive evidence.
- **Read-only enumeration contract** — complete and certified
  (ECOS-F:6:1); no deferred capability.
- **DI-4 direct-test obligations** — discharged with direct testing
  (6:1-F-7); nothing deferred.
- **Discovery/query INV integration** — realised in the production
  binary (6:2/6:3); no placeholder posture remains (the NOT REALISED
  placeholder was retired at 6:3).
- **General enumeration capability** — routed to ECOS-F:11 by charter
  (C-3 disposition); not an ECOS-F:6 debt.
- **OP-1/OP-2/OP-4/OP-5 ownership, indexing, pagination, mutation,
  governance authority** — exclusions held throughout (E-1..E-12 per
  work unit); not inherited debts but ratified boundary conditions.
