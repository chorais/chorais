# ECOS-F:13:1 Verification Evidence Note

Programme: ECOS (ECOS-ecosystem-expansion)
Tranche: ECOS-F:13 — Integration, Hardening and Certification
Work Unit: ECOS-F:13:1 — Conformance and Hardening Assessment
Collected: 2026-12-02

## Purpose

Machine-checkable gate logs collected during ECOS-F:13:1 evidence gathering,
per the assessment-only posture of AUTHORITY-ECOS-F-13-1-COMMISSION-01.
No implementation changes were made. The lattice repository was read and
executed read-only for verification purposes.

## Environment

- Repository: lattice
- HEAD at collection: `56e053637956bdec57cf385d76710d8fadd25383` ("ECOS-F-11 repository capability realisation")
- Working tree: clean (no modifications before or after gate runs)
- Register: `contracts/register.yaml` revision 14 (unchanged)

## Gate Results

| Gate | Command | Result | Log |
| --- | --- | --- | --- |
| Regeneration Gate | `go run ./cmd/registergen -verify` | PASS (empty diff) | `ECOS-F-13-1-registergen-verify.log` |
| Behavioural Corpus Gate | `go run ./cmd/behaviourgen -verify` | PASS (empty diff, 0 orphans) | `ECOS-F-13-1-behaviourgen-verify.log` |
| Test Corpus | `go test ./tests/ -count=1` | `ok github.com/chorais/lattice/tests` | `ECOS-F-13-1-go-test-corpus.log` |

## Interpretation Discipline

These runs are verification evidence only. They do not constitute
certification. Certification artefact production is a subsequent F:13
activity. These logs are effective as evidence from issue and carry no
authority determination; the conformance interpretation of the evidence is
recorded in ECOS-F-13-1-d1-conformance-matrix.md and is ineffective until
AUTHORITY-ECOS-F-13-1-REVIEW-01.
