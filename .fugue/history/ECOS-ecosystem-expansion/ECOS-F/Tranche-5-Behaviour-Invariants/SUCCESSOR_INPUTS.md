# ECOS-F:5
# Successor Inputs
# Behaviour & Invariants

## Status

Closure Output (Phase 9) — successor-planning evidence. Opens nothing,
commissions nothing, grants no authority. Every item carries source,
explanation, destination and rationale so successor work does not need
to rediscover known information.

---

## SI-1 Production Invocation Surface (successor-tranche implementation note)

```text
Source:       OBS-V01-A (ECOS-F:5:V-01 Behaviour Reality Report),
              dispositioned by the ECOS-F:5 Closure Determination
              ("Carry forward as successor-tranche implementation
              note").
Explanation:  Behaviours B-2..B-7, B-12 and X-12 exist as executable
              runtime code and are exercised by tests and the
              behavioural corpus runtime gate (class-complete), but
              their production invocation surface is not wired:
              `cmd/lattice` remains the declared placeholder and
              only B-1 has a CLI (`cmd/semantic-matrix`). This is
              consistent with ECOS-F:5 scope and does not invalidate
              executable-behaviour status under the ratified ECOS-F:5
              posture.
Destination:  Any successor tranche consuming behaviour at runtime —
              ECOS-F:6 (Discovery & Query) and ECOS-F:7 (Knowledge
              Execution) both have M-3 as their recorded entry
              dependency (programme charter). Successor work must
              account for the invocation-surface gap before
              designing runtime consumption.
Rationale:    Recorded-not-corrected discipline: the observation is
              successor-facing inheritance, not a defect, until an
              authority disposes it in a successor commission.
```

## SI-2 Kind-Complete Corpus Coverage (future corpus-expansion opportunity)

```text
Source:       OBS-V01-B (ECOS-F:5:V-01), dispositioned by the
              ECOS-F:5 Closure Determination ("Carry forward as
              future corpus-expansion opportunity").
Explanation:  The behavioural corpus is class-complete (per the
              ECOS-F:5:4 certification gate) but not kind-complete:
              runtime-declared fixtures cover 7 of 23 action kinds;
              the remaining action-kind coverage lives in unit tests.
              Kind-complete corpus coverage would strengthen future
              certification quality.
Destination:  Future corpus strengthening — a certification-quality
              opportunity, explicitly not a certification deficiency
              (Authority determination).
Rationale:    The runtime declaration architecture delivered at
              ECOS-F:5:4 (Runtime Action / Runtime Parameters /
              Runtime Expected Outcome) makes kind expansion a
              mechanical extension of an established pattern.
```

## SI-3 Recorded Operational Behaviours (no corrective action)

```text
Source:       OBS-V01-C / ECOS-F:5:5 OBS-5:5-B (restartcheck sqlite
              persist storage-root precondition — documented and
              fail-closed, reproduced during independent validation;
              the OBS-5:5-C semantic duplicate-key skip guard did not
              trigger); ECOS-F:5:5 OBS-5:5-A / risk R-1 (full-skip-
              free battery requires a reachable local PostgreSQL
              maintenance server — `LATTICE_PG_BASE_DSN` override
              exists; with the server up, everything executes and
              passes).
Explanation:  Both are recorded operational behaviours or standing
              verification preconditions, dispositioned by the
              closure act ("Record as operational behaviour; no
              corrective action required") or carried as a standing
              precondition.
Destination:  R-1 carries forward as a standing verification
              precondition alongside SD-1; OBS-V01-C is recorded
              behaviour, future commissioning decision only.
Rationale:    Fail-closed behaviour that is documented and
              reproduced is evidence, not debt.
```

## SI-4 Design Inputs DI-1..DI-4 / OBS-V-01-A/B/C/F (carried obligations)

```text
Source:       ECOS-F:5:0 D-3/D-4 (routed-obligation reconciliation;
              observation & design-input assessment — posture:
              Identify, Understand, Position, Trace); DI-1..DI-4 were
              mandatory inputs at every ECOS-F:5 commission.
Explanation:  OBS-V-01-A (graph-separation constraints), OBS-V-01-B
              (untyped-reference surfaces) and OBS-V-01-C
              (multiplicity posture) were acknowledged, preserved and
              never reclassified or redefined throughout ECOS-F:5; no
              disposition authority was ever granted over them.
              OBS-V-01-F is the DI-4 direct-test rule: direct tests
              become mandatory whenever `internal/contract/gen` or
              `internal/store` are modified. The trigger was never
              met during ECOS-F:5 (generator/store internals
              untouched at 5:2, 5:3 and 5:4), so no direct-test
              obligation arose — the rule itself remains binding.
Destination:  OBS-V-01-A/B/C — destinations per ECOS-F:5:0 D-3/D-4 and
              the ECOS-F:4 routing (Derivation Authority Review /
              successor awareness). OBS-V-01-F — BINDING for any
              successor work touching generator or store internals.
Rationale:    Carried obligations, not gaps (V-01 risk R-3); successor
              work must not rediscover or re-litigate them.
```

## SI-5 Excluded Behaviour Destinations (charter and disposition chain)

```text
Source:       ECOS-F:5 charter and the recorded disposition chains
              (X-12 Estate Policy Pack Disposition; Charter Approval
              Determination OG-3 discharge).
Explanation:  The behaviour inventory (9/9 entries: B-1..B-7, B-12,
              X-12) was fully implemented and certified in ECOS-F:5.
              Behaviour items outside the tranche mandate carry
              recorded destinations from the charter chain:
Destination:  B-8 / B-9 (Discovery & Query)  → ECOS-F:6, NOT OPENED
              B-2 residual (evolution-pipeline and mesh
                re-evaluation consumption)  → ECOS-F:7 gated G-6,
                NOT OPENED
              B-11                            → ECOS-F:7 gated G-6,
                NOT OPENED
              B-10 (Maturity)                 → ECOS-F:8 gated G-4,
                NOT OPENED
              B-13                            → ECOS-F:12 gated G-8,
                NOT OPENED
Rationale:    M-3 (Semantics Executable) is the recorded entry
              dependency of ECOS-F:6 and ECOS-F:7 (programme
              charter); the gated items cannot open before their
              gates (G-4, G-6, G-8) are discharged by authority.
```

## SI-6 Methodology and Governance Facts Worth Carrying

```text
Source:       Closure record — Lessons Preserved (L-1..L-6) and the
              V-01 methodology.
Explanation:  The EBR/FBR executable-behaviour postures (behaviour =
              code + tests + repository truth); engines-propose /
              governance-decides partition enforced structurally in
              every evaluation surface; the runtime declaration
              corpus architecture; coverage-gap closure discipline
              (Gap → Test → Re-run → Evidence Updated); fresh-
              execution equivalence verification; certification
              under discovery-only authority. All reusable
              methodology. The CP-2 evidence estate (traceability
              matrix, corpus index, certification reports) is the
              regression baseline successor work must preserve.
Destination:  Programme continuity (tranche-map, prior-tranche,
              programme records).
Rationale:    Future tranches inherit these as established practice,
              not new discovery.
```

## Not Carried Forward

```text
B-1..B-7, B-12, X-12  Implemented, certified, M-3/CP-2 achieved —
                      achieved programme state, not successor work
                      (their invocation surface is SI-1).
CP-1 floor            PRESERVED and re-verified; remains the
                      certification floor for successor work.
Register Revision 11  Unchanged throughout ECOS-F:5; remains
                      authoritative.
Routed obligations    OBS-4:3-C/OBS-4:4-C enforcement, TemporalInstant
discharged in 5:1     enforcement, ghost-identifier awareness
                      (OBS-V-01-D) — discharged by ECOS-F:5:1 and
                      certified at CP-2; nothing owed.
X-12 disposition      Discharged — X-12 Estate Policy Pack
                      consumption implemented and certified at 5:3;
                      the recorded destination is fulfilled.
Accepted corrective   B-4 register-truth correction (5:2, disclosed);
dispositions          coverage-gap closures (5:2, 5:3, 5:4) —
                      accepted dispositions, closed.
OBS-5:5-A skip-class  Resolved during 5:5 (PostgreSQL-reachability
                      skip class eliminated from the battery);
                      residual is R-1/SI-3.
```

## End Of Successor Inputs
