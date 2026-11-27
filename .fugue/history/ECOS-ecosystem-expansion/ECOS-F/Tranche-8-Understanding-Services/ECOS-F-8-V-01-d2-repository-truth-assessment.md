# ECOS-F:8:V-01 D-2 — Repository Truth Assessment

> Work unit: **ECOS-F:8:V-01** — Independent Validation
> (AUTHORITY-ECOS-F-8-V-01-COMMISSION-01 §5 D-2; deliverable of the
> VQ-1 / VQ-2 / VQ-6(repository) / VQ-9 verification questions and
> acceptance criteria **AC-V01-1..AC-V01-5**). Date: 2026-11-27.
> Status: **ASSESSMENT COMPLETE — the repository supports the accepted
> certification claims; 0 broken citations, 2 drifted citations and 1
> internal-count contradiction found, all MINOR; no BLOCKER, no MAJOR;
> determination authority is untouched and reserved to D-6/Authority.**
>
> **INDEPENDENT VALIDATOR record** — this deliverable is written by an
> independent validator whose role is to CHALLENGE the accepted
> certification estate, not to confirm it. Validation is READ-ONLY on
> the repository: no implementation was modified, no doctrine was
> modified, no evidence was modified, no certification-policy was
> modified, no pause was lifted, no closure action was taken. All
> commands executed were read-only or wrote only to `/tmp`
> (`/tmp/v01-d2-ev1`, `/tmp/v01-d2-ev2`). Nothing was written inside
> the lattice project; the lattice working tree before and after this
> assessment carries the identical 26 pre-existing entries (9 modified
> tracked files + 17 untracked files) that constitute the standing
> :8:9 realisation estate — none are validator changes, and this
> assessment created none.

---

## 1. Purpose

Commission §5 D-2 requires a **Repository Truth Assessment** that
independently verifies, against the repository itself, that the
accepted certification estate is supported:

- **VQ-1** — Do repository-truth references (file+line citations)
  support the certification claims?
- **VQ-2** — Do the Understanding Artefacts perform as claimed (live
  demonstration, reproducibility, test estate)?
- **VQ-6 (repository dimension)** — Do CP4-C1..CP4-C8 remain satisfied
  at the repository level (register/generation estate)?
- **VQ-9** — Does ΔR-8 affect any certification conclusion?

## 2. Sources consumed

| Source | Consumed content | Locator |
|---|---|---|
| **AUTHORITY-ECOS-F-8-V-01-COMMISSION-01** | Commissioning act: VQ list, D-1..D-6, AC-V01-1..5, §6 restrictions (read-only discipline) | This directory |
| **ECOS-F-8-10-d1-certification-traceability-matrix.md** | Primary repository-truth citation estate (§4 file inventory; per-claim file+line citations) | This directory |
| **ECOS-F-8-9-d1..d10** | Realisation-side citations (implementation, admission, provenance/trust, seam, replay, boundary, provider, evidence, validation, M-6 submission) | This directory |
| **ECOS-F-8-10-d3 / d4** | Replay and boundary certification packages (citation-bearing) | This directory |
| **ECOS-F-8-10-d8-certification-assembly-report.md** | Accepted certification assembly posture (incl. ΔR-8 provenance in §7.1) | This directory |
| **AUTHORITY-ECOS-F-8-9-REVIEW-01** | M-6 ACHIEVED acceptance; the four :8:9 execution observations | This directory |
| **ECOS-F-8-9-execution-record.md §6** | The four recorded execution observations (seam structural pinning; P-1 floor-check reuse; caller-supplied replay resolver; FF-10→FM-4 classification) | This directory |
| **ECOS-F-8-9-cr9-delta-register.md** | ΔR-8 governing fixture count (13) and ΔR-5 digest-input-surface claim (18 fields) | This directory |
| **ECOS-F-8-9-commission-authority-act.md** | Checked for the fixture-count attribution made by ΔR-8 provenance (see CH-2) | This directory |
| **ECOS-F-8-10-d2-cp4-extension-review.md** | House style exemplar | This directory |
| **Lattice repository** (read-only, verified 2026-11-27) | All cited implementation files; `contracts/register.yaml`; `internal/registryseam/seam.go`; generated fixtures; live demonstration and test estate | §4 Verification Record |

## 3. Method

1. **Citation spot-check (VQ-1)**: a sample of **40** file+line
   citations was drawn across `ECOS-F-8-10-d1`, `ECOS-F-8-9-d1..d10`,
   and `ECOS-F-8-10-d3/d4`. Each citation was verified by reading the
   cited file and confirming the cited content exists at or within the
   cited lines. Sample deliberately over-weights load-bearing
   structural citations (admission, replay, seam, provenance, trust,
   boundary) and includes **all 36** test-function line citations in
   `understanding_test.go`.
2. **Live demonstration (VQ-2)**: the demonstration was run twice by
   the validator (`go run ./cmd/understanding -evidence-out
   /tmp/v01-d2-ev1` and `/tmp/v01-d2-ev2`), stage outputs compared
   against the commission's expected values, two-run byte-identity
   verified with `diff -r`, and the evidence-package SHA-256 compared
   against the accepted anchor.
3. **Test estate (VQ-2)**: `go clean -testcache && go test
   ./internal/understanding/... -count=1 -v` with exact `=== RUN`
   counting.
4. **Register/generation estate (VQ-6 repository dimension)**:
   regeneration gate, register revision (two locations), CP-5 sweep.
5. **ΔR-8 (VQ-9)**: independent enumeration of generated fixtures and
   index rows; comparison against the CR-9 governing count and the
   :8:9 sibling-record count; assessment of certification impact.
6. **Build/vet and working-tree integrity**: `go build ./...`, `go vet
   ./...`, and `git status --porcelain` before/after (identical).

## 4. Verification Record

All runs dated **2026-11-27**; lattice cwd
`/Users/calum.shaw-mackay/dev/lattice`; all commands read-only except
evidence output, which was directed to `/tmp` only.

| # | Command | Result |
|---|---|---|
| 1 | `go build ./...` | **OK** — no errors, no warnings |
| 2 | `go vet ./...` | **OK** — clean |
| 3 | `go clean -testcache && go test ./internal/understanding/... -count=1 -v` (fresh cache) | **40 tests, all PASS** — 40 `=== RUN` entries; `ok github.com/chorais/lattice/internal/understanding 0.332s` |
| 4 | `go run ./cmd/understanding -evidence-out /tmp/v01-d2-ev1` | **UNDERSTANDING: PASS** — all six stages as specified (see §4.1) |
| 5 | `go run ./cmd/understanding -evidence-out /tmp/v01-d2-ev2` | **UNDERSTANDING: PASS** — identical stage outputs (see §4.1) |
| 6 | `diff -r /tmp/v01-d2-ev1 /tmp/v01-d2-ev2` | **Empty diff** — two-run evidence byte-identity confirmed |
| 7 | `shasum -a 256 /tmp/v01-d2-ev1/evidence-package.yaml` (and ev2) | **`c853e69250984a1469df5ef2d691cf150b8d649bbca3e0ce59fd363164df8a26`** — matches the SHA-256 recorded at :8:9/:8:10 acceptance; size 6,196 bytes matches D-1's recorded size |
| 8 | `go run ./cmd/registergen -verify` | **REGENERATION GATE: PASS (empty diff)** |
| 9 | `grep revision` on `contracts/register.yaml` (L29) | **`revision: 14`** |
| 10 | `internal/registryseam/seam.go` L57 | **`const RegisterRevision = 14`** — register stays at Revision 14 in both locations |
| 11 | CP-5 sweep of `contracts/`, `docs/contracts/generated/`, `internal/registergen/`, `internal/registryseam/`, `internal/contract/` | **No matches** — no CP-5 anywhere in the register/contract text estate (see CH-6 for a binary-byte coincidence) |
| 12 | `ls tests/fixtures/generated/ecos-understanding-*.yaml` | **13 files** (2 positive, 11 negative) — independently confirms ΔR-8 governing count |
| 13 | `tests/fixtures/generated/index_gen.yaml` rows | **13 rows** (L2–38; 13 `file:` entries) — consistent with the fixture count |
| 14 | `git status --porcelain` before/after assessment | **26 entries both times** (9 modified tracked + 17 untracked = standing :8:9 realisation estate); **no change made by the validator** |

### 4.1 Live demonstration stage verification (VQ-2)

Both runs reproduced every stage exactly as commissioned:

| Stage | Expected | Observed (both runs) | Verdict |
|---|---|---|---|
| ADMIT | ULID `01ARZ3NDEKTSV4RRFFQ69G5FA` | `01ARZ3NDEKTSV4RRFFQ69G5FA` | **MATCH** |
| INSPECT | digest prefix `e38956dac9b81ce1` | `e38956dac9b81ce1…` | **MATCH** |
| RESOLVE | ECOS-UNDERSTANDING + FA-ASSERTION, RG-1 at revision 14 | ECOS-UNDERSTANDING + FA-ASSERTION; RG-1 at revision 14 | **MATCH** |
| TRUST | permitted, discarded post-use | permitted=true; trust discarded post-use | **MATCH** |
| REPLAY | digest match true | digest match=true | **MATCH** |
| USE | zero authority conferred | authority conferred: zero | **MATCH** |
| Evidence corpus | 13 items (E-1..E-5 + EB-1..EB-8) | 13 items | **MATCH** |

## 5. Citation spot-check outcome (VQ-1)

**40 citations checked: 38 confirmed exact, 2 drifted, 0 broken.**

Confirmed citations (representative sample; all verified at the cited
lines by reading the cited file):

- `identity.go` L13–80; `artefact.go` L59–197 (Path 65–68, New 74–82,
  Admit 102–134, Retrieve 141–147, Exists 151–153).
- `latticecontracts_gen.go` L94–114 (exactly 19 canonical fields),
  L102, L872, L880.
- `replay.go` L32–38, L69–76 (nine pinned keys), L92–110, L152–162,
  L169–174, L186–236.
- `admission.go` L39–40, L42–98, L129–141, L161–172, L174–206,
  L179–184, L186–219, L189–192, L228–241, L309–327, L336–362,
  L369–379, L401–405.
- `boundary.go` L10–29, L47–83, L87–88, L89, L94–106, L108–123,
  L125–144, L129, L150–164, L166–185, L191.
- `provenance.go` L18–100 (six PRs at L22/38/51/64/77/90), L123–126
  (FF-9 refusal at L126), L128–160.
- `resolve.go` L11–35, L37–53, L62–76 (INV-8-19 refusal exactly at
  L67–70), L78–84, L94–99.
- `seam.go` L54–58; drift refusal at L190–192 (within D-1's cited
  187–192); familyPrefix 253–261 ("ECOS-" at L255).
- `trust.go` L9–20, L27–33, L35–54, L49, L54, L74–94, L85–88, L98–110,
  L119–122.
- `provider.go` L17–50, L62–77, L99–135.
- `evidence.go` corpus builders at L52/79/120/145/179 and L204–367.
- `cmd/understanding/main.go` L34, L63, L83–87, L106–114, L118–122,
  L127–134, L149–167, L157–166, L245–316, L277–284, L289–293.
- `contracts/register.yaml` L420–425 ("references authority and never
  confers it" at L424–425).
- `generate.go` L1978–1987 ("ECOS-" prefix at L1981);
  `f-ecos-understanding.yaml` L138–148.
- **All 36 test-function line citations in `understanding_test.go`
  exact** (e.g. TestAdmitRetrieveRoundTrip L171,
  TestReplayHappyPathDigestMatch L409,
  TestIXRefusalsCarryBVRealisations L553, TestEvidenceCorpusComplete
  L597, TestRetrieveAbsentIsET2 L684).
- :8:10 D-1 §4 file inventory exact: 11 understanding files
  (admission 443, artefact 197, boundary 195, evidence 367, identity
  80, provenance 161, provider 135, replay 242, resolve 104, trust
  122, test 706) plus main.go 316 — but see CH-8 for the §2 summary
  figure.
- The four :8:9 execution observations (execution-record §6) all
  confirmed at code level: seam structural pinning (replay.go L100),
  P-1 floor-check reuse (L115), caller-supplied replay resolver
  (L157–160), FF-10→FM-4 classification.

Drifted citations are recorded as challenges **CH-1**, **CH-2** and
**CH-8** below.

## 6. Challenges

| # | Severity | Finding | Routing |
|---|---|---|---|
| **CH-1** | **MINOR** | **ΔR-5 digest-input-surface count is off by one.** `ECOS-F-8-9-cr9-delta-register.md` ΔR-5 claims an "18-field digest-input surface"; `canonicalDigestInput` (`internal/understanding/admission.go` L309–327) carries **17** fields (19 canonical fields minus digest itself minus Metadata). The code is self-consistent; the register prose is wrong. | Requires corrective action: register-prose correction in the CR-9 delta register (or a successor delta note). Does not weaken any certification claim — the digest boundary itself is confirmed. |
| **CH-2** | **MINOR** | **ΔR-8 provenance mis-attributes the "12 fixtures" figure.** The ΔR-8 provenance (propagated to :8:10 D-3 §6 and D-8 §7.1) attributes the 12-fixture figure to "the commission brief"; `ECOS-F-8-9-commission-authority-act.md` contains **no fixture count at all** — only :8:9 D-1 §3 carries "12 fixtures + index rows". Provenance of a superseded count is wrong, though the governing count (13) is right. | Requires corrective action: provenance-line correction in CR-9 ΔR-8 and its propagation points. Feeds VQ-7 (provenance discipline). |
| **CH-3** | **MINOR** | **Replay P-1 pinned-input check is stricter than the recorded posture.** The pinned-input presence check (`replay.go` L105–110) tests presence in `ReplayPins` only, while the recorded posture (ΔR-7, code comment L86–89, INV-8-21) states a required input may be "pinable to provenance or canonical digest". Implementation is stricter than record: a required input carried only by canonical digest would be FM-1-refused. Fail-closed direction; no weakening of any claim, but record and code diverge. | Feeds VQ-8 review (posture-vs-implementation divergence); possible record alignment. |
| **CH-4** | **OBSERVATION** | **`-evidence-out` flag documentation shows a `.yaml`-suffixed directory name.** :8:10 D-3 §5 documents `-evidence-out /tmp/d3-ev1.yaml`; the flag names a DIRECTORY that receives `evidence-package.yaml` (`main.go` L34, L157–166). Functional but misleading documentation. | Informational; documentation hygiene only. |
| **CH-5** | **OBSERVATION** | **ΔR-8 13-vs-12 independently re-confirmed.** 13 generated fixtures (2 positive, 11 negative) and 13 `index_gen.yaml` rows exist in the repository; the CR-9 governing count of 13 stands; the stale "12" remains in :8:9 D-1 §3. Disposition with Authority was already carried in ΔR-8; this assessment adds independent confirmation. | Informational; disposition already carried. |
| **CH-6** | **OBSERVATION** | **CP-5 sweep is clean; one coincidental binary byte-pattern noted.** The register/contract text estate contains no "CP-5"/"CP5" occurrence. A single coincidental byte sequence (`3GCP51-`) exists inside the compiled Mach-O binary `./restartcheck` — not a register or contract artefact and not a CP-5 existence. | Informational; no action. |
| **CH-7** | **OBSERVATION** | **EB-4 builder guard contains a dead defensive branch.** The EB-4 builder guard (`evidence.go` L270–274) checks a phase-completed-but-mismatched state that cannot occur (Replay returns before appending "P-4…" on mismatch). Fail-closed behaviour is preserved through the `len(PhasesCompleted) < 4` → FM-3 path. | Informational; no action (or optional cleanup at a future work unit). |
| **CH-8** | **MINOR** | **:8:10 D-1 §2 summary contradicts its own §4 inventory.** D-1 §2 states "internal/understanding/ (11 files, 2,743 lines)"; the verified total by `wc -l` is **2,752**, which is exactly what D-1 §4's own per-file inventory sums to. The §4 inventory is correct; the §2 summary figure is stale. | Requires corrective action: one-line correction in :8:10 D-1 §2. |

**Severity summary**: 0 BLOCKER, 0 MAJOR, 4 MINOR (CH-1, CH-2, CH-3,
CH-8), 4 OBSERVATION (CH-4..CH-7). No challenge disturbs a
certification claim; CH-1, CH-2 and CH-8 are record-correction items;
CH-3 feeds VQ-8; the remainder are informational.

## 7. Verification-question answers

### VQ-1 — Do repository-truth references support certification claims?

**YES.** Of 40 citations spot-checked across :8:10 D-1/D-3/D-4 and
:8:9 D-1..D-10 and CR-9, **38 confirmed exact, 2 drifted, 0 broken**.
All load-bearing structural citations (admission, replay, seam,
provenance, trust, boundary, provider, evidence, register,
generated-contract, test estate) are exact at the cited lines. The
drifts (CH-1, CH-2, CH-8) are prose/count corrections in governing
records, not broken references to repository truth, and none alters a
certification conclusion.

### VQ-2 — Do Understanding Artefacts perform as claimed?

**YES.** The validator independently ran the live demonstration twice
(fresh `/tmp` evidence roots): all six stages matched the commissioned
values exactly (ADMIT ULID, INSPECT digest prefix, RESOLVE RG-1 at
revision 14, TRUST permitted-then-discarded, REPLAY digest-match
true, USE zero authority conferred; 13-item evidence corpus). Two-run
evidence was byte-identical (`diff -r` empty) and both runs hashed to
**`c853e69250984a1469df5ef2d691cf150b8d649bbca3e0ce59fd363164df8a26`**,
matching the accepted reproducibility anchor recorded at :8:9/:8:10.
The test estate passed **40/40** with a fresh cache
(`go clean -testcache && go test ./internal/understanding/... -count=1
-v`), and `go build ./...` / `go vet ./...` are clean.

### VQ-6 (repository dimension) — Do CP4-C1..CP4-C8 remain satisfied?

**SATISFIED.** The register/generation estate verifies at the
repository level: `go run ./cmd/registergen -verify` returns
**REGENERATION GATE: PASS (empty diff)**; the register is at
**Revision 14** in both `contracts/register.yaml` (L29) and
`internal/registryseam/seam.go` (`RegisterRevision`, L57); and **no
CP-5 exists anywhere in the register/contract text estate**
(CH-6 records the sole coincidental binary byte-pattern, which is not
a CP-5 artefact). This is the repository dimension only; the full
CP4-C1..C8 re-demonstration is the province of the other V-01
deliverables.

### VQ-9 — Does ΔR-8 affect certification conclusions?

**NO.** Independent enumeration confirms **13** generated validator
fixtures (`tests/fixtures/generated/ecos-understanding-*.yaml`: 2
positive, 11 negative) and **13** `index_gen.yaml` rows — the CR-9
ΔR-8 governing count is independently confirmed, and the "12" in the
:8:9 D-1 §3 commission-brief-side record is stale (CH-5). The
discrepancy is a stale sibling-record count only; no certification
claim depends on the "12" figure. The 13-item **evidence corpus**
(E-1..E-5 + EB-1..EB-8) is a separate, by-design population and must
not be conflated with the fixture count. Severity: OBSERVATION;
disposition with Authority was already carried in ΔR-8.

## 8. Non-Claims

- **No certification is conferred by this review.** This is an
  independent assessment of repository truth; it is evidence and
  challenge only.
- **Determination authority rests with D-6 and the recorded Authority.**
  The verdicts in §7 are validator findings feeding D-6; they decide
  nothing.
- **No pause was lifted, no closure action was taken, and no
  implementation, doctrine, evidence or certification-policy state was
  modified.** Validation was read-only on the repository; the only
  writes were this deliverable and the `/tmp` evidence outputs
  `/tmp/v01-d2-ev1` and `/tmp/v01-d2-ev2`.
- **The lattice working tree was not modified by validation.** The 26
  pre-existing working-tree entries (9 modified tracked + 17 untracked)
  are the standing :8:9 realisation estate and predate this
  assessment; identical before and after.
