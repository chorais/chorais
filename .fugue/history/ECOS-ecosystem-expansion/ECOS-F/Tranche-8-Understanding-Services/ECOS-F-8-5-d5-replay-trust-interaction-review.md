# ECOS-F:8:5 — D-5 Replay–Trust Interaction Review

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission Q5 (replay × trust-at-use) by consuming
> **DP-5-3** and determining replay, evaluation and certification
> obligations. It constructs no runtime replay machinery and no
> implementation; it amends no trust doctrine, no ADR-0157 semantics, no
> replay obligation, and no B-1..B-5 rule; it persists **no trust
> verdict** and introduces **no trust state and no trust propagation**
> (commission §7; C-3). DP-5-3 is consumed exactly as adopted
> (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-7) — cited, never reinterpreted.
> Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q5** — "How does replay interact with trust-at-use? Consume DP-5-3 and
determine: replay obligations, evaluation obligations, certification
obligations" (commission §5 Q5, L160–172). Acceptance criteria served:
**AC-8-5-5** (replay re-evaluates Layer-B trust), **AC-8-5-6** (replay
never reuses trust verdicts), **C-3** (no trust state survives replay).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| RP-5 | Replay shall re-execute Layer-B trust evaluation | Commission §4 L108–110 |
| RP-6 | Trust verdicts shall never be replayed | Commission §4 L112–114 |
| Governing sentence | "Replay reproduces production. Replay does not reproduce trust." | Commission §4 L84–87 |
| DP-5-3 | Re-evaluation, never verdict replay; no governance effect; trust-state-free replay; determinism boundary (verdicts off the byte-identity surface, evaluability on it) | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §2 DP-5-3 |
| :8:7 D-2 (accepted) | Four-phase stateless Layer-B lifecycle (pre-use → resolution → at-use → post-use discard); obligations LB-1..LB-6; FF-10 refusal posture | `ECOS-F-8-7-d2-trust-consumption-specification.md` §4–§7 |
| INV-8-25..8-29 | No governance effect/no Engram conversion; zero trust storage; evaluation only at use; zero propagation paths; no Layer-A surface | :8:1 D-6 I-E, I-F |
| ADR-0157 D-3/D-5 (via :8:7 D-2 §2) | Layer-B gate, INV-2-established, local and sovereign; outputs "conditions, not records"; verdicts MUST NOT travel as provenance | consumed via `ECOS-F-8-7-d2-trust-consumption-specification.md` §2 |

## 3. The governing sentence, unpacked

**"Replay reproduces production"** (RP-1..RP-4): replay re-executes the
deterministic production of the artefact — content, provenance chain
structure, identity semantics, references — and re-uses the seam's
resolution requirements at the pinned revision.

**"Replay does not reproduce trust"** (RP-5/RP-6): trust is not a
product to reproduce. It never existed as a record at production time
(verdicts were conditions discarded at each use point — :8:7 D-2 §4
post-use phase), so there is nothing to reproduce, nothing to compare,
nothing to carry forward. What replay does instead is **re-execute the
trust evaluation** at each replay-time use point (RP-5) — fresh, local,
INV-2-established, from the D-3 inputs reconstructed in the replay
context — and discard each verdict exactly as production did (RP-6).

The two halves are not in tension: the byte-identity surface excludes
verdicts precisely because verdicts were never artefact content
(DP-5-3 determinism boundary; D-2 §4 of this work unit). Evaluability —
the complete, answerable provenance that makes evaluation possible —
*is* on the surface, because it is carried provenance (DP-5-2-c).

## 4. Replay obligations (Q5, first determination)

| # | Obligation | Basis |
|---|---|---|
| RT-1 | Every replay-time use point on the replayed path is a **genuine use point**: resolution through the seam (RP-4, D-3) → Layer-B evaluation (RP-5) → verdict governs the use → verdict discarded | DP-5-3 row 1; :8:7 D-2 §4 |
| RT-2 | Cached verdicts from the original run are **not replay inputs and cannot exist as inputs** — they were discarded at the original use points | DP-5-3 row 1; INV-8-27; INV-8-21 |
| RT-3 | Replay creates, carries and persists **no trust state**, exactly as production does; each replay use point's verdict is a condition discarded with it | DP-5-3 row 3; INV-8-26/8-28; C-3 |
| RT-4 | Replay produces **no governance effect** and never converts a replayed artefact into an Engram | DP-5-3 row 2; INV-8-25; R-4 |
| RT-5 | Replay never relaxes the fail-closed floor: resolution failure → FF-4 (refusal, FM-1); unanswerable provenance → FF-9 (FM-5); Layer-B refusal → FF-10 — all conditions-not-records, discarded with the replay use point | DP-5-4-b/c; D-6 |

## 5. Evaluation obligations (Q5, second determination)

| # | Obligation | Basis |
|---|---|---|
| RE-1 | Layer B is re-evaluated **at each replay-time use point**, from Current Context, Policy, Access, Compatibility and Authority Trust reconstructed locally in the replay context (ADR-0157 D-3 inputs) | RP-5; DP-5-3 row 1; :8:7 D-2 §4 |
| RE-2 | Authority Trust is evaluated **locally as an input** under ADR-0157 D-2, from locally available authority evidence — never from a carried verdict | :8:7 D-2 §4 (at-use phase); LB-3 |
| RE-3 | Evaluation is **INV-2-established** and local; the replayed artefact cannot self-evaluate, pre-evaluate or delegate evaluation | LB-4; ADR-0157 D-3 |
| RE-4 | Evaluation happens **only at use** — never at pinning, never at re-execution steps that are not use points, never at comparison, never at evidence production | INV-8-27; :8:7 D-2 §4.1 ("never at replay except at replay-time use points") |
| RE-5 | On refusal, behaviour is fail-closed, typed, **FF-10**-classified, surfaced and discarded; no degraded use, no fallback input set | LB-5; DP-5-4-c |
| RE-6 | On unanswerable provenance at evaluation, the condition is **FF-9**, never a silent pass | LB-6; DP-5-4-c; INV-8-9 |
| RE-7 | Ownership precedence applies unchanged at replay: Discovery → Resolution → Trust → Compatibility; earliest applicable layer; classified exactly once | DP-5-4-d; ADR-0157 D-8 (consumed via :8:7 D-4 §2) |

**What trust-evaluation divergence means (and does not mean).** Because
verdicts are conditions that are never recorded, replay **cannot and
does not compare verdicts** — there is no original verdict to compare
against and no replay verdict to retain. Trust-evaluation divergence
(D-6 FM-4) is therefore **process divergence**: a replay run departing
from the stateless lifecycle obligations RT-1..RT-5/RE-1..RE-7 — for
example, a verdict retained past its use point, an evaluation skipped or
short-circuited, an evaluation performed somewhere other than a
replay-time use point, or a trust element surfacing anywhere on the
artefact, its provenance or replay evidence. Such divergence is a typed,
fail-closed failure (INV-8-26/8-27/8-28 checks remain reachable at
replay). It is *not* verdict-outcome disagreement, which is undefined by
doctrine and by this work unit alike.

## 6. Certification obligations (Q5, third determination)

| # | Obligation | Basis |
|---|---|---|
| RC-1 | Replay demonstrations must show Layer-B evaluation occurring **at replay-time use points** with verdicts discarded — never a replayed verdict, never a trust record | DP-5-3 closing obligation; DP-5-5-c |
| RC-2 | Trace-corpus evidence must show **zero trust state across the replay run** (M6-8 continuity) | DP-5-5-c; INV-8-25/8-26/8-27 |
| RC-3 | Evidence must demonstrate the **determinism boundary**: byte-identity claimed over artefact + provenance carriage only; evaluability present; verdicts absent from all evidence records | DP-5-3 row 4; D-2 §4 of this work unit |
| RC-4 | Failure-path evidence must show FF-4/FF-9/FF-10 conditions typed and discarded at replay use points | DP-5-5-d; D-6 §6 |
| RC-5 | Evidence records that persist carry no trust element of any kind and enter through admission themselves | INV-8-8/8-26; :8:0 D-7 §4 |

## 7. No governance effect, no trust state (C-3)

The replay run's trust posture is identical to production's: zero trust
storage (INV-8-26), evaluation only at use (INV-8-27), zero propagation
paths (INV-8-28), no Layer-A surface (INV-8-29), no governance effect
(INV-8-25). Replay introduces no new trust surface, no new cache point,
no new propagation channel, and no exception to any of the four-phase
lifecycle's state guarantees (:8:7 D-2 §4). The composition is strictly
additive-free: replay consumes the lifecycle; it does not extend it.

## 8. Worked replay scenarios

| # | Scenario | Determination |
|---|---|---|
| RT-1 | A replay path reaches a use point; Layer B evaluates from reconstructed D-3 inputs and returns Exercise Permitted | Verdict governs the replay use; discarded at the use point; not recorded in artefact, provenance or evidence (RT-1, RT-3, RC-3) |
| RT-2 | Layer B returns Exercise Refused at a replay use point | **FF-10**, typed, loud, fail closed; surfaced and discarded with the use point (RE-5); no degraded continuation |
| RT-3 | A replay harness retains a verdict in memory across use points to "speed up" replay | **Trust-evaluation divergence** (FM-4): violates RT-3/RE-1 statelessness; typed, fail-closed condition (INV-8-26 check reachable at replay) |
| RT-4 | Replay evidence cites a favourable provenance element to justify reuse of the original run's trust posture | **Prohibited twice over**: the original posture was never recorded (nothing to reuse — RP-6), and favourable provenance never writes a trust outcome (ADR-0157 D-6). If attempted, FM-4 |
| RT-5 | A replay-time use point has complete carriage but Layer B refuses | Fully consistent: carriage establishes evaluability only (§7, D-4 §7); refusal stands as FF-10 |

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-5 Replay re-evaluates Layer-B trust | **PASS** | §4 RT-1, §5 RE-1..RE-4 — RP-5 realised as consumed obligations |
| AC-8-5-6 Replay never reuses trust verdicts | **PASS** | §3, §4 RT-2, §5 (divergence definition), §8 RT-4 — RP-6 enforced structurally (nothing exists to reuse) and procedurally (FM-4) |
| C-2 DP-5-3 consumed without reinterpretation | **PASS** | §2–§6 — all four DP-5-3 determinations applied verbatim |
| C-3 No trust state survives replay | **PASS** | §7; INV-8-26/8-28; §8 RT-1/RT-3 |
| C-5 Fail-closed posture maintained | **PASS** | §5 RE-5/RE-6/RE-7; §8 RT-2 |

*End of D-5.*
