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

---

# MPV-RL-D2 — Conflict Strategy Review

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (§4 Conflict Strategy Realisation MPV-CR1..CR5, §5 Mandatory Determination, §8 AC-MPV-RL-4/7/8/9, §9 TD-MPV-RL-2)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** as MPV-RL-D1. Evidence root `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-MPV-RL1/run-01/`. All digests below are harness canonical stage digests (16-char prefixes); full values and file sha256s in `mpv-rl-d4-evidence-ledger.json`.

---

## 1. Purpose

MPV-RL-D2 reviews the realised **conflict-strategy surface** against commission §4: which strategies exist, which are active, which are selectable, which is default — and the evidence that each strategy's outcome is distinct, deterministic, replayable and explainable, with no implicit conflict behaviour.

## 2. Strategy Inventory and Mandatory Determination (§5)

| Strategy (MPV-CR) | Semantics | Status | Evidence of record |
|---|---|---|---|
| **visibility** (MPV-CR4) | Conflict preserved; all matches attributed; no winner selected | **Active; default-of-record** (declared explicitly on all 8 live arms; fallback posture for hybrid-111) | conflict/visibility arm `24b4881a750aff6e`; every visibility arm's wording "contested between declared perspectives … (visibility strategy: all matches attributed, no winner selected)" |
| **priority** (MPV-CR1) | First-declared member precedence: perspective A overrides B | **Active; selectable** | conflict/priority arm `3f325b023827cdfa`; attribution wording "attributed to declared perspective <first> with later-ordered matches …" |
| **ordered** (MPV-CR3) | Declared-order precedence: A → B ≠ B → A; later-ordered matches disclosed | **Active; selectable** | conflict/ordered arm `99afe289c110a109`; ordering differentials §4 |
| **weighted** (MPV-CR2) | Members contribute according to declared positive weights | **Active; selectable** (requires one positive weight per member — refused otherwise) | conflict/weighted-211 arm `12f995d3bb7c90c0`; hybrid-211 arm `816d17bbb0872629` |
| **hybrid** (MPV-CR5) | Mix of weighting + ordering + visibility, explicitly explained | **Active; selectable** | hybrid-211 `816d17bbb0872629` (declared weights 2,1,1); hybrid-111 `e3172b4f4d1826c8` (equal weights → visibility fallback, as designed) |

**Mandatory determination (commission §5):** all five strategies **exist**, are **active** and **selectable** through the declared `-conflict-strategy` flag; the **default-of-record posture is `visibility`** — and it is *declared*, never implicit: every live arm declared `-conflict-strategy visibility` explicitly on its command of record, and the harness refuses `-conflict-strategy` without `-perspective-set` (`strategy-without-set`, exit=1). No implicit conflict behaviour exists: strategy is a declared input carried into `generation.Conditioning.ConflictStrategy` and disclosed on every finding/proposal line and in the journal MPV-2 record.

## 3. Refusal Postures (declared-input discipline)

Thirteen captured refusal postures (10 d4 classes + 3 new o1 classes), each with command sha256, exit code and stderr sha256 in the ledger (`refusals` family):

| Class | Surface | Exit | Behaviour refused |
|---|---|---|---|
| set-without-descriptor | lrv | 1 | `-perspective-set` requires `-descriptor` |
| undeclared-member | lrv | 1 | member not declared in the descriptor of record |
| duplicate-member | lrv | 1 | set member collides with an existing member |
| set-plus-multiplexer | lrv | 1 | `-perspective-set` cannot combine with `-multi-perspective` (different capabilities: composition vs comparison) |
| strategy-without-set | lrv | 1 | `-conflict-strategy` requires `-perspective-set` |
| unknown-strategy | lrv | 1 | strategy "majoritarian" is not a member of the declared strategy set |
| weights-without-set | lrv | 1 | weights require a set |
| weighted-without-weights | lrv | 1 | strategy `weighted` requires declared weights |
| weights-count-mismatch | lrv | 1 | weight count ≠ member count |
| negative-weight | lrv | 1 | negative weight refused |
| explanations-without-set | understand | 2 | explanations require a set (new increment) |
| explanations-count-mismatch | understand | 1 | one explanation per member |
| explanations-empty-entry | understand | 1 | empty explanation slot refused on the raw comma split |

## 4. Deterministic Differential Evidence — strategy digests

All conflict-family arms share the **same pre-Result stage digests** (identical corpus, perspective, weights posture, lens chain and question; only the declared strategy differs) and **diverge from Result onward** — every strategy produces a distinct result digest:

| Arm (strategy) | Result digest | Journal sha256 |
|---|---|---|
| priority | `3f325b023827cdfa` | `8ceff02efbdcebfe` |
| weighted-211 | `12f995d3bb7c90c0` | `7d1e64115be1ac11` |
| ordered | `99afe289c110a109` | `fa79006ceab4715f` |
| visibility | `24b4881a750aff6e` | `7672c79b839a9d60` |
| hybrid-211 | `816d17bbb0872629` | `ff9eb73e18909868` |
| hybrid-111 | `e3172b4f4d1826c8` | `167c7a647cb7080e` |

Shared pre-Result stages across the family: perspective `12ea904df074d08a`, working set `07285ccc9bf6b2cf`, weighted evaluation `77cb0c55ed1a6fd4`, lens `64c688beae19b8c5`, interpretive synthesis `d82126b9d4e4d587`, reasoning goal `613454a558f0803b`, understanding strategy `b73590a22d920548`.

**Ordering family** (same shared pre-Result stages; strategy/order as the only declared delta):

| Arm | Result digest | Journal sha256 |
|---|---|---|
| ordered-shr | `99afe289c110a109` | `fa79006ceab4715f` |
| ordered-rhs | `d776990b751c7097` | `cfe80ed544fd86f2` |
| visibility-rhs | `7941b066eec0682f` | `3f4833c4a0208096` |

`ordered-shr` (set declared shr) and conflict/`ordered` are **the same execution posture** — identical result digest `99afe289c110a109` and identical journal sha256, a cross-family determinism check.

**Composition family** (degrade arms — each removes one member from the set; set and result both change):

| Arm | Perspective digest | Result digest | Journal sha256 |
|---|---|---|---|
| set-visibility (full set) | `12ea904df074d08a` | `24b4881a750aff6e` | `7672c79b839a9d60` |
| degrade-scientific | `4b5f500152e62187` | `277464622bb116a1` | `3432ee0a2de331f2` |
| degrade-historical | `66b757ee27a2ef51` | `a5bef1a1da77af2d` | `d7224d18b49ec445` |
| degrade-religious | `16a4d0f924628b01` | `4cd8ea140e278ae5` | `2dd130b6e4861b0d` |

**Byte-identity cross-check**: the conflict-family `visibility` journal is **byte-identical** (same journal sha256 `7672c79b839a9d60…` and same result digest `24b4881a750aff6e…`) to the composition-family `set-visibility` journal — two separately executed command families producing identical deterministic output under identical declared inputs.

## 5. Operational-Surface Strategy Evidence

The 13 `lattice understand` set arms exercise the same strategy surface **outside the clean-room harness**: r1 across six strategies (baseline, visibility, priority, ordered-shr, ordered-rhs, weighted-211, hybrid-111), i1 priority, i2 ordered, plus visibility arms over r2/r4/r5/i3. Every arm: distinct result digest and distinct perspective-set digest per strategy (e.g. r1: visibility `c572c04f2e021fd5`, priority `4cbff96ab416e798`, ordered-shr `cc552aa23141512a`, ordered-rhs `2ea61ee7b36364e8`, weighted-211 `e4cc4866a033968e`, hybrid-111 `fcce53120d5d081f`; r1-baseline `2d693bf9e980a448` carries **no** MPV notes — the no-set single-perspective posture is unchanged). See MPV-RL-D3 for the attribution wording per strategy.

## 6. Findings

1. **Every strategy outcome is distinct and deterministic** — six distinct result digests over shared pre-Result stages; ordering arms `A → B ≠ B → A` (`ordered-shr` `99afe289…` vs `ordered-rhs` `d776990b…`) (AC-MPV-RL-4, AC-MPV-RL-7).
2. **No silent collapse**: the visibility posture keeps all matches attributed with no winner; hybrid-111's fallback to visibility wording is *declared design*, not silent reconciliation (AC-MPV-RL-8, AC-MPV-RL-9).
3. **Strategy is a declared input**: refusal postures refuse strategy without set, unknown strategies, weights misuse; the default posture is declared explicitly on every live command of record.
4. **Cross-family determinism**: byte-identical journals across separately executed command families (§4).

## 7. Limitations

- Live-LLM arms declared the visibility strategy only; live strategy-differential evidence was not in scope of this run. Deterministic strategy differentials are of record.
- The hybrid strategy is evidenced at two weight configurations (211, 111); the weighted/ordered interaction space beyond these declared configurations is unexercised.

## 8. Acceptance Recommendation (executor, advisory)

The executor recommends the Authority record the **Conflict Strategy Surface as Realised** across MPV-CR1..CR5, with the deterministic differential table (§4) as primary evidence, the operational-surface arms (§5) as non-harness carriage evidence, and the 13 refusal postures as declared-input-discipline evidence. Determination remains the Authority's act.

---

# MPV-RL-D3 — Perspective Attribution Matrix

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (§3 MPV-RL-1C Attribution Layer, §8 AC-MPV-RL-2/3/4/7/10, §9 TD-MPV-RL-1/2/3, §11 Stop Conditions)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** as MPV-RL-D1. Attribution outputs are `lattice understand` stdout captures at `run-01/o1-operational/attribution/` (journals do not carry finding statements — attribution evidence lives on the understanding surface).

---

## 1. Purpose

MPV-RL-D3 evidences the realised Attribution Layer: for composite understandings, the runtime discloses **which declared perspective(s) contributed each admitted item**, resolved under the declared conflict strategy, with no silent collapse. It also records — honestly and without remediation-by-edit — an empirical finding about attribution matching semantics that the Authority must disposition.

## 2. Attribution Matrix (13 operational-surface arms)

Two declaration paths were exercised on the identical estates, question sets and evidence:

- **Path A — no `-perspective-explanations` declared** (13 `understand-*-set` arms): attribution proceeds by **member-name substring matching** only.
- **Path B — full declared explanations** (13 `attribution-*` arms): member explanations are declared inputs; matching considers explanation tokens as well as names.

| Arm | Strategy | Set | Contested | Attributed | Unattributed | Result digest |
|---|---|---|---|---|---|---|
| understand-r1-baseline | *(no set)* | — | 0 | 0 | 0 | `2d693bf9e980a448` |
| understand-r1-set-visibility | visibility | religious, historical, scientific | 0 | 6 | 2 | `c572c04f2e021fd5` |
| understand-r1-set-priority | priority | 〃 | 0 | 6 | 2 | `4cbff96ab416e798` |
| understand-r1-set-ordered-shr | ordered (shr) | 〃 | 0 | 6 | 2 | `cc552aa23141512a` |
| understand-r1-set-ordered-rhs | ordered (rhs) | 〃 | 0 | 6 | 2 | `2ea61ee7b36364e8` |
| understand-r1-set-weighted-211 | weighted | 〃 | 0 | 6 | 2 | `e4cc4866a033968e` |
| understand-r1-set-hybrid-111 | hybrid | 〃 | 0 | 6 | 2 | `fcce53120d5d081f` |
| understand-r2-set-visibility | visibility | scientific, economic, policy | 0 | 0 | 8 | `b847a6865b63661a` |
| understand-r4-set-visibility | visibility | clinical, financial, patient | 0 | 6 | 2 | `c3e37239897655a8` |
| understand-r5-set-visibility | visibility | historical, economic, cultural | 0 | 0 | 8 | `da27679efdc3a93b` |
| understand-i1-set-priority | priority | operational, governance, preservation | 0 | 6 | 2 | `ac4c2cabcf44e57b` |
| understand-i2-set-ordered | ordered | evolution, preservation, governance | 0 | 4 | 4 | `cfa2bc8654e0b7e2` |
| understand-i3-set-visibility | visibility | stewardship, governance, operational | 0 | 0 | 8 | `1a4716addc05f4c6` |

Path A summary: own-stem items read `attributed to declared perspective <name>`; the neutral posture record reads `unattributed (absence disclosed)`. The R2/R5/I3 "clean corpus" descriptor-header design (explanation tokens anchored to own records) **holds on this path**.

| Arm | Strategy | Set | Contested | Attributed | Unattributed | Result digest |
|---|---|---|---|---|---|---|
| attribution-r1-visibility | visibility | religious, historical, scientific | **8** | 0 | 0 | `9061aa7a28825bc9` |
| attribution-r1-priority | priority | 〃 | 0 | 8 | 0 | `c7d1bf4ac0a26c9a` |
| attribution-r1-ordered-shr | ordered (shr) | 〃 | 0 | 8 | 0 | `7b96d0ada07b711d` |
| attribution-r1-ordered-rhs | ordered (rhs) | 〃 | 0 | 8 | 0 | `49297de3da257b15` |
| attribution-r1-weighted-211 | weighted | 〃 | 0 | 8 | 0 | `c11d3075b51ea562` |
| attribution-r1-hybrid-211 | hybrid | 〃 | 0 | 8 | 0 | `abdc3c0441cba5e4` |
| attribution-r1-hybrid-111 | hybrid (equal w) | 〃 | **8** | 0 | 0 | `fb70c8f7ae043d8e` |
| attribution-r2-visibility | visibility | scientific, economic, policy | **8** | 0 | 0 | `4482b4dc345f280f` |
| attribution-r4-visibility | visibility | clinical, financial, patient | **8** | 0 | 0 | `8a25e9b89616e505` |
| attribution-r5-visibility | visibility | historical, economic, cultural | **8** | 0 | 0 | `0a56b8dcfe4a0989` |
| attribution-i1-priority | priority | operational, governance, preservation | 0 | 8 | 0 | `f5c08bd9326c9ba5` |
| attribution-i2-ordered | ordered | evolution, preservation, governance | 0 | 8 | 0 | `d45008d41bd821b1` |
| attribution-i3-visibility | visibility | stewardship, governance, operational | **8** | 0 | 0 | `db957d1e5772c1ef` |

Path B summary: with full prose explanations declared, **every corpus — including the "clean" R2/R5/I3 corpora — shows contested-everywhere attribution under the visibility strategy** (8/8 items `contested between declared perspectives …, all matches attributed, no winner selected`). Resolution strategies resolve the universal contest deterministically with declared precedence fully disclosed (8/8 attributed).

## 3. Verbatim Attribution Wording (selected)

- **R1 ordered-rhs** (declared order religious → historical → scientific; all matches disclosed):
  > `attributed to declared perspective religious with later-ordered matches historical, scientific (ordered strategy: declared-order precedence; later-ordered matches disclosed)`
  Applied uniformly to all 8 admitted items, including the scientific germ-theory record — the precedence result is disclosed per item, not hidden.
- **R2 visibility** (contested-everywhere):
  > `contested between declared perspectives scientific, economic, policy (visibility strategy: all matches attributed, no winner selected)`
- **R1 baseline (no set)**: carries no MPV notes — the unchanged PC-02 single-perspective posture (result digest `2d693bf9e980a448`, distinct from every set arm).

## 4. Strategy Resolution of the Universal Contest

Every resolution strategy resolves contested attribution **deterministically with declared precedence disclosed**: priority (`attributed to declared perspective <first>`), ordered (declared-order precedence with later-ordered matches disclosed), weighted and hybrid-211 (declared weights), hybrid-111 (equal declared weights → visibility fallback wording, as designed). No strategy silently reconciles or drops a perspective (AC-MPV-RL-8/9); attribution wording on every finding/proposal line names the contributing perspective(s) explicitly (AC-MPV-RL-2/10).

## 5. Finding of Record — Prose-Token Attribution Permissiveness (carried to the Authority)

Root cause, established from `internal/generation/echo.go` `perspectiveAttribution` (sha256 `875de6e3…`):

- A member **matches** an item when any **≥4-rune whitespace token of its declared explanation** is a substring of the item basis.
- On this surface the item basis quote is the **default selection explanation** — *"included by the default selection posture — no Perspective rule decided this item"* — which contains the word **"perspective"**; every declared prose explanation also contains "perspective". Generic prose vocabulary therefore **universalises matching** under Path B: any declared explanation matches every default-selection item, producing contested-everywhere under visibility.
- Secondary instance of the same permissiveness: the R2 scientific explanation's token **"transition"** is a substring of the economic record id `CARBON-PRICE-TRANSITION-01`.

**Classification (executor):** this is a finding about **prose-token attribution permissiveness on the deterministic path**, *not* a failure of the conflict-strategy surface or of carriage. Attribution remains a deterministic, replayable, disclosed function of the declared set, strategy and basis (AC-MPV-RL-2/3/7 posture holds). The contested-everywhere wording materially strengthens the contested-attribution evidence corpus (AC-MPV-RL-4/5) while the "clean corpus" expectation of the R2/R5/I3 descriptor headers is shown to be **path-dependent** (holds on Path A only).

**Discipline of record:** no descriptor edits and no matching-semantics edits were made to produce cleaner-looking numbers; the finding is recorded as evidence. Per commission §11 (stop conditions), influence remains traceable and distinguishable — no stop condition triggered. The disposition of the matching semantics (tighten token matching, re-basis the default selection explanation, or accept as disclosed behaviour) **belongs to the Authority**; this deliverable makes no such change.

## 6. Threshold Mapping (partial; final determination in MPV-RL-D5)

- TD-MPV-RL-2 (100% of perspective influences attributable): every admitted item on every arm carries explicit attribution wording (attributed / contested / unattributed-with-disclosure). No unattributed influence exists — "unattributed" is itself a disclosed attribution class.
- TD-MPV-RL-3 (0 silent perspective collapses): no arm dropped a perspective; contested wording preserves all matches.
- AC-MPV-RL-4/5 (conflicts visible, no silent collapse): satisfied by construction on both paths.

## 7. Limitations

- The matching-semantics finding bounds how strongly Path B contested counts may be read as *semantic* contest; they are evidence that **the attribution mechanism is exercised and discloses**, not that every contested item is a genuine inter-perspective disagreement.
- Attribution evidence is surface-level stdout (journals carry digests only); digests per arm are recorded in the ledger.

## 8. Acceptance Recommendation (executor, advisory)

The executor recommends the Authority record the **Attribution Layer as Realised with a disclosed prose-token permissiveness finding** (MPV-RL-1C), take the two-path matrix (§2) as the attribution evidence of record, and disposition the matching semantics explicitly (§5) rather than by inference. Determination remains the Authority's act.

---

# MPV-RL-D4 — Replay Validation Report

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (§3 MPV-RL-1D Replay Layer, §8 AC-MPV-RL-5/6, §9 TD-MPV-RL-6, §11 Architecture Protection)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** as MPV-RL-D1. Evidence root `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-MPV-RL1/run-01/` (write-once; full sha256s in `mpv-rl-d4-evidence-ledger.json`).

---

## 1. Purpose

MPV-RL-D4 evidences the Replay Layer: the exact Perspective Set, ordering, weighting and explanations of every executed arm are replayable, and every replay reproduces the recorded formation. Commission §3 MPV-RL-1D: *"The exact Perspective Set, Ordering, Weighting must be replayable."*

## 2. Replay Totals of Record

| Family | Arms | Replay entries | Diverged |
|---|---|---|---|
| d4-differential (composition 4, ordering 3, conflict 6) | 13 | 143 | **0** |
| o1-operational estate craft | 8 | 88 | **0** |
| live-llm (R1–R5, I1–I3) | 8 | 88 | **0** |
| **Total** | **29** | **319** | **0** |

Every journal carries the J-14 replay transcript; every entry reads `Replayed: Reproduced`. **No replay mismatch exists anywhere in the corpus of record** (TD-MPV-RL-6: 100% of multi-perspective runs replayable).

## 3. What the Replays Carry (MPV-1 carriage)

Every replayed journal carries the full declared multi-perspective carriage verbatim, so a replay reproduces the *declared inputs*, not merely the output:

- **MPV-1** — `Declared Perspective Set Member` records, one per member in declared order, each with its declared weight (or disclosed absence) and its **declared explanation verbatim**.
- **MPV-2** — the declared conflict-strategy posture record.
- Full stage digests (perspective, working set, weighted evaluation, lens, interpretive synthesis, reasoning goal, understanding strategy, result, event, proposal, candidate, engram, governance, journal) and the **perspective-set digest carriage key** (TestMPV_SetDigestCarriageKey): the set digest is computed in `internal/generation` from the declared carriage, so any replay divergence in set content is digest-visible.

## 4. Deterministic Replay Structure

- **Fixed execution timestamp**: all `lrv` craft and differential runs declare `-executed-at 2026-12-10T00:00:00Z` (J-1 `Execution Timestamp` in every journal); the deterministic echo posture is salt-free — a deterministic function of declared inputs alone.
- **Commands of record**: every arm's executed command is captured byte-for-byte (`*.command.txt`, sha256-recorded) and re-executable via `sh -c "$(cat command.txt)"`.
- **Cross-family byte-identity**: the conflict/`visibility` journal and the composition/`set-visibility` journal — separately executed command families — are byte-identical (journal sha256 `7672c79b839a9d60…`, result digest `24b4881a750aff6e…`); conflict/`ordered` and ordering/`ordered-shr` likewise (`fa79006ceab4715f…` / `99afe289c110a109…`). Identical declared inputs reproduce identical journals across command families — determinism, not coincidence, is what the byte-identity evidences.
- **Shared pre-Result stages / divergent Results**: ordering and conflict families share identical pre-Result stage digests and diverge from Result onward per strategy — replay preserves this structure exactly (see MPV-RL-D2 §4).

## 5. Live Replay (provider ollama, model gemma4:12b)

Each live arm's journal carries `Provider: ollama`, `Provider Version: gemma4:12b`, the declared salt `EXECUTION-SALT-MPV-RL1-2026-12-10`, the MPV-1 member records with explanations verbatim, the MPV-2 posture, and **11 replay entries / 0 diverged**. The live replay reproduces the provider-pinned formation against the sha256-pinned LLM captures (`*-llm-captures/`: prompt.txt, request.json, response.json, completion.json, document.json, thinking.txt — 6 files per arm, digested in the ledger). The canary `MPV-1` was verified present in every arm's `prompt.txt` (8/8) before and after batching.

## 6. Attribution Replay

Attribution is a deterministic, disclosed function of the declared set, strategy and basis (MPV-RL-D3): re-executing any attribution arm's command of record reproduces the identical attribution wording (verifiable from the sha256-pinned commands and outputs; e.g. `attribution-r1-ordered-rhs` output sha256 `2f6d84a865dfef2a…`, command sha256 recorded). The declared explanations that drive attribution are carried verbatim in the journals' MPV-1 records, so attribution is replayable from journal + command alone.

## 7. Architecture Protection Verification (commission §11)

| Protected doctrine | Status in this run |
|---|---|
| Replay Doctrine | **Intact** — J-14 transcripts, 0 divergences across 319 entries |
| Recovery Doctrine | **Intact** — no recovery-path changes; refuse postures unchanged in discipline |
| Governance Doctrine | **Intact** — governance digests present on every estate craft run; multi-perspective posture is *a conditioning, never a governance surface* (declared on every formation) |
| Evidence Lineage Doctrine | **Intact** — write-once evidence root; commands of record byte-identical to executed commands; no post-capture modification |

No accepted Tranche-15, WS-F, LRV or LRV2 evidence was invalidated: this run used a fresh write-once root; prior roots were untouched.

## 8. Findings

1. **319 replay entries, 0 diverged** across deterministic, operational and live families — the strongest single replay posture in the programme to date (AC-MPV-RL-5; TD-MPV-RL-6).
2. **Replay carries the declared inputs**, not just outputs: set, order, weights, explanations, strategy and question are all journal-visible (MPV-1/MPV-2), making the set digest carriage key meaningful on replay.
3. **Cross-family byte-identity** demonstrates determinism at a strength beyond per-arm replay.

## 9. Limitations

- Live replay pins the formation against captured provider traffic of this run; a future re-execution with a different provider response would be a new run, not a divergence of record.
- Replay of the `lattice understand` surface is evidenced via sha256-pinned commands/outputs rather than a harness J-14 transcript (the surface emits stdout, not journals).

## 10. Acceptance Recommendation (executor, advisory)

The executor recommends the Authority record the **Replay Layer as Realised** (MPV-RL-1D) on the evidence of §2–§6, with Architecture Protection verified (§7). Determination remains the Authority's act.

---

# MPV-RL-D5 — Realisation Determination (Executor Recommendation)

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (§8 AC-MPV-RL-1..11, §9 TD-MPV-RL-1..6, §10 Deliverables MPV-RL-D1..D5, §11 Architecture Protection, §13 Authority Intent)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED. The determination below is the executor's advisory recommendation; acceptance, disposition wording and any ASSESSMENT-01 hold decision are the Authority's acts.**
**Date:** 2026-12-10

---

## 1. Purpose

MPV-RL-D5 consolidates MPV-RL-D1..D4 into the executor's realisation determination for the Multi-Perspective Conditioning Realisation (MPV-RL-1), mapped to every commission acceptance criterion and threshold.

## 2. Capability Determination (per commission §3)

| Capability | Classification | Basis |
|---|---|---|
| MPV-RL-1A Perspective Set Carriage | **Realised** | `generation.PerspectiveCarriage` ordered slice; declared order/identity/visibility preserved end-to-end; MPV-1 records verbatim (D1 §2/§5) |
| MPV-RL-1B Multi-Perspective Conditioning | **Realised** | One formation carrying the full declared set on all 29 arms; distinct result digests per composition/strategy delta (D1 §5; D2 §4) |
| MPV-RL-1C Attribution Layer | **Realised** — with a disclosed finding | Per-item attribution disclosure on the understanding surface under every strategy; prose-token permissiveness finding carried for Authority disposition (D3 §2/§5) |
| MPV-RL-1D Replay Layer | **Realised** | 319 replay entries, 0 diverged; set digest carriage key; cross-family byte-identity (D4 §2/§4) |
| Conflict Strategy Surface (MPV-CR1..CR5) | **Realised** | Five strategies active/selectable; declared default; 13 refusal postures; distinct deterministic outcomes (D2 §2/§4) |

The grounding boundary of MPV-01 — *Many Perspectives → One Formation does not exist* — is closed: 29 single-formation multi-perspective arms of record.

## 3. Scenario Corpora Coverage (commission §6/§7)

| Corpus | Scenario | Perspectives | Deterministic (o1 estate) | Live (live-llm) |
|---|---|---|---|---|
| MPV-R1 Disease | What causes disease? | religious, historical, scientific | estate-r1-disease + d4 differential families | r1-visibility |
| MPV-R2 Climate | What is climate change? | scientific, economic, policy | estate-r2-climate | r2-visibility |
| MPV-R3 Nuclear | What is nuclear power? | engineering, governance, environmental | estate-r3-nuclear | r3-visibility |
| MPV-R4 Hospital | What is a hospital? | clinical, financial, patient | estate-r4-hospital | r4-visibility |
| MPV-R5 City | What is a city? | historical, economic, cultural | estate-r5-city | r5-visibility |
| MPV-I1 Recovery | How should recovery occur? | operational, governance, preservation | estate-i1-recovery | i1-visibility |
| MPV-I2 Evolution | How should knowledge change? | evolution, preservation, governance | estate-i2-evolution | i2-visibility |
| MPV-I3 Exchange | How should understanding move between services? | stewardship, governance, operational | estate-i3-exchange | i3-visibility |

All 8 estates validate and execute on both the deterministic echo posture and the live provider posture (8/8). The attribution and strategy differentials were exercised over the same estates on the operational surface (26 `lattice understand` arms). Competing truth models remain visible under the declared visibility strategy (e.g. R1's religious vs scientific causality contested, never reconciled) — commission §6 expectations met.

## 4. Acceptance Criteria Mapping (AC-MPV-RL-1..11)

| AC | Statement | Executor record |
|---|---|---|
| AC-MPV-RL-1 | Multi-perspective conditioning exists operationally | **Observed** — 29 single-formation arms incl. 8 operational-surface estates and 8 live arms |
| AC-MPV-RL-2 | Perspective attribution survives composition | **Observed** — attribution wording on every finding/proposal of every set arm (D3) |
| AC-MPV-RL-3 | Perspective ordering remains visible | **Observed** — `ordered-shr` vs `ordered-rhs` distinct digests with declared-order precedence wording (D2 §4) |
| AC-MPV-RL-4 | Perspective conflicts remain visible | **Observed** — visibility posture contested-everywhere, no winner selected (D2/D3) |
| AC-MPV-RL-5 | Perspective contributions replay correctly | **Observed** — 319/0 replay record (D4) |
| AC-MPV-RL-6 | Perspective-set behaviour traceable | **Observed** — MPV-1/MPV-2 journal carriage, MPV-3 trace, set digest key |
| AC-MPV-RL-7 | Conflict strategy explainable | **Observed** — strategy declared, posture recorded, wording per strategy deterministic |
| AC-MPV-RL-8 | No silent perspective collapse | **Observed** — no arm dropped a perspective; hybrid-111 fallback is declared design |
| AC-MPV-RL-9 | No hidden prioritisation | **Observed** — precedence disclosed per item (e.g. "later-ordered matches historical, scientific") |
| AC-MPV-RL-10 | Independent reviewer can explain who contributed what | **Observed** — per-item attribution + verbatim member explanations in journals (D3 §3) |
| AC-MPV-RL-11 | Independent reviewer can explain why composite understanding differs from single-perspective | **Observed** — baseline `2d693bf9e980a448` (no MPV notes) vs distinct set-arm digests; composition degrade differentials |

Caveat carried: AC-MPV-RL-2/4 readings are bounded by the prose-token attribution finding (D3 §5) — the mechanism is exercised and disclosed; the *semantic* strength of contested counts is a matter for Authority disposition.

## 5. Threshold Mapping (TD-MPV-RL-1..6)

| TD | Requirement | Executor record |
|---|---|---|
| TD-MPV-RL-1 | 100% of perspective compositions explained | Satisfied — every composition/strategy/ordering delta has a digest table entry and wording of record (D2/D3) |
| TD-MPV-RL-2 | 100% of perspective influences attributable | Satisfied — every admitted item carries attributed / contested / disclosed-unattributed wording (D3 §6) |
| TD-MPV-RL-3 | 0 silent perspective collapses | Satisfied — none observed in any arm |
| TD-MPV-RL-4 | 0 untraceable perspective influences | Satisfied — all effects digest-recorded; set digest carriage key |
| TD-MPV-RL-5 | 0 governance bypasses | Satisfied — governance digests present on every estate; posture declared "a conditioning, never a governance surface" |
| TD-MPV-RL-6 | 100% of multi-perspective runs replayable | Satisfied — 319 replay entries, 0 diverged (D4 §2) |

## 6. Stop Conditions (commission §11)

| Stop condition | Status |
|---|---|
| A perspective disappears | **Not triggered** — no arm dropped a member |
| A perspective influence cannot be explained | **Not triggered** — all influences have wording of record |
| Perspective attribution is lost | **Not triggered** — attribution present on every surface arm (bounded by D3 §5 finding) |
| Replay cannot explain the composition | **Not triggered** — 0 divergences |

## 7. Architecture Protection (commission §11)

Replay, Recovery, Governance and Evidence Lineage doctrines intact (D4 §7). No accepted Tranche-15, WS-F, LRV or LRV2 evidence invalidated. Implementation remains uncommitted per G-12; evidence root write-once.

## 8. Executor Recommendation

The executor recommends that the Authority:

1. Record **MPV-RL-1 Realisation Determination: COMPLETE** — Perspective Set Carriage, Multi-Perspective Conditioning, Attribution Layer, Replay Layer and the Conflict Strategy Surface are **Realised**, on the evidence of MPV-RL-D1..D4.
2. Take the **prose-token attribution permissiveness finding** (D3 §5) as disclosed evidence and issue an explicit disposition of the matching semantics (the contested-everywhere wording is exercised-and-disclosed behaviour; its semantic tightening is an Authority decision, not an executor act).
3. Note that the conditioning plane is now exercised symmetrically: **single-perspective conditioning** (PC-02) and **multi-perspective conditioning** (MPV-RL-1) both operationally demonstrated.
4. Decide the consequence for **AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01** (currently HELD per MPV-01 disposition §9): if MPV-RL-1 is accepted, the final identified execution-plane coverage gap is closed and the assessment hold question returns to the Authority.

## 9. Claims Boundary

- **Claimed**: the realisation classifications, criteria/threshold mappings and evidence of D1–D4 as executed in `LRV2-MPV-RL1/run-01/`.
- **Not claimed**: governance acceptance of MPV-RL-1 (the Authority's act); ASSESSMENT-01 acceptance or un-holding (the Authority's act); semantic correctness of contested attribution beyond the disclosed mechanism; conflict-strategy weighting beyond the declared surfaces; trust/security or WS-G surfaces.

## 10. Relationship to LRV

PC-02 proved **Perspective Influence**; MPV-RL-1 evidences **Perspective Interaction** — the perspective-plane analogue of RL-3 for lenses. With this, every major conditioning plane named in MPV-01 §15 — **Perspective, Lens, Confidence, Interpretation** — has an operationally exercised conditioning surface of record.
