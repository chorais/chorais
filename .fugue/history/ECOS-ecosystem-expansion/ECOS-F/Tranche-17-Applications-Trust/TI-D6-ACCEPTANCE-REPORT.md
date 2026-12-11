# TI-D6 — Acceptance Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D6 (Acceptance Report)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This report consolidates the acceptance evidence of the Tension Primitive
Realisation: release gates TI-R1..TI-R11, the acceptance battery TIT-1..TIT-23
(with the TI-5A advisory-integrity extension TIT-15..TIT-23), the TI-5A
amendment adoption, disclosure of the two derivation fixes made within the
unaccepted derivation revision, and boundary-preservation evidence. All
determinations herein are evidence-backed; the Authority is asked to
adjudicate acceptance.

## 2. Release Gates — TI-R1..TI-R11

| Gate | Determination | Evidence |
|---|---|---|
| TI-R1 Package created | **DISCHARGED** | `internal/tension/` exists (model.go, contracts.go, assessment.go, derive.go, replay.go — five-file reference decomposition of TDI-D2, stdlib-only) |
| TI-R2 Determinism suite passing | **DISCHARGED** | TIT-1 (identity determinism), TIT-2 (ordering invariance), witness/policy tests green (`tension.txt`) |
| TI-R3 Replay suite passing | **DISCHARGED** | TIT-3 (R1 deterministic recompute), `TestReplayDisclosesRevisionDrift` (R2 witnessed disclosure) green |
| TI-R4 Synaptic integration passing | **DISCHARGED** | TIT-4..TIT-8, TIT-13, TIT-14, TIT-20, TIT-23, TI-R11 green (`synaptic-tension.txt`) |
| TI-R5 Understanding-context integration passing | **DISCHARGED** | TIT-15..TIT-19, TIT-21, TIT-22 green (`synthesis-tit.txt`); TIT-15 green at CLI boundary (`cmd-tit15.txt`) |
| TI-R6 No persistence introduced | **DISCHARGED** | TIT-10 posture: no FA-TENSION record class exists; assessments are stdout-presentational only (`estate writes: none` invariant) |
| TI-R7 No governance behaviour changes | **DISCHARGED** | TIT-8/TIT-20/TIT-23: no governance outcome change, no hidden coupling; zero governance code modified |
| TI-R8 No LRV changes | **DISCHARGED** | TIT-11: `cmd/lrv` and `internal/reeval` untouched (git status evidence §6); full LRV corpus green in full-suite run |
| TI-R9 No conditioning changes | **DISCHARGED** | TIT-12/TIT-22: conditioning outputs identical; no lens/MPV/conditioning code modified (C-4) |
| TI-R10 All acceptance tests passing | **DISCHARGED** | TIT-1..TIT-23 all PASS (mapping §3); `go test ./...` 54 packages ok |
| TI-R11 Advisory integrity | **DISCHARGED** | `TestTIR11AdvisoryIntegrity`: tension visible AND replayable AND derivable AND non-authoritative simultaneously |

## 3. Acceptance Battery — TIT-1..TIT-23

### Core battery (TI-7)

| Test | Requirement | Result | Where |
|---|---|---|---|
| TIT-1 | Identity determinism (same contributors/digests/revision ⇒ same identity) | PASS | internal/tension |
| TIT-2 | Ordering invariance (permuted contributors ⇒ score/band/identity unchanged) | PASS | internal/tension |
| TIT-3 | R1 replay consistency (equivalent inputs ⇒ equivalent outputs) | PASS | internal/tension |
| TIT-4 | Contradiction influence (contradiction ⇒ band ≥ MODERATE) | PASS | internal/synaptic |
| TIT-5 | Temporal distinction (CE-4 disjoint windows ⇒ no temporal contributor) | PASS | internal/synaptic |
| TIT-6 | Confidence reversal (CE-3 ⇒ relationship tension produced) | PASS | internal/synaptic |
| TIT-7 | Provenance divergence (CE-7 ⇒ relationship tension produced) | PASS | internal/synaptic |
| TIT-8 | Governance independence (CRITICAL ⇒ no governance outcome change) | PASS | internal/synaptic |
| TIT-9 | Understanding context integration (HIGH tension disclosed, corpus/relationships/prompt structure unchanged) | PASS | internal/synthesis + cmd/lattice (TIT-15..TIT-19 discharge this jointly — the disclosure IS the integration) |
| TIT-10 | No persistence (no FA-TENSION record created) | PASS | discharged via TI-R11/TIT-23 read-only proofs; no record class exists in the codebase |
| TIT-11 | No LRV impact (LRV validation corpus behaviour identical) | PASS | full-suite run; zero `cmd/lrv`/`internal/reeval` code changes |
| TIT-12 | No conditioning impact (conditioning corpus identical) | PASS | full-suite run; zero conditioning code changes |
| TIT-13 | Mass event stability (CE-8 scale, deterministic scoring, replay passes) | PASS | internal/synaptic (3.20s) |
| TIT-14 | Read-only surfacing (no writes, no governance state modification) | PASS | internal/synaptic |

### TI-5A advisory-integrity extension (Amendment TI-5A)

| Test | Requirement | Result | Where |
|---|---|---|---|
| TIT-15 | Advisory context preservation (tension visible in materialised output) | PASS | cmd/lattice |
| TIT-16 | Corpus invariance (same records/count/ordering) | PASS | internal/synthesis |
| TIT-17 | Relationship invariance (no add/remove/reprioritise) | PASS | internal/synthesis |
| TIT-18 | Prompt construction invariance (only the disclosure section differs) | PASS | internal/synthesis |
| TIT-19 | Formation independence (pipeline identical, no alternative path) | PASS | internal/synthesis |
| TIT-20 | Governance independence (behavioural strengthening of TIT-8) | PASS | internal/synaptic |
| TIT-21 | Selection neutrality (band never enters selection logic, LOW→CRITICAL) | PASS | internal/synthesis |
| TIT-22 | Conditioning neutrality (tension not consumed by conditioning) | PASS | internal/synthesis |
| TIT-23 | No hidden governance coupling (no branch conditioned on tension value) | PASS | internal/synaptic |

**TIT-1..TIT-23: 23 of 23 PASS.**

## 4. TI-5A Amendment Adoption

The Amendment (TI-5A Understanding Prompt Materialisation Clarification) is
adopted **in full**: tension participates in prompt materialisation as
disclosed contextual information only, and is not permitted to participate in
corpus construction, relationship selection, weighting, governance routing,
understanding formation, conditioning behaviour, or any other
decision-producing runtime activity. PT-1..PT-6 prohibited forms are each
individually dispositioned NOT IMPLEMENTED with proving tests (TI-D5 §4).
Additional release gate **TI-R11 (Advisory Integrity)** is discharged: tension
can influence visibility but cannot influence decisions.

## 5. Derivation Fixes — Disclosure of Record

Two fixes were made within the derivation implementation during execution.
Both are disclosed here under the programme's Revision Disclosure doctrine.
**Derivation revision `tension-derivation-r1` has not yet been accepted by any
disposition; nothing accepted is retroactively altered.**

1. **Rung reduction scoped to the provenance chain** (TI-D2 §5). The initial
   implementation reduced a claim's rung only when confidence and actor were
   equal; the actor-blind comparison killed CE-7 provenance-divergence
   contributors (two actors over one claim collapsed to one side). The fix
   scopes rung reduction to the provenance chain: a lower rung reduces only
   if confidence is equal **and** the actor is equal. Empirically verified:
   the actor-blind version fails TIT-7/CE-7; the scoped version passes while
   preserving all other battery tests.
2. **TIT-13 fixture fidelity** (TI-D4 §fixture note). The mass-event fixture
   initially enumerated claim pairs in a manner that collided under the
   unordered-set `claimKey` (reversed pairs collide). The fixture now
   performs unordered-pair triangular enumeration so every synthetic claim is
   distinct. This is a fixture fix, not a derivation change.

Neither fix reopens any ratified doctrine: derivation inputs, formulas, bands
and identity rules of record are unchanged (pinned by
`TestTensionDerivationRevisionPinned` and the formula-of-record tests).

## 6. Boundary Preservation Evidence

`git --no-optional-locks status --short` in the implementation repository
(`lattice`): **45 paths**, of which 5 are ` M` modified, all pre-existing
I05/TI-era state carried into this session and untouched by new TI-01 work:
`Makefile`, `cmd/lattice/main.go`, `cmd/lattice/understand.go`,
`internal/generation/echo.go`, `internal/generation/provider.go`. The
TI-01-attributable surfaces are untracked new paths: `internal/tension/`,
`internal/synaptic/` (incl. `tension.go`), `internal/synthesis/`,
`cmd/lattice/synthesis.go`, `cmd/lattice/synthesis_test.go`. **Zero**
modifications to protected surfaces.
Untracked paths include the commissioned surface (`internal/tension/`) and
the declared integration surfaces (`internal/synaptic/`, `internal/synthesis/`,
`cmd/lattice/synthesis.go`, `cmd/lattice/synthesis_test.go`), plus other
pre-existing I05-era untracked paths.

Explicitly **absent** from the change set (C-4 / TI out-of-scope preservation):

- `cmd/lrv` — untouched
- `internal/reeval` — untouched
- lens / MPV / conditioning code — untouched
- governance code — untouched
- `internal/iceberg`, preservation code — untouched
- no FA-TENSION record class anywhere in the codebase

Validation of record: `go build ./...` BUILD-OK, `go vet ./...` VET-OK,
`gofmt -l` clean on touched dirs, `go test ./...` **54 packages ok**
(`full-suite.txt`, TI-D7).

## 7. Fixture Doctrine

No certified fixture was recreated. FX-A/B/C/D/E/F and EX-SUN regression
fixtures were reused where applicable; no substitute fixtures were created.
The TIT-13 mass-event fixture is a new synthetic in-test scenario (CE-8
scale), not a substitute for any certified fixture.

## 8. Traceability Summary

| Commission requirement | Discharged by |
|---|---|
| TI-1 Runtime Package Realisation | TI-D1; TI-R1 |
| TI-2 Scoring Realisation (pure deterministic) | TI-D1/TI-D4; TIT-1/TIT-2; no wall clock, no randomness, no environment dependence, no provider interaction |
| TI-3 Replay Realisation (R1 + R2) | TI-D3; TIT-3; revision-drift disclosure |
| TI-4 Synaptic Integration (TI-D6 accepted derivation inputs) | TI-D2; TIT-4..TIT-7, TIT-13 |
| TI-5 Understanding Integration (Context Only) | TI-D5; TIT-9 via TIT-15..TIT-19 |
| TI-5A Amendment (Advisory Context only; PT-1..PT-6) | TI-D5 §3–§5; TIT-15..TIT-23 |
| TI-6 Assessment Surfacing (read-only) | TI-D2 §2; TIT-14; `estate writes: none` invariant |
| TI-7 Test Framework (mandatory determinism suite) | TI-D4; this report §3 |
| Acceptance criteria AC-1..AC-10 of the act | Mapped §2/§3; all discharged |

## 9. Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY DISPOSITION.** The Authority is
asked to adjudicate the release gates TI-R1..TI-R11 and the acceptance battery
TIT-1..TIT-23. On acceptance, the derivation revision of record
(`tension-derivation-r1`) becomes the accepted revision including the two
disclosed fixes (§5), and Tension Primitive Realisation may be entered into
programme record as **RELATIONSHIP TENSION REALISED** within
**RELATIONSHIP STEWARDSHIP REALISED**.
