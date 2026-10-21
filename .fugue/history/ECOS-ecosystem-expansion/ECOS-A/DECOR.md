# DECOR — ECOS-A (Stage & Action Semantics Unification)

**Status:** ACTIVE
**DECOR anchor:** DECOR-ECOS.1 (ECOS-A Tranche Activation) — activated 2026-10-15 by figurativelycthulhu (Tech Lead)
**Programme:** ECOS-ecosystem-expansion (OPEN, opened 2026-10-15) — programme records authoritative at `.fugue/history/ECOS-ecosystem-expansion/`
**Charter provenance:** TIER-2 — `programme-charter.md` §10 + `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4.1 + `programme-completion-model.md` §2. No ECOS-A successor charter exists (confirmed by authority Q7).
**Opening record:** `session-log.md` §5 (verbatim A1/A2/A3 grants)

---

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| A-R1 | Opening Authorisation | ECOS-A authorised to open by figurativelycthulhu (Tech Lead); authority basis: ECOS programme-open completed 2026-10-15; programme OPEN; all tranche-open preconditions satisfied. (Verbatim grant: `session-log.md` §5.) |
| A-R2 | §A1 Debt Disposition | Debt-register §A1 (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation) **RE-ROUTED to ECOS-D** Plugin Formalisation & Architecture (1st Pass) — provider-surface concern, not semantic-unification concern; "D1 remains inherited debt. It is not ECOS-A's mission." Execution disposition (execute/retire, certified-surface authority event, deterministic-path byte-identity per D2 precedent) is owned by ECOS-D's charter evaluation. |
| A-R3 | DP-7 Boundary Decision | Debt-register §A2: DP-7 arbitrary-provider validation boundary **re-affirmed unchanged** — no narrowing, no expansion; real-wired-tests discipline reserved for any future modification. |
| A-R4 | P-S4–P-S8 Re-adoption | P-S4, P-S5, P-S6, P-S7, P-S8 **re-adopted for ECOS-A** as standing tranche rules (the recorded next-opening charter-evaluation mechanism executed). |
| A-R5 | Standing-Pause Carriage | No lifts authorised. ADR-RX-01 in force; cluster authority ungranted; P-R2 expired; O-R10 binding — all standing pauses and inherited constraints carry forward unchanged. |

## Mandate and Scope

(verbatim authority mandate, Q8, structure normalised only)

> Establish a single authoritative Stage & Action semantic model for Chorais execution surfaces.
>
> Unify: stage semantics · action semantics · tool invocation semantics · orchestration semantics — across: scena · chord · runtime execution.
>
> Closure target: Single semantic contract, ratified by ADR, consumed by lowering and runtime without per-surface semantic forks. **"Existing tests and regression suite remains green - any failures should be raised and surfaced."**

Scope basis: recorded frame §4.1 (`.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` L225–229). The authority mandate refines it (orchestration semantics named; suite-green clause added) — refinement within programme outcome O1; contradicts nothing in the programme charter.

## Programme Alignment

**Supported Programme Outcomes**
- **O1 — One semantic model** — ECOS-A is the primary locus (`programme-completion-model.md` §2).
- **O7 — Entry debt consumed** — progressed by A-R2 (§A1 re-routed, recorded destination) and A-R3 (§A2 re-affirmed); §A4 already resolved.

**Programme Acceptance Criteria Supported**
- AC1 (capability demonstrated — via tranche closure criteria)
- AC2 (debt dispositioned — first disposition event taken at this opening)
- AC3 (governance integrated — A-R5 carriage; no pause touched)
- AC7 (honest boundaries — truth-scale triage at closure)

**Inherited Programme Obligations** (classification)
- §A1 (D1) — **re-routed to ECOS-D** (A-R2); deferred from ECOS-A
- §A2 (DP-7) — **adopted as standing boundary** (A-R3); no work created
- §A3 (P-S4–P-S8) — **adopted** as standing tranche rules (A-R4)
- §A4 (register consolidation) — **already satisfied** (AD-3)
- §A5 (suite-green early concern) — **adopted into ECOS-A scope** by the authority mandate clause (R2/R3 ownership unchanged — outside ECOS)
- Capability floor (E9) — inherited baseline; extended, never rewritten
- Governance corpus (E10) — inherited operating pattern
- Recorded frame (S6) — adopted as scope source; ADR substrate (S8) — read-before-implementation

**Relevant Programme Constraints**
- xm8 freeze discipline (digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`)
- HITL-3 five-fixture reference corpus — parse/IR regression sentinel; grammar changes are separate authority events
- Federated-platform shape — six peer roots; per-subsystem contract tests (`-contract.md`); frozen API surface
- Registry posture — unify first, extend second (ECOS-C consolidation); no new first-class registry systems
- Deterministic-path byte-identity expectation (relevant to §A1 execution at ECOS-D, not ECOS-A)
- Governance lifecycle/protected-area rules

### Non-Goals

(per `programme-charter.md` §12, confirmed exactly by authority Q8)

- No ADR-RX-01 implementation (standing pause in force)
- No multi-node networked execution validation (HITL-4 territory)
- No governance maturation, enforcement, drift detection, or compliance suites (GOV)
- No release qualification, freezing, or artifact-set-wide SHA pinning (RC)
- No DX tooling, documentation experience, onboarding, or adoption UX (DX)
- No core cognition-engine memory integration (future/core territory)
- No Fugue methodology evolution or FM-queue disposition (baseline review)
- No re-litigation of HITL-3 outcomes (ratified, protected records)
- No lifting of standing pauses as a side-effect of any work
- No new first-class registry systems where consolidation suffices (registry strategy §5)
- No provider-surface work in this tranche (§A1 re-routed to ECOS-D)

## Routed DECOR Items

| Source (ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `SUCCESSOR_INPUTS.md` §2 row 3, §3 (D1) | CLI Mode B transport wiring + operator-facing installed-CLI provider invocation | **ECOS-D** (A-R2) | Re-routed — deferred from ECOS-A; ECOS-D's charter evaluation owns execution disposition |
| `SUCCESSOR_INPUTS.md` §4.2 item 6 (DP-7) | Arbitrary-provider validation boundary | ECOS-A standing boundary | Adopted — re-affirmed unchanged (A-R3); never drifted |
| `SUCCESSOR_INPUTS.md` §2 row 11, §4.3 item 13 | P-S4–P-S8 standing rules | ECOS-A | Adopted — standing tranche rules (A-R4) |
| `SUCCESSOR_INPUTS.md` §5 items 1–4 | Standing pauses + O-R10 | ECOS-A constraints | Still Open — carried unchanged (A-R5) |
| `SUCCESSOR_INPUTS.md` §2 rows 4–5 (R2/R3) | Suite drift residual classes | Owners outside ECOS | Deferred — suite-green concern adopted per mandate (§A5) |
| `SUCCESSOR_INPUTS.md` §2 rows 6–7 (V-3, grammar-gate UNKNOWN) | Governance-maintenance items | Governance maintenance visibility | Deferred — register §B3–B4 |
| `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 | Posture-unknowns | Recorded disposition paths | Still Open — noted, never invented |

## Inherited Constraints and Standing Pauses

- **"No ADR-RX-01 implementation"** — IN FORCE (`Batch-M/session-log.md` §39; AD-4; A-R5); any lift is its own separate recorded authority decision
- **Post-closure cluster execution/activation/unfencing** — separate recorded authority required (P-S1/P-S2 expired; A-R5)
- **P-R2 docstring first-contact grant** — expired, unexercised (A-R5)
- **O-R10 consensus-before-arbitration** — binding (A-R5)
- **xm8 freeze** — frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; epochs unchanged; membership never expanded
- **HITL-3 reference corpus** — five parse/IR regression sentinels (P-R9)
- **Federated six-peer-root shape; frozen API surface; per-subsystem contract tests**
- **Certified-surface authority requirement** — noted for ECOS-D, not exercised in ECOS-A
- **Protected-area rules** — `archive/` always; `.fugue/history/` per open-tranche exception; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated

## Exit Expectations

1. **Single authoritative stage/action semantic contract ratified by ADR** — the closure criterion (recorded frame §4.1). ADR creation/modification is approval-gated and outside tranche-open; **ECOS-A may prepare ADR material and may not silently ratify ADRs** (authority Q13).
2. **Consumption without forks** — lowering and runtime consume the contract without per-surface semantic forks; ECOS-B consumption shape evidenced.
3. **Suite green** — existing tests and regression suite remain green; any failures raised and surfaced (authority mandate Q8; register §A5 concern).
4. **xm8 discipline** — pinned-file changes are loud breaks requiring authority-owned re-freeze; reference corpus sentinels must not break silently.
5. **Honest boundaries** — capability claims triaged on the truth scale; boundaries never upgraded.
6. **Fugue tranche governance** — DECOR reconciliation, ratification, closure per repository convention; records protected post-ratification.

## Provenance Differences Surfaced

1. **No successor charter (TIER-2):** mandate drawn from programme records; Batch P's DRAFT charter was consumed at programme level as raw material only (AD-2) — never as an ECOS-A charter.
2. **Authority mandate refines the recorded frame:** orchestration semantics named; suite-green clause added (Q8) — refinement within O1, no contradiction.
3. **§A1 destination change:** register destination (ECOS entry-debt register) preserved; execution destination now ECOS-D by A-R2 — recorded in the register.

---

## Authority Baseline Ratification — WU-3 Checkpoint (2026-10-16)

**Record type:** authority ruling recorded from the authority direction of 2026-10-16 (figurativelycthulhu, Tech Lead); identifiers below are authority-supplied, reproduced verbatim. Provenance: `session-log.md` (Authority Checkpoint entry, 2026-10-16); ratified determinations from `WU3-AUTHORITY-REEVALUATION.md`.

**Posture of record:** WU-3 investigation stream COMPLETE · WU-3 Authority Re-Evaluation COMPLETE · **ECOS-A ACTIVE** · **WU-4+ AUTHORISED** (subject to implementation-hold state). ECOS-A remains open; no tranche-close and no programme-close are authorised.

### Established Authority Outcomes (ratified for subsequent ECOS-A work)

| # | Outcome | Content |
|---|---|---|
| AO-1 | Single Semantic Authority | Established through ADR-0094 · `chord/ir/types.py` · the G2 authority chain |
| AO-2 | Single Lowering Authority | `chord/lowering/` |
| AO-3 | Single Execution Authority | `run_chord_source` → `DefaultRuntimeLoop` |
| AO-4 | Convergence Strategy Successful | The WU-3D assimilation model is validated. Authority accepts **Assimilation — not Promotion, not Compatibility** as the correct convergence pattern |
| AO-5 | No Hidden Compatibility Architecture | Revalidated by WU-3E; no further investigation required |

### Remaining Active Authority Item

**ADR-0078 disposition — the sole material unresolved authority item and the next checkpoint:** **Posture A** (conditional ratification) or **Posture B** (deferred ratification), together with disposition of the remaining package §12 items. This is an **active authority matter — not a forward concern** — and must be resolved before implementation-hold status is reconsidered.

### Hold Position

Implementation hold **REMAINS IN FORCE** until the ADR-0078 disposition completes. Authorised meanwhile: analysis work, planning work, governance work, contract work, WU-4 preparation, WU-5 preparation.

### Forward Concerns Accepted

Authority accepts `programme-debt-register.md` §E as valid Fugue Forward Concerns, tracked through normal concern routing rather than ECOS-A blockage: **FC-E1** S7 stale pin → ECOS-D (Known-Red Test Debt) · **FC-E2** x4914 timeout → verification-suite owner · **FC-E3** XM8 re-freeze → programme-close (Expected Freeze Event) · **FC-E4–E10** continue routing exactly as recorded in register §E via standard Fugue ownership transfer. All remain **visible, owned, tracked** — none is an ECOS-A blocker.

### Successor Authorisation

The converged architecture is the **authoritative ECOS-A baseline**. The original WU-3 findings are successfully re-evaluated against the post-convergence architecture; **WU-4 and successor ECOS-A work units may proceed** (subject to the hold boundary above). ADR-0078 remains the sole active authority checkpoint.

**Re-affirmed 2026-10-16 (follow-on authority directive):** the converged architecture is the **active ECOS-A working baseline**; WU-4 preparation is commissioned under the hold boundary (`WU4-PREPARATION-BRIEF.md` — commissions nothing); the ADR-0078 disposition briefing is commissioned as the next authority checkpoint (`ADR-0078-DISPOSITION-BRIEFING.md`); all §E items stand as Forward Concerns with transferred ownership; **no further implementation until the ADR-0078 decision and hold review are completed**.

### ADR-0078 Disposition, Hold Lift & WU-4 Commissioning (2026-10-16 — follow-on ruling set)

**Record type:** authority ruling recorded from the ADR-0078 checkpoint decision form (`ADR-0078-DISPOSITION-BRIEFING.md` §9 — all items confirmed 2026-10-16 by figurativelycthulhu, Tech Lead). Decision-form items 1–7 are the ruling anchors of record; no outcome identifiers beyond AO-1…AO-5 are minted. Provenance: `session-log.md` (ADR-0078 Checkpoint entry, 2026-10-16).

| # | Decision-form item | Ruling of record |
|---|---|---|
| 1 | Ratification posture | **Posture A — ADR-0078 RATIFIED (conditioned on C1–C5)**, applied through the approval-gated amendment to `docs/adr/0078-effective-ir-v2.md` (ratification record appended 2026-10-16; clauses 1–4 verbatim from `WU3-ADR-0078-RATIFICATION-PACKAGE.md` §11). Basis: the as-found v2 surface is unacceptable as an authority surface (type erosion, field loss, vocabulary divergence, predicate-blind digests, merge-evidence loss), but the remediation path is known, the conditions are defined, and the baseline is established — Posture B would leave ADR-0078 in the unresolved layered-canonicality state identified by WU-3B |
| 2 | Digest posture (§12 item 2) | **Option (b)** — erasure-free carriers, then digest-over-v2; dual L1 digests **not** adopted. Once C1 lands, digest(v2) = digest(authoritative semantic content); a dual-digest strategy creates temporary complexity and two authority surfaces, contradicting the convergence duplication-reduction pattern |
| 3 | Legacy-merger defect (§12 item 3) | **Confirmed into the implementation register** — `chord/lowering/scena_merge.py:201,226–233` in-place mutation (duplicated block `:211–222`; last-wins `:195`) = known implementation defect, tracked, remediation held for the implementation WU, **not a ratification blocker** (contract authority and implementation remediation remain correctly separated) |
| 4 | Fabricated-default provenance (§12 item 4) | **Option (ii) — hashed projection records** (the `derived: true` marker is **not** adopted): hashed projection records capture provenance, traceability, projection evidence, and replay evidence through the same mechanism as C1, keeping the model coherent |
| 5 | Providers dialect (companion ruling) | **Taken now** — providers are **binding/routing material, not invocation kinds**; they remain outside the closed invocation-kind vocabulary `{tool, persona, cluster, memory, custom}` (consistent with G3 and ADR-0094 Open Item 2); provider gating moves to capability/binding material (`provider_candidates`). Gates the compile-boundary repair design |
| 6 | ADR-0074 housekeeping (companion ruling) | **Recorded now** — ADR-0074 **Retained**: historical design authority + convergence-source authority, **not execution authority**; the actual status-line amendment remains with the normal governance path (register §E E5). No architectural questions reopened |
| 7 | Hold review + WU-4 commissioning | **Hold LIFTED (2026-10-16)** — ADR-0094 filed, ADR-0078 dispositioned, WU-3 complete, convergence validated, implementation baseline established. **WU-4 Candidate A (Semantic Fork Reconciliation & Convergence Specification) commissioned immediately**: consumes the WU-1 fork register, ADR-0094, the ADR-0078 conditions, and the converged baseline; avoids implementation-first drift; creates clean implementation targets for future WUs |

Boundary note: the ADR-0078 amendment was the separately-authorised checkpoint act; WU-4 remains **non-implementing** (zero code/test/grammar changes; ADR/annex filing material only, approval-gated). Commit remains deferred to tranche-close.

### Post-WU-4 Authority Direction (2026-10-16 — AD-1…AD-8)

**Record type:** authority directive recorded from the post-WU-4 commissioning direction (figurativelycthulhu, Tech Lead, 2026-10-16). Identifiers AD-1…AD-8 are authority-supplied, reproduced verbatim. Provenance: `session-log.md` (Post-WU-4 Authority Direction entry, 2026-10-16).

**Posture of record:** ECOS-A ACTIVE · ADR-0078 RATIFIED (conditioned) · implementation hold LIFTED · WU-4 COMPLETE · baseline RATIFIED · authority ambiguity RESOLVED. WU-1…WU-4 establish the valid authoritative baseline for continuation; **no further re-litigation of the v1/v2 convergence question is authorised unless new evidence emerges**.

| # | Determination | Content |
|---|---|---|
| AD-1 | WU-5 Commissioning Approved | **WU-5 — Scena Canonical Convergence** approved as the next ECOS-A work unit. Executes against ADR-0094, ADR-0078 (conditioned obligations C1–C5), AO-1…AO-5, and the WU-4 convergence specification. Shall **not** reopen WU-3/WU-3A/WU-3B findings or convergence-strategy decisions except where directly required to evidence an ADR-0078 condition |
| AD-2 | WU-6 Reserved | The WU-5 → WU-6 sequence is provisionally accepted; **commissioning deferred until WU-5 completion review** — no automatic activation |
| AD-3 | R1–R12 Enactment Model | R1–R12 are **NOT bulk approved** — each remains independently governed, independently evidenced, independently dispositioned via the G6 retirement process and the E6 retirement stream. No omnibus enactment authority granted |
| AD-4 | Specification Filing Decision | `WU4-FORK-RECONCILIATION-CONVERGENCE-SPECIFICATION.md` remains **ECOS-A tranche-record material**; no ADR conversion authorised — a **Reference Document, not a Normative Authority Document** (execution specification; derives from already-ratified authority; creates no new policy). Future ADR extraction remains permitted if later warranted |
| AD-5 | E5 Governance Path | E5 (ADR-0074 housekeeping) remains a **Forward Concern** — owned, tracked — until the governance amendment path executes; no further ECOS-A gating effect |
| AD-6 | E7 Governance Path | E7 (X.11 blueprint correction) remains **approval-gated**, a Forward Concern, not an ECOS-A blocker; no corrective action within the current work unit |
| AD-7 | Retirement Stream Boundary | **Retirement ≠ Convergence** — RuntimeLoopV2 family, pipeline_v2 remnants, v2 exports, remaining fallback surfaces, and other G6 candidates remain retirement-stream concerns and shall **not** be absorbed into WU-5/WU-6 unless explicitly commissioned |
| AD-8 | Continued ECOS-A Direction | Programme emphasis shifts from Authority Discovery / Convergence Validation to **Contract Consumption · Canonical Surface Alignment · Implementation Delivery** under the ratified baseline; future work units consume the established authority model rather than revisit it |

**Final authority statement (recorded):** the WU-3 stream is complete; the convergence baseline is ratified; ADR-0078 is ratified with binding conditions; WU-4 is complete; WU-5 may be commissioned; WU-6 remains reserved; R1–R12 remain individually governed; specification artefacts remain tranche-record material; E5 and E7 remain forward concerns; ECOS-A continues on the converged baseline.

---

*DECOR for ECOS-A under anchor DECOR-ECOS.1. Mutable while ECOS-A is open; protected on ratification and closure.*