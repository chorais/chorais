# ECOS-F:7:5
# D-5 CP4-C5 CP-1/CP-2/CP-3 Floor Revalidation Report (M-5; CP4-C5)

## Status

Execution deliverable of work unit ECOS-F:7:5 "CP-4 Certification"
(milestone M-5), commissioned under Part II of the Combined
ECOS-F:7:4 Acceptance Determination & ECOS-F:7:5 CP-4 Certification
Commissioning Authority Act (fourth Fugue-Fast AF-2 activity),
certification target CP-4 (Knowledge Execution Certification, ratified
at charter approval CA-F-2). This report records the fresh revalidation
of the three standing certification floors CP-1, CP-2 and CP-3 against
the final code state of the lattice repository, and records the
per-component certification verdict for CP4-C5 as execution evidence.
Every evidence item in this report was executed fresh 2026-11-22 this
session (MR-1: no evidence reuse — the :6:5 and :7:4 floor results are
cited as provenance only). The CP-4 certification determination itself
remains an act of the Authority: nothing herein is self-accepted, no
tranche is certified, nothing is closed. All thirteen standing pauses
remain unlifted.

## The CP4-C5 Floor Definition

CP4-C5 requires that every standing certification floor established
before CP-4 is revalidated fresh against the current code state:

```text
CP-1  structural floor       Register Revision 11 / layer-1 byte-
                             stability — the registergen regeneration
                             gate must return an empty diff against
                             the authoritative Register

CP-2  behavioural floor      the behaviourgen corpus must remain
                             orphan-free (empty diff, 0 orphans) and
                             the full go test battery must pass with
                             no caching (-count=1)

CP-3  certification floor    the discovery/query conformance corpus —
                             28 discovery + 62 query fixtures under
                             tests/fixtures/{discovery,query}/ (:6
                             SI-4 reuse) — remains intact and passing;
                             included in the fresh battery via the
                             tests package, ran green
```

The provider and restart floors are carried by CP4-C6 (D-6) and are
not restated here.

## Fresh Revalidation Transcript (MR-2/MR-3)

Executed fresh 2026-11-22 this session, on the final code state of
`/Users/calum.shaw-mackay/dev/lattice`, all batteries rerun from that
state with no caching:

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./... -count=1                21 packages ok, 0 FAIL
                                      PostgreSQL legs executed, not
                                      skipped: internal/store/postgres
                                      7.4s; corpus provider legs in the
                                      assessment, determination and
                                      evolution packages each ~10-12s
go run ./cmd/registergen -verify      PASS — REGENERATION GATE: PASS,
                                      empty diff
go run ./cmd/behaviourgen -verify     PASS — BEHAVIOURAL CORPUS GATE:
                                      PASS, empty diff, 0 orphans
```

## Byte-Stability Evidence

The empty registergen diff is byte-stability evidence that Register
Revision 11 and the layer-1 generated surface are unchanged: the
authoritative Register regenerates to the identical bytes from the
current code state. The empty behaviourgen diff with 0 orphans is the
behavioural counterpart: the behaviour matrix regenerates identically
and no corpus entry has lost its covering behaviour. Together these
gate the CP-1 structural floor and the corpus half of the CP-2
behavioural floor; the battery half is the 21-package `-count=1` green
run above, which also carries the CP-3 discovery/query corpus (28+62
fixtures) green inside the tests package.

```text
CP-1 floor   revalidated fresh — REGENERATION GATE: PASS, empty diff;
             Register Revision 11 byte-stability and layer-1 integrity
             intact

CP-2 floor   revalidated fresh — BEHAVIOURAL CORPUS GATE: PASS,
             empty diff, 0 orphans; full battery 21 packages ok,
             0 FAIL, -count=1

CP-3 floor   revalidated fresh — the :6 SI-4 discovery/query corpus
             estate ran green within the fresh battery; provider and
             restart stability posture carried by D-6
```

## Non-Reuse Discipline (MR-1)

The floors were last verified at ECOS-F:6:5 (CP-3 certification) and
at ECOS-F:7:4 D-3 (preparation revalidation). Both prior results are
cited here as **provenance only**: they establish which floors exist
and were previously green. The certification evidence for CP4-C5 is
exclusively **this session's fresh re-execution on 2026-11-22**, from
the final code state, with `-count=1` and fresh generator runs. No
prior floor result is reused, no cached result is counted, and nothing
in this report discharges a prior unit's obligation by reference.

## Component Verdict

| ID | Component | Fresh CP4-C5 evidence | Determination |
|---|---|---|---|
| CP4-C5 | CP-1/CP-2/CP-3 floor revalidation | all three floors revalidated fresh 2026-11-22 on the final code state: battery green (21 packages, 0 FAIL, PostgreSQL legs executed), registergen and behaviourgen gates PASS with empty diffs, :6 SI-4 corpus green — transcript above | **CERTIFIED — PASS** |

Per MR-6, the certification fails if any CP4 component fails; no
component of CP4-C5 failed.

## Exclusions Held (E-1..E-5)

All five commission exclusions held throughout: no tranche closure
(E-1), no validation execution (E-2), no closure determination (E-3),
no ECOS-F:9 scope (E-4), no ECOS-F:11 scope (E-5). Mandatory rules
MR-1..MR-4 are satisfied as evidenced herein; MR-5 (repository-truth
inspection) is discharged by the separate deliverable D-8.

## Submission for Determination

This report is submitted to the Authority as execution evidence toward
the ECOS-F:7:5 Certification Determination. The CP4-C5 component
verdict **CERTIFIED — PASS** is recorded as execution evidence only;
the CP-4 certification determination itself remains an act of the
Authority. Nothing herein is self-accepted, no tranche is certified,
and no closure act occurs. All thirteen standing pauses remain
unlifted.

End of D-5.
