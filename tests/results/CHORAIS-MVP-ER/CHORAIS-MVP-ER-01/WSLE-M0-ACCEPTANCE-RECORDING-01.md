# WSLE-M0-ACCEPTANCE-RECORDING-01

LE-M0 Acceptance Recording Evidence — AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ACCEPTANCE-MILESTONE-RATIFICATION-AND-WITH-REALISATION-DETERMINATION-01

Executor: Zed (FM-M7 Fugue-Fast) · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01 · Workstream: WS-LE
Date: 2026-12-21 · HEAD at recording: bbaf0feb (post ad5197a9, 23f399b1)

## R-1. Instrument Recorded Verbatim

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ACCEPTANCE-MILESTONE-RATIFICATION-AND-WITH-REALISATION-DETERMINATION-01 recorded verbatim (§1–13 + Authority Sign-off + drafting rationale, unchanged) at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ACCEPTANCE-MILESTONE-RATIFICATION-AND-WITH-REALISATION-DETERMINATION-01.md`. Section headings, tables, gate lists, D-1..D-16 and sign-off block transcribed without amendment.

## R-2. Accepted Population Verified Against Recorded Assessment

| Accepted population (instrument §1) | Recorded evidence | Match |
|---|---|---|
| LE-M0 entry 12/12 PASS | `WSLE-M0-ENTRY-VERIFICATION-REPORT-01.md` (ENTRY01..ENTRY12 all PASS) | ✓ |
| Parent fixtures F01..F20 20/20 | `WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-REPORT-01.md` (54,637 bytes, commit ad5197a9) | ✓ |
| Error-handling fixtures EH-F01..F20 20/20 | same report, EH section | ✓ |
| Parent acceptance AC01..AC24 24/24 | same report | ✓ |
| Error-handling acceptance EH-AC01..AC16 16/16 | same report | ✓ |
| Deliverables D01..D16 + EH-D01..D13 | same report, deliverables index | ✓ |
| Product-source changes Zero | tracked tree clean at recording; zero behavioural commits in WS-LE lineage | ✓ |
| Unexplained XM8 drift Zero | 19-member attributed ledger unchanged; no protected-surface modification since WS-7 closure | ✓ |

Determination recorded: **LE-M0 ACCEPTED GREEN** (instrument D-1, D-2).

## R-3. Ratified Milestone Allocation (D-3, D-4)

D15 revised and ratified: LE-M1 computed indexing (FIRST IMPLEMENTATION CANDIDATE) → LE-M2 immutable define (SECOND) → **LE-M3 bounded `for each` + persona-scoped `with` realisation (THIRD, AMENDED)** → LE-M4 authored `on error` using Model A′ (FOURTH) → LE-M5 final integration (FIFTH). LE-M3 scope amendment does NOT grant implementation authority; LE-M3 remains subject to its own certified-surface, fixture, regression and acceptance commission.

## R-4. Distinct-Semantics and Shared-Architecture Determinations Recorded (D-5, D-6, D-7)

- `for each` = bounded iteration over a finite collection of values; `with` = persona-scoped invocation fan-out over an explicitly identified persona target or authorised set. Constructs remain distinct (D-5); NOT aliases; `with` retains its authored persona-target/invocation-body structure (target forms: explicit persona, all/_all normalisation, missing/unknown persona, empty authorised set, multiple authorised personas — unrecognised target fails explicitly).
- Both SHALL reuse existing governed stage-invocation execution, lexical binding, expression evaluation, reference resolution, scheduler, governance admission, error taxonomy, journal/replay architecture — one execution/evidence architecture, two constructs (D-6). Shared machinery SHALL NOT require identical lexical binding namespaces: `for each` binds data values, `with` binds an execution target.
- Default execution mode sequential and deterministic; **no implicit parallel fan-out authorised**; parallel remains the explicit `> parallel` pathway (D-7). The LE-M0 finding that the existing `> parallel` qualifier is the actual parallel-execution mechanism remains accepted.

## R-5. REJECTED-LOUD Preservation Verified Live (D-8)

- Rejection boundary `scena.materialisation.unsupported_with_blocks` verified present at `chorais/scena/ast.py:637` at recording time. The REJECTED-LOUD gate remains binding until LE-M3 implementation acceptance; it SHALL NOT be removed before the corresponding execution and evidence contracts are implemented and verified.
- Existing `with` fixtures continue to demonstrate parsing/lowering/round-trip with loud materialisation rejection; no invocation is silently dropped. Graduation (rejection fixtures reconciled, positive conformance introduced, typed negative paths retained, no permanent expected-failure marker for supported syntax) is an instrument §7 LE-M3 obligation.

## R-6. Certified-Surface and Preservation Posture (D-14, D-15)

Certified digests recomputed at recording, all matching accepted values:

| Surface | SHA-256 (prefix) |
|---|---|
| `chord/bootstrap/run_chord.py` | `55aba185eb4630dc` |
| `chorais/runtime/context_builder.py` | `ca1725124b239ae78` |
| `chorais/runtime/replay_contract.py` | `4ed52378d0fad8ef7` |
| `chorais/runtime/replay_harness.py` | `0a38fbc49a962fb50` |

LE-M3 candidate surfaces recorded as CANDIDATES ONLY (instrument §8): `chorais/scena/ast.py`, Chord IR/EffectiveIR carriage, canonical Scena materialisation, stage-invocation execution, lexical binding infrastructure, accepted-output journalling, replay contracts, conformance fixtures — none is a modification grant until the LE-M3 commission verifies exact SHA-256 values, XM8 membership and M7 pin status. No parser regeneration is required solely because `with` becomes executable provided its grammar is unchanged; `for each` grammar introduction WILL require the parser-regeneration + full-regression cycle.

XM8 `43060214…`/405/X.M.8/LOCKED unchanged (19 attributed, zero unexplained); M7 pins preserved; FCQR R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED unchanged; all thirteen standing pauses binding incl. Pause #12; no re-freeze, no re-pin, no FCQR mutation.

## R-7. LE-M3-AC01..AC24 Adopted (D-9); LE-M4 Model A′ Ratified (D-10, D-11, D-12)

- LE-M3-AC01..AC24 adopted as the provisional implementation acceptance checklist (24/24 required), including AC09–AC12/AC15/AC18 (`with` target validation, all/_all normalisation, deterministic persona ordering, governed invocation execution, per-target governance and evidence), AC13 (no implicit parallel execution), AC21 (REJECTED-LOUD fixture graduation), AC24 (XM8/M7 drift fully attributed).
- LE-M4 initial scope ratified: authorise-reach the existing runtime ERROR stage type (Model A′) with ON_ERROR transition compatibility, `error.*` binding, governance refusal precedence, journal/replay evidence, failed-but-complete semantics. Deferred: block-scoped handlers, nested lexical handlers, try/catch/finally, automatic restart, recovery/snapshot machinery, new lifecycle states. Pause #12 binding.
- LE-M1 progression direction recorded (instrument §11): literal indexing preserved; evaluated indices introduced; typed evaluator and WS-3 resolver reused; Boolean/float/string/negative/nil indices rejected; out-of-range classifications preserved; parser regeneration + full regression mandatory; LE-M1 requires a separate implementation commission and stops before LE-M2.

## R-8. Recording Acts Completed (instrument §12)

1. Instrument recorded verbatim (R-1). 2. LE-M0 marked ACCEPTED GREEN (R-2). 3. Revised D15 allocation ratified and recorded (R-3). 4. Provisional LE-M3 checklist amended to include `with` (R-7). 5. Distinct `with`/`for each` semantics recorded (R-4). 6. REJECTED-LOUD contract preserved and live-verified (R-5). 7. Shared execution/evidence architecture requirement recorded (R-4). 8. LE-M4 Model A′ recorded as preferred initial handler scope (R-7). 9. Session log and active tranche appended additively; tranche-map `:01-ws-le-opened` status carried forward. 10. This acceptance-recording evidence returned (R-1..R-8).

## R-9. Boundary

STOPPED before LE-M1, LE-M2, LE-M3 and LE-M4 implementation. Zero product-source, parser, runtime, EMR, grammar, test or fixture modification in this recording act. Records additive, no historical rewrite. Scratch excluded from commits. LOCAL commits only; **NO remote push** (D-16).

**RETURN: LE-M0 ACCEPTANCE AND MILESTONE RATIFICATION RECORDED — GREEN. STOPPED before LE-M1.**
