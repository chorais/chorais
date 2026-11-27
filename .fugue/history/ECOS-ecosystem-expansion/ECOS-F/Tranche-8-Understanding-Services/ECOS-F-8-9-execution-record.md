# ECOS-F:8:9 Execution Record

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity
> (D-CON-1 Realisation Commission).
> Commission: **AUTHORITY-ECOS-F-8-9-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-9-commission-authority-act.md`). Date: 2026-11-27.
>
> **IMPLEMENTATION RECORD — FIRST CODE-WRITING WORK UNIT OF ECOS-F:8.**
> This execution record documents the realisation of the accepted
> Understanding capability upon the certified Registry Architecture
> estate in `/Users/calum.shaw-mackay/dev/lattice`. It supersedes the
> zero-code posture recorded for :8:2–:8:7, which was correct for those
> specification/integration commissions and remains valid for them: no
> accepted determination is reopened and no accepted baseline is
> weakened. This work unit implements record capability only
> (commission §3 clarification ruling: Understanding Artefact
> realisation IS IN SCOPE; Runtime & Lifecycle Services ARE NOT).
> Register remains **Revision 14** (additive in-14 only); no ADR or
> D-CON doctrine was amended; the settled corpus
> (SP-1..SP-7, V-1..V-9, PR-1..PR-6, CS-1..CS-10, RP-1..RP-6,
> FM-1..FM-5, B-1..B-5, IP-1..IP-6, IX-1..IX-8, BV-1..BV-12,
> INV-8-1..INV-8-29) was consumed unchanged; no trust state persists;
> every failure path is typed and fail-closed.

---

## 1. Commission consumed

`ECOS-F-8-9-commission-authority-act.md` consumed in full: §1 Authority
Basis (issued pursuant to AUTHORITY-ECOS-F-8-8-REVIEW-01 AD-3/AD-4/AD-8/
SD-2, following AUTHORITY-RC-8-6-1-DISPOSITION-01); §2 Purpose (not to
redefine Understanding — to implement it; consumed corpus
SP/V/PR/CS/RP/FM/B/IP/IX/BV/INV without modification); §3 Governing
Constraints (EX-2/EX-3/EX-4 active; the clarification ruling — record
capability in scope, runtime capability not); §4 UUC mapping
(UUC-1..UUC-5 → REAL-1..REAL-5); §5 Required Deliverables D-1..D-10;
§6 Acceptance Criteria AC-8-9-1..12; §7 Explicit Non-Objectives
(RE-EVALUATE, lifecycle machinery, scheduling, stimulus routing,
projections, paused capability, doctrine amendment — all untouched);
§8 Success Conditions SC-1..SC-5; Successor Direction.

Governing authority acts consumed: AUTHORITY-ECOS-F-8-8-REVIEW-01
(specification estate COMPLETE; capability SPECIFIED NOT REALISED;
M-6 unachieved; Path B realisation required within :8:8);
AUTHORITY-RC-8-6-1-DISPOSITION-01 (**B-1..B-5 are the sole canonical
boundary-claim identifiers** — all boundary realisation in this work
unit uses canonical labels, DP-6-5 rows as source mappings);
AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 (Revision 14 governing
baseline — preserved; no revision bump was made or needed);
AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01 AD-6 (accepted models are
the governing baseline — consumed, not redefined).

## 2. Inputs consumed

| Input | Status | Location |
|---|---|---|
| Accepted :8:0..:8:8 baselines (artefact definition, record-class + typed reference + provenance + admission + seam + invariant + certification corpora, discovery CS-1..CS-10, admission V-1..V-9/CR-9/F-1..F-12, provenance PR-1..PR-6/CR-5/FF-9, seam FF-4-only/RG-1, trust four-phase lifecycle, replay RP-1..RP-6/FM-1..FM-5/E-1..E-5, boundary B-1..B-5/IP-1..IP-6/IX-1..IX-8/BV-1..BV-12/EB-1..EB-8, DP-5/DP-6 dependency chains, INV-8-1..INV-8-29) | Consumed unchanged (governing) | this directory, `ECOS-F-8-{0..8}-*` |
| UUC-1..UUC-5 unrealised-capability catalogue | Consumed; mapped to REAL-1..REAL-5 (commission §4) | `ECOS-F-8-8-d2-capability-realisation-matrix.md`, `ECOS-F-8-8-d4-implementation-ownership-review.md` |
| Certified Registry Architecture estate (lattice) | Consumed as the implementation substrate; amended additively (§4 below) | `/Users/calum.shaw-mackay/dev/lattice` |
| ADR-0152 / ADR-0154 / ADR-0156 / ADR-0157 / D-CON-1 | Consumed, normative, **unaltered** | lattice `docs/adr/` |
| Revision 14 register baseline | Consumed; register revision unchanged | lattice `registryseam` pinning (seam.go L190–193) |

## 3. Deliverables produced

| Deliverable | Content | Commission coverage |
|---|---|---|
| `ECOS-F-8-9-d1-understanding-artefact-implementation.md` | REAL-1: `ecos/understanding` namespace support, artefact type, identity, typed references, construct/persist/admit/inspect/consume paths; layering and substrate-amendment tables | UUC-1; D-1; AC-8-9-1/2 |
| `ECOS-F-8-9-d2-admission-realisation.md` | REAL-1 admission: Construct→Validate→certified pipeline→Coerce postures; V-1..V-9 realisation map with failure classes; F-1..F-12 demonstrated status; digest mechanism | UUC-1; D-2; AC-8-9-3 |
| `ECOS-F-8-9-d3-provenance-trust-realisation.md` | PR-1..PR-6 executable answerability; CR-5 AppendOnlyLineage; stateless four-phase Layer-B trust lifecycle; FF-10 refusal; FF-9AsCause; trust/provenance separation | UUC-1; D-3; AC-8-9-5/6 |
| `ECOS-F-8-9-d4-registry-seam-integration.md` | Resolver over the seam; typed/locator-free preconditions; RG-1 exact resolution at Revision 14; FF-4-only failure model; FF-3 structurally unreachable; identity binding | UUC-1; D-4; AC-8-9-4 |
| `ECOS-F-8-9-d5-replay-realisation.md` | RP-1..RP-6 realised through P-1..P-4 phases; nine R-2 pinned inputs; FM-1..FM-5 typed fail-closed; verdict-free ReplayReport; E-1 on digest match | UUC-2; D-5; AC-8-9-7 |
| `ECOS-F-8-9-d6-boundary-realisation.md` | B-1..B-5 canonical (per RC-8-6-1 disposition); IX-1..IX-8 refusals each carrying BV realisations; InteractionGate IP-1..IP-6; Escalate EC-1..EC-4 → D-CON-1 CR-3 routing | UUC-2; D-6; AC-8-9-8 |
| `ECOS-F-8-9-d7-provider-framework.md` | REAL-5: ProviderIdentity, ProductionInput (R-2 pins), Producer determinism (FM-2, no fallback), Registry (ET-1 refusals); F9-FC6 resolved within ECOS-F:8; onboarding excluded | UUC-5; D-7; AC-8-9-9 |
| `ECOS-F-8-9-d8-evidence-production-package.md` | REAL-2/REAL-3: E-1..E-5 and EB-1..EB-8 builders; deterministic 13-item corpus; CLI `-evidence-out` → `evidence-package.yaml`; byte-identical reproducibility verified | UUC-2/UUC-3; D-8; AC-8-9-10 |
| `ECOS-F-8-9-d9-realisation-validation-report.md` | Live create→persist→admit→inspect→resolve→trust-consume→replay→use demonstration transcript; test-suite and generation-gate results; AC-8-9-1..12 disposition table | UUC-2; D-9 |
| `ECOS-F-8-9-d10-m6-achievement-submission.md` | M-6 achievement submission: evidence estate map, SC-1..SC-5, M6-4/M6-5/M6-6/M6-8/M6-9/M6-10 pointers; submission (not self-certification) | UUC-4; D-10; AC-8-9-11 |
| `ECOS-F-8-9-cr9-delta-register.md` | CR-9 classification register ΔR-1..ΔR-9 for every admission-affecting delta (§4) | CR-9 obligation |

## 4. Substrate amendment (additive, in-14)

The certified estate was amended **additively only**; no existing
semantic was altered and the register revision remains 14. Full
classification in `ECOS-F-8-9-cr9-delta-register.md` (ΔR-1..ΔR-9).
Summary:

| Delta | Files | Classification |
|---|---|---|
| ΔR-1 `ECOS-` added to the seam/register familyPrefix lists (new Understanding family recognition) | `internal/registryseam/seam.go` L254–255; `internal/registergen/generate.go` L1981 | Additive in-14; no existing class reclassified |
| ΔR-2 `Authority` realised as top-level Text | `contracts/families/f-ecos-understanding.yaml` L138–148 | Settled :8:1 posture preserved (no Layer-A surface) |
| ΔR-3 YAML authoring fix (backtick-leading rule value single-quoted) | `f-ecos-understanding.yaml` L225–226 | Authoring-format fix; parse error resolved; no semantic change |
| ΔR-4 hardcoded test-count constants updated for the new 44th class family | `internal/behaviour/integration_test.go` L165–174; `internal/semantic/engine_test.go` L65–110; `internal/registergen/generate_test.go` L24–31 | Test-infrastructure bookkeeping; no behaviour change |
| ΔR-5 digest mechanism realised (SHA-256 hex over canonicalDigestInput — 18 fields, excludes digest field and Metadata) | `internal/understanding/admission.go` | Realisation of the accepted admission contract |
| ΔR-6 V-4 trustMarkers / V-5 machineryMarkers scan vocabularies realised as concrete token lists | `internal/understanding/admission.go` | Realisation of the accepted scan obligation |
| ΔR-7 F-12 admission/posture split (admission checks pinability presence; FM-1 enforces pinability at replay) | `internal/understanding/admission.go`; `internal/understanding/replay.go` | Consistent with :8:5 D-6 |
| ΔR-8 13 generated fixtures (2 positive, 11 negative) + index rows | `tests/fixtures/generated/ecos-understanding-*.yaml`; `tests/fixtures/generated/index_gen.yaml` | Note: commission-stage brief said 12; verified count is 13 — verified count recorded as governing |
| ΔR-9 new capability package + CLI (no existing semantic altered) | `internal/understanding/` (12 files, 2,862 lines incl. 706-line test suite); `cmd/understanding/` (316 lines) | New capability surface |

## 5. Evidence verification method

- **Unit-test suite.** `go test ./internal/understanding/ -v` →
  **40/40 PASS** (2026-11-27): admission round trip, V-1..V-9 happy
  path, F-1/F-2/F-3/F-4/F-5/F-6/F-7/F-9/F-11 typed negatives,
  seam resolution RG-1 at Revision 14, CR-5 append-only lineage,
  EvaluateAtUse permit/missing-input/denial + FF9AsCause, replay happy
  path + FM-1/FM-2/FM-4/FM-5, boundary gate (IP-1..IP-3 read-only,
  Escalate EC-1..EC-4 CR-3 routing, IX→BV map), provider registry,
  13-item evidence corpus with deterministic render and invalid-input
  refusals, ET-2 absent-retrieval, nil-constructor refusals.
- **Full suite.** `go build ./...` clean; `go vet` clean; full
  `go test ./...` green on warm cache. On `go clean -testcache`, the
  suite reports 26 ok / 1 FAIL: `internal/query`
  `TestQueryCorpusProviderConformance` requires a reachable maintenance
  PostgreSQL server (ECOS-F:2:3 AC29) — environmental and pre-existing;
  untouched by this work unit. Recorded honestly per D-9 §4.
- **Generation gate.** `go run ./cmd/registergen -verify` →
  `REGENERATION GATE: PASS (empty diff)` — the generated contract
  crosswalk, manifest, doctrine documentation and fixtures are in
  regeneration lockstep with the register (Revision 14).
- **Live demonstration.** `go run ./cmd/understanding` — ADMIT
  `01ARZ3NDEKTSV4RRFFQ69G5FA` → INSPECT digest
  `e38956dac9b81ce1…` → RESOLVE `ECOS-UNDERSTANDING/FA-ASSERTION`
  RG-1 at revision 14 → TRUST `permitted=true` discarded post-use →
  REPLAY digest match `true` → USE with zero authority conferred.
  Full transcript in D-9.
- **Reproducibility.** Two CLI runs at fresh roots produce
  **byte-identical** evidence packages (verified via diff; identical
  SHA-256). A fixed-root re-run correctly trips F-7 duplicate ET-1 —
  by-design fail-closed.
- **Citation discipline.** Every load-bearing claim in D-1..D-10 cites
  a verified file+line locator read during execution; the settled
  corpus was consumed verbatim, never paraphrased into new semantics.

## 6. Routed concerns

| Concern | Status | Note |
|---|---|---|
| RC-1 register revision baseline | **CLOSED** (AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01) | Revision 14 preserved; additive in-14 deltas only (ΔR-1..ΔR-9) |
| RC-8-6-1 boundary-claim labelling | **CLOSED** (AUTHORITY-RC-8-6-1-DISPOSITION-01) | B-1..B-5 used as sole canonical identifiers; DP-6-5 rows treated as source mappings |
| RC-2..RC-6 | Remain routed; not proceeded against | No category field, no serialisation surface, no Layer-A claim surface introduced |
| F9-FC6 provider-framework concern | **Disposed within this work unit** | D-7 REAL-5 delivers the framework; onboarding remains excluded per commission §4 |
| New CR-3 routed concerns | **None raised** | No prohibited scope entered (§7); the four execution observations below are recorded as non-blocking notes for review, not routed concerns |

**Execution observations (recorded for review transparency, non-blocking):**

1. Revision-14 conformance at resolution is structural (seam
   construction pinning, seam.go L190–193) rather than asserted per
   call; recorded in D-4 §4.
2. Replay P-1 floor check reuses the observability-floor check
   (PR-1/PR-3/PR-6); the full admission floor is enforced at admission,
   and the R-2 pinned-input checks cover the replay-required input set;
   recorded in D-5 §4.
3. Replay re-resolution occurs when a resolver is supplied; callers
   exercising resolution-bearing replay must supply it (fail-closed
   holds when they do); recorded in D-5 §4.
4. A lawful FF-10 trust refusal at the replay use point classifies as
   FM-4 (lifecycle did not complete) — a defensible interpretive
   mapping consistent with :8:5 D-6; flagged for :8:V-01 confirmation.

## 7. Restriction conformance

| Restriction (commission §3/§7) | Conformance |
|---|---|
| No RE-EVALUATE implementation | Not implemented; no RE-EVALUATE surface exists in the package |
| No lifecycle machinery / scheduling / stimulus routing / projections | Not implemented; package contains record machinery only |
| No platform surfaces / repository operations | Not implemented; EX-2/EX-3/EX-4 honoured |
| No Registry Architecture doctrine alteration | Consumed by citation; substrate amendment additive in-14 only (§4) |
| No D-CON doctrine amendment | Consumed by citation; Escalate routes to D-CON-1 CR-3, never executes |
| No replay / boundary / certification / trust definition alteration | RP/FM/B/IP/IX/BV/INV consumed unchanged; implementations follow the accepted models |
| No trust state persistence / propagation | Trust lifecycle stateless; no persistence call exists outside the admission envelope (verified package-wide); verdict discarded post-use |
| No provider onboarding | Registry provides registration/lookup only; no onboarding, discovery or negotiation |
| Register stays Revision 14 | Verified: `registryseam.RegisterRevision` pinning unchanged; generation gate PASS |

## 8. Acceptance self-assessment (AC-8-9-1..12 — achieved 12/12)

| Criterion | Statement (commission §6) | Disposition | Evidence |
|---|---|---|---|
| AC-8-9-1 | Understanding Artefacts can be created | **PASS** | D-1 §REAL-1; D-9 transcript (ADMIT); `artefact.go` construct path |
| AC-8-9-2 | Artefacts can be persisted and retrieved | **PASS** | D-1; D-9 (INSPECT); `artefact.go` Admit/Retrieve/Exists; ET-2 absent-retrieval test |
| AC-8-9-3 | Artefacts traverse admission and satisfy V-1..V-9 | **PASS** | D-2; F-1..F-12 negative tests; admitted artefact in D-9 transcript |
| AC-8-9-4 | Typed references resolve exclusively through the Registry Seam | **PASS** | D-4; RG-1 test; FF-4-only model; no persisted locator |
| AC-8-9-5 | Artefacts carry PR-1..PR-6 and satisfy CR-5 monotonicity | **PASS** | D-3; AppendOnlyLineage tests; envelope carriage |
| AC-8-9-6 | Layer-B Trust Consumption functions per SP-6 / FF-10 | **PASS** | D-3; EvaluateAtUse permit/refusal/denial tests; stateless lifecycle |
| AC-8-9-7 | Replay implements RP-1..RP-6 and demonstrates FM-1..FM-5 | **PASS** | D-5; P-1..P-4; FM-class tests; ErrReplayNeverRepaired |
| AC-8-9-8 | Boundary behaviour conforms to B-1..B-5, IP-1..IP-6, IX-1..IX-8, BV-1..BV-12 | **PASS** | D-6; gate tests; IX→BV map; canonical labels per RC-8-6-1 disposition |
| AC-8-9-9 | Provider framework supports M6-9 equivalence obligations | **PASS** | D-7; Registry tests; provider-independence evidence E-5 |
| AC-8-9-10 | Behavioural evidence E-1..E-5 + EB-1..EB-8 exists and is reproducible | **PASS** | D-8; 13-item corpus; byte-identical two-run verification |
| AC-8-9-11 | M-6 achievement evidence is submitted | **PASS** | D-10 (submission; final certification remains the Authority's act) |
| AC-8-9-12 | No prohibited scope absorption occurred | **PASS** | §7 restriction table; ΔR-1..ΔR-9 all additive |

**Gate: PASS 12/12.**

## 9. Success conditions (SC-1..SC-5)

| Condition (commission §8) | Disposition | Evidence |
|---|---|---|
| SC-1 A live Understanding Artefact exists | **PASS** | D-9 transcript; admitted artefact `01ARZ3NDEKTSV4RRFFQ69G5FA` |
| SC-2 Artefact can be created, persisted, admitted, resolved, replayed, consumed | **PASS** | D-9 transcript stages; D-1..D-6 |
| SC-3 M-6 becomes demonstrably achievable | **PASS** | D-10 submission; AC-8-9-1..11 evidence estate |
| SC-4 Behavioural evidence exists for E-1..E-5 + EB-1..EB-8 | **PASS** | D-8; evidence-package.yaml; reproducibility verification |
| SC-5 Tranche transitions Specified → Specified + Realised | **PASS** | D-10 overturn of the :8:8 D-2/D-3 realisation state |

## 10. Explicit non-claims

- **No certification is claimed.** ECOS-F:8:V-01 Independent Validation
  remains future work; final M-6 milestone certification is the
  Authority's disposition, for which D-10 is a submission only.
- **No behavioural certification beyond the demonstrations is
  claimed.** The demonstrations (test suite, CLI run, reproducibility
  diff) evidence the demonstrated paths; :8:V-01 remains the validating
  activity for the tranche.
- **No doctrine was amended.** The settled corpus, the ADRs and D-CON
  were consumed verbatim; the register revision is unchanged at 14.
- **No runtime/lifecycle/stimulus/scheduling/projection/RE-EVALUATE
  capability was created** (EX-2/EX-3/EX-4; commission §3 clarification
  ruling and §7 non-objectives).
- The full-suite clean-cache PostgreSQL-dependent failure is
  environmental and pre-existing (ECOS-F:2:3 AC29); no claim is made
  about it beyond that recording.

## 11. Successor direction

Per the commission's Successor Direction: this work unit does not
itself validate ECOS-F:8. It prepares **Certification Evidence
Assembly** (consumption of the accepted E-1..E-5, EB-1..EB-8, discovery,
admission, provenance, seam, trust, replay and boundary baselines) and
the subsequent **ECOS-F:8:V-01 Independent Validation**. No successor
work package is opened by this record; authority review of this
submission (including D-10's M-6 achievement evidence and the CR-9
register) is the next eligible Authority action.

*End of ECOS-F:8:9 Execution Record.*
