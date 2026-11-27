# ECOS-F:8:5 — D-6 Replay Failure Catalogue

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission Q6 by consuming **DP-5-4** and producing
> a fail-closed replay model with the five commission-required failure
> classes: replay refusal, replay mismatch, replay incompleteness,
> trust-evaluation divergence, provenance incompleteness. It constructs
> no runtime replay machinery and no implementation; it creates **no new
> failure classes** (ADR-0157 D-8; ADR-0152 D-H — every classification
> below is consumed from FR-CAN-1 through the accepted :8:7 integrated
> failure model); it amends no doctrine, no ADR, no replay obligation,
> and no B-1..B-5 rule; it persists no trust verdict and introduces no
> trust state (commission §7). Semantic-only specification: no
> serialisation format is adopted (ADR-0157 D-11; routed concern RC-3,
> :8:1 D-8).

---

## 1. Commission question answered

**Q6** — "What replay failures are possible? Consume DP-5-4 and produce
a fail-closed replay model" (commission §5 Q6, L174–182; §6 D-6
L219–229 names the five classes). Acceptance criteria served:
**AC-8-5-7** (failure classes typed), **AC-8-5-8** (replay mismatch
fails closed), **C-5** (fail-closed posture maintained).

## 2. Composition law consumed unchanged

Replay failures compose into the accepted five-layer integrated failure
model (:8:7 D-4) under two consumed precedence rules, unchanged:

1. **Ownership precedence** (ADR-0157 D-8, consumed via :8:7 D-4 §2):
   failures are owned in the order **Discovery → Resolution → Trust →
   Compatibility**, classified at the **earliest applicable layer**, and
   the same condition is **classified exactly once**. All remain Typed,
   Fail Closed, Conditions-Not-Records (OC-01B, CON-5).
2. **Addressability precedence** (ADR-0152 D-H, consumed via :8:7 D-4
   §2): identity/lookup-stage failures classify FF-4; FF-5/6/9/10 are
   downstream of addressability and unchanged; grammar failures keep
   their E-* classification (`register.yaml` L449–451).

Replay adds **no layer** to this model and **no class** to its set
{FF-1..FF-10} ∪ {E-classified grammar refusals}. The five replay failure
classes below are *replay-side typed conditions*, each owned by, and
classified through, the consumed layer model — they are not a parallel
taxonomy (DP-5-4-a..e are the consumed obligations they realise).

## 3. The five replay failure classes (typed, fail-closed)

### FM-1 — Replay refusal

| Property | Determination |
|---|---|
| **Definition** | The replay cannot lawfully begin or cannot proceed past a required step because a precondition of lawful replay is absent |
| **Named causes** | (a) a required input cannot be pinned — never approximated or substituted (INV-8-23; R-6; DP-5-4-a); (b) the register source is not at Revision 14 — construction refusal (DP-5-1-c; `seam.go` L190–193); (c) resolution failure at a replay-time use point — **FF-4** (only reachable resolution class, `seam.go` L108–113) or an E-classified grammar refusal (DP-5-4-b); (d) an unpinned ambient input offered to the replay (INV-8-21) |
| **Classification** | Owned at the earliest applicable layer per §2; cause-class FF-4/E-classified/construction-refusal as consumed; never FF-3 at runtime |
| **Fail-closed behaviour** | Loud, typed; nothing persisted as understanding; no fallback, no synthesis (`register.yaml` L465–468); no mutation of the replayed artefact, its chain or the register baseline (DP-5-4-e) |
| **Trace** | INV-8-21/8-23; R-6; DP-5-4-a/b; DP-5-1-c; :8:7 D-4 §4 W-3/W-5 |

### FM-2 — Replay mismatch

| Property | Determination |
|---|---|
| **Definition** | Re-execution completed over pinned inputs but the replay-produced artefact diverges from the original record on any byte-identity surface: content, provenance chain structure, identity semantics, or reference set (INV-8-22 violated; D-2 §7 enumerates the divergences) |
| **Named causes** | Any digest divergence on an identity-bearing surface (D-2 §7 items 1–4); any attempt to reconcile divergence by mutation (item 5 — itself a further typed failure) |
| **Classification** | Determinism check failure (INV-8-22; mechanism class D, :8:1 D-6); typed |
| **Fail-closed behaviour** | **The replay fails closed** (AC-8-5-8): no degraded acceptance, no tolerance band, no retry with substituted inputs, no persistence of the divergent artefact, no repair-by-replay, no mutation of the original record or chain (DP-5-4-e). The run's only permissible outputs remain byte-identical reproduction or a typed fail-closed condition (D-1 §7) |
| **Trace** | INV-8-22; R-1/R-5; AC-8-5-8; D-2 §7; DP-5-4-e |

### FM-3 — Replay incompleteness

| Property | Determination |
|---|---|
| **Definition** | A replay pathway required for the determinism claim cannot be exercised to completion — a resolution-bearing reference cannot be exercised at the pinned revision, a replay-time use point cannot be reached, or the run terminates before the comparison phase with a lawful cause. (Corpus/coverage incompleteness across demonstrations is an *evidence-sufficiency* concern — D-7 §4 — not a runtime failure class; at runtime, inability to proceed is always FM-1, FM-2 or FM-5) |
| **Named causes** | A required pathway absent from the pinned carriage (unpinable — FM-1 cause a); a use point unreachable without ambient state (INV-8-21) |
| **Classification** | Owned at the earliest applicable layer; typed |
| **Fail-closed behaviour** | The incomplete run yields **no partial determinism claim**: partial replay output is never evidence, never persisted as understanding, never presented as byte-identity (R-5 requires the complete comparison). Fail closed; nothing mutated |
| **Trace** | INV-8-21/8-23; R-5; DP-5-4-a; DP-5-5-b |

### FM-4 — Trust-evaluation divergence

| Property | Determination |
|---|---|
| **Definition** | The replay run departs from the stateless Layer-B lifecycle obligations at replay-time use points — a verdict retained past its use point, an evaluation skipped or short-circuited, evaluation performed anywhere other than a replay-time use point, or any trust element surfacing on the artefact, its provenance or replay evidence (D-5 §5; D-5 §8 RT-3/RT-4) |
| **Named causes** | Process divergence from RT-1..RT-5 / RE-1..RE-7 (:8:7 D-2 §4 lifecycle violated at replay) |
| **Classification** | Trust-layer, typed; checked by the consumed trust invariants INV-8-25/8-26/8-27/8-28 (all remain reachable at replay) |
| **Fail-closed behaviour** | Typed, loud, fail closed; the divergent run produces no valid determinism evidence; no verdict is ever persisted or propagated as a result (C-3) |
| **Trace** | RP-5/RP-6; DP-5-3; INV-8-25..8-28; :8:7 D-2 §4/§6; DP-5-4-c |

### FM-5 — Provenance incompleteness

| Property | Determination |
|---|---|
| **Definition** | A required provenance element is unanswerable at admission-or-replay — a carriage-floor element (PR-1..PR-6) whose question cannot be answered at a replay-time use point, or a replay-required input outside the pinned carriage set (INV-8-9; INV-8-21) |
| **Named causes** | Unanswerable PR element at a replay use point; partial lineage offered where the floor demands an element (the "partial lineage is valid" principle never lowers the floor — :8:0 D-2 #17) |
| **Classification** | **FF-9** — "required provenance unavailable or cannot be evaluated" (ADR-0157 D-8 L438–440, consumed via :8:7 D-4 §3 row 3); owned at the earliest applicable layer |
| **Fail-closed behaviour** | Fail closed, typed; replay cannot reconstruct what provenance does not carry (R-6); the chain is never rewritten to supply the missing answer (DP-5-4-e); nothing persists |
| **Trace** | INV-8-9/8-21/8-23; R-6; DP-5-2-a/c; DP-5-4-a; :8:4 D-4 |

## 4. Precedence and exactly-once at replay (DP-5-4-d)

Ownership precedence applies **unchanged in replay** (DP-5-4-d):
Discovery → Resolution → Trust → Compatibility; earliest applicable
layer; classified exactly once. Worked dispositions:

| # | Scenario | Classification |
|---|---|---|
| F-1 | A reference that resolved at original production no longer resolves at Revision 14 during replay | **FF-4** at the resolution layer → **FM-1** replay refusal; trust never reached; classified exactly once |
| F-2 | A carriage-floor element unanswerable at a replay-time Layer-B evaluation | **FF-9**, owned by the trust layer at evaluation time (the chain was complete *as carried*; evaluability still failed) → **FM-5** |
| F-3 | Re-execution completes; recomputed digest diverges | **FM-2** — owned by the determinism comparison; no layer reclassifies or absorbs it |
| F-4 | A replay harness holds a verdict across use points | **FM-4** — trust layer, typed; the run yields no valid evidence |
| F-5 | Register source at Revision 13 | Construction refusal → **FM-1**; no resolution attempt occurs (F-1/RS-3 pattern, D-3 §8) |

## 5. Fail-closed behaviour summary

| Class | Persists? | Mutates artefact/chain/register? | Downgrades? | Retries via substitution? |
|---|---|---|---|---|
| FM-1 refusal | No | Never | No | Never (INV-8-23) |
| FM-2 mismatch | No (as understanding) | Never (DP-5-4-e) | No (AC-8-5-8) | Never |
| FM-3 incompleteness | No partial claim | Never | No | Never |
| FM-4 trust divergence | No verdict ever | Never | No | Never |
| FM-5 provenance incompleteness | No | Never (chain never rewritten) | No | Never |

Every class is **typed, loud, fail-closed and recorded nowhere** — the
Conditions-Not-Records posture (OC-01B/CON-5) holding at the replay
layer exactly as it holds at the five consumed layers. Replay-refusal
and mismatch conditions may be *observed* for evidence purposes only as
typed failure-path evidence (§6), never as persisted understanding.

## 6. Failure-path evidence obligations (DP-5-5-d)

The M6-10 evidence corpus must demonstrate the fail-closed paths
themselves (D-7 §3 E-4): unpinable input → typed fail-closed (INV-8-23);
resolution miss → FF-4; Layer-B refusal → FF-10; unanswerable provenance
→ FF-9 — "all conditions-not-records" (DP-5-5-d). A mismatch-path
demonstration (FM-2) is required to show AC-8-5-8 behaviourally at
:8:8/:8:V-01: divergence observed → fail closed → nothing mutated.

## 7. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-7 Replay failure classes are typed | **PASS** | §3 — FM-1..FM-5, each with classification, cause set and trace |
| AC-8-5-8 Replay mismatch fails closed | **PASS** | §3 FM-2; §4 F-3; §5 table — no downgrade, no repair, no persistence |
| C-2 DP-5-4 consumed without reinterpretation | **PASS** | §2–§4 — DP-5-4-a..e applied verbatim |
| C-5 Fail-closed replay posture maintained | **PASS** | §5 summary; every class fail-closed, conditions-not-records |
| C-3 No trust state survives replay | **PASS** | §3 FM-4; §5 — no verdict ever persisted or propagated |

*End of D-6.*
