# SYN-I1 — Synthesis Service Implementation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 (+ ADDENDUM-01, ADDENDUM-02)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: every claim is tagged **Fact** (executed and observed), **Inference** (reasoned from facts), or **Assumption** (unverified). Realisation confidence ~92% (Fact-dominant; one honest boundary finding — the ENG-EQ-2 echo posture — flagged explicitly for Authority determination in SYN-I4/§7 and SYN-I6).

## 1. Scope of realisation

This commission realised the **Synthesis Stewardship Service** — the Understanding Stewardship service of the Knowledge Fabric — as surface, stewardship and governance wiring over already-realised runtime capabilities. No new understanding engine, no parallel runtime, no competing governance model was created. Register revision remains **18**; no contract class was added; no B-8 request-key surface changed; `lrv` is untouched (read-only reference instrument); the `understand` command of record is unchanged; the SDK and all protected runtime packages are untouched.

Binding inputs consumed without deviation (Fact): WSG-SYN1..SYN6 (ratified design), the ratified Engram ownership model (Synthesis = formation/candidates/handoff; Governance = admissibility; Lattice = persistence; Iceberg = preservation), SP-1..SP-6 (accepted with zero deviations), SDK-C1..SDK-C6, ACA-09 D-2, Protected Runtime Addendum, M-B4-4 integration posture.

## 2. Realised package — `internal/synthesis` (Fact)

Pure wiring over the runtime packages, realising the RS-3..RS-15 understanding-stewardship chain in one entry point:

| Realisation | Content |
|---|---|
| `synthesis.go` | `Formulate` — the full chain: RS-3 perspective execution, RS-4 initial working set + weighted evaluation over the declared canonical confidence basis, RS-6 interpretive synthesis, RS-7/RS-8 reasoning goal and strategy resolution, RS-9/RS-10 provider execution, RS-11 derived-assertion proposal estate, RS-12 Understanding Event construction, RS-13 candidate estate, RS-14 Engram Candidate construction (via `generation.GenerateEngramCandidate`), RS-15 governance handoff. Service identity constants: `StewardshipService = "Synthesis"`, `ServiceRealisation = "AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03"`, `RealisedChain = "RS-3..RS-15 understanding stewardship chain"`. Derived deterministic `EventIdentity` = `fa-understanding-event-syn-` + first 32 hex chars of SHA-256 over (goal \| strategy \| working set \| result) — no timestamp, no salt, no wall clock anywhere. |
| `replay.go` | `Replay` — QFG-2 per-stage re-derivation: RS-9/RS-10 provider execution, RS-10 result, RS-11 proposal estate, RS-13 candidate estate, RS-14 Engram Candidate, RS-15 governance handoff — each re-derived and pinned against the formation digests. Digest drift surfaces the runtime `ReplayEngramCandidate` typed refusal verbatim (classification RAT-RS14-F5 — replay drift, not a silent mismatch). Zero divergence is the only passing posture (TD-SYN-7). |
| `synthesis_test.go` | 10 tests, all passing: full-chain formulation, event-carriage disclosures, ENG-EQ-1..2 and conditioning-mutation fixtures (A/B/C/D), replay completeness, tampered-pin detection (RAT-RS14-F5), typed negative refusals (ENG-N1..N4 posture), evidence grounding. |

The package writes nothing to any estate and promotes nothing (zero estate writes, TD-SYN-5/6; ENG-4/ENG-5) — persistence is Lattice's, preservation Iceberg's, admissibility the Governance Framework's.

## 3. Realised CLI surface — `lattice synthesis` (Fact)

`cmd/lattice/synthesis.go`, registered in `cmd/lattice/main.go` (`case "synthesis"` after `pathfinder`; usage line updated — SYN-X10 satisfied by the `Makefile evidence-synthesis` target; no runtime command required a new Makefile build step beyond the battery target).

Subcommand dispatch of record:

| Subcommand | Posture | Basis |
|---|---|---|
| `synthesis run` | Realised understanding-stewardship execution surface | flags, guards and declared-input discipline mirror the `understand` command of record **verbatim** (same MPV-RL-1 §3/§4/§5 surface guards, same declared canonical confidence basis, same FA-ASSERTION corpus discipline); formation then runs `synthesis.Formulate`; attribution `RequestedBy/ExecutedBy = "lattice-synthesis"` |
| `synthesis synthesise` / `synthesis condition` | **DO-NOT-CREATE** — refused with the ratified design determination quoted (WSG-SYN-ALL_DELIVERABLES §9) | creating them would violate accepted ownership and SDK-boundary principles |
| `synthesis compare` / `explain` / `refresh` | Future surface candidates — refused with definition-act pointer (WSG-SYN5) | no definition act is recorded; never implemented speculatively |
| unknown | Usage refusal | exit 2 |

`runSynthesisRun` output is deterministic (no timestamps/salts): service identity lines, goal/strategy/working-set/result/document digests, disclosed conditioning absence or lens-conditioning digest, Understanding Event id with carriages and disclosed absences (attribution roles, signal carriage, empty lens chain, not-completed), proposal/candidate/engram/handoff digests with governance boundaries and lineage pins, per-candidate ENG-6 carriage with verbatim evidence quotes, per-stage replay lines, and the zero-estate-write statement. **Replay before report**: every emitted formation carries its own zero-divergence replay report (SYN-X7, TD-SYN-7).

Exit discipline observed across the battery (Fact): definitive completions exit **0**; typed refusals exit **1**; usage-shaped refusals exit **2**.

## 4. Parity with the canonical chain — RG-1 (Fact)

`TestSynthesisParityWithUnderstandCore` executes `runUnderstandingCore` (the `understand` command chain) and `synthesis.Formulate` over the identical seeded estate and identical declared inputs (attribution `lattice-understand` on both) and asserts **identical provider-execution digest and identical lineage digests at every stage**. The Synthesis Service surface therefore exercises the exact understanding formation of record — no new understanding engine, no fork (AC-SYN-1, SYN-X1, commission §1).

## 5. Test and battery validation (Fact)

- `go vet ./...` — clean. `go test ./...` — fully green (observed 2026-12-11).
- CLI tests: `TestSynthesisParityWithUnderstandCore`, `TestSynthesisSurfaceUsageAndRefusals`, `TestSynthesisRunRealised`, `TestSynthesisRunConditioned` (lens digest carried; divergence via result digests), `TestSynthesisRunDeterministic` (Fixture A byte-identical stdout).
- `make build` verified via `go build -o /tmp/syn-lattice ./cmd/lattice`.
- Executable-evidence battery (`scripts-syn/build-estate.sh` + `scripts-syn/exercise.sh`, invoked by the new `make evidence-synthesis` target): 8 realisation/replay records (01, 02, 03, 10, 20, 21 + comparison records 40, 41) and 8 refusal records (30..37), captured verbatim under `/tmp/syn-evidence/`. Estates: `/tmp/syn-estate` (Blue) and `/tmp/syn-estate-red` (Red) — identical identifiers, mutated content on `asrt-bob-001` only (ENG-EQ-2 discipline). Nothing touches an accepted estate; all battery state is in fresh temp directories.

Key battery determinations (full analysis in SYN-I4, SYN-EC2, SYN-EC3):

| Record | Result digest | Event identity | Determination |
|---|---|---|---|
| 01 unconditioned (Blue) | `a8611f90…0ff0d6` | `fa-understanding-event-syn-fe38f66e…` | zero-divergence replay; zero estate writes; disclosed absences |
| 02 conditioned (`-lenses fa-lens-001`) | `f2d4058a…267066` | `fa-understanding-event-syn-c273c6b6…` | **Fixture D divergence demonstrated** — lens conditioning digest `0264971f…a72a98` enters formation; declared conditioning changes the outcome |
| 03 MPV (`-perspective-set Governance,Climate -conflict-strategy weighted -perspective-weights 1.0,2.0`) | `6e83084a…429583c` | `fa-understanding-event-syn-d131215d…` | perspective-set digest `bfd05886…839c7c` enters formation; MPV conditioning changes the outcome |
| 10 Fixture B (Red estate, identical declared inputs) | `a8611f90…0ff0d6` (identical to 01) | identical to 01 | **echo posture of record** — see §7 |
| 20/21 replay-pristine | byte-identical to 01 / zero divergence | — | **Fixture A equivalence at the service surface** (`40-replay-identity.txt`: byte-identical) |

## 6. Boundaries preserved (Fact)

- **Governance (TD-SYN-4, AC-SYN-6):** zero bypasses. `GenerateEngramCandidate` refuses tampered digests (RAT-RS14-F1) and injected governance (RAT-RS14-F4); the tampered-*pinned* replay path carries RAT-RS14-F5. Attribution carries RequestedBy/ExecutedBy only; ReviewedBy/ApprovedBy are never fabricated (disclosed on output); no `WithAttribution`, no `Complete` (M-B4-4) — completion is disclosed as "not completed (constructed, never completed)".
- **Persistence (AC-SYN-7):** zero estate writes, asserted baseline-relative in tests and stated on every CLI output.
- **Preservation (AC-SYN-8):** no snapshot, archive, retention or rehydration surface touched.
- **Replay (AC-SYN-9, TD-SYN-7):** replay-before-report on every formation; zero divergence observed everywhere in the battery; tampered-pin path typed.
- **SDK (AC-SYN-10) and `lrv` (AC-SYN-11):** untouched; no protected mechanism crossed the SDK boundary; `lrv` remains the Permanent Reference Instrument, read-only.

## 7. Honest finding of record — the ENG-EQ-2 echo posture (Fact; flagged for Authority determination)

Fixture B (source-content mutation: `asrt-bob-001` Blue → Red, all identifiers identical) produced **identical** result digests and event identities (record `41-fixture-b-echo-posture.txt`). The formation chain consumes declared references verbatim: under the deterministic echo provider, the estate content behind a declared identifier never enters formation, so identical declared inputs derive identical candidates regardless of source-content mutation. This is the **boundary of record**, asserted honestly and not widened: forcing content divergence would have required re-deriving meaning from estate content, which would trip the §14 replay-divergence rollback gate and fork the accepted deterministic runtime posture (WS-D-UR-01 C5). No divergence is claimed silently (AC-PFR-13 posture). Divergence under controlled mutation **is** demonstrated through the declared-input channels that do enter formation: declared relationship corpus membership (Fixture C, package level) and declared conditioning (Fixtures D, MPV). The Authority is asked to determine whether this echo posture is accepted as the deterministic boundary of record or whether a content-resolving formation surface should be commissioned separately.

## 8. Disclosure register (Fact)

Disclosed absences carried on every output, never fabricated: attribution roles reviewed-by/approved-by (Synthesis does not review or approve); signal carriage (no stimulus source at this surface); empty lens chain under the Serial posture; lens conditioning absence in unconditioned runs; completion (M-B4-4 boundary); perspective explanation when undeclared (MPV-RL-1C). No silent widening, no silent influence claim, no silent repair anywhere in the surface.
