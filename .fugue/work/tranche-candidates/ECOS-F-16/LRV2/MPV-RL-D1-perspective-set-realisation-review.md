# MPV-RL-D1 — Perspective Set Realisation Review

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (Multi-Perspective Conditioning Realisation; §3 Required Realisation Scope MPV-RL-1A/1B/1C/1D, §10 Evidence Requirements, §8 Acceptance Criteria AC-MPV-RL-1..11, §9 Thresholds TD-MPV-RL-1..6, §11 Architecture Protection)
**Predecessor of record:** AUTHORITY-ECOS-F-16-MPV-01-DISPOSITION-01 (grounding: Single-Perspective Conditioning = Realised; Multi-Perspective Conditioning = Requires Further Realisation)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** All evidence produced from the single modified tree of record (uncommitted MPV-RL-1 realisation increments A–F plus the `cmd/lattice/understand.go` `-perspective-explanations` increment of record — G-11: increment Complete+Verified; G-12: no commit/merge/tag forms part of evidence). Increment-of-record source sha256s: `internal/generation/multiperspective_test.go` `b32e2ff6…ee8`, `internal/generation/provider.go` `680fbf2e…5f3`, `internal/generation/echo.go` `875de6e3…edf`, `cmd/lattice/understand.go` `9a3886d2…f92`. Toolchain go1.26.2 darwin/arm64; `go vet` clean; `go test ./...` exit=0 (48 packages); TestMPV suite **9/9 PASS**. Write-once evidence root: `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-MPV-RL1/run-01/`.

---

## 1. Purpose

MPV-RL-D1 reviews the realised **Perspective Set Carriage** (MPV-RL-1A), **Multi-Perspective Conditioning** (MPV-RL-1B) and the **Attribution Layer** declaration surface (MPV-RL-1C) against the grounding finding of MPV-01: the runtime possessed *Many Perspectives → Many Independent Runs → Comparative Report* (perspective comparison) but not *Many Perspectives → One Understanding Formation* (perspective composition). This deliverable documents what was realised, where it lives, and the evidence that the realised behaviour is runtime behaviour rather than harness behaviour.

## 2. Realisation Scope Review

| Scope item | Commission requirement | Realisation of record | Classification |
|---|---|---|---|
| MPV-RL-1A | Runtime support for a **Perspective Set** instead of a single perspective, preserving Perspective Identity, Attribution, Order, Visibility | `generation.PerspectiveCarriage` (Name, Weight, Explanation) carried as an ordered slice on `generation.Conditioning.PerspectiveSet`; declared order preserved end-to-end; identity preserved via per-member name carriage (MPV-1 journal class `Declared Perspective Set Member`); attribution carried per item (MPV-3) | **Realised** |
| MPV-RL-1B | Extend `generation.Conditioning` for simultaneous perspective influence — Perspectives A, B, C within one formation | `Conditioning.PerspectiveSet []PerspectiveCarriage` + `Conditioning.ConflictStrategy` consumed by the deterministic generation posture and by the live provider posture; one formation per run carries the full declared set (13 deterministic differential arms + 8 operational estates + 8 live LLM arms, all single-formation) | **Realised** |
| MPV-RL-1C | Attribution Layer — the runtime answers "which perspective contributed this idea?" | Per-item attribution disclosure on the understanding surface (`MPV-3 attribution` trace) and on every finding/proposal line; resolved under the declared conflict strategy; absence disclosed, never fabricated | **Realised** (with a disclosed prose-token permissiveness finding — see MPV-RL-D3 §5) |
| MPV-RL-1D | Replay Layer — exact Perspective Set, Ordering, Weighting replayable | Perspective-set digest carriage key (TestMPV_SetDigestCarriageKey); declared set/order/weights/explanations verbatim in journal MPV-1 records; J-14 replay transcripts across all families: **319 replay entries, 0 diverged** | **Realised** (MPV-RL-D4) |

## 3. Increment of Record — `cmd/lattice/understand.go` `-perspective-explanations`

The understand operational surface previously rendered no perspective explanations; contested attribution wording (MPV-3) was therefore unreachable on any rendered surface (journals carry digests only). This session's increment of record (`cmd/lattice/understand.go`, sha256 `9a3886d239e586718cb6ce48b097a6c6e896244ce4f86327dc8a0cf28aab3f92`) adds `-perspective-explanations` (MPV-RL-1C):

- **Mirrors `-perspective-weights` refusal discipline**: refused without `-perspective-set` (exit=2 — `explanations-without-set`), member-count mismatch refused (exit=1 — `explanations-count-mismatch`), empty entry refused via the **RAW comma split** before trimming (`splitCommaList` silently drops empties, so the emptiness check runs on the raw split; exit=1 — `explanations-empty-entry`). Declared inputs are never defaulted, repaired or fabricated.
- **Single-member degrade**: a one-member set clears the flag along with weights and the set itself — the declared member becomes the single declared perspective and the unchanged PC-02 single path executes, disclosed on stdout (`perspective set degraded to the single-perspective posture: …`). The multi-perspective posture is never simulated for a single member.
- **Byte-identity of the absence posture**: with the flag undeclared, output is byte-identical to the pre-increment capture (verified by diff against the pre-increment capture and by `TestMPV_SinglePostureByteIdentity`). The increment adds no behaviour to the single-perspective path.
- Carriage: explanations enter `generation.PerspectiveCarriage.Explanation` exactly as declared (declared order, per member); when undeclared the absence is disclosed on the reasoning trace, never fabricated.
- `gofmt`/`go vet` clean on the increment; flagged generated files (`latticecontracts_gen.go`, `harness.go`) untouched.

Captured refusal postures (new, `o1-operational/refusals/`): `explanations-without-set` exit=2; `explanations-count-mismatch` exit=1; `explanations-empty-entry` exit=1 — alongside the ten pre-existing classes at `d4-differential/refusals/`.

## 4. Runtime Placement Review

Consistent with the RL-1 placement doctrine (lens semantics in the runtime, declaration/binding/rendering on surfaces):

| Concern | Placement | Justification |
|---|---|---|
| Perspective-set semantics (composition, ordering, conflict resolution, attribution) | `internal/generation` (runtime) | Conditioning is a formation concern; every consumer of `generation.Conditioning` (LRV harness, `lattice understand` operational surface, live provider posture) inherits identical behaviour with no harness dependency |
| Set declaration, validation, refusal postures | Surface (`cmd/lattice understand` flags; `lrv` harness flags) | Declaration is a surface responsibility; validation refuses undeclared/invalid input before generation is entered |
| Set digest carriage key | `internal/generation` (runtime) | Replay and attribution are runtime concerns; digests are computed in generation, not assembled by the harness |
| Explanations | Declared on surface, consumed in runtime | `PerspectiveCarriage.Explanation` is consumed by runtime attribution and rendered verbatim in journals (MPV-1) and traces (MPV-3) |

The operational-surface evidence (`lattice understand` arms, §5) demonstrates the realised behaviour executes and influences formation **outside** the clean-room harness — the placement gate of MPV-RL-1 §3 and the RL-1 ADDENDUM-01 non-LRV validation requirement, applied to the perspective plane.

## 5. Evidence Inventory (write-once paths, sha256 prefixes)

Evidence root: `tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-MPV-RL1/run-01/` (full sha256s in `mpv-rl-d4-evidence-ledger.json`).

**Descriptors of record** (`tests/descriptors/`, file sha256):

| Estate | Descriptor | sha256 (prefix) |
|---|---|---|
| EX-MPV-R1-DISEASE | `EX-MPV-R1-DISEASE.yaml` | `a7de8d497cc3b9d1` |
| EX-MPV-R2-CLIMATE | `EX-MPV-R2-CLIMATE.yaml` | `d7b0955365bd2cd9` |
| EX-MPV-R3-NUCLEAR | `EX-MPV-R3-NUCLEAR.yaml` | `842d3856708d6c42` |
| EX-MPV-R4-HOSPITAL | `EX-MPV-R4-HOSPITAL.yaml` | `9f1ef929ae9c18c5` |
| EX-MPV-R5-CITY | `EX-MPV-R5-CITY.yaml` | `dec355545e399262` |
| EX-MPV-I1-RECOVERY | `EX-MPV-I1-RECOVERY.yaml` | `f66ad34186220865` |
| EX-MPV-I2-EVOLUTION | `EX-MPV-I2-EVOLUTION.yaml` | `f1cc3769796f5883` |
| EX-MPV-I3-EXCHANGE | `EX-MPV-I3-EXCHANGE.yaml` | `59c7d680f88cb093` |

**Operational estate craft runs (8)** — every MPV descriptor validates and executes through `bin/lrv -descriptor … -executed-at 2026-12-10T00:00:00Z`:

| Estate | Journal sha256 | Descriptor digest | Perspective digest | Result digest | Proposal | Candidate | Governance |
|---|---|---|---|---|---|---|---|
| estate-r1-disease | `756ecbc3d435ca1b` | `1880402a664999b2` | `12ea904df074d08a` | `fb4134f7be4e8b65` | `9e170fd046216ede` | `95ff45bd85f8113e` | `f5a03dea01cb7b81` |
| estate-r2-climate | `25de7471245ee40b` | `9abe4a5e629272fd` | `a9d66e8000529eb3` | `d66a89a96db34242` | `bb8cf81004a36aaf` | `676802a02c24818c` | `2d40921842cf603d` |
| estate-r3-nuclear | `070a1b4eb2a12fe0` | `17b9bb580aa9a059` | `2bff2352d5193b18` | `9f8e7a2477ff70fb` | `210b571697d36dec` | `840b9ed63b68cbb1` | `b893268f72a0a9ac` |
| estate-r4-hospital | `eab11d2582bd5465` | `72db2d36f9c04701` | `cf62dacbf0391f26` | `2ea6b3bdd31cca38` | `8ba42c1b218b5b86` | `93f8fba70e8682b7` | `838f66848eeda161` |
| estate-r5-city | `53872dfd41d2aa67` | `fe0ff8f5bd53e38b` | `4f06ca63e4eab365` | `c5f0815921c6cdec` | `78e04601421db6a0` | `86b43d662c67b676` | `10f1d1ab4419f0f7` |
| estate-i1-recovery | `1fc0c79c8d2e8d51` | `8dee0efe42b2f76f` | `453ed395a4200f90` | `fe22ec10851dd1a0` | `e1c4f8811e7ffb1a` | `3be7654f572a7477` | `729a4c955d4e6015` |
| estate-i2-evolution | `2a8ff439cf1fad85` | `6728419095730906` | `29904fe6592a31aa` | `6d4f7cd8c3a4c172` | `a471e9fcdaa05d2c` | `34dfdb64b57053e0` | `4d8f0d03e1723c42` |
| estate-i3-exchange | `4543f55f5a1a8e4d` | `e18ee24817a934a8` | `c4d04f53b278a328` | `d9247f2627388b54` | `233a4ca0f55272d5` | `bccf9617eb68ecdd` | `38f1e650a36dc76c` |

Every craft journal: 11 replay entries, 0 diverged; `Declared Perspective Set Member` records (MPV-1) carry each member's declared explanation verbatim; MPV-2 conflict-strategy posture present.

**Live LLM arms (8)** — provider ollama `http://192.168.68.86:11434`, model `gemma4:12b`, salt `EXECUTION-SALT-MPV-RL1-2026-12-10`, `-conflict-strategy visibility` declared on every run; canary `MPV-1` verified present in all 8 prompts:

| Arm | Estate | Set | Journal sha256 | Result digest | Replay |
|---|---|---|---|---|---|
| r1-visibility | EX-MPV-R1-DISEASE | religious, historical, scientific | `eefa1f6ee36acd34` | `15894e71fbbee8bb` | 11 / 0 diverged |
| r2-visibility | EX-MPV-R2-CLIMATE | scientific, economic, policy | `ba1bd126cf38f3fd` | `425d115a468c36ae` | 11 / 0 |
| r3-visibility | EX-MPV-R3-NUCLEAR | engineering, governance, environmental | `e6350157b28ae6da` | `34f92d649cf131a4` | 11 / 0 |
| r4-visibility | EX-MPV-R4-HOSPITAL | clinical, financial, patient | `9625448dae74a93d` | `7a10a57b6c6e5cc3` | 11 / 0 |
| r5-visibility | EX-MPV-R5-CITY | historical, economic, cultural | `973c8f76ccc336f9` | `863cad9de6f8ff43` | 11 / 0 |
| i1-visibility | EX-MPV-I1-RECOVERY | operational, governance, preservation | `93bb0aa80f482818` | `1bf00c0480942291` | 11 / 0 |
| i2-visibility | EX-MPV-I2-EVOLUTION | evolution, preservation, governance | `d2af3ed75fba407f` | `c6b7d962cee9daf4` | 11 / 0 |
| i3-visibility | EX-MPV-I3-EXCHANGE | stewardship, governance, operational | `be59460be0bdc3ac` | `e9ac615b206df381` | 11 / 0 |

Live result digests are distinct per arm and distinct from the deterministic echo digests — the provider produced a genuinely formed understanding under the declared set, not an echo. Capture directories (`*-llm-captures/`: prompt.txt, request.json, response.json, completion.json, document.json, thinking.txt) are sha256-recorded per arm in the ledger (`live_llm` family).

## 6. Verification Record

- **Runtime test suite of record**: `go test ./internal/generation/ -run 'TestMPV' -count=1 -v` → **9/9 PASS**: SinglePostureByteIdentity; CompositionDivergesDigests; OrderingDivergesDigests; StrategyDivergesDigests; AttributionDeterministicAndDisclosed; ContestedAttributionPerStrategy; RefusalPostures; SetDigestCarriageKey; CarriedThroughProposalAndCandidateEstates. Full `go test ./...` exit=0 (48 packages).
- **Deterministic differential families**: composition (4 arms), ordering (3), conflict (6) — see MPV-RL-D2 §4 for the strategy digest table.
- **Operational-surface arms**: 13 understand set arms + 13 attribution arms, all exit=0, all commands of record sha256-recorded.
- **Refusal postures**: 13 captured (10 d4 classes + 3 new o1 classes), each with command sha256, exit code and stderr sha256 — declared-input discipline enforced at both surfaces.

## 7. Findings

1. **Perspective-set carriage is runtime behaviour.** The set, order, weights, explanations and strategy enter `generation.Conditioning` as declared inputs; journals (MPV-1/MPV-2) and traces (MPV-3) carry them verbatim; the identical posture executes on the clean-room harness and on the `lattice understand` operational surface (AC-MPV-RL-1, AC-MPV-RL-6).
2. **One formation, many perspectives.** Every arm executed here is a *single* understanding formation carrying multiple simultaneously active perspectives — the composition capability the grounding report found absent. The distinct result digests per composition/strategy arm evidence that the set materially influences formation (AC-MPV-RL-2 posture; differentials in MPV-RL-D2).
3. **Absence is disclosed, never fabricated.** Undeclared explanations are disclosed on the reasoning trace; undeclared weights are disclosed; single-member sets degrade with disclosure rather than simulating a multi-perspective formation.
4. **The prose-token attribution finding** (contested-everywhere under declared prose explanations) is recorded in MPV-RL-D3 and carried to the Authority for disposition; it does not alter the carriage/conditioning classification above.

## 8. Limitations

- Attribution matching semantics on the deterministic path are permissive toward declared prose explanations (see MPV-RL-D3 §5); the R2/R5/I3 "clean corpus" descriptor-header expectation is path-dependent.
- Live validation used one model (`gemma4:12b`) on one endpoint with the visibility strategy declared; strategy-differential live evidence was not in scope of this run (deterministic strategy differentials are of record).
- Evidence is write-once and uncommitted (G-12); no release or branch transition forms part of this evidence.

## 9. Acceptance Recommendation (executor, advisory)

The executor recommends the Authority record **Perspective Set Carriage, Multi-Perspective Conditioning and the Attribution Declaration Surface as Realised** (MPV-RL-1A/1B/1C), with the prose-token attribution finding carried as disclosed evidence in MPV-RL-D3 and replay validation in MPV-RL-D4. Determination remains the Authority's act.
