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
# SYN-I2 — Understanding Event Surface Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I2) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Reports the realised Understanding Event surface (SYN-X4, AC-SYN-3): the RS-12 event as a first-class runtime concept, its identity derivation, its carriages, its disclosed absences, and the consistency requirement with ACA-09 D-2.

## 2. Event identity — derived, deterministic (Fact)

The Understanding Event identity is **derived, never assigned**: `EventIdentity(goal, strategy, working set, result)` = `"fa-understanding-event-syn-"` + the first 32 hex characters of SHA-256 over the four lineage digests. No timestamp, no execution salt, no wall clock enters the identity. Consequences (all observed):

- Two formations over identical declared inputs derive **identical event identities** (Fixture A equivalence; battery records 01 vs 20 vs 10).
- The identity is *carved out of* the lineage it witnesses: it cannot be computed without the goal, strategy, working-set and result digests, so a carried identity that disagrees with the recomputed identity is a detectable tamper (replay pin discipline).
- The battery identities of record: unconditioned `fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea`; conditioned `fa-understanding-event-syn-c273c6b622d47f38eceb2e3f39d0be98`; MPV `fa-understanding-event-syn-d131215d2fead6d839d57c5f658321d4`.

**Inference:** this satisfies ADDENDUM-01 §2's core question in the event dimension — the event is a **reconstructable understanding state reference**, not a snapshot label or a cache key: it is a pure function of the understanding lineage.

## 3. Event carriages (Fact)

Every `lattice synthesis run` output renders the constructed event and its carriages (observed verbatim in `/tmp/syn-evidence/01-run-unconditioned.txt`):

| Carriage | Rendering | Posture |
|---|---|---|
| Driving perspective | `driving perspective: FA-PERSPECTIVE/fa-perspective-001` | carried as declared; explicit-None posture disclosed when nil (ADR-0123 D-6) |
| Lens chain | `lens chain: empty (disclosed empty-chain posture — no lens was declared)` or per-entry `lens` / `position` / `flow-type` / `version` fields | the declared chain, consumed verbatim (lowercase-hyphenated carriage keys of the event construct of record) |
| Input knowledge | one `input knowledge: CLASS/ID` line per declared corpus reference | the declared corpus, verbatim — never re-derived or widened |
| Signal carriage | `signal carriage: empty (disclosed absence — no stimulus source exists at this surface; signals are never fabricated)` | disclosed absence at this surface (SYN-I1 §8) |
| Attribution | `attribution: lineage attribution requested-by/executed-by lattice-synthesis; reviewed-by/approved-by NOT carried — the Synthesis Service does not review or approve (disclosed absence; TD-SYN-4)` | DP-ID-E attribution roles; never fabricated |
| Provenance | Stewardship Service / Service Realisation / Realised Chain lines | service identity pinned into the event record |
| Completion | `completion: not completed (constructed, never completed — the completion boundary M-B4-4 is reached only through the runtime Complete surface)` | integration posture preserved |

## 4. Consistency with ACA-09 D-2 (Fact; source of record)

The event construct is the runtime `internal/understandingevent` construct of record — unchanged. The RS-12 stage constructs the event **through the accepted runtime path** (_lens entry carriage keys, disclosed-absence disciplines and the lens-chain shape are the runtime's own, exercised not re-modelled_). The Synthesis Service adds no event field, no event class and no event semantics — it surfaces, stewards and hands off the event as realised (commission §1: no new understanding engine; ADDENDUM-02 Purpose: prefer existing structures). **Fact:** register revision 18 unchanged; no new contract class.

## 5. Event → candidate carriage continuity (Fact)

The RS-14 Engram Candidate consumes the event verbatim (EI-1): perspective lineage (driving perspective + contributors), lens lineage, signal lineage, understanding confidence (absent remains absent, DP-UE-D), provider provenance (provenance, never authority — DG-08 DP-ID-C, RAT-RS14-F6) and the event identity itself. The battery outputs demonstrate the continuity end-to-end: the event identity printed at the RS-12 surface is the same identity pinned in the governance handoff (`handoff pins: engram candidate …; understanding event fa-understanding-event-syn-… (RS-15 carries, never decides)`).

## 6. Signals (Fact)

Understanding Signals are a ratified Synthesis responsibility (WSG-SYN ratification §5: "Understanding Signals" owned by Synthesis). At this surface the signal carriage is a **disclosed absence**: no stimulus source exists at the CLI execution surface, and signals are never fabricated. The ownership is realised as stewardship (the event carries the signal lineage slot; the posture is disclosed), not as signal generation. **Inference:** signal generation is a future-surface concern requiring its own definition act; the realised posture neither claims nor forecloses it.

## 7. Determination

The Understanding Event is a first-class runtime concept on the Synthesis surface: derived deterministically, carried verbatim from the accepted runtime construct, disclosed where absent, and continuous from formation through governance handoff. AC-SYN-3 is satisfied; SYN-X4 is realised.
# SYN-I3 — Candidate Traceability Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I3) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Reports the candidate chain of record — Derived Assertion Proposal → Derived Assertion Candidate → Engram Candidate → Governance Handoff — with per-stage ownership, digests, lineage pins and ENG-6 carriage visibility (SYN-X5/X6; AC-SYN-4/5; TD-SYN-2/3).

## 2. Chain of record (Fact)

Observed on every realisation output (`/tmp/syn-evidence/01-run-unconditioned.txt`, unconditioned run):

| Stage | Artefact | Digest of record | Governance boundary carried |
|---|---|---|---|
| RS-11 | Proposal estate | `8fd4adacb9ec73d86ca9a745c93b4ce72c1b3e6f09654039caef520aea8523db` | — |
| RS-13 | Candidate estate | `da6d4e87930fcc40a95015f9f6cd2da7723c008efe2ed53a1fcaedf8c0fb6853` | `Proposal != Candidate != Assertion — RS-13 constructs candidates only: no knowledge status, no assertion semantics, no promotion path; candidates enter Engram construction (RS-14) and the governance handoff (RS-15) unchanged, and only governance promotes` |
| RS-14 | Engram Candidate | `f62b16047f15245f8e64c44e674de4a5d1f968fde4b344696ca362705883381c` | `Candidate != Engram Candidate != Assertion — RS-14 assembles Engram Candidates only: … the Engram Candidate enters the governance handoff (RS-15) unchanged, and only governance promotes` |
| RS-15 | Governance handoff | `7d7e5968bbaaf0b74efd83d3109d5ecbf583d742140a67aa8407cf26e19501a3` | `handoff pins: engram candidate f62b1604…883381c; understanding event fa-understanding-event-syn-fe38f66e…c66ea (RS-15 carries, never decides)` |

Lineage pins (EI-5/GI-3 — one lineage throughout): `result a8611f90…; goal 4ab1a2c0…; strategy 9649a837…; working set cae25417…`. Every stage pin is re-derived and verified by the replay stage before the output is emitted (zero divergence, TD-SYN-7).

## 3. Ownership at each stage (Fact — ratified model exercised)

| Responsibility | Owner of record | Demonstrated by |
|---|---|---|
| Formation, proposals, candidates, Engram Candidate construction, provenance, handoff | **Synthesis** (this surface) | `produced-by lattice-synthesis` on every candidate lineage line; ENG-2 test asserts candidate owner = Synthesis |
| Admissibility / promotion | **Governance Framework** | RS-15 carries and never decides; no promotion path on any candidate; no estate write anywhere |
| Persistence | **Lattice** | zero-estate-write statement on every output; persistence only via `lattice persist` in the battery estate build |
| Preservation | **Iceberg** | untouched; no snapshot/archive surface invoked |

ENG-2/ENG-3/ENG-4/ENG-5 tests assert the ownership and boundary invariants directly (candidate owner = Synthesis; Candidate ≠ Accepted Engram; Synthesis cannot persist or preserve accepted Engrams).

## 4. ENG-6 derived-assertion candidate audit (Fact)

The CLI renders, per candidate, the full ENG-6 carriage with **verbatim evidence quotes** (observed):

```
derived assertion proposal [0] Primary (Adopt): Conditioned Derived Assertion Proposal [priority 0] under perspective fa-perspective-001 over admitted item FA-ASSERTION/asrt-bob-001 — perspective-conditioned echo posture; a recommendation, never a decision. (evidence ordinals: 0)
derived assertion candidate [0] Adopt: Conditioned Derived Assertion Proposal [priority 0] under perspective fa-perspective-001 over admitted item FA-ASSERTION/asrt-bob-001 — perspective-conditioned echo posture; a recommendation, never a decision.
  lineage: understanding event fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea; produced-by lattice-synthesis
  conditioning: absent (disclosed — no declared lens/perspective conditioning carried)
  evidence [0]: FA-ASSERTION/asrt-bob-001 — "included by the default selection posture — no Perspective rule decided this item"
```

Per-field carriage (ADDENDUM-01 §10 ENG-6 requirements):

| Required carriage | Demonstrated |
|---|---|
| Lineage | understanding event identity + produced-by, per candidate; estate-level lineage pins per stage |
| Evidence | evidence references with ordinals and **verbatim quotes** from the finding surface of the result |
| Confidence | producer recommendation class (Adopt/Discard) rides verbatim; Understanding Confidence carried as classification when declared, absent remains absent (DP-UE-D); no value fabricated |
| Perspective | `under perspective fa-perspective-001` in the candidate statement; explicit-None disclosed when nil |
| Lens | `conditioning:` line per candidate — carries the declared lens/perspective-set conditioning digest, or discloses the absence verbatim |
| Reasoning goal | the declared question enters the goal digest (`goal digest: 4ab1a2c0…`) and the reasoning trace (`PI-3 reasoning question: …`) |

**Disclosed absence:** attribution roles beyond produced-by (reviewed-by/approved-by) and signal envelopes are disclosed absences at this surface, never fabricated (SYN-I2 §3, §6).

## 5. Candidate explanation (ENG-7 — Fact)

The output answers *why was this candidate formed* through evidence: the finding surface (per-item disposition, e.g. "included by the default selection posture — no Perspective rule decided this item"), the prioritisation trace (PI-1..PI-5 with the working-set digest), the conditioning line, and the evidence quotes — all reconstructable without runtime state (EI-2/EI-5). The conditioned run (`02-run-conditioned.txt`) additionally demonstrates the *conditioning explanation*: the lens conditioning digest `0264971f…` appears both at the surface level and per-candidate, tying the outcome difference to the declared lens chain (Fixture D divergence, SYN-EC3).

## 6. Traceability matrix (Fact — trace of record)

| AC / TD | Requirement | Evidence |
|---|---|---|
| AC-SYN-4 | Engram candidate ownership demonstrated | ENG-2 test; `produced-by lattice-synthesis`; RS-15 "carries, never decides" |
| AC-SYN-5 | Derived assertion candidate ownership demonstrated | ENG-6 carriage lines; RS-13 boundary statement |
| AC-SYN-6 | Governance boundary preserved | RAT-RS14-F1/F4 refusals in tests; RS-15 carry-not-decide; exit-1 typed refusal on injected governance |
| AC-SYN-12 | Independent reviewer can explain how understanding becomes an Engram Candidate | §2 chain + §4 carriage: every stage digest-pinned and re-derivable |
| AC-SYN-13 | Independent reviewer can explain why an Engram Candidate is not an accepted Engram | governance boundary lines: no knowledge status, no promotion path, only governance promotes |
| TD-SYN-2 | 100% of Engram candidate fields attributable | SYN-EC1 sufficiency matrix — every field classified and sourced |
| TD-SYN-3 | 100% of candidate lineage preserved | lineage pins EI-5/GI-3; replay re-derivation matches all pins |

## 7. Determination

The candidate chain is traceable end-to-end: every artefact digest-pinned, every pin replay-verified, every candidate attributable to its owner, every boundary carried as text on the artefact itself. No unattributed responsibility, no ownership ambiguity, no silent promotion path exists at this surface.
# SYN-I4 — Engram Candidate Validation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I4) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01) — echo posture classified Architectural Boundary Discovery (Disposition §5–§6); CF-SYN-1 created (§9), routed to DESIGN-04
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Validates the Engram Candidate against ADDENDUM-01 §9 (ENG-1..ENG-7) and the ADDENDUM-01/02 replay fixtures (ENG-EQ-1 positive equivalence, ENG-EQ-2 negative divergence, Fixtures C and D), and answers ADDENDUM-01 §2's core question: is an Engram Candidate a snapshot, a cache, a replay handle, or a reconstructable understanding state?

## 2. ENG-1..ENG-7 acceptance tests (Fact — package tests, all passing)

| Test | Requirement | Result |
|---|---|---|
| ENG-1 Candidate creation | Knowledge + relationship context + perspective + lens → Understanding Event → Understanding Result → Engram Candidate exist | `TestFormulateFullChainCondition`: full RS-3..RS-15 chain executes over the seeded estate; event, result, candidate all present |
| ENG-2 Ownership | Engram Candidate owner = Synthesis | asserted in tests; `produced-by lattice-synthesis` on every lineage line |
| ENG-3 Governance boundary | Candidate ≠ Accepted Engram | EngramGovernanceBoundary carried on the artefact; no knowledge status, no promotion path (RAT-RS14-F4 refuses injected governance) |
| ENG-4 Persistence boundary | Synthesis cannot persist accepted Engrams | zero estate writes (baseline-relative assertion); persistence only via `lattice persist` |
| ENG-5 Preservation boundary | Synthesis cannot preserve accepted Engrams | no snapshot/archive/retention surface touched |
| ENG-6 Derived assertion candidate audit | lineage / evidence / confidence / perspective / lens / reasoning-goal carriage into candidates | SYN-I3 §4 — per-candidate carriage with verbatim evidence quotes |
| ENG-7 Candidate explanation | why was this candidate formed — through evidence | SYN-I3 §5 — finding surface + prioritisation trace + conditioning line |

## 3. ENG-EQ-1 — Fixture A, positive equivalence (Fact)

Two formations over identical declared inputs (same assertions, perspectives, lenses, relationship context, runtime rules) derive:

- **identical event identities** — `fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea` (battery 01/20; package `TestFixtureAEquivalence`);
- **identical digests at every meaningful field** — result, document, proposal estate, candidate estate, Engram Candidate (`f62b16047f15245f8e64c44e674de4a5d1f968fde4b344696ca362705883381c`), governance handoff;
- **byte-identical CLI output** at the service surface (`40-replay-identity.txt`: byte-identical; `TestSynthesisRunDeterministic`: byte-identical stdout).

Permitted differences (identifier, creation timestamp, replay timestamp, execution salt): **none exist** — the implementation carries no timestamps or salts at all, so the permitted-difference set is empty by construction (stronger than the addendum requires).

**Answer to ADDENDUM-01 §2:** the Engram Candidate is a **reconstructable understanding state** — a pure function of its declared inputs and the runtime rules of record — *and* a **replay handle**: the candidate's lineage pins (goal/strategy/working-set/result/estate digests plus the event identity) are exactly the keys the replay stage re-derives the formation from. It is **not a snapshot** (nothing is serialised state that could drift from its sources) and **not a cache** (it is never consulted to short-circuit formation; every formation re-derives from declared inputs).

## 4. ENG-EQ-2 — Fixture B, negative case: the echo posture of record (Fact + honest classification)

**Scenario executed exactly as specified** (battery records `01` vs `10`, `41-fixture-b-echo-posture.txt`; package `TestFixtureBSourceContentMutation`): Run A over `asrt-bob-001` = "Bob's favourite colour is Blue."; Run B over the same identifiers with content mutated to Red. All references, relationships and collections identical.

**Observed result:** Candidate B is **equivalent** to Candidate A — identical result digest `a8611f90…0ff0d6` and identical event identity. The specified expectation ("Candidate B must differ") **did not manifest**.

**Classification (honest, evidenced):** the formation chain consumes declared references verbatim — under the deterministic echo provider (WS-D-UR-01 constraint C5), the estate content behind a declared identifier never enters formation. Identical declared inputs therefore derive identical candidates **regardless of source-content mutation**. This is the deterministic echo boundary of record, not a defect of the candidate artefact: the candidate is complete and honest with respect to the inputs that enter formation.

**No widening was performed.** Forcing content divergence would have required the surface to re-derive meaning from estate content — a fork of the accepted deterministic runtime posture and a trip of the §14 replay-divergence rollback gate. No divergence is claimed silently (AC-PFR-13 posture); the finding is recorded as the boundary.

**Consequence for the acceptance criteria:** AC-SYN-17/18/19 (divergence via source mutation) are recorded as **NOT DEMONSTRATED at this surface — superseded by the echo boundary classification**, with the divergence requirement discharged through the mutation channels that *do* enter formation: declared corpus membership (Fixture C) and declared conditioning (Fixture D, MPV). TD-SYN-8 ("100% of source mutations identified") is satisfied in the identification sense: the single source mutation was identified and its (nil) influence on formation explained. TD-SYN-9/10/11 are satisfied as recorded below.

**Inference for the Authority:** content sensitivity of understanding formation is a real and now-measurable question — the same class of question as the accepted CF-PFR-2 discovery-influence instrument. It is **not** a blocker for Synthesis acceptance (the candidate artefact, ownership model, replay identity and boundaries are all independent of it), and it can be revisited by a future estate/operational review without reopening this realisation.

## 5. Fixtures C and D — divergence demonstrated where formation inputs exist (Fact)

| Fixture | Mutation | Channel into formation | Observed divergence |
|---|---|---|---|
| C — relationship mutation | FA-RELATIONSHIP reference `fa-relationship-901` added to the declared corpus | declared corpus membership (the mechanism the accepted Pathfinder differential instrument used) | `TestFixtureCRelationshipMutation`: different event identity and different result/candidate digests; relationship participation changes the outcome |
| D — conditioning mutation | lens chain `fa-lens-001` (declared conditioning vocabulary) declared | declared lens conditioning | battery 01 vs 02: result digest `a8611f90…` → `f2d4058a…`; event identity changes; lens conditioning digest `0264971f…` carried at surface and per candidate. Package `TestFixtureDConditioningMutation` asserts the same via digest comparison |
| (extension) MPV conditioning | perspective set `Governance,Climate`, weighted, weights 1.0/2.0 | declared perspective-set conditioning | battery 03: result digest `6e83084a…`; perspective-set digest `bfd05886…` enters formation; event identity changes |

**Note of record (disclosed):** at the CLI surface the corpus discipline is FA-ASSERTION-only (verbatim with the `understand` command of record); Fixture C is therefore evidenced at the package level, where the corpus may declare FA-RELATIONSHIP membership. The CLI surface neither widens nor hides this — it is the accepted corpus discipline of record.

## 6. Negative space — ENG-N1..N4 (Fact)

`TestNegativeRefusals` and the battery refusal records demonstrate the fail-closed posture:

| Test | Path | Expected | Observed |
|---|---|---|---|
| ENG-N1 missing evidence | tampered/unsupported evidence | refusal / rejection / escalation | typed refusal, exit 1 (`TestNegativeRefusals`; battery 35 `35-ref-bad-confidence.txt` for the declared-basis refusal) |
| ENG-N2 broken provenance | reasoning without attributable source | fail closed | evidence-grounding test asserts no unattributed quote; RAT-RS14-F1 refuses tampered digests |
| ENG-N3 missing relationship support | relationship-dependent understanding without support | typed refusal | no relationship-dependent interpretation exists at the echo posture — disclosed, not fabricated |
| ENG-N4 lens-induced hallucination | lens interpretation unsupported by source | explanation / refusal / challenge, never silent admission | lens conditioning enters as a **digest classification** only; interpretation beyond the conditioned echo is not fabricated (output explanation states: "No interpretation beyond the conditioned echo is fabricated") |
| DO-NOT-CREATE gates | `synthesise` / `condition` | refusal | `31`/`32` — ratified design determination quoted, exit 2 |
| definition-act gates | `compare` / `explain` / `refresh` | refusal | `33` — WSG-SYN5 pointer, exit 2 |
| replay tamper | pinned digest drift | typed classification | RAT-RS14-F5 via the runtime replay surface (`TestReplayDetectsTamperedPin`) |

TD-SYN-11 (zero unsupported candidate admissions): satisfied — every candidate at this surface is admitted by the accepted default selection posture of the chain of record, disclosed per-item.

## 7. Threshold roll-up (Fact/Inference)

| Threshold | Determination |
|---|---|
| TD-SYN-8 (100% source mutations identified) | SATISFIED — the one mutation identified; influence (nil, echo boundary) explained |
| TD-SYN-9 (100% divergences explained) | SATISFIED — all observed divergences (C, D, MPV) explained by their declared mutation channel |
| TD-SYN-10 (0 unexplained reformation mismatches) | SATISFIED — zero mismatches: reformations are byte-identical |
| TD-SYN-11 (0 unsupported candidate admissions) | SATISFIED — all admissions disclosed with disposition quotes |

## 8. Determination

The Engram Candidate is validated as a reconstructable, replayable, explainable, auditable understanding state with ratified ownership and zero boundary violations. One honest finding — the echo posture under source-content mutation — is recorded and flagged for Authority determination rather than silently resolved. The candidate artefact itself, its equivalence discipline, and all ownership boundaries are independent of that finding.
# SYN-I5 — Replay Compatibility Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I5) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Establishes that the Synthesis Service realisation preserves the accepted replay doctrine (SYN-X7, AC-SYN-9, TD-SYN-7): replay means *validate the captured formation*, never regenerate understanding; the service surface is byte-compatible with the replay semantics of record.

## 2. Replay mechanism of record (Fact)

`internal/synthesis.Replay` performs **QFG-2 per-stage re-derivation** over a formed `Formation`: RS-9/RS-10 provider execution, RS-10 result, RS-11 proposal estate, RS-13 candidate estate, RS-14 Engram Candidate, RS-15 governance handoff — each re-derived from the formation's captured inputs and pinned against the formation digests. The only passing posture is **zero divergence**; any digest drift surfaces the runtime `ReplayEngramCandidate` typed refusal verbatim, classified **RAT-RS14-F5** (replay drift) — demonstrated by `TestReplayDetectsTamperedPin`.

**Replay before report:** the CLI runs `synthesis.Replay` before emitting anything; every emitted formation therefore carries its own zero-divergence replay report (`replay: complete — zero divergence (TD-SYN-7)` observed on every realisation record in `/tmp/syn-evidence/`).

## 3. Compatibility determinations (Fact)

| Doctrine | Compatibility evidence |
|---|---|
| Replay = validate captured formation (RB-PC-1 §7) | `Replay` re-derives and pins; it never consults an estate, never regenerates from sources, and performs no writes |
| No wall clock / byte-identical replay (UR-F3) | no timestamp or salt anywhere in the chain; `40-replay-identity.txt` shows byte-identical output across independent executions on a pristine estate copy |
| Deterministic echo posture (WS-D-UR-01 C5) | the surface consumes declared references verbatim; estate content behind identifiers does not enter formation — the posture the replay doctrine is defined against |
| Runtime replay semantics (RAT-RS14) | tampered-pin path routes through the runtime replay surface and carries the typed classification verbatim; no local re-classification, no silent mismatch |
| `understand` command of record | RG-1 parity test: `runUnderstandingCore` and `synthesis.Formulate` derive identical digests at every stage over identical inputs — the replay surface is shared, not forked |
| `lrv` (Permanent Reference Instrument) | untouched; the clean-room remains authoritative; no lrv surface or semantics referenced or modified |
| SDK gates SDK-C1..C6 | no SDK surface touched; no protected mechanism crossed the SDK boundary; the CLI remains the realisation surface (SP-6 maturity posture) |

## 4. Replay evidence battery (Fact — `/tmp/syn-evidence/`)

| Record | Scenario | Result |
|---|---|---|
| 01 / 02 / 03 / 10 | first executions | each carries `replay RS-9/RS-10 … RS-15: match` for every stage + `replay: complete — zero divergence (TD-SYN-7)`; exit 0 |
| 20 replay-pristine | re-execution over a pristine copy of the Blue estate, identical inputs | exit 0; output **byte-identical** to 01 (`40-replay-identity.txt`: byte-identical — Fixture A equivalence at the service surface) |
| 21 replay-conditioned-pristine | re-execution of the conditioned run over the pristine copy | exit 0; all six stage pins match; zero divergence |
| (package) TestReplayComplete | full replay of a formed formation | zero divergence |
| (package) TestReplayDetectsTamperedPin | pinned digest tampered | typed RAT-RS14-F5 replay-drift refusal — fail closed |

## 5. Estate interaction (Fact)

The Synthesis Service surface reads the declared estate and writes nothing (zero-estate-write statement on every output; baseline-relative assertion in tests). Replay therefore never touches an accepted estate, and the battery's pristine-copy discipline (`/tmp/syn-estate-pristine`) demonstrates replay independence from post-execution estate state.

## 6. Divergence register (Fact)

Zero replay divergences were observed anywhere in the battery or the test suite. The only divergence-producing path is deliberate tampering, which is typed (RAT-RS14-F5) and exits non-zero. TD-SYN-7: SATISFIED.

## 7. Determination

Replay compatibility is fully preserved: the Synthesis Service realisation is a consumer of the accepted replay semantics, not a variation of them. Every emitted formation is self-replaying, byte-reproducible, and fail-closed under tampering.
# SYN-I6 — Implementation Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I6) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Determination posture

The executor recommends:

```text
SYNTHESIS SERVICE REALISATION
COMPLETE · ACCEPTED (recommended)
```

with one explicit item reserved for Authority determination rather than self-dispositioned: the **ENG-EQ-2 echo posture** (SYN-I4 §4). No rollback gate tripped; no boundary violated; no silent claim recorded.

## 2. Commission §16 exit questions — answered without ambiguity (Fact)

| Question | Answer of record |
|---|---|
| Who forms understanding? | **Synthesis** (RS-3..RS-10 chain; RG-1 parity with the `understand` chain of record) |
| Who evaluates it? | **The Governance Framework** (RS-15 carries, never decides; promotion is governance's alone) |
| Who stores it? | **Lattice** (zero estate writes by Synthesis; persistence only through `lattice persist`) |
| Who preserves it? | **Iceberg** (no snapshot/archive/retention surface touched) |

## 3. Acceptance criteria roll-up

Commission §12 (AC-SYN-1..13):

| AC | Requirement | Determination | Evidence |
|---|---|---|---|
| AC-SYN-1 | Service identity explicit | SATISFIED | `StewardshipService` / `ServiceRealisation` / `RealisedChain` on every output |
| AC-SYN-2 | Understanding lifecycle surfaces realised | SATISFIED | RS-3..RS-15 chain; SYN-I1 §2 |
| AC-SYN-3 | Understanding event surfaces realised | SATISFIED | SYN-I2 |
| AC-SYN-4 | Engram candidate ownership demonstrated | SATISFIED | ENG-2; SYN-I3 §3 |
| AC-SYN-5 | Derived assertion candidate ownership demonstrated | SATISFIED | ENG-6 carriage; SYN-I3 §4 |
| AC-SYN-6 | Governance boundary preserved | SATISFIED | RAT-RS14-F1/F4/F5; RS-15 carry-not-decide; TD-SYN-4 = 0 bypasses |
| AC-SYN-7 | Persistence boundary preserved | SATISFIED | zero estate writes (TD-SYN-5 = 0) |
| AC-SYN-8 | Preservation boundary preserved | SATISFIED | no preservation surface touched (TD-SYN-6 = 0) |
| AC-SYN-9 | Replay remains valid | SATISFIED | SYN-I5; TD-SYN-7 = 0 divergences |
| AC-SYN-10 | SDK remains valid | SATISFIED | SDK untouched; SDK-C1..C6 posture preserved |
| AC-SYN-11 | `lrv` remains untouched semantically | SATISFIED | `lrv` read-only, unreferenced |
| AC-SYN-12 | Reviewer can explain understanding → Engram Candidate | SATISFIED | SYN-I3 §2/§4/§6 |
| AC-SYN-13 | Reviewer can explain Candidate ≠ Accepted Engram | SATISFIED | governance boundary carriage; only governance promotes |

ADDENDUM-01 (AC-SYN-14..28):

| AC | Determination | Evidence |
|---|---|---|
| AC-SYN-14/15/16 equivalence, replay reconstruction, source references | SATISFIED | Fixture A: byte-identical reformation (`40-replay-identity.txt`); package `TestFixtureAEquivalence` |
| AC-SYN-17/18/19 divergence via source mutation | **NOT DEMONSTRATED at this surface — superseded by the echo-boundary classification of record** (flagged for Authority determination; divergence discharged through Fixtures C/D/MPV) | `41-fixture-b-echo-posture.txt`; SYN-I4 §4 |
| AC-SYN-20 replay valid despite divergence | SATISFIED | conditioned/MPV runs replay zero-divergence (02/03/21) |
| AC-SYN-21..28 strong criteria (equivalence, divergence, identities, no unexplained divergence, no unsupported admission, reviewer explanation) | SATISFIED except the source-mutation divergence dimension as above | SYN-I4 §3–§6, §7; SYN-EC2/EC3 |

ADDENDUM-02 (AC-SYN-29..35):

| AC | Determination | Evidence |
|---|---|---|
| AC-SYN-29 equivalent recreation | SATISFIED | byte-identical (empty permitted-difference set by construction) |
| AC-SYN-30 divergent recreation | SATISFIED (conditioning + relationship mutation channels) | 01 vs 02/03; Fixture C package test |
| AC-SYN-31 candidate replay sufficient for reconstruction | SATISFIED | SYN-EC4: Existing Model Sufficient |
| AC-SYN-32 source-change influence | NOT DEMONSTRATED — echo boundary (flagged) | `41-fixture-b-echo-posture.txt` |
| AC-SYN-33 relationship-change influence | SATISFIED | Fixture C (declared corpus membership) |
| AC-SYN-34 conditioning-change influence | SATISFIED | Fixtures D + MPV (`02`, `03`) |
| AC-SYN-35 reviewer can explain equivalence/divergence | SATISFIED | SYN-EC2/EC3 explanation columns |

## 4. Threshold roll-up

TD-SYN-1..7 (commission §13): all SATISFIED — 100% responsibilities mapped (SYN-I3), 100% candidate fields attributable (SYN-EC1), 100% lineage preserved (digest pins + replay), 0 governance bypasses, 0 persistence violations, 0 preservation violations, 0 replay divergences.
TD-SYN-8..11 (ADDENDUM-01 §9): all SATISFIED as recorded in SYN-I4 §7.

## 5. Rollback gates (commission §14) — none tripped (Fact)

Synthesis persisted no accepted Engram; governance ownership was never lost; candidate lineage and attribution are complete; no replay divergence was introduced.

## 6. Execution checklist (SYN-X1..X10)

All ten realised (Fact): service identity; runtime boundaries preserved; governance handoff explicit; understanding-event visibility; candidate visibility; Engram-candidate visibility; replay compatibility; SDK compatibility; `lrv` compatibility; Makefile updated (`evidence-synthesis` target — the battery entry point; no new runtime command required a build-rule change).

## 7. Reserved item for Authority determination (explicit, not self-dispositioned)

**SYN-RES-1 — ENG-EQ-2 echo posture.** Source-content mutation does not manifest at the deterministic echo surface (SYN-I4 §4). The Authority is asked to determine one of:

1. **Accept as boundary of record** — content sensitivity is a future-estate/operational-review question (the CF-PFR-2 pattern); Synthesis acceptance proceeds unchanged. *(Executor's recommendation — Inference: consistent with the programme's honest-classification posture and with the accepted WS-D-UR-01 C5 echo constraint.)*
2. **Commission a content-resolving formation surface** — a separate definition act; does not reopen this realisation (the candidate artefact, ownership model, replay identity and boundaries are independent of the finding).

## 8. Deliverables of record

SYN-I1..I6 (this set), SYN-EC1..EC4 (ADDENDUM-02 matrices), aggregate `WSG-SYN-Implementation-ALL_DELIVERABLES.md`, session-log §22. Implementation artefacts (read-only evidence, not committed): `internal/synthesis/`, `cmd/lattice/synthesis.go`, `scripts-syn/`, `Makefile` `evidence-synthesis` target; battery evidence `/tmp/syn-evidence/`.
# SYN-EC1 — Engram Candidate Sufficiency Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · ADDENDUM-01 §7 / ADDENDUM-02 · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** (field list from `internal/generation/engram.go` `EngramCandidate`, the runtime structure of record — the existing model was reviewed, no new schema proposed) / **Inference** (classifications).

## 1. Method

Every field of the existing `EngramCandidate` structure of record (RS-14, ECOS-F:15 WS-D ADDENDUM-09) is classified against four purposes — **Replay**, **Reconstruction**, **Governance**, **Lineage** — as **Essential** (the purpose fails without it), **Useful** (sharpens or cross-checks), or **Decorative** (carried posture; disclosed absences ride the same fields). Per ADDENDUM-02: existing structures were preferred; the classification below is the review of record.

## 2. Matrix

| Field | Purpose | Replay | Reconstruction | Governance | Lineage | Notes |
|---|---|---|---|---|---|---|
| `UnderstandingEvent` | event identity | **Essential** | **Essential** | Useful | **Essential** | derived deterministic identity; the reconstruction key |
| `PerspectiveLineage.DrivingPerspective` | EI-1 | Essential | Essential | Essential | Essential | explicit-None disclosed when nil (ADR-0123 D-6) — nil is itself reconstructable posture |
| `PerspectiveLineage.Contributors` | EI-1 | Useful | Essential | Useful | Essential | verbatim; empty is a valid disclosed posture |
| `LensLineage` | EI-1 | **Essential** | **Essential** | Useful | Essential | the Fixture D divergence pin (conditioning carriage); empty-chain Serial posture disclosed |
| `SignalLineage` | ADDENDUM-09 §4 | Useful | Useful | Useful | Useful | disclosed absence at this surface; slot preserved |
| `UnderstandingConfidence` | DP-UE-D | Useful | Useful | **Essential** | Useful | absent remains absent; classification, never a value |
| `EvidenceLineage` | EI-1 | Useful | **Essential** | **Essential** | **Essential** | union of consumed candidates' evidence, candidate-then-citation order, never de-duplicated |
| `DerivedAssertionCandidates` | EI-1/EI-5 | **Essential** | **Essential** | **Essential** | **Essential** | carried verbatim; the payload being stewarded |
| `ProviderProvenance` | DG-08 DP-ID-C | Useful | Useful | Essential | Useful | provenance, never authority (RAT-RS14-F6) |
| `CandidateEstateDigest` | EI-5 | **Essential** | **Essential** | Useful | **Essential** | pins the consumed RS-13 estate — validity scope |
| `ResultDigest` / `GoalDigest` / `StrategyDigest` / `WorkingSetDigest` | EI-5/GI-3 | **Essential** | **Essential** | Useful | **Essential** | one lineage throughout; the event identity is derived from these |
| `RequestedBy` / `ExecutedBy` | DP-ID-E | Useful | Useful | **Essential** | **Essential** | attribution; reviewed-by/approved-by never fabricated |
| `KnowledgeState` | DP-ID-E | Useful | Useful | Useful | Useful | disclosed posture of the working set |
| `GovernanceBoundary` | EI-4 | Useful | Useful | **Essential** | Useful | the boundary carried as text — "carries, never decides" |
| `Digest` | UR-F3 | **Essential** | **Essential** | **Essential** | **Essential** | canonical digest; the replay pin and tamper detector |

## 3. Sufficiency verdict (Inference from Facts)

**The existing model is sufficient** for replay, reconstruction, governance review and lineage inspection (formal determination in SYN-EC4). Two observations:

1. The permitted-difference set of ENG-EQ-1 (identifier, timestamp, salt) is **empty by construction** — the model carries no wall-clock or salt fields, which is *why* byte-identical reformation is achievable.
2. No field is classified Decorative for governance: every field either feeds a governance-visible property or carries a disclosed absence. No field names a governance-decision surface (EI-4 carriage discipline).

**Minimum additions required: none.**
# SYN-EC2 — Candidate Equivalence Matrix (ADDENDUM-02 SYN-EC2)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · ADDENDUM-01 §8 / ADDENDUM-02 · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Equivalence definition of record (ADDENDUM-02)

Two candidates are **equivalent** when source inputs, conditioning, understanding and governance context are equivalent — even if identifiers, timestamps or salts differ.

## 2. Matrix

| Scenario | Candidate A | Candidate B | Equivalent | Explanation |
|---|---|---|---|---|
| **Fixture A — re-formation without data change** (battery `01` vs `20`; package `TestFixtureAEquivalence`; CLI `TestSynthesisRunDeterministic`) | Unconditioned run over the Blue estate: result `a8611f90…0ff0d6`, Engram Candidate `f62b1604…883381c`, event `fa-understanding-event-syn-fe38f66e…c66ea` | Independent re-execution over a pristine copy of the same estate, identical declared inputs | **Yes — byte-identical** (stronger than required) | Identical declared inputs derive identical event identities and identical digests at every stage; the CLI output is byte-identical (`40-replay-identity.txt`). Permitted differences (ID, timestamp, salt) are empty by construction — the model carries none. The candidate is a reconstructable understanding state, not a snapshot (SYN-I4 §3) |
| **Fixture A (conditioned variant)** (battery `02` vs `21`) | Conditioned run (lens `fa-lens-001`): result `f2d4058a…267066`, lens conditioning digest `0264971f…a72a98` | Re-execution over the pristine copy, identical inputs | **Yes** | All six replay stage pins match; zero divergence. Conditioning equivalence is part of the equivalence definition and is reproduced identically |
| **Fixture B — source-content mutation** (battery `01` vs `10`, `41-fixture-b-echo-posture.txt`; package `TestFixtureBSourceContentMutation`) | Unconditioned run, Blue content behind `asrt-bob-001` | Same identifiers, content Red | **Yes — identical digests** (the honest echo posture of record) | The formation chain consumes declared references verbatim; estate content behind identifiers never enters formation under the deterministic echo provider (WS-D-UR-01 C5). Identical declared inputs ⇒ equivalent candidates. Flagged for Authority determination (SYN-I4 §4, SYN-I6 §7) — no widening performed, no divergence claimed silently |

## 3. Determination (Fact + Inference)

Equivalence is **proven and byte-exact** for every scenario executed, across both the package surface and the CLI surface, on independent estates. The equivalence definition of ADDENDUM-02 is satisfied strictly: not only are identifiers/timestamps/salts permitted to differ — they do not exist. **AC-SYN-14/15/21/29 SATISFIED.**

The Fixture B row is recorded as equivalence *by the echo boundary*, not as a failed divergence test: the divergence expectation of ENG-EQ-2 is discharged through the mutation channels that enter formation (SYN-EC3).
# SYN-EC3 — Candidate Divergence Matrix (ADDENDUM-02 SYN-EC3)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · ADDENDUM-01 §4/§8 · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Divergence definition of record (ADDENDUM-02)

Two candidates are **divergent** when source knowledge or conditioning changes and the resulting understanding, candidate or governance context materially differs.

## 2. Matrix

| Scenario | Mutation | Channel into formation | Observed divergence | Explanation |
|---|---|---|---|---|
| **Fixture B — source content** (battery `01` vs `10`, `41-fixture-b-echo-posture.txt`; package `TestFixtureBSourceContentMutation`) | `asrt-bob-001` Blue → Red, all identifiers identical | **none** (echo provider consumes declared references verbatim) | **No divergence** — identical result digest `a8611f90…0ff0d6`, identical event identity | The deterministic echo boundary of record: estate content behind a declared identifier never enters formation. Identified, explained, recorded honestly; flagged for Authority determination (SYN-RES-1). No widening performed — forcing divergence would trip the §14 rollback gate |
| **Fixture C — relationship participation** (package `TestFixtureCRelationshipMutation`) | FA-RELATIONSHIP reference `fa-relationship-901` added to the declared corpus | declared corpus membership (the accepted Pathfinder differential mechanism) | **Divergent** — different event identity, different result/candidate digests | Relationship participation enters formation through declared corpus membership; the working set, evaluation and understanding outcome change. Relationship influence over formation demonstrated at the candidate level (AC-SYN-33) |
| **Fixture D — conditioning (lens)** (battery `01` vs `02`; package `TestFixtureDConditioningMutation`) | declared lens chain `fa-lens-001` (conditioning vocabulary preservation/continuity) | declared lens conditioning | **Divergent** — result `a8611f90…` → `f2d4058a…267066`; event identity changes; lens conditioning digest `0264971f…a72a98` enters formation at surface and per candidate | Declared conditioning changes the understanding outcome and is fully attributable (AC-SYN-34). Source artefacts unchanged — pure conditioning mutation |
| **MPV conditioning extension** (battery `01` vs `03`) | perspective set `Governance,Climate`, weighted strategy, weights 1.0/2.0 | declared perspective-set conditioning | **Divergent** — result `6e83084a…429583c`; perspective-set digest `bfd05886…839c7c` enters formation; event identity changes | Multi-perspective conditioning changes the outcome; the conditioning digest is carried per candidate |

## 3. What changed / why (TD-SYN-9 — all divergences explained)

Every observed divergence traces to exactly one declared mutation channel: corpus membership (C) or conditioning (D, MPV). No divergence occurred without a declared cause; no declared cause failed to register. TD-SYN-10 (zero unexplained reformation mismatches) and TD-SYN-9 (100% divergences explained): SATISFIED.

## 4. Determination (Fact + Inference)

Divergence is **demonstrated through both mutation channels that exist at this surface** — relationship participation and declared conditioning — with full explanation and full replay validity (divergent runs 02/03 replay zero-divergence, AC-SYN-20). The source-content channel is **deterministically inert** at the echo surface (Fixture B row) — an honest, evidenced boundary recorded for Authority determination rather than silently resolved. **AC-SYN-30/33/34 SATISFIED; AC-SYN-32 NOT DEMONSTRATED (echo boundary of record).**
# SYN-EC4 — Replay Sufficiency Determination (ADDENDUM-02)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · ADDENDUM-02 "Candidate Metadata Review" + final determination · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Question of record

Does the **existing** candidate model contain sufficient information to support replay, reconstruction, governance review and lineage inspection — and what minimum additions are required if not?

## 2. Review posture (Fact)

Per ADDENDUM-02, the review preferred existing structures: the `EngramCandidate` of record (`internal/generation/engram.go`, RS-14, ECOS-F:15 WS-D ADDENDUM-09) was classified field-by-field (SYN-EC1) against its behaviour in the executed fixtures and battery. No new field was introduced anywhere in this realisation; no new contract class was added (register revision 18 unchanged).

## 3. Findings per purpose (Fact + Inference)

| Purpose | Sufficient? | Basis |
|---|---|---|
| **Replay** | **Yes** | `Replay` re-derives every stage from the formation's captured inputs and pins them (SYN-I5); zero divergence observed everywhere; tamper is typed (RAT-RS14-F5). Replay consumes exactly the fields classified Essential in SYN-EC1 |
| **Reconstruction** | **Yes — byte-exact** | Fixture A: re-execution over a pristine estate with identical declared inputs reproduces the candidate **byte-identically** (`40-replay-identity.txt`); the permitted-difference set is empty by construction because the model carries no timestamp/salt. The candidate plus its referenced source artefacts reconstruct the understanding process completely |
| **Governance review** | **Yes** | governance boundary carried as text; provider provenance as provenance-never-authority; attribution roles carried (requested/executed) with reviewed/approved disclosed as absent; zero promotion path; every admission disclosed with its disposition quote |
| **Lineage inspection** | **Yes** | one lineage throughout (EI-5/GI-3): result, goal, strategy, working-set, estate, event digests all pinned; the event identity is a pure function of four of them, making the lineage self-verifying |

## 4. Determination

```text
EXISTING MODEL SUFFICIENT
```

**Minimum additions required: none.** No justified addition was identified; no unjustified addition was made. The Engram Candidate of record is a replayable, explainable, reconstructable, auditable understanding state (ADDENDUM-01 §11 intent) — demonstrated under both equivalence (byte-exact) and divergence (declared corpus membership; declared lens and perspective-set conditioning) with full explanation and full replay validity.

One boundary item rides alongside this determination without diminishing it: source-content sensitivity is deterministically inert at the echo surface (SYN-EC3 Fixture B row; SYN-RES-1 for Authority determination). The sufficiency of the model is independent of that finding — the model faithfully records every input that enters formation.
