# ECOS-F:10:5 — D-1: Certification Estate Assembly

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:5 · Deliverable: D-1
Executor: Fugue · Status: COMPLETE · ESTATE ASSEMBLED WITHOUT MODIFICATION
Assembly verification runs: 2026-11-30, lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321`, tree clean, Register Revision 14, all runs uncached (`-count=1`)

> Commission obligation (AUTHORITY-ECOS-F-10-5-COMMISSION-01): "Assemble,
> examine and certify the completed F:10 evidence estate for progression
> to independent validation." Assembly consumes the accepted :10:4
> verification estate (AUTHORITY-ECOS-F-10-4-REVIEW-01 AD-2..AD-6)
> without modification.

## 1. Assembly principle

The certification estate is an **assembly-grade** artefact: it binds the
accepted :10:4 evidence corpora, the validator-target assessment and the
M-8 verification matrix into a single certified progression estate. No
evidence corpus was modified, re-scored, extended or re-executed as new
evidence; the assembly re-verified repository truth under
unchanged-repository conditions (§4) so that every claim below is bound
to a provenance-verified artefact (SP-3; RT-4..RT-6).

## 2. Certified estate inventory

| # | Component | Source (accepted at :10:4 review) | Certified content |
|---|---|---|---|
| C-1 | EV-10-B Golden evidence | `ECOS-F-10-4-d1-golden-evidence-corpus.md` (AD-2) | G-1..G-7 DEMONSTRATED — one golden corpus per surface family |
| C-2 | EV-10-X Dark evidence | `ECOS-F-10-4-d2-dark-evidence-corpus.md` (AD-3) | DX-1..DX-9 FAIL CLOSED; M8-12 aggregate 9/9, no exception or waiver |
| C-3 | EV-10-I Integration evidence | `ECOS-F-10-4-d3-integration-evidence-corpus.md` (AD-4) | I-1..I-5 DEMONSTRATED; I-1 digest-invariance spine via recorded transient harness |
| C-4 | EV-10-O Operational evidence | `ECOS-F-10-4-d4-operational-evidence-corpus.md` (AD-5) | O-1..O-4 DEMONSTRATED; PB-11 plane separation held |
| C-5 | Validator-target assessment | `ECOS-F-10-4-d5-validator-target-assessment.md` (AD-6) | VT-10-1..8: 8 PASS / 0 FAIL / 0 FINDING |
| C-6 | M-8 verification matrix | `ECOS-F-10-4-d6-m8-verification-matrix.md` | M8-1..M8-9, M8-11, M8-12 VERIFIED (implementation-grade); M8-10 NOT VALIDATED (readiness-only) |
| C-7 | Specification estate | :10:2 D-1..D-7 (AUTHORITY-ECOS-F-10-2-REVIEW-01 AD-2..AD-8) | Normative basis for every certified claim |
| C-8 | Boundary estate | :10:1 ratified estate (AUTHORITY-ECOS-F-10-1-REVIEW-01 AD-2..AD-12) | PS-1..PS-8; PB-1..PB-12 (PB-2..PB-5 cornerstones); C/S/X; X-1..X-9; F10-R-1..R-10; operator estate; M-8 + M8-1..M8-12 |
| C-9 | Certification package | `ECOS-F-10-4-d7-certification-package.md` | CR-G1..CR-G8 satisfied; HN-1..HN-3 identification-only refresh; carried limitation record |
| C-10 | Execution records | `ECOS-F-10-3-execution-record.md`, `ECOS-F-10-4-execution-record.md` | Realisation + verification provenance chains |

Evidence provenance logs:
`chorais/tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/`
(`ECOS-F-10-4-full-suite-uncached.log`, `ECOS-F-10-4-platform-corpus-verbose.log`,
`ECOS-F-10-4-integration-chain-harness.log`, `ECOS-F-10-4-regeneration-gate.log`,
plus the :10:5 assembly re-verification logs of §4).

## 3. Assembly integrity determinations

1. **No corpus was modified.** Each C-1..C-6 component is consumed
   verbatim from its accepted :10:4 deliverable (AD-2..AD-6). The
   assembly adds no new evidence, no new requirement and no new
   milestone condition.
2. **No class-family merging.** EV-10 remains a distinct, non-merging
   evidence-class family (PB-11). The certified capability estates
   (`ecos/understanding`, `ecos/reeval`, `ecos/lifecycle`) and their
   EV-9 evidence are **consumed, never modified** (PB-1).
3. **Provenance-bound claims.** Every certification claim attaches only
   to artefacts whose provenance satisfies RT-4..RT-6 (SP-3): each
   component traces to the lattice estate at `56a7f2f` under a PASS
   REGENERATION GATE with empty diff and unchanged Register Revision 14.
   A claim on an unverifiable artefact is impossible by construction.
4. **Cornerstone continuity.** PB-2 (secrets never create trust),
   PB-3 (authentication ≠ identity), PB-4 (administrative access never
   invalidates governance), PB-5 (no certified-surface bypass) are
   preserved across every assembled claim; no assembled statement
   contradicts any PB-1..PB-12 constraint.
5. **Implemented ≠ Validated preserved.** The assembly certifies
   implementation-grade completeness only; M8-10 remains NOT VALIDATED
   and M-8 remains UNACHIEVED until :10:V-01 succeeds (CR-G8).

## 4. Assembly re-verification (repository truth, SP-3 posture)

Run at assembly time from the lattice repository root, tree clean at
`56a7f2f`, Register Revision 14 unchanged:

| # | Command | Result | Log |
|---|---|---|---|
| R-1 | `go build ./...` | **PASS** | `ECOS-F-10-5-build-vet.log` |
| R-2 | `go vet ./...` | **PASS** | `ECOS-F-10-5-build-vet.log` |
| R-3 | `go test ./... -count=1` | **PASS** — 30 packages ok, 0 FAIL | `ECOS-F-10-5-full-suite-uncached.log` |
| R-4 | `go run ./cmd/registergen -verify` | **PASS** — empty diff; post-gate `git diff --exit-code` clean; `git status --porcelain` empty | `ECOS-F-10-5-regeneration-gate.log` |

## 5. Namespace posture (recorded, not acted upon)

`ecos/platform` remains a **candidate** class per ECOS-F-10-2-d7 §6.
The realised estate satisfies the registration-doctrine posture
(exists / tested / demonstrated / integrated; stable identity surface in
`internal/platform` with 16-test corpus coverage), and this assembly
records that readiness. **No registration act is performed by :10:5** —
namespace registration is an Authority-ratified Register mutation and is
forwarded to the :10:5 review as decision point DP-1 (D-5 FL-5).
No Register Revision change occurs in this work unit (PB-12; Revision 14).

## 6. Exclusions

- Performs no validation activity (that is :10:V-01 work).
- Creates no new certification family; **CP-5 DOES NOT EXIST** (E-12).
- Modifies no CP-4 conclusion (see D-4).
- Modifies no implementation, specification or verification artefact.
- Opens no F:12 work; lifts no pause.

*End of D-1.*
