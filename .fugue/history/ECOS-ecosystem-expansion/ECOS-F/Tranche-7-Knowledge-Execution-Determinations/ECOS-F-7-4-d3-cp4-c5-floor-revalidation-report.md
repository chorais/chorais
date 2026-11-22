# ECOS-F:7:4
# D-3 CP4-C5 Floor Revalidation Report (S-3)

## Status

Deliverable of ECOS-F:7:4 Corpus & CP-4 Preparation, commissioned under
Part II of the Combined ECOS-F:7:3 Acceptance Determination &
ECOS-F:7:4 Commissioning Authority Act. This report records the fresh
floor revalidation battery executed on the final code state of the
lattice repository at the close of this work unit, toward CP4-C5
(CP-1/CP-2/CP-3 floor revalidation). This is preparation evidence
only: no CP-4 certification execution occurred (E-1), and the fresh
re-execution of these floors at CP-4 certification remains the ECOS-F:7:5
obligation. All thirteen standing pauses remain unlifted.

## The CP4-C5 Floor Definition

CP4-C5 requires that every standing certification floor established
before ECOS-F:7 is revalidated fresh against the current code state:

```text
CP-1  structural floor          register generation is byte-stable and
                                behaviour generation is orphan-free:
                                registergen -verify (empty diff) and
                                behaviourgen -verify (0 orphans); build
                                and vet clean across the module

CP-2  behavioural floor         the full go test battery passes with no
                                caching (-count=1); EBR/FBR posture
                                preserved; no regressions against the
                                entering-tranche baseline (ECOS-F:7:0
                                D-6: 18 test-bearing packages at
                                baseline)

CP-3  certification floor       the CP-3-certified discovery/query
                                posture is preserved: the CP-3 corpus
                                estate (28 discovery + 62 query
                                fixtures) remains intact and passing;
                                provider and restart stability posture
                                unchanged
```

All three floors were revalidated fresh this work unit, on the final
code state, after the corpus estates of S-1 were added.

## Fresh Battery Transcript Summary

Executed on the final code state (lattice, Go):

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./... -count=1                21 packages ok (PostgreSQL legs
                                      ran and passed, not skipped)
go run ./cmd/registergen -verify      PASS — empty diff
go run ./cmd/behaviourgen -verify     PASS — 0 orphans
```

The battery is all green with zero cached results (`-count=1`). The
21-package total includes the three new corpus runners introduced by
this work unit (D-1); the corpus estates introduced no new persisted
artefact classes and no new invocation surface.

## Floor Preservation Statements

```text
CP-1 preserved    registergen -verify returns an empty diff and
                  behaviourgen -verify reports 0 orphans — byte-
                  stability evidence that Register Revision 11 and the
                  behaviour matrix are unchanged by ECOS-F:7 work,
                  including this unit's additive corpus estates

CP-2 preserved    the full battery passes -count=1 with the new
                  corpus runners included; the entering-tranche
                  baseline of 18 test-bearing packages has grown to 21
                  by additive conformance work only, with no
                  regressions

CP-3 preserved    the CP-3-certified discovery/query posture is
                  unchanged; no CP-3 surface, corpus or gate was
                  modified by this work unit (additive files only)

M-4  preserved    the milestone posture entering the tranche is
                  intact; no milestone-carrying work was undone or
                  weakened
```

No existing file was modified, no commit was made, and no record was
advanced by any corpus execution (strict zero-delta invariant, D-1).

## Non-Reuse Discipline

This battery is **consolidated evidence, not a pre-executed CP-4
result**. The CP-4 certification at ECOS-F:7:5 shall re-execute the
floors fresh — build, vet, full `go test -count=1` battery,
`registergen -verify`, `behaviourgen -verify` — against the code state
at certification time. Nothing in this work unit discharges that
obligation, and no result herein may be reused as a CP-4 result.

## Standing Pauses

All thirteen standing pauses remain unlifted. Exclusions E-1..E-10
held throughout this work unit, including E-1 (no CP-4 certification
execution) and E-10 (no tranche certification determination).
Register Revision 11 unchanged; CP-1, CP-2 and CP-3 remain preserved
certification floors; M-4 preserved.

## Conclusion

The CP4-C5 floor definition is revalidated fresh on the final code
state: the battery is green, byte-stability is evidenced by
empty-diff and orphan-free verification, and the preservation posture
is complete. The evidence is banked as PREPARED for CP-4; the fresh
re-execution obligation at :7:5 stands explicitly. S-3 is satisfied.

---

This report is submitted for the ECOS-F:7:4 Disposition Review. No
certification execution occurred (E-1); all thirteen standing pauses
remain unlifted; nothing herein is self-accepted.
