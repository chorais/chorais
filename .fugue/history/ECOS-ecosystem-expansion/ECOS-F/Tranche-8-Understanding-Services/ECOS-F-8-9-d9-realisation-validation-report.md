# ECOS-F:8:9 D-9 — Realisation Validation Report

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity
> (AUTHORITY-ECOS-F-8-9-COMMISSION-01 §5 D-9; UUC-1..UUC-5).
> Deliverable: **D-9 — Realisation Validation Report** — demonstrate create,
> persist, admit, inspect, resolve, trust-consume, replay and use for live
> Understanding Artefacts (commission §5 D-9). Date: 2026-11-27.
>
> **IMPLEMENTATION RECORD — FIRST CODE-WRITING WORK UNIT OF ECOS-F:8.**
> This report validates realised behaviour, executed live by the reporting
> work unit against the certified Registry Architecture estate. It
> supersedes the zero-code posture recorded by :8:2–:8:7 (and by the
> :8:8 "Specified ≠ Realised" baseline), which was correct for those
> specification/integration commissions and is overtaken by this realisation.
> The accepted specification corpus was consumed closed and governing;
> no doctrine, ADR, D-CON register or accepted determination was amended;
> the register remains **Revision 14, additive in-14 only** (deltas
> classified in `ECOS-F-8-9-cr9-delta-register.md`).

---

## 1. Execution record

All demonstrations were executed by this work unit on 2026-11-27 against
the Lattice estate (`lattice`), on the realised Understanding package
`internal/understanding/` and demonstration CLI `cmd/understanding`
(D-1 §5; D-8 execution surface):

- `go run ./cmd/understanding` — executed **twice**, each run over a fresh
  temporary provider root, the second with `-evidence-out` capture.
- `go run ./cmd/understanding -evidence-out /tmp/ecos-f-8-9-evidence` —
  evidence package captured and inspected.
- `go run ./cmd/understanding -root <fixed-root>` — executed **twice over
  the same fixed root** to witness the F-7 duplicate posture live.
- `go test ./internal/understanding/ -v` — package test suite executed.
- `go test ./...` — full estate suite executed (with a clean test cache).
- `go run ./cmd/registergen -verify` — regeneration gate executed.

Every value in §2–§4 below is a value captured from these executions.
Nothing is invented; where a prior reference value existed it was
re-verified against this run.

## 2. Live demonstration transcript (commission §5 D-9 stages)

Captured output of `go run ./cmd/understanding` (identical across both
default-root runs; reproduced verbatim):

```
ADMIT:    01ARZ3NDEKTSV4RRFFQ69G5FA admitted (ECOS-UNDERSTANDING)
INSPECT:  ecos/understanding/ecos-demonstration@1.0.0 carried digest e38956dac9b81ce1…
RESOLVE:  ECOS-UNDERSTANDING -> class ECOS-UNDERSTANDING (RG-1 at revision 14)
RESOLVE:  FA-ASSERTION -> class FA-ASSERTION (RG-1 at revision 14)
TRUST:    evaluated at use; permitted=true; verdict discarded at post-use
REPLAY:   ecos/understanding/ecos-demonstration@1.0.0 phases complete; digest match=true
USE:      consumed as input candidate; provenance observed read-only; artefact unchanged; authority conferred: zero
EVIDENCE: written to /tmp/ecos-f-8-9-evidence/evidence-package.yaml
EVIDENCE: 13 items (E-1..E-5, EB-1..EB-8)
UNDERSTANDING: PASS
```

Stage-by-stage reading (all stage machinery per D-1/D-2 and the package
sources):

| Stage | Demonstrated behaviour | Observed value | Machinery |
|---|---|---|---|
| **ADMIT** (create + persist + admit) | Candidate `ecos/understanding/ecos-demonstration@1.0.0` created with fixed identity, full PR-1..PR-6 carriage floor and the nine R-2 replay pins; admitted through the certified pipeline (Construct → Ingest → Validate → Arbitrate → Coerce consumed unchanged; class postures V-1..V-9 attached) | record identity `01ARZ3NDEKTSV4RRFFQ69G5FA`; class `ECOS-UNDERSTANDING` | `cmd/understanding/main.go` L80–96; `internal/understanding/artefact.go` L102–134; `admission.go` L48–98 |
| **INSPECT** (inspect) | Retrieval through the certified persistence path; carried canonical production digest observed on the live record | carried digest prefix `e38956dac9b81ce1` (full: `e38956dac9b81ce11a6b8c232dd0f0288b4f8c713bcab3def1e4bf1d0793e238`) | `main.go` L98–104; `artefact.go` L141–147 |
| **RESOLVE** (resolve) | Typed resolution exclusively through the Registry Seam, regime RG-1 (exact), at the pinned register revision | `ECOS-UNDERSTANDING` and `FA-ASSERTION` both resolved to their classes at **revision 14** | `main.go` L106–114; `resolve.go` L45–84 |
| **TRUST** (trust-consume) | Layer-B use-time evaluation over the five D-3 inputs; stateless; verdict discarded at post-use; nothing survives evaluation | `permitted=true`; verdict discarded; zero trust state persisted | `main.go` L116–122; `trust.go` L74–94 |
| **REPLAY** (replay) | Deterministic re-execution over the pinned inputs through P-1..P-4; trust re-evaluated at the replay use point (RP-5), verdicts never replayed (RP-6); INV-8-22 digest comparison | identity reproduced; all four phases complete; **digest match = true** | `main.go` L124–134; `replay.go` L83–182 |
| **USE** (use) | Boundary-preserved consumption: read-only input consumption (IP-1), read-only provenance observation (IP-3), artefact immutable, zero authority conferred (B-2/B-3) | artefact unchanged; authority conferred: zero | `main.go` L136–146; `boundary.go` L102–144 |
| **EVIDENCE** | Full behavioural corpus assembled from the live run and rendered deterministically | **13 items** — E-1..E-5 (replay half) + EB-1..EB-8 (Engram half) | `main.go` L148–167; `evidence.go` L52–367 |

Reference values from prior execution re-verified against this run: demo
artefact ULID `01ARZ3NDEKTSV4RRFFQ69G5FA` — **match**; digest prefix
`e38956dac9b81ce1` — **match**; register revision 14 — **match**.

## 3. Reproducibility and fail-closed posture (live)

1. **Byte-identical evidence across runs.** Both default-root runs were
   executed with `-evidence-out` capture to separate directories; the two
   `evidence-package.yaml` files were compared with `diff` on 2026-11-27 —
   **byte-identical (empty diff)**. Every identity, digest, trace and
   observation in the evidence corpus is deterministic run over run
   (AC-8-9-10; `evidence.go` L30–36; `main.go` L12–16).
2. **Fixed-root re-run trips F-7, fail closed, by design.** The second run
   over the same fixed root was refused by the certified provider gate:

   ```
   UNDERSTANDING: FAIL
   admit: ET-1 persist: record already exists: ECOS-UNDERSTANDING/01ARZ3NDEKTSV4RRFFQ69G5FA
   exit status 1
   ```

   This is the certified duplicate/collision classification (F-7, ET-1,
   ECOS-CON-ADM-01 §2A) consumed, not reclassified; the refusal persists
   nothing (INV-8-13). Admission is fail closed on duplicates by design
   (`main.go` L46–50; D-2 §4). No run over a fresh root was affected.

3. **Evidence package contents (captured).** The 13 items carry the
   observations recorded live: E-1 carried/recomputed digests equal
   (`e38956dac9b81ce1…`, full 64-hex digest identical); E-2 two
   resolution traces at pinned revision 14, `outcome_persisted: false`;
   E-3 one replay use point, `trust_state_across_run: zero`,
   `verdicts_replayed: false`; E-4 five typed failure paths (FM-1, FF-4,
   FF-10, FF-9, FM-2), each `fail_closed: true`, `nothing_persisted:
   true`, `condition_not_record: true`; E-5 two provider rides with
   `identical_digests: true`; EB-1..EB-8 each carrying its scanned-clean
   observation and the standing IX-refusal surface text (IX-1/IX-2/IX-3/
   IX-4/IX-7 present in the captured package; IX-5/IX-6/IX-8 held
   structurally and by the refusal constants at `boundary.go` L47–83).

## 4. Test-suite and generation-gate results (captured)

| Check | Command | Captured result |
|---|---|---|
| Understanding package suite | `go test ./internal/understanding/ -v` | **40 tests, 40 PASS, 0 FAIL** (`ok github.com/chorais/lattice/internal/understanding`). The suite covers the happy path (V-1..V-9), the F-1..F-12 negative catalogue (D-2 §4), seam resolution (typed refusals, unknown class), provenance append-only lineage, trust (permit, missing input, denial condition, FF-9-as-cause), replay (digest match; FM-1 unpinable/no-pins/no-producer; FM-2 mismatch; FM-4 trust refusal; FM-5 provenance incompleteness; seam-resolved references), boundary (read-only consumption, typed linkage, provenance observation, EC escalation routing, IX→BV refusals), provider registry, evidence-corpus completeness and ET-2 absence |
| Full estate suite | `go test ./...` (clean test cache) | **26 packages `ok`; 1 package `FAIL`** — `internal/query`, `TestQueryCorpusProviderConformance`, failing with `no maintenance PostgreSQL server reachable (start one, then rerun; ECOS-F:2:3 AC29)` |
| Regeneration gate | `go run ./cmd/registergen -verify` | **`REGENERATION GATE: PASS (empty diff)`** — the generated estate (contract layer, docs, fixtures, index) is verify-clean at Revision 14 |

Note on the full-suite result: the `internal/query` failure is an
environmental precondition, not a code failure — the test itself reports
the missing maintenance PostgreSQL server and directs starting one and
rerunning (its own message cites ECOS-F:2:3 AC29). During this session the
package was also observed passing (`ok … internal/query (cached)` on a
cache-present run and in one uncached run where the server was reachable).
The package is untouched by ECOS-F:8:9 and shares no surface with the
Understanding realisation. All Understanding-relevant packages pass:
`internal/understanding`, `internal/registryseam`, `internal/registergen`,
`internal/store`, `internal/store/admission`, `internal/store/fs`,
`internal/store/postgres`, `internal/store/sqlite`, `internal/provenance`,
`internal/authoritytrust`, `internal/semantic`, `internal/behaviour`,
`internal/behaviourgen`, `internal/certify`, `internal/assertion`,
`internal/assessment`, `internal/identity`, `internal/invocation`,
`internal/determination`, `internal/discovery`, `internal/evolution`,
`internal/fabric`, `internal/harness`, `internal/restart`, `internal/query`
(server-dependent), `tests`.

## 5. AC-8-9-1 .. AC-8-9-12 disposition (commission §6)

| Criterion | Disposition | Evidence pointer |
|---|---|---|
| **AC-8-9-1** Understanding Artefacts can be created | **PASS — demonstrated live** | §2 ADMIT stage; candidate constructed with full carriage floor and nine R-2 pins (`main.go` L80–87, L171–215); `TestAdmitRetrieveRoundTrip` |
| **AC-8-9-2** Understanding Artefacts can be persisted and retrieved | **PASS — demonstrated live** | §2 ADMIT (persist through certified pipeline) + INSPECT (retrieve); `artefact.go` L102–153; `TestRetrieveAbsentIsET2` |
| **AC-8-9-3** Artefacts traverse the admission pathway and satisfy V-1..V-9 | **PASS — demonstrated live** | §2 ADMIT; admission sequence D-2 §2; `TestAdmitHappyPathRealisesV1toV9`; F-1..F-12 negatives per D-2 §4; F-7 additionally demonstrated live over a fixed root (§3.2) |
| **AC-8-9-4** Typed references resolve exclusively through the Registry Seam | **PASS — demonstrated live** | §2 RESOLVE (RG-1 at revision 14); `resolve.go` L45–84; E-2 traces; `TestResolveClassDesignationsThroughSeam`, `TestResolveReferenceTypedAndRefusesProhibitedForms` |
| **AC-8-9-5** Artefacts carry PR-1..PR-6 and satisfy CR-5 monotonicity | **PASS — demonstrated live** | ADMIT carriage floor (`provenance.go` L22–100); CR-5 append-only extension (`provenance.go` L140–161, `TestAppendOnlyLineageExtendsNeverRewrites`); EB-7 |
| **AC-8-9-6** Layer-B Trust Consumption functions per SP-6 / FF-10 | **PASS — demonstrated live** | §2 TRUST (permitted at use, verdict discarded); `trust.go` L56–110; `TestTrustEvaluateAtUsePermits`, `TestTrustMissingInputRefuses`, `TestTrustDenialConditionRefuses`; E-3 |
| **AC-8-9-7** Replay implements RP-1..RP-6 and demonstrates FM-1..FM-5 handling | **PASS — demonstrated live** | §2 REPLAY (P-1..P-4, digest match); E-4 five typed failure paths; `TestReplay*` suite (FM-1/FM-2/FM-4/FM-5 exercises); `replay.go` L83–182 |
| **AC-8-9-8** Boundary behaviour conforms to B-1..B-5, IP-1..IP-6, IX-1..IX-8, BV-1..BV-12 | **PASS — demonstrated live** | §2 USE; EB-1..EB-8 items; canonical B-labels per AUTHORITY-RC-8-6-1-DISPOSITION-01 AD-RC-1/AD-RC-4; `boundary.go` L10–195; `TestIXRefusalsCarryBVRealisations`, `TestBoundaryEscalationRouting` |
| **AC-8-9-9** Provider framework supports M6-9 equivalence obligations | **PASS — demonstrated live** | E-5 provider-independence observation (identical digests across rides); `provider.go` L21–135 (interface, registration, identity models; onboarding out of scope per commission §4 restriction); `TestProviderRegistryRegisterLookupDuplicate` |
| **AC-8-9-10** Behavioural evidence E-1..E-5 / EB-1..EB-8 exists and is reproducible | **PASS — demonstrated live** | 13-item evidence package captured (§2 EVIDENCE, §3.3); two-run byte-identity verified by diff (§3.1); `TestEvidenceCorpusComplete` |
| **AC-8-9-11** M-6 achievement evidence is submitted | **PASS — submitted** | D-10, `ECOS-F-8-9-d10-m6-achievement-submission.md` — the submission package for Authority review; final certification remains the Authority's act |
| **AC-8-9-12** No prohibited scope absorption occurred | **PASS — restriction conformance per execution record** | Commission §3 clarification ruling (record capability, not runtime capability) and §7 non-objectives honoured: no RE-EVALUATE, lifecycle, scheduling, stimulus, projection or paused capability implemented; no Registry Architecture / D-CON / replay / boundary / certification / trust doctrine altered; register stays Revision 14 additive in-14 (CR-9 register ΔR-1..ΔR-9); EX-2/EX-3/EX-4 honoured |

## 6. Binding constraints honoured in execution

- **Register stays Revision 14, additive in-14 only.** Live resolutions
  report revision 14; the regeneration gate passes with empty diff; the
  register gained the ECOS- prefix admission and the ECOS-UNDERSTANDING
  class it already ratified at :8:1 — no existing class reclassified
  (CR-9 register).
- **Authority stays Text.** The admitted artefact carries the top-level
  `Authority` Text declaration; no Layer-A claim surface exists (gen
  contract L872; `f-ecos-understanding.yaml` L138–148).
- **No trust persistence.** TRUST and REPLAY stages persist nothing; the
  captured evidence package itself records `trust_state_across_run: zero`
  and `verdicts_replayed: false` (E-3).
- **Denials persist nothing.** The live F-7 refusal (§3.2) persisted
  nothing; every E-4 failure path records `nothing_persisted: true`.
- **Fail-closed throughout.** Every refusal observed is typed and loud
  (ET-1, FM-1..FM-5, FF-x, IX/BV); no degradation, retry or fallback path
  was exercised or exists.
- **EX-2/EX-3/EX-4 honoured.** No runtime, lifecycle, stimulus,
  scheduling, projection, RE-EVALUATE, platform-surface or repository-
  operation machinery was absorbed (§5 AC-8-9-12 row).

## 7. Explicit non-claims

- **No certification is claimed.** Nothing in ECOS-F:8 is Certified
  (state scale, :8:8 D-2 §1); final milestone certification (M6-10 and the
  Understanding Capability Extension) remains reserved to the Authority
  and the :8:8/:8:V-01 stages.
- **No validation is claimed.** ECOS-F:8:V-01 Independent Validation is
  future work and remains unopened; nothing herein is Validated.
- **No doctrine determination is made.** This report demonstrates
  behaviour against the accepted corpus; it reinterprets nothing and
  routes any ambiguity rather than resolving it.
- **The demonstration producer is demonstration-grade.** The
  `echoProducer` deterministic producer witnesses the framework and
  replay posture; certified-grade re-realisation discipline (AP-6,
  :8:5 D-7 §4 item 1) remains the assembly-stage obligation.

*End of D-9.*
