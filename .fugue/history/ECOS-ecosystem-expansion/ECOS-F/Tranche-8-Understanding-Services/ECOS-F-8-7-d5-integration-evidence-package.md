# ECOS-F:8:7 — D-5 Integration Evidence Package

> Work unit: **ECOS-F:8:7** — Registry Seam Resolution & Trust Consumption.
> Commission: **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-7-commission-authority-act.md`). Date: 2026-11-27.
>
> **INTEGRATION RECORD — SPECIFICATION ONLY.** This deliverable packages
> the integration evidence for the three commission-required paths. It
> implements no code, creates no discovery, execution, Engram or replay
> runtime or capability, persists no trust state, amends no doctrine, and
> alters no ADR-0152 or ADR-0157 semantics (commission §6). All evidence
> herein is **specification-grade**: it establishes by consumed doctrine
> and certified-machinery citation that the integrated posture is sound.
> **No behavioural claim is made**; behavioural demonstration evidence
> belongs to :8:5/:8:6/:8:8/:8:V-01 scope and is recorded as obligations
> (§6). Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

Commission §5 D-5 (L173–181): the Integration Evidence Package
demonstrating the **candidate → understanding path**, the **admission →
provenance path**, and the **resolution → trust path**. Serves Q1–Q4
evidence assembly, **AC-8-7-9..AC-8-7-11**, and the common criteria
C-1..C-5, C-7.

## 2. Evidence-type declaration (no over-claim boundary)

| Grade | What it establishes | Where produced |
|---|---|---|
| **Specification-grade** (this package) | That the integrated posture is required by consumed doctrine, realised by certified machinery citations, and internally consistent | This work unit |
| **Demonstration-grade** | That the posture holds under executed behaviour (resolution outcomes observed, trust verdicts evaluated-and-discarded, replay byte-identity, boundary refusals) | **:8:5** (replay), **:8:6** (Engram boundaries), **:8:8** (assembly), **:8:V-01** (validation) — recorded obligations, D-6 of this work unit |

Every evidence item below is specification-grade and cites consumed,
accepted or certified sources. Nothing in this package claims an executed
run, an observed verdict, or a demonstrated refusal.

## 3. Path 1 — Candidate → Understanding (discovery consumption → artefact)

| Step | Consumed element | Evidence |
|---|---|---|
| 1.1 | Discovery produces **candidate sets only** — no discovery runtime, no persisted discovery expression | :8:2 D-1..D-5 (accepted); ADR-0152 D-I; V-1..V-11 (:8:2 D-4); INV-8-19 |
| 1.2 | Candidates enter admission as consumption inputs under CCC-8-2; surfaces S-1..S-7 consumed read-only | :8:2 D-3 (CCC-8-2); :8:2 D-2 (S-1..S-7) |
| 1.3 | Admission integrates the candidate through the five-stage pipeline (V-1..V-9); failures F-1..F-12 own the refusal paths | :8:3 D-1..D-5 (accepted) |
| 1.4 | The admitted artefact exists as the class `ecos/understanding/<name>@<version>` with five semantic blocks, absence guarantees and zero-authority linkage | :8:1 D-1 (record-class spec); INV-8-15/8-16 (:8:1 D-6 I-D) |
| 1.5 | The artefact carries PR-1..PR-6 with CR-5 append-only lineage | :8:4 D-1..D-2 (accepted); INV-8-7/8-9 |
| 1.6 | All persisted references are deterministic-in-intent; no discovery expression, no locator persisted | INV-8-19/INV-8-20 (:8:1 D-6 I-D) |

**Path determination:** the candidate→understanding path terminates in a
reference-only artefact whose every external linkage is a deterministic
designation awaiting seam resolution at use — the exact precondition
D-1 §4 requires. No contradiction between layers.

## 4. Path 2 — Admission → Provenance (validation → carriage)

| Step | Consumed element | Evidence |
|---|---|---|
| 2.1 | Admission validates carriage structure and admission obligations; it evaluates **no trust** | :8:3 D-2 (V-1..V-9); INV-8-27 ("never before, never at production") |
| 2.2 | Admission establishes the artefact's initial provenance posture; chains extend only from there (CR-5) | :8:3 D-1 §CR-9 Δ1..Δ8; :8:4 D-1 §CR-5 |
| 2.3 | Carriage floor PR-1..PR-6 attached such that every element's question is answerable at the receiving domain | ADR-0157 D-5 floor (L319–343); :8:4 D-2 |
| 2.4 | MUST-NOT-travel classes excluded from the chain (verdicts, grants, interpretations, acceptance decisions) | ADR-0157 D-5 L339–343; :8:4 D-5 |
| 2.5 | Monotonicity: provenance extends, never rewrites; favourable provenance never writes a trust outcome | :8:4 D-3 (monotonicity verification); ADR-0157 D-6 (L367–393) |

**Path determination:** admission→provenance delivers a complete,
answerable, read-only carriage set with **evaluability only** — never
acceptance, authority or trust (D-5 Sufficiency Clarification, L345–353).
The artefact arrives at any use point with zero trust state (INV-8-26),
which is the exact precondition the trust lifecycle (D-2 §4) requires.

## 5. Path 3 — Resolution → Trust (seam condition → Layer-B gate)

| Step | Consumed element | Evidence |
|---|---|---|
| 3.1 | At a use point, the artefact's deterministic reference resolves **exclusively through the Registry Seam** (three-mode arbitration, RG-1, Revision 14) | `seam.go` L57, L80–84; `register.yaml` L386–478; D-1 §4 |
| 3.2 | The resolution outcome is a condition — Mode/Class/Scheme/Regime/Revision/Designation — that "persists nothing, emits nothing and grants nothing" | `seam.go` L139–143, L144–159; `register.yaml` L406–411 |
| 3.3 | Failure at resolution is **FF-4** (only reachable resolution class), typed and loud; Layer B is never reached | `seam.go` L108–113; `register.yaml` L441–451; D-1 §5; D-4 §4 W-3 |
| 3.4 | With resolution satisfied, **Layer B evaluates locally** from its five D-3 inputs at the use point; output Exercise Permitted/Refused, conditions-not-records | ADR-0157 D-3 L266–285; D-2 §4 |
| 3.5 | The verdict governs the use and is **discarded** — never cached, persisted, carried or propagated | D-2 §4 post-use; INV-8-26/8-28; ADR-0157 D-5 L339–343 |
| 3.6 | Refusals classify FF-10 (or FF-9/FF-3/FF-8 as cause classes) through FR-CAN-1; no new classes | ADR-0157 D-8 L425–452; D-2 §7; D-4 §3 |

**Path determination:** resolution→trust is a strictly ordered, one-way
condition flow with zero state flow (D-2 §8). The seam grants no trust;
Layer B creates no state; the composition adds no capability to either
side.

## 6. Evidence-to-criteria mapping

| Criterion | Evidence item(s) | Grade | Disposition |
|---|---|---|---|
| AC-8-7-1 Resolution exclusively through the Registry Seam | §3 step 1.6; §5 steps 3.1–3.2; D-1 §4, §9 | Specification | PASS |
| AC-8-7-2 No persisted locator | §3 step 1.6; D-1 §7 (INV-8-19/8-20; `seam.go` L139–143) | Specification | PASS |
| AC-8-7-3 Ambiguity cannot resolve | D-1 §6 (`seam.go` L88–91; ADR-0152 D-H L531–534) | Specification | PASS |
| AC-8-7-4 FF-4 behaviour | §5 step 3.3; D-1 §5 (certified estate citations) | Specification; **demonstration = :8:5 obligation (DP-5-4)** | PASS at grade |
| AC-8-7-5 Layer-B evaluation exclusively at use | §4 step 2.1; §5 steps 3.4–3.5; D-2 §4.1 | Specification | PASS |
| AC-8-7-6 No trust value travels with the artefact | §4 step 2.4; D-3 §7 | Specification | PASS |
| AC-8-7-7 No trust value enters provenance | §4 step 2.4; D-3 §4 (PR-5 row), §5 CA-5 | Specification | PASS |
| AC-8-7-8 No trust value survives evaluation | §5 step 3.5; D-2 §4 | Specification | PASS |
| AC-8-7-9 Five layers compose without contradiction | D-4 §2–§4 | Specification | PASS |
| AC-8-7-10 Integrated model supports M6-4/M6-5/M6-6/M6-8 simultaneously | §3 (M6-6 half), §4 (M6-4/M6-5 halves), §5 (M6-8 half); :8:1 D-7 §1 (M6 rows; evidence work units) | Specification | PASS |
| AC-8-7-11 No accepted Consumption Wave result invalidated | D-4 §6; §3–§5 consume :8:2/:8:3/:8:4 outputs unchanged | Specification | PASS |
| C-1 Accepted :8:2/:8:3/:8:4 outputs valid and unmodified | All paths consume by reference; no amendment anywhere in D-1..D-6 | Specification | PASS |
| C-2 Revision 14 consumed correctly | D-1 §3 (`seam.go` L54–57, L190–193; `register.yaml` revision 14, registry_seam L386–478) | Specification | PASS |
| C-3 No trust state persists | §5 step 3.5; D-2 §6; D-3 §7 | Specification | PASS |
| C-4 No trust propagation path exists | D-3 §7 termination table | Specification | PASS |
| C-5 Fail-closed guarantees intact | D-4 §5 | Specification | PASS |
| C-6 No new CR-3 concern ignored | Execution record §Routed concerns (this work unit raised none beyond the standing RC register) | Record | PASS |
| C-7 No prohibited scope entered | Execution record restriction-conformance section | Record | PASS |

## 7. M6 evidence-mapping confirmation (AC-8-7-10)

Consumed from :8:1 D-7 §1 — the matrix assigns this work unit as the
evidence work unit for M6-7 and M6-8:

| Milestone | Integrated evidence (this package) | Behavioural complement (obligation) |
|---|---|---|
| **M6-6** Discovery candidate sets only | §3 path (candidate→understanding); INV-8-19 | :8:2 (accepted, consumption demonstration) |
| **M6-7** Resolution exclusively through the Registry Seam | §5 path (resolution→trust, steps 3.1–3.3); D-1 §4 | :8:5/:8:8 (demonstration) |
| **M6-8** Trust Layer-B only, evaluated at use, never cached/propagated | §5 path (steps 3.4–3.6); D-2 §4, §6; D-3 §7 | :8:5/:8:6 (demonstration) |
| M6-4 / M6-5 (simultaneity support) | §4 path consumed unchanged (M6-4); :8:3 outputs consumed unchanged (M6-5) | :8:4 / :8:3 (accepted) |

The integrated model supports M6-4, M6-5, M6-6 and M6-8 simultaneously
because each path consumes the others' outputs by reference, with the
precedence and statelessness laws (D-4 §2; D-2 §4) guaranteeing that no
path can undermine another. **AC-8-7-10: PASS** (specification grade).

*End of D-5.*
