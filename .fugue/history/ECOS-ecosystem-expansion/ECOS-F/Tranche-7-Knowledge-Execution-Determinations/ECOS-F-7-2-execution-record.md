# ECOS-F:7:2 Execution Record
# Determination Artefacts, Persistence & Status Evolution — Execution Submission

## Commission

ECOS-F:7:2 was commissioned under Part II of the Combined
ECOS-F:7:1 Acceptance Determination & ECOS-F:7:2 Commissioning
Authority Act (Fugue-Fast AF-2), status AUTHORISED FOR EXECUTION, dated
2026-11-22, under the approved ECOS-F:7 charter (M-5 active; CP-4
active target; WS-2 + WS-3 per the accepted :7:0 roadmap). This record
submits the completed execution for the **ECOS-F:7:2 Disposition
Review**. Nothing herein is self-accepted.

## Execution Summary

Executed 2026-11-22 against `lattice` under implementation authority:
determination artefact runtime, F-F persistence, proposal persistence
and status-evolution proposal lifecycle only. Determination execution
was realised as executable, invocation-reachable behaviour in a new
`internal/determination/` package, integrated with the approved
invocation estate (`propose` / `determine` behavioural kinds; production
CLI dispatch via `lattice propose` and `lattice determine`).

The determination runtime is clerical by construction: `determine`
transcribes Decision, Authority Class, Instrument, Roles (`{role: X}`
mapping elements) and Audit Tier verbatim from the closed request
grammar; Proposals are always empty on the determine outcome; denial
outcomes are content-free. `propose` emits exactly one
STATUS-EVOLUTION-PROPOSAL with a deterministic digest over the
`type|subject|detail` content lines. Persistence rides the certified
Store seam as two register-derived artefact classes —
FF-EVOLUTION-CANDIDATE and FB-GOVERNANCE-RECORDS — linked by
`proposal_digest`. No `internal/store` or `internal/contract/gen`
change was required, so **DI-4 was not activated** (trigger analysis
recorded in D-6; divergent from the :7:0 planning-stage expectation,
which is not a directive).

Trust consumption preserves the :7:1-certified posture: trust is
resolved at use, never cached (tri-phase no-cache test: executor
reuse, None→Strong→None), divergent-trust resolves to None + ambiguous
with the proposal still emitted, and zero-matched trust resolves to
None with consumed=true (lawful). Governance doctrines hold:
Assessment Never Grants, Engines Propose / Governance Decides, Schema
≠ Governance, Trust Never Cached, Visibility Evaluated At Access —
verified through executable evidence (D-5).

SD-1 was executed as a mandatory inherited discipline: the restart
chain was extended with `determination-persist` / `-verify` /
`-compare` phases. All 9 restart-chain phases exit 0 on filesystem,
sqlite and postgres (determination-verify: 3/3 executions, candidates
5/5, governance 3/3 per provider); the three-way
determination-compare PASSES with all pairs AGREE.

One real executor defect was found and fixed during execution,
pre-certification: a ladder field was resolved against the wrong
register class. Fail-closed behaviour held throughout the defect
window; no certification evidence was invalidated (D-8).

Deliverables D-1..D-8 accompany this record, plus D-8A Fugue-Fast
Successor Readiness (SR-1..SR-5; recommendation READY; successor
readiness YES) supporting a potential second AF-2 combined act.

## File Inventory (lattice)

```text
internal/determination/determination.go   Executor; propose/determine
                                          pipeline; closed key-set
                                          gating; trust resolution at
                                          use; enum gates (outcomes,
                                          authority classes, instruments,
                                          audit tiers, attribution)
internal/determination/request.go         Request parsing; closed key
                                          sets; node-faithful duplicate
                                          detection; ET-1 violations on
                                          channel "determination-request"
internal/determination/artefact.go        FF-EVOLUTION-CANDIDATE and
                                          FB-GOVERNANCE-RECORDS artefact
                                          classes; proposal_digest
                                          linkage; content-free denials
internal/determination/determination_test.go   T-series tests
                                          (in-package, filesystem
                                          provider)
internal/determination/provider_test.go        Provider-equivalence
                                          tests (black-box, three
                                          providers)
internal/restart/determination.go         SD-1 seed documents (inline
                                          raw-strings), canonical
                                          persist/verify/compare phases
internal/restart/determination_restart_test.go  Restart tests (24
                                          restart tests incl. these)
internal/restart/restartcheck.go          restartcheck integration of
                                          determination phases
cmd/restartcheck/main.go                  -detmanifest flag;
                                          determination-persist/-verify/
                                          -compare phase wiring
internal/invocation/invocation.go         Kinds for propose/determine
cmd/lattice/main.go                       "propose"/"determine"
                                          dispatch; executor
                                          registration; usage line
```

No changes to `contracts/`, `internal/contract/gen`, `internal/store`,
regeneration inputs or generated fixtures. No commits made; commit
authority rests with the Authority.

## Fresh Verification Battery (all green)

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./... -count=1                20 packages ok (35 determination
                                      tests, 24 restart tests;
                                      PostgreSQL legs ran and passed,
                                      not skipped)
go run ./cmd/registergen -verify      PASS — empty diff
go run ./cmd/behaviourgen -verify     PASS — empty diff, 0 orphans
```

SD-1 chain: 9 phases (persist → enumerate-verify → discovery-persist →
discovery-verify → determination-persist → determination-verify →
query-persist → query-verify → verify) exit 0 on filesystem, sqlite
and postgres; three-way determination-compare PASS.

Live CLI invocation of `lattice propose` and `lattice determine`
succeeded against a live store with fresh identifiers; duplicate-id
re-proposal collided ET-1 at the CLI as designed.

## Submission Statements (per commission)

```text
DI-4 Activated / Not Activated:            NOT ACTIVATED
SD-1 Executed / Not Executed:              EXECUTED
Trust Never Cached Preserved:              PRESERVED
Assessment Never Grants Preserved:         PRESERVED
Register Revision 11 Changed / Unchanged:  UNCHANGED
Successor Readiness (SR-1..SR-5):          YES
```

## Deliverables

```text
D-1    ECOS-F-7-2-d1-determination-artefact-report.md
D-2    ECOS-F-7-2-d2-persistence-report.md
D-3    ECOS-F-7-2-d3-status-evolution-proposal-report.md
D-4    ECOS-F-7-2-d4-trust-consumption-report.md
D-5    ECOS-F-7-2-d5-governance-doctrine-verification-report.md
D-6    ECOS-F-7-2-d6-restart-di4-report.md
D-7    ECOS-F-7-2-d7-test-certification-evidence-report.md
D-8    ECOS-F-7-2-d8-execution-record-recommendations.md
D-8A   ECOS-F-7-2-d8a-fugue-fast-successor-readiness.md
```

## Exclusions Held

No governance authority or grant path; no automatic record
advancement; no evolution-candidate runtime beyond persistence of
candidate artefacts (lifecycle machinery remains ECOS-F:9 under the
ratified WI-6 WHAT/HOW separation); no runtime distribution; no
repository operations; no registry mode; no understanding services.
CP4-C5 dependency preservation confirmed: CP-1, CP-2, CP-3 and M-4
remain preserved. All thirteen standing pauses remain unlifted.

## Next Authority Activity

**ECOS-F:7:2 Disposition Review** — requested by name. The Authority
is asked to review the submitted execution package (this record and
D-1..D-8A) against the commissioned acceptance criteria and, if the
evidence supports it, to consider the second Fugue-Fast combined act
(ECOS-F:7:2 Acceptance + ECOS-F:7:3 Commissioning Authority Act) per
D-8A SR-4.
