# ECOS-F-13-2-d1 — Structural-Absence Observability

Work Unit: ECOS-F:13:2 — Conformance Remediation and Hardening
Work Package A (GAP-1 / HR-1)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-13-2-REVIEW-01

---

## 1. Authority Basis

- AUTHORITY-ECOS-F-13-2-COMMISSION-01 §5 (Work Package A)
- ADR-0150 LD-3.1 (ECOS-F-12-8-d6-terminal-determination-package.md; AUTHORITY-ECOS-F-12-8-REVIEW-01 AD-12-8-R3)
- AUTHORITY-ECOS-F-13-1-REVIEW-01 RR-13-1 (Structural-Absence Observability)

## 2. Obligation

ADR-0150 LD-3.1 records structural absence as an observable property of the
determined design: Lattice 1.0 excludes Federation, Cross-Estate
Collaboration and Cross-Boundary Exchange. ECOS-F:13:1 (RR-13-1) recorded
that the realised estate demonstrated this exclusion by absence of evidence
rather than by observability artefacts. This work package produces the
missing artefacts: repeatable, machine-checkable, reviewable,
certification-grade proof that the excluded planes are absent from the
realised estate.

## 3. Realisation

| Artefact | Path |
|---|---|
| Absence gate (library) | `lattice/internal/absence/absence.go` |
| Absence CLI | `lattice/cmd/absencecheck/main.go` |
| Absence validation corpus | `lattice/tests/absence_validation_test.go` (AV-1 .. AV-8) |
| Machine-readable report | `go run ./cmd/absencecheck -report <path>` |

## 4. Gate Design

The gate scans identifiers only — never comments, strings or prose. Lattice
doctrine legitimately discusses the excluded planes in ADR prose and
refusal-path marker strings; those are doctrine, not structure.

### 4.1 Scanning surface (AB-1 .. AB-4)

| Check | Surface | Scope |
|---|---|---|
| AB-1 | Register class identifiers | `contracts/families/*.yaml` class-ids |
| AB-2 | Generated contract layer | declaration names in `internal/contract/gen` |
| AB-3 | Realised source | all `.go` under `internal/` + `cmd/` — declarations and all identifier uses; `testdata/` excluded |
| AB-4 | Command surface | `cmd/` directory names |

### 4.2 Negative-guard presence (AB-5 .. AB-7)

A scan that finds nothing is only strong if the guards that would refuse are
present. The gate therefore also verifies the presence of the doctrine's
negative guards, making the refusal behaviour observable rather than
accidental:

| Check | Guard | Target |
|---|---|---|
| AB-5 | PKG-9 | `internal/platform/package.go` federation-semantics prohibition marker |
| AB-6 | VIS-CLASS-MESH | `internal/behaviour/visibility.go` mesh visibility classification |
| AB-7 | FF-3 / FF-9 | `internal/authoritytrust/gate.go` `FailureOriginUnestablishable` / `FailureProvenanceUnanswerable` markers |

Guard absence is a failing check verdict, not an execution error: a missing
guard is a finding for review.

### 4.3 Forbidden-stem list

The stem list is deliberately narrow — the LD-3.1 excluded planes only:

```
federat, collaborat, crossestate, crossboundary
```

`instrument`, `exchange` and `bridge` are **forbidden stems** (never
scanned): the realised estate legitimately carries `GoverningInstrument`
(determination plane) and `Exchange*`/`Bridge*` enum values in the ratified
register (relationship and agreement classes that pre-date and are
independent of the F:12 federation determination). Scanning them would
produce false positives against accepted doctrine. The stem-list discipline
is itself guarded by `TestAbsenceStemListDiscipline`.

### 4.4 False-positive analysis (recorded for review)

The narrow list was verified against the real estate by a throwaway
go/parser scan: every identifier matched by the four stems was examined and
none is a legitimate construct of an excluded plane. Conversely, widening
the list to the intuitively plausible stems above was examined and
**rejected** with concrete counter-examples recorded in §4.3. The gate
observes the excluded F:12 planes only — federation, cross-estate
collaboration and cross-boundary exchange as realised constructs.

## 5. Verification Evidence

### 5.1 Golden estate (AV corpus, `tests/absence_validation_test.go`)

The golden run against the real repository estate scans 46 register classes
and 181 Go files and returns `ABSENCE: PASS` (exit 0):

| Test | Verifies |
|---|---|
| AV-1 | Golden real-estate run passes |
| AV-2 | Register class-id detection (planted class-id in dark tree) |
| AV-3 | Generated contract layer detection (`FederationParticipant` decl) |
| AV-4 | Realised-source detection (declaration + identifier use) |
| AV-5 | Command-surface detection (planted cmd directory) |
| AV-6 | Comment/string immunity (planted prose is never flagged) |
| AV-7 | Guard non-vacuity (missing guard is a failing verdict) |
| AV-8 | Stem-list discipline |

### 5.2 Dark corpus

All planted violations live in `t.TempDir()` trees only. The real corpus is
never modified; absencecheck against the real estate would fail permanently
if violations were planted there.

### 5.3 CLI execution record

```
$ go run ./cmd/absencecheck
AB-1 .. AB-7  PASS (46 classes, 181 files)
ABSENCE: PASS   (exit 0)
```

Log: `tests/results/ECOS/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/ECOS-F-13-2-absencecheck.log`

## 6. Authority-Axis Statement

- **Where authority does not live:** in the scan results. A passing absence
  scan grants nothing, admits nothing and confers no authority; absence of
  an identifier is a structural observation, not an authorisation.
- **Where authority does live:** in the Programme Authority review act that
  accepts this evidence (AUTHORITY-ECOS-F-13-2-REVIEW-01) and, for the
  excluded planes themselves, in the accepted F:12 determinations (ADR-0150
  LD-3.1; ADR-0148 authority-boundary doctrine).
- **What authority is exercised:** none. The gate is read-only; it writes
  no record, mutates no surface and refuses nothing at runtime.
- **What authority is prohibited:** the gate may not remove, edit or
  "clean up" any construct it finds in an excluded plane. A finding is
  routed to review; deletion would be an unauthorised architectural act.

## 7. Disposition

GAP-1 closed; HR-1 completed. Structural absence is now observable by
machine-checkable, certification-grade evidence with guard non-vacuity.
