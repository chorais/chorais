# ECOS-F:7:2
# D-8 Execution Record & Recommendations

## Status

Deliverable of ECOS-F:7:2 Determination Artefacts, Persistence & Status
Evolution, executed under Part II of the Combined ECOS-F:7:1 Acceptance
Determination & ECOS-F:7:2 Commissioning Authority Act. This report records
the execution narrative, the submission statements, the exclusions review,
the :7:1 recommendation adoption review, and recommendations to the next
work unit.

## Execution Narrative

1. Determination runtime realised in the additive package
   `internal/determination/` (propose + determine executors, request
   parse, artefact builders, outcomes) hosted on the invocation estate
   (`internal/invocation` KindPropose/KindDetermine; `cmd/lattice`
   dispatch).
2. Integration testing surfaced one real executor defect (ladder
   derivation resolved the status field against the candidate class
   instead of the realised subject class — every propose failed
   closed). Corrected and regression-covered; the fail-closed posture
   held throughout and no incorrect artefact was produced or persisted.
3. Roles transcription shape resolved against the contract-layer
   sequence-of-mappings requirement: request-side scalar roles are
   transcribed deterministically to `{role: <role>}` mapping elements in
   the governance artefact.
4. Trust consumption preserved (tri-phase no-cache, divergence, zero
   matched postures lawful); visibility evaluated at access per
   execution; zero grant paths swept.
5. Full test estate written and executed (35 determination tests, 24
   restart-package tests); full fresh battery green.
6. SD-1 restart chain realised additively (determination-persist /
   determination-verify / determination-compare; `-detmanifest`),
   executed as separate OS processes across all three providers, with
   three-way equivalence PASS.
7. CLI smoke executions through the production command (propose,
   determine, duplicate-identity collision) recorded invocation
   reachability.

## Submission Statements (commission-required)

```text
DI-4 Activated / Not Activated        NOT ACTIVATED (trigger analysis
                                      in D-6)
SD-1 Executed / Not Executed          EXECUTED (D-6)
Trust Never Cached Preserved          PRESERVED (D-4, D-5)
Assessment Never Grants Preserved     PRESERVED (D-5)
Register Revision 11 Changed          UNCHANGED (registergen -verify
/ Unchanged                           empty diff; contracts/ untouched)
Successor Readiness: Yes / No         YES (D-8A)
```

## Exclusions Review (commission exclusions held)

```text
no governance authority                   HELD (D-5; zero grant paths)
no automatic record advancement           HELD (subject records unmutated;
                                          no advancement path exists)
no evolution-candidate runtime            HELD (re-evaluation reserved to
                                          :7:3)
no runtime distribution                   HELD (no stimulus, scheduling
                                          or lifecycle machinery)
no repository operations                  HELD (no OP-x, no registry mode,
                                          no indexing/pagination)
no understanding services                 HELD (no B-10/IA-05 surface)
```

## :7:1 Inheritance Recommendations — Adoption Review

```text
1 Store-seam persistence      ADOPTED — no store change (D-2/D-6)
2 DI-4 expected activation    ADDRESSED — trigger did not arise; DI-4 NOT
                              ACTIVATED with recorded analysis (D-6)
3 governance_proposals tally  ADOPTED — uniform across outcome kinds (D-1)
4 digest precedent            ADOPTED — proposal_digest over
                              type|subject|detail (D-1/D-3)
5 SD-1 restart discipline     ADOPTED — new artefact classes restart-
                              certified (D-6)
6 corpus reuse                ADOPTED — corpus and fixtures unmodified;
                              both regeneration gates PASS empty diff
7 watch items                 W-1 register boundary HELD (Revision 11
                              unchanged); W-2 DI-4 test budget NOT
                              CONSUMED (no activation); W-3 R-6 wording
                              unchanged (no re-evaluation scope entered)
```

## Repository Truth

Every claim in this package routes claim → code → test → fixture →
evidence:

```text
claim: propose/determine runtime     code: internal/determination/
test: 35 determination tests         fixture: generated corpus (unmodified)
evidence: D-7 battery + D-7 live invocation + D-6 restart chains
```

No documentation-only implementation claim; no shadow implementation.

## Verification Battery Summary

```text
go build ./...                       PASS
go vet ./...                         PASS
go test ./... -count=1               20 packages ok (PostgreSQL legs ran)
go run ./cmd/registergen -verify     PASS — empty diff
go run ./cmd/behaviourgen -verify    PASS — empty diff, 0 orphans
restartcheck full chain (9 phases)   PASS ×3 providers
determination-compare                PASS (3/3 pair agreements)
CLI smoke (propose/determine/ET-1)   PASS
```

## Recommendations to the Next Work Unit (:7:3)

1. **Re-evaluation is the :7:3 core.** The lifecycle stage-6 RE-EVALUATE
   is deliberately unimplemented; evolution-candidate assessment and
   mesh re-evaluation foundations (IS-4/IS-5/R-6) should build on the
   candidate records this unit persists, not re-derive them.
2. **Candidate consumption, not duplication.** Read FF-EVOLUTION-CANDIDATE
   through the certified Enumerate/Retrieve surfaces; the candidate
   artefact shape (subject, evidence, suggested change, reason, summary,
   status) is the stable consumption contract.
3. **Digest and tally precedents.** Reuse the proposal digest and
   governance-proposals tally disciplines so CP-4 evidence stays uniform
   across outcome kinds.
4. **SD-1 inherits again.** Any new persisted state at :7:3 must extend
   the restart chain (additive pattern now proven twice: discovery,
   determination).
5. **Store seam first.** :7:2 moved no store semantics; :7:3 should
   equally ride the certified seam before considering any extension. DI-4
   remains armed.
6. **Corpus additive.** Continue extending fixtures additively; both
   regeneration gates are the floor evidence.

## Next Authority Activity

ECOS-F:7:2 Disposition Review, upon submission of this execution package
(D-1..D-8, D-8A, execution record).
