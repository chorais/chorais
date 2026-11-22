# ECOS-F:7:3 Execution Record
# Evolution Candidates & Mesh Re-Evaluation Foundations — Execution Submission

## Commission

ECOS-F:7:3 was commissioned under Part II of the Combined
ECOS-F:7:2 Acceptance Determination & ECOS-F:7:3 Commissioning
Authority Act (second Fugue-Fast AF-2 activity), status AUTHORISED FOR
EXECUTION, dated 2026-11-22, under the approved ECOS-F:7 charter (M-5
active; CP-4 active target; WS-4 per the accepted :7:0 roadmap). This
record submits the completed execution for the **ECOS-F:7:3 Disposition
Review**. Nothing herein is self-accepted.

## Execution Summary

Executed 2026-11-22 against `lattice` under implementation authority:
evolution-candidate consumption, candidate assessment integration,
candidate linkage, re-evaluation foundations and linkage persistence
only. The foundation surface was realised as executable,
invocation-reachable behaviour in a new `internal/evolution/` package,
integrated with the approved invocation estate (`foundation`
behavioural kind; production CLI dispatch via `lattice foundation`).

The foundation executor runs a 13-stage production pipeline: the
requested candidate must appear in the canonical enumeration of the
persisted FF-EVOLUTION-CANDIDATE estate (otherwise content-free denial,
ADR-0126 posture); the candidate is retrieved and revalidated at layer
1; a charter-scoped gate admits StatusEvolution change-type candidates
only (IS-3); the candidate's change surface must name the subject's
register-declared status surface; the B-11 assessment runtime is
invoked against persisted state with an identity-independent assessment
digest (SHA-256 over `type|subject|detail`); candidate→record linkage
resolution, re-evaluation input assembly and provenance generation
follow; and the outcome persists as an
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS trigger-event record
through the certified Store seam with fail-closed guarantees at record
identity.

The RE-EVALUATE determination lifecycle stage remains deliberately
unimplemented (commission E-10): :7:3 delivers re-evaluation
*foundations* only, per the ratified WI-6 WHAT/HOW separation (:7 owns
candidate record semantics; :9 owns lifecycle execution machinery). No
`internal/store`, `internal/contract/gen` or `contracts/` change was
required, so **DI-4 was not activated** (trigger analysis in D-6).

Trust consumption preserves the certified posture: trust is resolved at
use via TRUST-USE-DECISION and never cached; visibility is evaluated at
access per execution. Governance doctrines hold: Assessment Never
Grants, Engines Propose / Governance Decides, Schema ≠ Governance,
Trust Never Cached, Visibility Evaluated At Access — verified through
executable evidence (D-5), with zero grant paths.

SD-1 was executed as a mandatory inherited discipline: the restart
chain was extended with `foundation-persist` / `-verify` /
`-compare` phases (now 11 phases). All phases exit 0 on filesystem,
sqlite and postgres as separate OS processes; foundation-verify executed
2/2 with the FD estate enumerated 5/5 per provider (1 fixture + 2
canonical + 2 reproduction records); FD record SHA-256s are identical
across providers; linkage is deterministic (det-001 → 2 governance
references, det-002 → 0); the three-way foundation-compare PASSES with
all providers AGREE (cross report `/tmp/lattice-fnd-compare.yaml`).

Three non-blocking disclosures are recorded in D-8 (outcome-class
divergence against the register's empty-allowed trigger-event text,
charter-scoped change-type gate, defence-in-depth evidence-class gate
behind Store-seam IR-4 admission). No open defects; no shadow
implementation.

Deliverables D-1..D-8 accompany this record, plus D-8A Fugue-Fast
Successor Readiness (SR-1..SR-5; recommendation READY; successor
readiness YES) supporting a potential third AF-2 combined act.

## File Inventory (lattice)

```text
internal/evolution/doc.go                 Package documentation; scope and
                                          doctrine posture
internal/evolution/foundation.go          FoundationExecutor; register-
                                          derived fail-closed gates
                                          (subject classes, status
                                          surfaces, outcome enums);
                                          trust resolution at use
                                          (TRUST-USE-DECISION); visibility
                                          evaluation at access
internal/evolution/request.go             Request parsing; closed key
                                          sets; ET-1 on channel
                                          "foundation-request"
internal/evolution/execute.go             13-stage foundation pipeline;
                                          assessment-request build;
                                          linkage resolution; denial
                                          outcomes
internal/evolution/outcome.go             FoundationOutcome construction
                                          and marshal; provenance and
                                          assessment-digest surfaces;
                                          envelope parsing
internal/evolution/record.go              FD-RE-EVALUATION-TRIGGER-AND-
                                          OUTCOME-RECORDS trigger-event
                                          record build
internal/evolution/foundation_test.go     T-series tests (32 tests;
                                          in-package, filesystem
                                          provider)
internal/evolution/provider_test.go       Provider-equivalence tests
                                          (black-box, three providers)
internal/restart/foundation.go            SD-1 seed documents and
                                          foundation-persist/-verify/
                                          -compare phases (additive)
internal/restart/foundation_restart_test.go  Restart tests (4 tests)
cmd/restartcheck/main.go                  -fmanifest flag; foundation
                                          phase wiring in the 11-phase
                                          chain
internal/invocation/invocation.go         KindFoundation ("foundation")
cmd/lattice/main.go                       "foundation" dispatch;
                                          executor registration; usage
                                          line
```

No changes to `contracts/`, `internal/contract/gen`, `internal/store`,
regeneration inputs or generated fixtures. No commits made; commit
authority rests with the Authority.

## Fresh Verification Battery (all green)

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./... -count=1                21 packages ok (32 evolution tests,
                                      2 provider tests, 4 restart
                                      foundation tests; PostgreSQL legs
                                      ran and passed, not skipped)
go run ./cmd/registergen -verify      PASS — empty diff
go run ./cmd/behaviourgen -verify     PASS — 0 orphans
```

SD-1 chain: 11 phases (persist → enumerate-verify → discovery-persist →
discovery-verify → determination-persist → determination-verify →
foundation-persist → foundation-verify → query-persist → query-verify →
verify) exit 0 on filesystem, sqlite and postgres; three-way
foundation-compare PASS.

Live CLI invocation of `lattice foundation` (request `fnd-cli-smoke-001`,
record `fd-re-evaluation-trigger-cli-smoke`) succeeded against a live
store with a full outcome produced — the invocation surface is
production-reachable.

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
D-1    ECOS-F-7-3-d1-evolution-candidate-runtime-report.md
D-2    ECOS-F-7-3-d2-candidate-consumption-report.md
D-3    ECOS-F-7-3-d3-re-evaluation-foundations-report.md
D-4    ECOS-F-7-3-d4-candidate-linkage-provenance-report.md
D-5    ECOS-F-7-3-d5-governance-doctrine-verification-report.md
D-6    ECOS-F-7-3-d6-restart-di4-report.md
D-7    ECOS-F-7-3-d7-test-certification-evidence-report.md
D-8    ECOS-F-7-3-d8-execution-record-recommendations.md
D-8A   ECOS-F-7-3-d8a-fugue-fast-successor-readiness.md
```

## Exclusions Held

No governance authority or grant path; no automatic record advancement;
no lifecycle execution machinery, stimulus, scheduling or distributed
runtime (ECOS-F:9 scope held); no ECOS-F:11 repository operations; no
understanding services; no RE-EVALUATE execution engine — deliberately
deferred to ECOS-F:9 per the ratified WI-6 WHAT/HOW separation. CP4-C5
dependency preservation confirmed: CP-1, CP-2, CP-3 and M-4 remain
preserved. Register Revision 11 unchanged. All thirteen standing pauses
remain unlifted.

## Next Authority Activity

**ECOS-F:7:3 Disposition Review** — requested by name. The Authority
is asked to review the submitted execution package (this record and
D-1..D-8A) against the commissioned acceptance criteria and, if the
evidence supports it, to consider the third Fugue-Fast combined act
(ECOS-F:7:3 Acceptance + ECOS-F:7:4 Commissioning Authority Act) per
D-8A SR-4.
