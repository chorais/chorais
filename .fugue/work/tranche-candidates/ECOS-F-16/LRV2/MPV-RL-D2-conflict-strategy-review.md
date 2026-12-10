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
