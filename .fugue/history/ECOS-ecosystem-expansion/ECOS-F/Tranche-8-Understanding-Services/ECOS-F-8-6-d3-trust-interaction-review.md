# ECOS-F:8:6 — D-3 Trust Interaction Review

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission **Q3** (Layer-B trust × the Engram
> Boundary) by consuming **DP-6-2** and determining permitted trust
> interactions, prohibited trust interactions and certification
> implications. It creates no Engram capability, no Engram persistence
> and no Engram governance mechanism; it does not redefine Understanding,
> replay, trust, provenance or Registry Seam behaviour; it introduces no
> authority-granting semantics; it amends no ADR, no D-CON register and
> no B-1..B-5 rule; it persists no trust verdict and introduces no trust
> state and no propagation (commission §7). DP-6-2 is consumed exactly as
> adopted (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8) — cited, never
> reinterpreted. Replay concerns are settled by AUTHORITY-ECOS-F-8-5-REVIEW-01
> and consumed, never governed (commission §10). Semantic-only
> specification: no serialisation format is adopted (ADR-0157 D-11;
> routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q3** — "How does Layer-B trust interact with the Engram Boundary?
Consume DP-6-2 and determine: permitted trust interactions, prohibited
trust interactions, certification implications" (commission §5 Q3,
L122–133). Acceptance criteria served: **AC-8-6-4** (boundary-preserving
trust interaction is demonstrated), **S-3** (trust interaction model
established). Common criteria served: C-2 (DP-6-2 consumed), C-3 (no
trust state persists), C-4 (no authority-granting semantics).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| DP-6-2 (a..e) | Layer-B-only with Layer-A absence confirmed (INV-8-29); zero trust storage on the record or any cache (INV-8-26); evaluation only at use, including at any boundary-crossing use point; zero propagation across boundaries — provenance and references only, never verdicts, grants, interpretations, acceptance decisions (INV-8-28; ADR-0157 D-5); failures classify through FR-CAN-1 with no new classes; malformed constructs FF-8 with boundary precedence; refusal FF-10 | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 DP-6-2 L104–113 |
| ADR-0157 D-3 (via :8:7 D-2) | Use Trust is the Layer-B gate; established through INV-2; local and sovereign; federation never evaluates, carries or harmonises Use Trust; outputs are "conditions, not records" | consumed via `ECOS-F-8-7-d2-trust-consumption-specification.md` §2, §4 |
| ADR-0157 D-5 | Verdicts, grants, interpretations, acceptance decisions MUST NOT travel as provenance; carried provenance is NOT trusted provenance — the floor establishes evaluability only | same, §2 (D-5 L339–353) |
| ADR-0157 D-6 | Favourable provenance never writes a trust outcome | consumed via :8:7 D-2 §2 |
| :8:7 D-2 (accepted) | Four-phase stateless Layer-B lifecycle (pre-use → resolution → at-use → post-use discard); obligations LB-1..LB-6; FF-10 refusal posture | `ECOS-F-8-7-d2-trust-consumption-specification.md` §4–§7 |
| :8:1 D-6 I-F | INV-8-26 (zero trust storage), INV-8-27 (evaluated only at use), INV-8-28 (zero propagation paths), INV-8-29 (no Layer-A surface) | `ECOS-F-8-1-d6-invariant-catalogue.md` L78–86 |
| :8:5 D-5 (accepted) | Replay re-evaluates Layer B at replay-time use points and never reuses verdicts; zero trust state across the replay run | `ECOS-F-8-5-d5-replay-trust-interaction-review.md` §4–§7 |

## 3. Layer-B-only posture at the boundary (DP-6-2-a confirmed)

The boundary demonstration confirms **Layer-A absence** on the
Understanding side: "No Layer-A surface is created by the class; Layer A
remains admission-side and absent from the record" (INV-8-29). Nothing
in the accepted estate (:8:2 discovery, :8:3 admission, :8:4 provenance,
:8:7 integration) introduced a Layer-A surface, and nothing in this work
unit's characterisation creates one. The artefact's sole trust
relationship — at either side of the boundary — is as the **evaluated
subject** of a Layer-B gate at a use point, never as a trust evaluator
and never as a trust carrier (:8:7 D-2 §3).

**Boundary determination:** trust never crosses the boundary in any
form. What crosses (permitted interactions IP-2..IP-4, D-2 §4) is
typed references and read-only provenance carriage. Trust exists only
as a live, local, INV-2-established condition inside a single use point
on whichever side evaluates — and it is discarded with that use point.

## 4. Permitted trust interactions (determined)

| ID | Interaction | Boundary-preserving basis | Consumed trace |
|---|---|---|---|
| **T-P1** | **Layer-B evaluation at an Understanding-side use point** — the artefact is the evaluated subject; resolution through the seam precedes evaluation; the verdict governs the use and is discarded | The consumed four-phase stateless lifecycle, unchanged at the boundary | :8:7 D-2 §4; INV-8-26/8-27 |
| **T-P2** | **Layer-B evaluation at a consuming (Engram-side) use point** — where Engram Construction (a separate stage, its own machinery) consumes the artefact, the consuming context evaluates its own use through its own Layer-B gate, locally, from its own D-3 inputs | Layer B is local and sovereign (ADR-0157 D-3); the artefact cannot self-evaluate, pre-evaluate or delegate evaluation (LB-4); the artefact confers no trust by being consumed (B-2) | DP-6-2-c; ADR-0157 D-3; :8:7 D-2 §5 LB-4 |
| **T-P3** | **Zero-state arrival**: the artefact arrives at any consuming context with zero trust state of any kind, on the record or any cache of it | INV-8-26; the artefact's carriage set is exactly PR-1..PR-6 with no trust element (INV-8-8/8-28) | DP-6-2-b; ADR-0157 D-5 |
| **T-P4** | **Replay-path evaluation**: Layer B re-evaluates at replay-time use points with verdicts discarded — never a replayed verdict, never a trust record, zero trust state across the replay run | INV-8-25/8-26/8-27; RP-5/RP-6; the replay posture consumed from :8:5 | DP-6-2-c; :8:5 D-5 §4 RT-1..RT-3 |

**Permitted-class property:** in every permitted interaction trust is
**evaluated locally at a use point and discarded**; the boundary itself
is trust-inert — no verdict, grant, interpretation or acceptance
decision exists on it, travels across it, or survives it.

## 5. Prohibited trust interactions (determined)

| ID | Interaction | Prohibiting rule | Failure realisation |
|---|---|---|---|
| **T-X1** | A trust verdict, grant, interpretation or acceptance decision **travelling across the boundary** — with the artefact, in its provenance, or into any Engram-side record via the crossing | INV-8-28; INV-8-8; ADR-0157 D-5 MUST-NOT-travel; DP-6-2-d | Typed invariant failure; no append path exists for such an element (CR-5 chain classes exclude it) |
| **T-X2** | **Trust deposition**: trust state written onto the artefact, any cache of it, or any Engram-side record as a result of the crossing | INV-8-26; DP-6-2-b | Typed invariant failure; the artefact's carriage set admits no trust field |
| **T-X3** | **Mis-timed evaluation**: trust evaluated at production, admission, carriage, resolution, at the crossing itself, or anywhere other than a use point on the evaluating side | INV-8-27; DP-6-2-c; :8:7 D-2 §4.1 timing constraints | Typed behavioural invariant failure; the evaluation is void, the use fails closed |
| **T-X4** | **Layer-A surface creation**: any Layer-A trust surface on the artefact or introduced by the crossing | INV-8-29; DP-6-2-a; ECOS-CON-TRUST-01 §3 | Typed structural failure; conformant-by-absence posture breached |
| **T-X5** | **Provenance-to-trust write**: favourable provenance at the boundary written into a trust outcome | ADR-0157 D-6; INV-8-8 | Typed invariant failure; carried ≠ trusted holds at every boundary (DP-6-3-d) |
| **T-X6** | **Federation harmonisation**: Use Trust evaluated, carried or harmonised across domains at the boundary | ADR-0157 D-3 ("local, sovereign"); DP-6-2-c | No such path exists; an attempted path is a prohibited propagation channel (INV-8-28) |
| **T-X7** | **Verdict reuse**: a cached verdict from any prior use point (Understanding-side or replay-side) substituted for evaluation at a consuming-side use point | INV-8-27; RP-6; :8:5 D-5 §4 RT-2 | The verdict does not exist (post-use discard); an attempt is trust-evaluation divergence (:8:5 D-6 FM-4 pattern), typed, fail-closed |

**Prohibited-class property:** every prohibited interaction requires
either a trust element that structurally cannot exist on the artefact,
an evaluation timing the lifecycle forbids, or a channel the invariant
set closes — each fails typed and fail-closed, with no new failure
class created (DP-6-2-e; D-6 of this work unit).

## 6. Certification implications (determined)

| # | Implication | Basis |
|---|---|---|
| TC-1 | Boundary trust evidence must witness **Layer-A absence** (INV-8-29) and **zero trust storage** (INV-8-26) across every demonstrated boundary interaction | DP-6-2-a/b; DP-6-5 B-4 row |
| TC-2 | Evidence must witness **evaluation-only-at-use** on both sides of any demonstrated crossing, with each verdict discarded (nothing cached, persisted, carried or propagated) | DP-6-2-c/d; INV-8-27/8-28 |
| TC-3 | Failure-path evidence must show boundary trust failures as typed FF-10 (refusal) / FF-9 (unanswerable provenance as cause) / FF-8 (malformed boundary construct, with boundary precedence) conditions — classified through FR-CAN-1, **no new classes** | DP-6-2-e; ADR-0157 D-8 L432–445 |
| TC-4 | Zero trust content in any boundary evidence record; favourable provenance never justifies a trust posture in evidence | INV-8-8/8-26; ADR-0157 D-6 (consumed via :8:5 D-7 §4 item 5 posture) |
| TC-5 | M6-8 continuity: the boundary trust corpus is additional evidence of the same Layer-B-only posture :8:7 specified and :8:5 demonstrated on the replay path — it alters no trust doctrine | :8:7 D-2; :8:5 D-5; DP-6-5 B-4 row |
| TC-6 | Replay evidence must not be construed as boundary trust evidence, and conversely; the corpora are distinct obligations assembled separately by :8:8 | :8:5 D-7 §6 (interface discipline, consumed) |

## 7. Worked boundary trust scenarios

| # | Scenario | Determination |
|---|---|---|
| BT-1 | Engram Construction (as consuming machinery) reads an admitted artefact; its context evaluates its own use via Layer B and proceeds | T-P2/T-P3: evaluation local to the consuming use point; verdict discarded; the artefact unchanged, carrying zero trust state throughout (B-2 intact) |
| BT-2 | A consuming context treats the artefact's complete, answerable provenance as justifying use without evaluating | **T-X5/T-X7 class**: carried ≠ trusted (ADR-0157 D-5 Sufficiency Clarification); refusal required — a use without evaluation is a mis-timed/absent evaluation (T-X3), fail closed |
| BT-3 | A boundary-crossing record is drafted carrying the original run's favourable trust posture | **T-X1**: no such posture was ever recorded (verdicts are conditions-not-records, :8:7 D-2 §4); favourable provenance never writes a trust outcome (ADR-0157 D-6); typed failure |
| BT-4 | Layer B refuses at a consuming-side use point over an artefact with complete carriage | Consistent: carriage establishes evaluability only; **FF-10**, typed, loud, discarded with the use point (T-P4 posture; LB-5) |
| BT-5 | A replayed artefact is offered directly to Engram Construction as if replay "endorsed" it | **IX-3/T-X5 class**: replay produces no governance effect and confers nothing (INV-8-25); the artefact confers no authority on consumption (B-2); the consuming context must evaluate its own use (T-P2) |

## 8. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-4 Boundary-preserving trust interaction is demonstrated | **PASS** (specification grade; behavioural witnesses are :8:8/:8:V-01 obligations, D-7) | §3 (Layer-A absence confirmed), §4 (T-P1..T-P4), §7 (worked scenarios) |
| S-3 Trust interaction model established | **PASS** | §3–§7 (posture, permitted, prohibited, certification implications, scenarios) |
| C-2 DP-6-2 consumed without reinterpretation | **PASS** | §2–§5 — conditions a..e applied verbatim |
| C-3 No trust state persists | **PASS** | §3, §4, §5 T-X1/T-X2 — zero storage, zero carriage, zero survival |
| C-5 Fail-closed posture maintained | **PASS** | §5 (typed failure realisations), §6 TC-3 (no new classes) |

*End of D-3.*
