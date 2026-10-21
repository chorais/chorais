# WU-3 — ADR-0078 Ratification Package (ECOS-A)

**Status of this artefact:** GOVERNANCE MATERIAL — prepared under authority rulings W-1…W-4 (session-log §6, "WU-3 Authorisation"). NOT ratified. Proposes text for the ADR-0078 approval gate; performs no ratification, no code change, no ADR edit.
**Prepared by:** WU-3, ECOS-A, 2026-10-15 · **Design basis:** `WU2-SEMANTIC-CONTRACT-DRAFT.md` (normative annex of ADR-0094) · **Evidence basis:** `WU1-SEMANTIC-MODEL-SURVEY.md` (forks X1, X4, A1, A2), direct read of the pipeline_v2 surface
**Governing question (authority, W-3):** *"Can ADR-0078 be ratified without semantic loss relative to the canonical contract established by ADR-0094?"*
**Constraints honored:** implementation hold in force — analysis and governance material only; `chord/pipeline_v2/` and `chord/ir/types.py` read but never modified; suite untouched; ADR-0078 not edited (proposed text only); G2 respected throughout (v2 treated as non-authoritative in every finding).

---

## 1. Scope

ADR-0078 (`docs/adr/0078-effective-ir-v2.md`, status **Proposed**, Path B B2.3 design) is the outstanding semantic authority: G2 held pipeline_v2 non-authoritative until it ratifies. This package assembles the ratification material required by the ADR-0094 normative annex §10 (six checklist items) and answers the governing question.

Surface as-found (all read 2026-10-15, `chord/pipeline_v2/`):

| Module | Role | As-found |
|---|---|---|
| `types.py` | L2/L3/semantic carriers | frozen dataclasses; lossy vs L1 (§4) |
| `lowering.py` | L1 ScenaIR → L2 ScenaIRv2 | erasing + dropping mapper (§4) |
| `projection.py` | L2 → L3 Effective | faithful 1:1 mirror + validation gates (§4.5) |
| `semantic_projection.py` | L3 → SemanticScenaV2 | further-erasing projection + digest computation (§4.6, §8) |
| `semantic_enforcement.py` | semantic diagnostics | vocabulary fork — rejects L1-authoritative kinds (§5) |
| `ordering.py` | canonical JSON + digests | digest primitive over asdict() (§8) |
| `handoff.py` | evaluator/runtime envelopes | transition-vector digest omits predicate (§8) |
| `pipeline.py` | compile chain | lowering→projection→semantic→handoff (no merge stage) |
| `scena_merge.py` | v2 merge | **EMPTY (0 lines)** — no v2 merge capability (§6) |
| `errors.py`, `assembly_lowering.py` | error envelopes / assembly lowering | out of this package's scena matrix scope; error-family coverage per B2.4.1 |

---

## 2. Authority posture

1. **ADR-0094 is filed and accepted (2026-10-15).** It binds the four-layer anchor model, the closed vocabularies, and the single transition mapping. ADR-0078 ratification must position ADR-0078 as **consuming** ADR-0094 — the v2 chain implements layers L2/L3 of ADR-0094's architecture, it does not compete with it.
2. **`chord/ir/types.py` remains the semantic authority (G2)** until ratification completes. Every loss finding below is therefore a *ratification gap*, not a licence to re-anchor.
3. **Sequencing (AD-4):** ADR-0094 → ADR-0078 package → implementation. This package completes the second link.
4. **Hold boundary (W-2/W-4):** the lossless type model, convergence plan, and digest posture below are **design-binding material**. Enacting them is implementation work and stays held.

---

## 3. Field-preservation matrix — L1 → L2 (`lower_scena_ir_to_ir_v2`)

Legend: **S** survives · **T** transforms (shape noted) · **D** drops (no equivalent) · **DA** derived-additive. Evidence locators are exact.

### 3.1 `StageIR` (28 fields, `chord/ir/types.py:758–794`) → `StageIRv2` (6 fields, `chord/pipeline_v2/types.py:73–79`)

| L1 field | L2 disposition | Evidence / loss class |
|---|---|---|
| `id` | S | fabricated when absent: `slugify(name)__source_order` (`lowering.py:225`) |
| `name` | S | — |
| `source_order` | S | sort key `(source_order, name, id)` (`lowering.py:219–222`) |
| `invocations` | T | per-invocation losses §3.2 |
| `transitions` | T | per-transition losses §3.3 |
| `governance` (`StageGovernanceIR` → `dict[str, ValueIR]`) | T | **type-erasure**: `value_ir_to_primitive` (`lowering.py:262–264`) |
| `stage_type` (category anchor, J.3 4B.4) | **D** | Axis-1 category has **no home** in the v2 chain (ADR-0094 §2.1 requires it) |
| `seq` (ORD-1) | **D** | determinism metadata |
| `canonical_order` (ORD-20) | **D** | canonical index lost |
| `logical_tick` (TS-1) | **D** | hashed-time metadata |
| `parallel_mode`, `parallel_actions`, `wait_for`, `aggregate_mode`, `with_blocks` | **D** | G.3 parallel/aggregate semantics |
| `timeout_ms`, `timeout_mode` | **D** | G.5 (ADR-0089 unit posture inherits the drop) |
| `parallel_strategy`, `deterministic`, `barrier_stages`, `dependency_edges` (ORD-13…16) | **D** | J.3 first-class concurrency |
| `replay_metadata` (RPL-1…8) | **D** | replay surface |
| `origin` | **D** | merge provenance (pairs with §6) |
| `implicit_next`, `original_transitions_count`, `implicit_when_true`, `implicit_error_fallback`, `implicit_self_loop` | **D** | G.2.x raising metadata — raise fidelity irrecoverable through v2 |

**Count: 6 carried (of which 3 transformed), 22 dropped.** Survey X1 ("drops ~20 fields") confirmed and made exact.

### 3.2 `InvocationIR` (7 fields, `chord/ir/types.py:696–708`) → `InvocationIRv2` (4 fields, `types.py:57–61`)

| L1 field | L2 disposition | Evidence / loss class |
|---|---|---|
| `kind` | S (vocabulary unconverged — §5) | passed raw (`lowering.py:228`) |
| `target` | S | — |
| `arguments` (`dict[str, ValueIR]`) | T | **type-erasure** to `dict[str, object]` (`lowering.py:230`) — `ReferenceIR`/`InterpolationIR`/`FilterCallIR` structure destroyed; the typed value model is L1-authoritative |
| `source_order` | S | — |
| `dsl_name` (J.3 dual naming) | **D** | ADR-0094 §3.1 requires it **stay on the invocation node** |
| `seq` (ORD-3/4) | **D** | determinism metadata |
| `logical_tick` (TS-1) | **D** | hashed-time metadata |

### 3.3 `TransitionIR` (5 fields, `chord/ir/types.py:712–717`) → `TransitionIRv2` (4 fields, `types.py:65–69`)

| L1 field | L2 disposition | Evidence / loss class |
|---|---|---|
| `kind` | S but **raw pass-through** | the ADR-0094 §4.1 mapping (`goto/when/on_error/default → always/conditional/error`) is **not applied at L2** — the single-mapping-applied-once rule is currently unimplemented in the v2 chain |
| `target_stage` → `target_stage_id` | T | name→id resolution (`lowering.py:237–239`); ADR-0094 §4.1: `target_stage` is authoritative, `target_stage_id` converges **at ratification** |
| `predicate` | S | free-form `str \| None` — no `{always, conditional, error}` closure at L2 |
| `source_order` | S | — |
| `origin` | **D** | merge provenance |

### 3.4 `ScenaIR` (29 fields, `chord/ir/types.py:947–985`) → `ScenaIRv2` (11 fields, `types.py:83–94`)

| L1 field | L2 disposition | Evidence / loss class |
|---|---|---|
| `name`, `version` | S | — |
| `entry_stage` | T | → `entry_stage_id` with name→id resolution + unknown-target rejection (`lowering.py:277–289`) |
| `run` | T | → `run_target = "name@version"` (`lowering.py:318`) |
| `stages` | T | `dict[str, StageIR]` → sorted `tuple[StageIRv2]` (`lowering.py:219–222`) |
| `metadata` (`MetadataIR` → `dict[str, ValueIR]`) | T | sectioned into `MetadataV2` buckets, **type-erased** (`lowering.py:40–56, 291–312`) |
| `resources`, `providers`, `memory`, `safety`, `ingress`, `allow`, `deny`, `registry`, `identity`, `governance`, `compatibility`, `uses`, `profile_refs` | T | carried **only** as flattened primitives inside `metadata.extra["scena_surfaces"]` (`lowering.py:103–127, 296–311`) — structure survives, typed ValueIR provenance does not |
| `extends` | **D** | inheritance resolved upstream by the legacy merger; parent linkage not carried |
| `origins` | **D** | H.3 merge provenance map dropped |
| `implicit_entry` | **D** | G.2.5 raising metadata |
| `merge_report`, `conflicts`, `inheritance_traces` | **D** | **H.3.3 merge evidence destroyed below L1** (§6) |
| `block_presence` | **D** | G.2-C raising metadata |
| `stage_order` (ORD-20) | **D** | canonical order |
| `concurrency_determinism` (SC-1…7) | **D** | CDC scoring metadata |
| `replay_metadata` (RPL-1…8) | **D** | replay surface (distinct from the `metadata` replay section, which is carried) |
| `persona`, `capability`, `distributed`, `determinism` envelopes | DA | **defaults fabricated** at lowering (`persona_id` falls back to alias or `"compiler.default"` `lowering.py:157–159`; `capability_id` synthesised `:167–169`; lineage keys defaulted `:180–187`) — derivation is deterministic but **authored-absence is unrecorded** |

### 3.5 L2 → L3 (`project_ir_v2_to_effective_ir_v2`, `projection.py`)

**Faithful 1:1** — every L2 field copied, re-sorted, validated (duplicate-id / unknown-target / unknown-entry / envelope-completeness gates, `projection.py:15–150`; copy `:152–191`). **No additional loss.** L3 inherits all L2 losses; adds schema-version gate (`effective-ir-v2/` prefix) and validation DA.

### 3.6 L3 → Semantic (`project_effective_ir_v2_to_semantic_scena`, `semantic_projection.py`)

Additional drops beyond L2's losses:

| L3 element | Semantic disposition |
|---|---|
| stage `id`, `source_order` | D (`SemanticStageV2` carries name only, `:64–86`) |
| transition `source_order` | D |
| `target_stage_id` → `target_stage` | T (id→name — identity further weakened) |
| `errors` envelope | D |
| persona/capability/distributed envelopes | D from the semantic surface (only `replay.mode` + digests carried, `:108–112`) |
| `metadata` buckets | reduced to `extra` only (`:119`) |
| digests | computed here over the **post-erasure** payload (§8) |

### 3.7 Loss-class summary

1. **Type-erasure loss** — every `dict[str, ValueIR]` surface (arguments, stage governance, scena metadata, scena surfaces) flattened by `value_ir_to_primitive`; the typed value model (L1 authority) is unrecoverable from v2.
2. **Field-dropping loss** — 22 stage fields + 3 invocation fields + 1 transition field + 10 scena fields, spanning: raising fidelity (G.2.x), determinism metadata (ORD/TS), concurrency semantics (G.3/J.3/ORD-13–16), replay (RPL), merge evidence (H.3.3), CDC scoring (SC), stage category (4B.4).
3. **Vocabulary loss** — §5: intra-v2 kind forks; mapping not applied; predicate unclosed; category axis missing.

---

## 4. Vocabulary convergence plan (A1, A2 tail)

### 4.1 Invocation kinds — three surfaces disagree

| Surface | Set | Evidence | Posture vs G3/L1 |
|---|---|---|---|
| L1 `InvocationIR.kind` | `{tool, persona, cluster, memory, custom}` | `chord/ir/types.py:697` | **authority** (G2, ADR-0094 §3.1) |
| v2 enforcement `valid_kinds` | `{tool, memory}` | `semantic_enforcement.py:200` (rejection `:205–216`, `E-CSAF-INVOCATION-INVALID-KIND`) | **over-strict** — persona/cluster/custom scenas fail v2 diagnostics; contradicts L1 |
| v2 projection `provider_required_kinds` | `{tool, memory, provider}` | `semantic_projection.py:43` | **misaligned** — expects `provider`, which no L1 producer emits; G3 ruled provider is binding material, not a kind |

**Convergence requirement:** both v2 surfaces converge to the closed L1 set `{tool, persona, cluster, memory, custom}`. Provider-bound invocation gating moves from kind-membership to **capability/binding material** (`provider_candidates`, already present in `CapabilityMetadataV2`). This is the ratification-carrying fix for A1 and directly enforces ADR-0094 Open Item 2's ruling (retain provider *stage category*; never promote provider *invocation kind*).

### 4.2 Transition kinds and predicates (A2 tail)

- **Mapping not applied at L2** (`lowering.py:255` passes authored kinds raw). ADR-0094 §4.1 requires the single authored→canonical mapping applied at L2 exactly once. Ratification binds this as the L2 obligation; predicates close to `{always, conditional, error}` at L3.
- **Field naming:** `target_stage_id` converges to `target_stage` at ratification (ADR-0094 §4.1 verbatim: "converges to it at ratification (§8)").
- **Reconciliation with the M.2.1 ruling (round-trip draft §5.1):** the kind-less→`default` ruling governs the *canonical* layer (`CanonicalTransition.type` may be `default`, never re-typed to `always`); ADR-0094 §4.1 governs the *executable predicate* layer (default→`always`, valid only as lowest-priority outgoing edge, one `always`-class edge per priority class — ADR-0094 resolved item 1). The two compose without contradiction: `default` remains a canonical-layer value; the executable normalisation `default→always` stands as ratified semantics (round-trip draft P4) now constrained by the accepted priority rule.

### 4.3 Stage category

`StageIR.stage_type` (Axis-1 anchor per ADR-0094 §2.1) has no carrier in `StageIRv2`/`EffectiveStageIRv2`. Ratification requires the category field (or its §6.2-style hashed projection record) on both L2 stage carriers.

---

## 5. Merge-capability design (X4)

**As-found:** `chord/pipeline_v2/scena_merge.py` is **empty (0 lines)** — v2 has no merge. The sole merge path is the legacy `chord/lowering/scena_merge.py`, operating **pre-lowering at L1** (`ScenaMerger.merge_scenas`, fragments/extends/override/conflict resolution).

**Design answer — documented reliance, single-owner merge:**

1. **Merge stays L1-authoritative.** Fragment merge, inheritance, conflict detection are authored-semantics operations on typed carriers; the v2 chain consumes already-merged `ScenaIR`. This is consistent with the ownership model (L1 owns authored semantics) and avoids duplicating merge semantics in an erasing layer.
2. **Reliance must be recorded in the ADR-0078 ratification text** (§8 below) — silence is what made X4 a fork.
3. **Merge-evidence preservation requirement:** `merge_report` / `conflicts` / `inheritance_traces` / `origins` are H.3.3 determinism-reporting surfaces produced by the merger and **destroyed by v2 lowering** (§3.4). Lossless-v2 ratification requires these to survive into L2 (carried surfaces or hashed projection records).
4. **Legacy-merger defects recorded (not enacted — implementation-held):**
   - `merged_scena = copy.copy(fragments[-1])` (`scena_merge.py:201`) — shallow base shares nested containers; the subsequent `.values =` reassignments (`:226–233`) mutate the last fragment's `metadata`/`providers`/`memory`/`safety` objects **in place** (side-effect on input fragments).
   - Stage re-key `final_stages = {s.id: s …}` (`:207`) rebuilds the dict by id as downstream expects; duplicate-name stages collide earlier at `merged_stages[stage.name] = deepcopy` (`:195`, last-wins with an override trace — behaviour, not defect, but undocumented).
   - `merge_report` is assigned twice (`:211–222` — duplicated block; harmless, cosmetic).

---

## 6. Round-trip contract alignment (Batch M/M.2.1)

The Batch M/M.2.1 round-trip contract draft (`docs/design/ir/round-trip-contract-draft.md`) governs the chorus/scena chains A/B. This package's matrix (§3) is the **pipeline_v2 analogue** — the two are complementary, not competing:

| M/M.2.1 artefact | WU-3 alignment |
|---|---|
| Artefact 1 Field-Survival Matrix (chains A/B) | §3 extends the same S/T/D/A method to the v2 chain; its findings mirror the draft's own row "`concurrency_determinism`, `replay_metadata`, `seq`, `logical_tick`, `dsl_name`, `stage_order` … **D** on both chains" |
| Artefact 2 J1–J7 join subset + X-register | v2-chain digests fall under the same X3-style exclusion ("hashes computed over post-erasure surfaces; every drop is invisible to replay verification") until §7 lands |
| Artefact 3 P1–P5 predicate clauses | adopted; reconciliation with ADR-0094 §4.1 recorded in §4.2 above |
| Artefact 4 unknowns (RS-U2/U3/U4) | unchanged; out of WU-3 scope |

**Raise/emit fidelity (G4 exclusions stand):** raising fixes remain excluded — `chord/ir/raising.py:442–465` always emits explicit kind prefixes (A7: anchor provenance irrecoverable); the emitter never emits stages (X2, `chord/emitter/common.py:186–215`); AsBlock (A8) and phantom `input` (X3) remain grammar-adjacent future authority events. The matrix records these gaps; nothing is remediated here.

---

## 7. Digest-surface treatment

As-found digests (all computed over **post-erasure v2 forms**, violating annex §10 item 5 / P4 "digests over L1-authoritative forms"):

| Digest | Computed over | Defect |
|---|---|---|
| `semantic` | Effective-derived payload incl. erased metadata (`semantic_projection.py:88–100`) | hashes the eroded model — source semantics (typed values, dropped fields) invisible |
| `ordering` | **stage names only** (`:101`) | does not hash `source_order`/ids — reordering stages with equal names is digest-invisible |
| `metadata` | `MetadataV2` (`:102`) | post-erasure |
| `transition_vector_digest` | `{from, to, kind}` triples (`handoff.py:54–63, 101`) | **omits `predicate`** — two `when` transitions differing only by condition hash identically (collision finding) |
| `source_envelope_digest` | evaluator envelope (`:114`) | derivative of the above |

**Required posture:** once the lossless type model (§8) lands, digests over v2 forms coincide with L1-authoritative digests (single definition surface — ADR-0094 consequence). During the adapter period, either (a) dual digests (`*_l1` computed over the L1 typed form) or (b) v2-erasure-free carriers are acceptable; the package recommends (b) as the terminal posture and records the predicate-omission fix as a mandatory ratification condition (the transition vector must carry predicate + priority).

---

## 8. Lossless v2 type model (design material — non-implementing)

**Recommendation: typed-carrier convergence, hashed-projection-record fallback.**

1. **Typed carriers as the terminal model:** v2 stage/invocation/transition/scena carriers regain the dropped L1 fields with L1 types (`ValueIR` retained, not primitives). This makes L2 a **re-structuring** of L1 (total, order-preserving) rather than a projection — then digests over v2 forms are L1-authoritative automatically (§7 terminal posture), and the annex §11 totality rule ("no field at L3 without an L1 provenance rule") becomes checkable.
2. **Adapter-period alternative for any field the v2 consumers genuinely cannot carry:** an explicit, **hashed projection record** per dropped field — a canonical `{field, reason, digest_of_l1_form}` entry on the carrier. Silent dropping is never conformant (annex §10 item 1 verbatim).
3. **Mandatory additions** (minimum set for ratification): `stage_type` (§4.3); `dsl_name`, `seq`, `logical_tick` on invocations; `origin` on transitions; the raising-metadata block (G.2.x) OR its projection records; concurrency surfaces (`parallel_*`, `wait_for`, `aggregate_mode`, `with_blocks`, `timeout_ms/mode`, `deterministic`, `barrier_stages`, `dependency_edges`); `seq`/`canonical_order`/`logical_tick` on stages; scena-level `stage_order`, `concurrency_determinism`, `replay_metadata`, `merge_report`/`conflicts`/`inheritance_traces`/`origins`, `block_presence`, `implicit_entry`, `extends`; typed `ValueIR` carriage for arguments/governance/metadata (or the documented primitive-projection rule + L1 digests).
4. **Fabricated-default provenance:** the DA envelope defaults (persona/capability/distributed/determinism) must record authored-absence (e.g. a `derived: true` marker or projection record) so replay evidence can distinguish authored from synthesised values.
5. **Nothing here is enacted.** Field-level design detail (exact dataclass shapes) is implementation-shape work, deliberately left to the implementation WUs under a lifted hold; this section binds the *requirements*, not the code.

---

## 9. Ratification requirements checklist (annex §10 items → disposition)

| # | §10 requirement | As-found | Resolution path | Status |
|---|---|---|---|---|
| 1 | Losslessness | **NOT MET** — 3 loss classes (§3.7) | §8 type model | **Ratification precondition** |
| 2 | Vocabulary convergence | **NOT MET** — A1 fork + enforcement over-strictness; mapping unapplied; `target_stage_id` divergence | §4 | **Ratification precondition** |
| 3 | Merge capability | **MET WITH CONDITIONS** — v2 module empty; legacy L1 merger is sole path | §5 documented reliance + evidence preservation + defect recording | Condition binds in ratification text |
| 4 | Round-trip evidence | **MET (governance-material)** — matrix produced (§3), aligned to Batch M draft (§6); raising fixes excluded per G4 | test obligations deferred to implementation WUs | Partial — tests are implementation |
| 5 | Digest surfaces | **NOT MET** — post-erasure digests; predicate omission; names-only ordering digest | §7 posture | **Ratification precondition** |
| 6 | Status transition Proposed → Ratified | Pending | §10 proposed text via approval gate | **The gate itself** |

---

## 10. Answer to the governing question

> **Can ADR-0078 be ratified without semantic loss relative to the canonical contract established by ADR-0094?**

**As the v2 surface stands today: NO.** The chain loses semantics in three classes (type-erasure, 36 field drops across the matrix, vocabulary forks), the enforcement layer rejects L1-authoritative invocation kinds, the transition mapping is unapplied, merge evidence is destroyed, and every digest hashes the eroded model — including a predicate-blind transition-vector digest. Ratifying that surface as-is would ratify semantic loss and contradict ADR-0094.

**Conditionally: YES.** ADR-0078 can be ratified without semantic loss **iff** the ratification text binds, as conditions of ratification: (i) the lossless v2 type model (§8, with hashed-projection records as the only sanctioned dropping mechanism), (ii) vocabulary convergence to the ADR-0094 closed sets (§4), (iii) documented L1-level merge reliance with merge-evidence preservation (§5), (iv) the L1-provenance digest posture including the predicate+priority transition vector (§7), and (v) the G4 raising exclusions recorded as explicit non-goals (§6). None of these conditions require implementation to *begin*; they are design-binding requirements the implementation WUs must then satisfy — matching the ADR-0094 precedent (accepted with open implementation preconditions recorded in Consequences).

---

## 11. Proposed ratification record text (for the approval gate — not applied)

```text
ADR-0078 — Status: PROPOSED → RATIFIED (conditioned)
Amendment of 2026-10-15 (ECOS-A WU-3, authority gate):

1. ADR-0078 is RATIFIED as the EffectiveIR v2 semantic contract, as the L2/L3
   projection-and-envelope layer CONSUMING ADR-0094 (Unified Stage & Action
   Semantic Contract, filed 2026-10-15). It does not supersede ADR-0094,
   ADR-0074, or ADR-0077.

2. Ratification conditions (binding on all implementation WUs; drawn from the
   ECOS-A WU-3 ratification package, .fugue/history/ECOS-ecosystem-expansion/
   ECOS-A/WU3-ADR-0078-RATIFICATION-PACKAGE.md):
   C1. Lossless v2 type model — every L1 field carried, or an explicit hashed
       projection record per dropped field; no silent dropping (X1).
   C2. Vocabulary convergence — invocation kinds {tool, persona, cluster,
       memory, custom} (G3; provider stays binding material); transition
       mapping applied at L2 exactly once; predicates closed to
       {always, conditional, error} at L3; target_stage naming converges.
   C3. Merge reliance recorded — fragment merge remains L1-authoritative
       (chord/lowering/scena_merge.py); merge evidence (merge_report,
       conflicts, inheritance_traces, origins) preserved into L2.
   C4. Digest posture — digests over L1-authoritative forms; transition
       vector carries predicate + priority; ordering digest hashes the
       authored-order derivation.
   C5. Raising-fidelity fixes excluded per G4 (A7/A8/X3 remain future
       authority events); XM-8 pins and HITL-3 sentinel untouched.

3. Until conditions C1–C4 are evidenced by implementation, pipeline_v2 remains
   non-authoritative for contract purposes (G2 posture continues), and
   chord/ir/types.py remains the semantic authority.

4. No Path A surfaces modified by ratification itself; implementation follows
   the ECOS hold-and-lift process.
```

---

## 12. Open items for authority disposition

1. **Ratification posture:** **Posture A** — ratify now as conditioned (§11 text), implementation to follow under a lifted hold (recommended; matches ADR-0094 precedent, keeps one convergence ladder) — or **Posture B** — defer ratification until implementation evidences C1–C4 (keeps G2 non-authoritative posture longest).
2. **Digest terminal posture:** v2-erasure-free carriers then digest-over-v2 (recommended) vs dual L1 digests during the adapter period.
3. **Legacy-merger in-place-mutation defect** (`scena_merge.py:201,226–233`): recorded here; remediation is implementation work — confirm it enters the implementation WU register rather than being dispositioned separately.
4. **Fabricated-default provenance** (§8.4): confirm the `derived` marker approach or select the alternative at ratification.

---

## 13. Constraints honored (WU-3 record)

- Implementation hold respected: zero code changes; `chord/**`, `scena/**`, `spec/**`, grammar, pins, sentinels untouched; suite untouched (read-only WU — suite-green clause not exercised).
- Protected areas respected: no `docs/adr/`, `docs/architecture/`, `docs/design/` writes — ADR-0078 amendment text is **proposed** here, applied only through the approval gate.
- G2 honored: pipeline_v2 analysed as non-authoritative throughout; no finding treats StageIRv2/InvocationIRv2/pipeline_v2 as canonical.
- xm8 digest and HITL-3 five-fixture sentinel untouched.

*End of WU-3 ratification package. Next authority checkpoint: review and disposition of this package (Posture A/B + open items) → then the explicit Lift Hold / Extend Hold decision per W-3's exit condition.*