# ECOS-F:5:1 — D-8 Execution Record & Recommendations

## Status

Submitted for Authority Acceptance Review (AC-24). Terminal deliverable
of the ECOS-F:5:1 package.

## 1. Completion Statement (Commission AC-24)

> A functioning layer-2 semantic-invariant evaluation capability has
> been implemented over the realised invariant corpus; routed
> obligations OBS-4:3-C, OBS-4:4-C and TemporalInstant are explicitly
> implemented and evidenced; OBS-V-01-D has been dispositioned within
> authorised scope; behavioural corpus extensions and verification
> evidence exist; all required testing has passed; ADR-0140 and G-7
> boundaries remain intact; no governance authority has been created;
> Register Revision 11 and layer-1 remain unchanged; and sufficient
> evidence exists to proceed to ECOS-F:5:2.

**Assessment: TRUE.** Evidence: D-1 (engine implemented and
operational; 50 direct-kind invariants evaluated per record; 209
doctrine-bound acknowledged), D-3 (routed obligations explicitly
implemented with dedicated tests and fixtures), D-4 (OBS-V-01-D
dispositioned within authorised scope; layer-1 admission untouched),
D-5 (12-fixture corpus + index, 0 orphans), D-6 (28/28 tests PASS;
full battery including CP-1 certification PASS), D-1 §6 / D-6 §2
(boundaries intact; register and layer-1 unchanged), D-7 §3 (5:2
destinations positioned).

## 2. Acceptance Criteria Summary (AC-1..AC-24)

| Criteria | Result | Evidence |
|---|---|---|
| AC-1 layer-2 engine implemented | SATISFIED | D-1 §1 (internal/semantic; cmd surfaces) |
| AC-2 invariant evaluation operational | SATISFIED | D-1 §2/§5; D-2 matrix; D-6 §1.1 |
| AC-3 evidence outputs produced | SATISFIED | D-1 §1.1 outcome/evidence model; D-6 §4 |
| AC-4 traceability demonstrated | SATISFIED | D-5 §3 closed chains; D-2 owning-ADR lineage |
| AC-5 OBS-4:3-C implemented | SATISFIED | D-3 §1 |
| AC-6 OBS-4:4-C reconciled | SATISFIED | D-3 §1 (single reconciled obligation per 5:0 D-3) |
| AC-7 TemporalInstant implemented | SATISFIED | D-3 §2 |
| AC-8 OBS-V-01-D reviewed | SATISFIED | D-4 §1 |
| AC-9 positive tests implemented | SATISFIED | D-6 §3 T-1 |
| AC-10 negative tests implemented | SATISFIED | D-6 §3 T-2 |
| AC-11 fail-closed paths verified | SATISFIED | D-6 §3 T-3 |
| AC-12 determinism demonstrated | SATISFIED | D-6 §3 T-5 |
| AC-13 corpus verification complete | SATISFIED | D-6 §3 T-6; D-5 §6 |
| AC-14 direct tests added where DI-4 applies | SATISFIED (not triggered) | D-4 §2 DI-4; D-6 §3 T-8 — generator/store untouched |
| AC-15 Register Revision 11 unchanged | SATISFIED | D-6 §2 registergen empty diff |
| AC-16 layer-1 unchanged | SATISFIED | D-6 §2; certify PASS; no layer-1 file modified |
| AC-17 ADR-0140 boundaries preserved | SATISFIED | D-1 §1.3, §6 |
| AC-18 G-7 posture preserved | SATISFIED | D-1 §1.3; D-4 §1.5 |
| AC-19 no governance authority created | SATISFIED | D-1 §1.1 closed taxonomy without governance kinds; D-7 C-7 |
| AC-20 no standing pause impacted | SATISFIED | no pause surface touched; D-8 §4 |
| AC-21 CP-2 impacts identified | SATISFIED | D-7 §1 (8/8 components) |
| AC-22 future evidence requirements identified | SATISFIED | D-7 §2 |
| AC-23 future work-unit destinations identified | SATISFIED | D-7 §3 |
| AC-24 completion statement demonstrably true | TRUE | this report §1 |

## 3. Recommendations (evidence-backed)

R-1 — **Commission ECOS-F:5:2 next.** The B-1 engine, its corpus
machinery and its acceptance-evidence population are in place; the
D-1 evaluation pipeline, D-5 strategy and D-7 §3 destinations define
the 5:2 commission inputs (B-2..B-5 family behaviours with propose-only
ladder semantics at C-7 posture).

R-2 — **Route min-refs combination semantics explicitly.** The
MINIMUM-REFERENCE-SURFACES evaluator withholds prose-named surfaces
without declared fields (NOT-EVALUABLE, recorded never guessed). The
register's "carried by the evidence surfaces in combination" semantics
has no declared binding at 5:1 and should be given an explicit
destination — 5:2 (family behaviours) or 5:3 — rather than left
implicit. Any future binding must remain register-authority-grounded,
never fuzzy matching.

R-3 — **Carry the design-input bindings and test-discipline
expectation forward.** Per the ECOS-F:5:0 acceptance act: OBS-V-01-A/B/C
postures remain Derivation-Authority-held; OBS-V-01-F/SI-4 (charter
C-9) direct-test requirements apply mandatorily at any work unit that
touches `internal/contract/gen` or `internal/store` — 5:1 did not, and
this was verified rather than asserted.

R-4 — **Preserve the duplicate-identity layer-2 detection as-is.**
Layer-1 accepting duplicate `Id:` keys is now a documented, tested
layer-2 semantic violation. No layer-1 correction is proposed at 5:1;
if the Authority later wants a layer-1 gate for it, that requires a
register/layer-1 authority act — it must not happen implicitly.

R-5 — **No posture changes proposed.** ECOS-F:5:1 proposes no change
to Register Revision 11, the OBS-V-01-A/B/C/D recorded postures, any
standing pause, or any gate. The identity-resolution tiering (D-1 §3)
is disclosed for Authority review as a register-authority discipline
extension, not a register change.

## 4. Execution Integrity

- Implementation exists and is evidenced; documentation was not
  substituted for implementation.
- Working tree uncommitted (no commit made; commit requires
  Authority direction). New/changed paths confined to:
  `internal/semantic/`, `internal/behaviourgen/`,
  `cmd/behaviourgen/`, `cmd/semantic-matrix/`,
  `tests/fixtures/generated/behaviour/`.
- Register Revision 11, family files, generated contracts, existing
  401 fixtures + index, generated docs, `internal/certify`,
  `internal/store`, `internal/registergen`: all untouched and verified
  byte-stable.
- All thirteen standing pauses unlifted; no gate touched; serial
  commissioning respected; no self-acceptance, no self-commission of
  5:2.

## 5. Disposition

**ECOS-F:5:1 — EXECUTION COMPLETE.** Submitted for Authority
Disposition Review. Next authority activity per the commission:
ECOS-F:5:1 Disposition Review, followed — if accepted — by the
ECOS-F:5:2 Commissioning Authority Act.
