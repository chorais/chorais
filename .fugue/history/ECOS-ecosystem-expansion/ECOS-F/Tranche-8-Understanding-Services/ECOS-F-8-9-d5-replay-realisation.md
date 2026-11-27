# ECOS-F:8:9 D-5 — Replay Realisation

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity.
> Commission: **AUTHORITY-ECOS-F-8-9-COMMISSION-01** (§5 D-5).
> Deliverable: **D-5** — Replay Realisation (RP-1..RP-6 and FM-1..FM-5
> through executable replay capability; AC-8-9-7).
> Date: 2026-11-27.
> Status: **IMPLEMENTED — FAIL-CLOSED, TEST-DEMONSTRATED.**

> **Discipline note.** This is an IMPLEMENTATION record — the first
> code-writing work unit of ECOS-F:8; it supersedes the zero-code posture
> of :8:2–:8:7, which was correct for those specification/integration
> commissions. The consumed corpus (SP, V, PR, CS, RP, FM, B, IP, IX, BV,
> INV) is consumed unchanged; Registry Revision 14 is preserved; no trust
> state is persisted anywhere; every failure is typed and fail closed.

## 1. What was realised

Executable implementation of the accepted deterministic replay baseline
(ECOS-F:8:5 D-1 §3/§6; R-1..R-6 as ratified) inside
`internal/understanding/replay.go`. Replay is the certification lens on
production, not a second production path: it re-executes production over
the pinned inputs, re-evaluates trust at the replay use point, and
compares the re-produced digest against the carried canonical production
digest. Governing principle, consumed verbatim: **replay reproduces
production; replay does not reproduce trust.**

| Obligation | Realisation | Locator |
|---|---|---|
| RP-1 reproduces the artefact | re-execution reproduces the produced record (descriptive sequences) over pinned inputs; replay never mints | `internal/understanding/replay.go` L129–150 |
| RP-2 reproduces provenance | the re-produced candidate carries the admitted baseline chain unchanged — provenance reproduced, never rewritten (CR-5) | `internal/understanding/replay.go` L139–145 |
| RP-3 reproduces references | the reference set is re-carried and re-resolved (with RP-4) — same deterministic references, never re-minted | `internal/understanding/replay.go` L115–125 |
| RP-4 reuses Registry Seam resolution requirements | reference carriage resolves through the seam exactly as at use — no cached resolution, no persisted locator (D-4 surface) | `internal/understanding/replay.go` L115–125; `Resolver` D-4 |
| RP-5 re-executes Layer-B trust | Layer-B trust is re-evaluated fresh at the replay use point from the D-3 inputs reconstructed in the replay context | `internal/understanding/replay.go` L152–162 |
| RP-6 trust verdicts never replayed | no verdict is read from carriage, provenance or any prior evaluation; the fresh verdict is disposed of at post-use; the `ReplayReport` carries no verdict | `internal/understanding/replay.go` L59–63, L152–162 |

## 2. The four replay phases (P-1..P-4)

`Replay` (`internal/understanding/replay.go` L83–182) executes the four
consumed phases (:8:5 D-1 §6):

| Phase | Behaviour | Locator |
|---|---|---|
| **P-1 Pinning validation** | The pinned set is exactly the provenance carriage: replay pins present (refusal if absent — FM-1), canonical input digests present (FM-1), carriage-floor observability (FM-5, FF-9), every R-2 pinned input pinable (FM-1 — never approximated or substituted), reference carriage re-resolved through the Registry Seam (FM-1 on FF-4) | `internal/understanding/replay.go` L86–127 (pins L92–99; floor L100–103; unpinable L105–110; seam L115–125) |
| **P-2 Re-execution** | The producer re-executes deterministically over the pinned inputs; no producer is an FM-1 refusal (no implicit provider); production failure is FM-1 (no fallback producer); provenance reproduced, never rewritten; re-produced digest computed | `internal/understanding/replay.go` L129–150 |
| **P-3 Replay-time trust evaluation** | `EvaluateAtUse` re-evaluates Layer-B trust at the replay use point (RP-5); no trust verdict is replayed (RP-6); a refusal is typed, loud, fail closed (FF-10) and classifies FM-4 | `internal/understanding/replay.go` L152–162 (evaluation L157–160) |
| **P-4 Comparison and evidence** | The re-produced digest is compared against the carried canonical production digest (INV-8-22); a mismatch is FM-2 — never retried, degraded or repaired; a completed replay yields the E-1 evidence item; no partial claim exists on any failure path (FM-3) | `internal/understanding/replay.go` L164–181 (comparison L169–174; evidence L176–180) |

## 3. Pinned inputs — the nine R-2 keys

`pinnedInputKeys` (`internal/understanding/replay.go` L73–76) carries the
nine R-2 production-input keys (:8:0 D-7): knowledge state, perspective,
lens chain, reasoning goal, strategy, provider, provider version, model
version, context. Every replay-required input must be carried as
provenance or canonical digest — no unpinned ambient input exists
(INV-8-21). An input that cannot be pinned makes replay impossible by
construction: typed FM-1 refusal, never approximated or substituted
(R-6; INV-8-23).

`readPins` (`internal/understanding/replay.go` L186–236) reads the pinned
carriage into the typed `ProductionInput` (`internal/understanding/
provider.go` L42–50): each key must be present and a non-empty scalar
(L188–197); `lens-chain` must be a sequence of non-empty scalars (L224–234).
The typed input set is the complete production input surface — a producer
consumes exactly what the pins declare (`internal/understanding/
provider.go` L39–41).

Test evidence: `TestReplayUnpinableInputIsFM1` (`understanding_test.go`
L432–437 — a deleted required pin refuses FM-1);
`TestReplayNoPinsIsFM1` (L439–444 — absent pins refuse FM-1).

## 4. FM-1..FM-5 — typed fail-closed failure classes

The const block (`internal/understanding/replay.go` L32–38) carries the
five consumed classes; `ErrReplayNeverRepaired` (L242) carries the FM-2
posture verbatim for evidence surfaces.

| Class | Condition | Realised refusal path | Locator | Test evidence |
|---|---|---|---|---|
| FM-1 replay refusal | Unpinable/absent pinned input; absent digests; no producer; production failure; unresolvable reference carriage | P-1/P-2 typed ET-1 refusals, class FM-1 | `internal/understanding/replay.go` L92–99, L105–110, L120–122, L132–134, L136–138 | `TestReplayUnpinableInputIsFM1` L432–437; `TestReplayNoPinsIsFM1` L439–444; `TestReplayNoProducerIsFM1` L472–476; `TestReplayResolvesReferencesThroughSeam` L478–490 (unresolvable carriage → FM-1, L485–489) |
| FM-2 replay mismatch | Re-produced digest diverges from the carried canonical production digest (INV-8-22) | P-4 typed ET-1, class FM-2 — never retried, never degraded, never self-repaired; the divergent run produces no valid evidence and no partial claim | `internal/understanding/replay.go` L169–174; posture var L238–242 | `TestReplayMismatchIsFM2` `understanding_test.go` L461–470 (a divergent producer refuses FM-2) |
| FM-3 replay incompleteness | The run terminates before the comparison phase with a lawful cause | A failed replay returns before P-4 with no claim and no partial evidence — the incomplete run never reaches comparison, so no partial determinism claim can exist | `internal/understanding/replay.go` L79–80, L126–181 structure (evidence appended only after P-4 completes, L180) | structural in every failure-path test above (evidence list empty on all refusals); happy path only in `TestReplayHappyPathDigestMatch` L409–430 |
| FM-4 trust-evaluation divergence | The replay-time trust lifecycle does not complete (refusal at the replay use point) | P-3 typed ET-1, class FM-4 — the run yields no valid determinism evidence; no verdict is persisted or propagated | `internal/understanding/replay.go` L157–160 | `TestReplayTrustRefusalIsFM4` `understanding_test.go` L453–459 (a `refused: true` compatibility input refuses FM-4) |
| FM-5 provenance incompleteness | The carriage floor is unanswerable at replay (INV-8-9; FF-9) | P-1 typed ET-1, class FM-5 via the observation-floor check — the chain is never rewritten to supply a missing answer | `internal/understanding/replay.go` L100–103; check `internal/understanding/boundary.go` L150–164 | `TestReplayProvenanceIncompletenessIsFM5` `understanding_test.go` L446–451 (empty Authority → FM-5) |

Every class is typed, loud, fail-closed and recorded nowhere — the
Conditions-Not-Records posture (OC-01B/CON-5) holds at the replay layer
exactly as at the consumed layers (:8:5 D-6 §5).

## 5. `ReplayReport` — evidence without trust

`ReplayReport` (`internal/understanding/replay.go` L43–67) is the
completed replay's evidence-bearing report: identity (RP-1 — replay
produces the same identity, replay never mints), phases completed,
pinned inputs, carried and recomputed digests, the INV-8-22 comparison
outcome, the RP-5 marker `TrustReevaluatedAtReplayUsePoint` (a boolean
fact — **the verdict itself is never carried in the report**, L59–63) and
the E-1 evidence item. The report is a value consumed by the caller's use
frame; this package persists nothing — evidence, if persisted, enters
through admission itself (IP-5, L40–42).

**E-1 evidence on digest match.** A completed replay whose digests match
appends the replay-half evidence item via `ReplayEvidenceE1`
(`internal/understanding/replay.go` L176–180); demonstrated by
`TestReplayHappyPathDigestMatch` (`understanding_test.go` L409–430 —
digest match, four phases completed, trust re-evaluated marker true,
exactly one E-1 evidence item, identity reproduced).

**Resolver exercised in P-1 (RP-4).** Where a `Resolver` is supplied, the
reference carriage (source knowledge, evidence, lineage, understanding and
boundary references) re-resolves through the Registry Seam before P-1
completes (`internal/understanding/replay.go` L115–125); demonstrated by
`TestReplayResolvesReferencesThroughSeam` (`understanding_test.go`
L478–490 — replay with a seam resolver completes; an unresolvable
reference carriage is an FM-1 refusal).

## 6. Binding constraints honoured

- Registry Revision 14 preserved (additive in-14 only); no ADR or D-CON
  register edited; the settled corpus (RP-1..RP-6, R-1..R-6, FM-1..FM-5,
  DP-5-1..DP-5-5, INV-8-21..8-25) consumed unchanged — no replay
  definition altered.
- Replay never amends the original record's provenance — no
  repair-by-replay (CR-5; DP-5-4-e); the re-produced candidate carries
  the admitted baseline chain unchanged.
- No governance effect, no Engram conversion (INV-8-25); replay is an
  Understanding concern only.
- No trust state created, carried or persisted by the replay run (C-3;
  INV-8-26/8-28) — `ReplayReport` carries no verdict (RP-6).
- All failures typed, fail closed, conditions-never-records (FR-CAN-1;
  no new failure classes).
- No runtime, lifecycle, scheduling, stimulus, projection or RE-EVALUATE
  machinery (EX-2/EX-3/EX-4).

## 7. Explicit non-claims

This record does not claim: any runtime replay machinery beyond the
deterministic comparison capability (no scheduling, no triggers, no
projection surfaces); any retry, degradation, tolerance band or
self-repair on mismatch; any partial determinism claim; any trust verdict
persisted, propagated or carried in evidence; any rewrite of provenance
to make re-execution succeed; any Engram conversion; any alteration of
replay, trust or provenance doctrine.

**Success condition (commission §5 D-5):** replay implements RP-1..RP-6
and demonstrates handling of FM-1..FM-5 (AC-8-9-7) — implemented and
test-demonstrated; final certification and validation remain with
ECOS-F:8:V-01 and the Authority disposition.

*End of D-5.*
