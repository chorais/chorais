# WU-4 Preparation Brief — Pre-Commissioning (ECOS-A)

**Status of this artefact:** PREPARATION ONLY — it commissions nothing, defines no ruling, and lifts no hold. WU-4 content and sequencing remain set by authority commissioning (`WU3-AUTHORITY-REEVALUATION.md` §11: "nothing in this re-evaluation pre-defines them"). Prepared 2026-10-16 under the authority directive: *"Proceed with WU-4 preparation under the hold boundary."*

**Programme:** ECOS-ecosystem-expansion · **Tranche:** ECOS-A · **DECOR anchor:** DECOR-ECOS.1
**Hold boundary:** implementation hold (W-4) **in force** — no code/runtime/compiler/lowering/execution-surface/semantic-convergence implementation until the **ADR-0078 disposition** and the **hold review (Lift/Extend)** are completed. Analysis, planning, governance, and contract work remain authorised.

**Commissioning update (2026-10-16, post-checkpoint):** the ADR-0078 disposition completed (Posture A ratified conditioned C1–C5) and the hold was **LIFTED**; **Candidate A was commissioned** (decision-form item 7). The preparation content above stands as written — the commissioning outcome and the §6 answers are recorded in §7.

---

## 1. Position

- ECOS-A **ACTIVE** on the **converged baseline** (AO-1…AO-5, ratified 2026-10-16): one semantic authority (ADR-0094 filed + `chord/ir/types.py` under G2 + ADR-0074 design authority under G1), one lowering authority (`chord/lowering/`), one execution authority (v1 spine, `run_chord_source` sole entry, assimilated concept families), no hidden compatibility architecture.
- WU-1 (semantic survey), WU-2 (contract draft + ADR-0094), WU-3 (ADR-0078 package + WU-3A–3E stream + authority re-evaluation) are **COMPLETE and closed** — WU-3 is not reopened.
- The next authority checkpoint is the **ADR-0078 disposition** (briefing prepared: `ADR-0078-DISPOSITION-BRIEFING.md`); the **hold review** follows it.

## 2. What This Preparation Established

**Gating map** — what may start now vs what waits:

| Work class | Status under the hold |
|---|---|
| Contract-level reconciliation and specification drafting | **May start on commissioning** (non-implementing) |
| Analysis, evidence gathering, governance material, ADR *preparation* | **May start on commissioning** |
| Code, runtime, compiler, lowering, execution-surface, semantic-convergence implementation | **Gated** — ADR-0078 decision + hold review must complete first |
| Test changes tied to implementation | **Gated** with implementation |

**Dependency notes recorded during preparation:**

1. **`state_transition.py` wiring decision is contract-gated** — the assimilated lossless digest-chain module (predicate + priority + topology carried) is deliberately unwired "until the ADR-0078/WU-2 contract decisions wire it" (re-evaluation §10). Its wiring belongs to the first implementation WU after any hold lift, against the ADR-0078 conditions if Posture A is taken.
2. **Providers-dialect decision gates the compile-input repair design** (WU-3A Q1/WU-3B Q1; re-evaluation §9.3 item 3) — recommended to be taken at the ADR-0078 checkpoint (companion ruling, briefing §8.1).
3. **The WU-1 fork register's open semantic forks are reconciled through the contract against the converged-baseline authorities**, not against the dormant v2 surfaces (re-evaluation §10).
4. **E-series items are transferred Forward Concerns** — none may be absorbed into WU-4 scope without a recorded authority re-route.

## 3. Candidate WU-4 Scope (PROPOSED — awaiting authority commissioning)

Two candidate shapes exist in the record. Neither is commissioned by this brief.

**Candidate A — Semantic Fork Reconciliation & Convergence Specification** (contract-level; executable now under the hold):
Reconcile every open WU-1 semantic fork against its disposition surface — ADR-0094 clauses, ADR-0078 ratification conditions (C1–C5 if Posture A), WU-2 contract elements, transferred Forward Concerns, or future-authority events — and produce the **implementation-ready convergence specification** per execution surface (scena · chord · runtime execution), so that the first implementation WU after any hold lift executes against a complete, authority-anchored specification rather than a fork register.

- Mandate lineage: ECOS-A closure target — "Single semantic contract, ratified by ADR, **consumed by lowering and runtime without per-surface semantic forks**" (DECOR). ADR-0094 supplies the contract; consumption-without-forks is the remaining gap, and its specification is contract work.
- Objectives (proposed): (a) fork-by-fork disposition mapping with citations; (b) per-surface consumption specification (lowering · runtime); (c) contract-side ADR preparation material where the specification needs an approval-gated record; (d) proposed decomposition of the post-lift implementation WUs (WU-5/WU-6 candidates) for authority commissioning.
- Acceptance criteria (proposed draft): every open fork carries an explicit disposition surface with locator citations; zero forks left implicitly open; specification is non-implementing and states its own hold boundary; suite untouched.

**Candidate B — First Implementation Work Unit** (post-lift only):
Blocked until the ADR-0078 disposition **and** the hold review complete. Natural first candidates from the record: `state_transition.py` wiring (note 1) and the C1–C5 implementation obligations if Posture A is taken. Cannot be commissioned before the hold review regardless.

**Preparation recommendation (not a decision):** Candidate A is the only shape executable under the current hold boundary; Candidate B becomes commissionable immediately after a Lift ruling. Authority may commission A now, or defer all WU-4 commissioning until after the hold review.

## 4. Inputs Available (verified present)

- `WU1-SEMANTIC-MODEL-SURVEY.md` (fork register) · `WU2-SEMANTIC-CONTRACT-DRAFT.md` + `WU2-ADR-DRAFT-STAGE-ACTION-SEMANTIC-CONTRACT.md` · `WU3-ADR-0078-RATIFICATION-PACKAGE.md` · WU-3A/3B/3C/3D/3E deliverables · `POST-CONVERGENCE-PIPELINE-MAP.md` · `ADR-0078-DISPOSITION-BRIEFING.md` · `programme-debt-register.md` (§A–§E) · `DECOR.md` (baseline addendum).

## 5. Non-Goals (binding on any WU-4 execution)

- No code/test/manifest/sentinel changes; no grammar changes; no ADR modifications (preparation material only).
- No v2 promotion, no retirement execution (E6 stays with authority per item), no XM8 refreeze (E3).
- No reopening of WU-3; no absorption of transferred E-series items; no ECOS-A closure acts.

## 6. Open Questions for Authority Commissioning

1. Commission **Candidate A** now (under the hold), or defer WU-4 commissioning until after the hold review?
2. Is the **providers-dialect** ruling taken at the ADR-0078 checkpoint (recommended companion), and does it then bind Candidate A's compile-input repair design?
3. Should Candidate A's convergence specification be filed as an ADR/annex through the approval gate, or remain tranche-record material consumed by implementation WUs?
4. Sequencing guidance for WU-5/WU-6 (implementation candidates) — to be set after the hold review.

---

## 7. Commissioning Record (2026-10-16 — appended at execution; preparation content above unchanged)

**Outcome:** Candidate A **COMMISSIONED** (2026-10-16, hold lifted) — ADR-0078 checkpoint decision-form item 7 (`ADR-0078-DISPOSITION-BRIEFING.md` §9; DECOR addendum "ADR-0078 Disposition, Hold Lift & WU-4 Commissioning"). Commissioning rationale: consumes WU-1 findings + ADR-0094 + ADR-0078 conditions + the converged baseline; avoids implementation-first drift; creates clean implementation targets for future WUs.

**§6 answers (of record):**

1. **Candidate A commissioned** — executed as WU-4 under the lifted hold (non-implementing specification work).
2. **Providers dialect: TAKEN at the checkpoint** (decision-form item 5) — providers are binding/routing material, **not invocation kinds**; the ruling binds the compile-input repair design in WU-4's chord/lowering specification.
3. **NOT ruled** — the convergence specification is produced as **tranche-record material** consumed by implementation WUs; ADR/annex filing remains approval-gated (WU-4 produces filing material only, on authority request).
4. **WU-4's deliverable proposes the WU-5/WU-6 decomposition** (§6 of the specification); commissioning of implementation WUs remains reserved to authority.

Deliverable: `WU4-FORK-RECONCILIATION-CONVERGENCE-SPECIFICATION.md` (this directory).

---

*Preparation artefact under DECOR-ECOS.1; mutable while ECOS-A is open; commissioning authority reserved to figurativelycthulhu (Tech Lead).*