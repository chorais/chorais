# ECOS-F:8:7 — D-4 Integrated Failure Model

> Work unit: **ECOS-F:8:7** — Registry Seam Resolution & Trust Consumption.
> Commission: **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-7-commission-authority-act.md`). Date: 2026-11-27.
>
> **INTEGRATION RECORD — SPECIFICATION ONLY.** This deliverable composes
> the failure models of the accepted Consumption Wave with the seam and
> trust layers into a single integrated failure model. It implements no
> code, creates no discovery, execution, Engram or replay runtime or
> capability, persists no trust state, amends no doctrine, and alters no
> ADR-0152 or ADR-0157 semantics (commission §6). It creates **no new
> failure classes** (ADR-0157 D-8; ADR-0152 D-H): every classification
> below is consumed from FR-CAN-1 through the certified estate. Semantic-
> only specification: no serialisation format is adopted (ADR-0157 D-11;
> routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q4** — "How is fail-closed behaviour preserved across: discovery,
admission, provenance, seam resolution, trust consumption?" (commission
§4, L113–121). Acceptance criteria served: **AC-8-7-9** (five layers
compose without contradiction), **AC-8-7-11** (no accepted Consumption
Wave result is invalidated), **C-5** (all fail-closed guarantees remain
demonstrably intact). Serves commission §5 D-4 (L163–172): FF-4, FF-9,
admission failures, resolution failures.

## 2. Composition law (consumed, unchanged)

Two consumed precedence rules compose the five layers into one model
without contradiction:

1. **Ownership precedence** (ADR-0157 D-8, L446–451): failures are owned
   in the order **Discovery → Resolution → Trust → Compatibility**,
   classified at the **earliest applicable layer**, and the same
   condition is **classified exactly once**. All remain Typed, Fail
   Closed, Conditions-Not-Records (OC-01B, CON-5).
2. **Addressability precedence** (ADR-0152 D-H, L550–555): visibility-
   stage failures classify FF-1; authority-evaluation-stage failures
   classify FF-3/FF-7/FF-8 per the boundary-violation rule;
   identity/lookup-stage failures classify FF-4. "FF-2 applies upstream
   of locator construction (discovery stage); FF-5, FF-6, FF-9 and FF-10
   are downstream of addressability and unchanged."

Consequence: a condition that could be observed at two layers is
classified at the earliest layer that owns it, exactly once, and
downstream layers never reclassify, absorb or mask it. This is the
mechanism by which the five layers compose without contradiction
(AC-8-7-9) and by which no accepted layer's failure model is invalidated
(AC-8-7-11).

## 3. The integrated failure table (five layers)

| Layer (order of ownership) | Consumed failure model | Classes | Fail-closed posture | Trace |
|---|---|---|---|---|
| **1. Discovery** (:8:2) | Candidate-set-only consumption; visibility precedes resolution | **FF-1** advertisement failure (precedes resolution — "a declaration that cannot be made visible in a required context never reaches locator construction"); **FF-2** discovery-stage failure (upstream of locator construction) | No candidate → no resolution attempt; prohibition-verified posture (V-1..V-11, :8:2 D-4) | ADR-0152 D-H L544–547, L553–554; :8:2 D-1..D-5 |
| **2. Admission** (:8:3) | Five-stage pipeline with obligations V-1..V-9; failures F-1..F-12 | Admission-stage conditions per the :8:3 catalogue, incl. malformed carriage constructs (**FF-8** precedence — "boundary-construct failure precedes boundary evaluation") | Unadmitted → never reaches carriage, resolution or use; no partial admission | :8:3 D-4 F-1..F-12; ADR-0157 D-8 L432–437 |
| **3. Provenance** (:8:4) | PR-1..PR-6 carriage; CR-5 append-only; read-only consumption | **FF-9** — "required provenance unavailable or cannot be evaluated (including any unanswerable carriage-floor element per D-5)" | Unanswerable element → evaluability fails at evaluation; never a silent pass; chain never rewritten to repair | ADR-0157 D-8 L438–440; D-5 L345–353; :8:4 D-4 |
| **4. Seam resolution** (:8:1 D-5; certified estate) | Three-mode arbitration under RG-1 at the pinned revision | **FF-4** — the only reachable resolution class (`seam.go` L108–113); E-classified grammar refusals for designations the grammar does not admit; FF-3 unreachable (construction refusal on revision drift, `seam.go` L190–193) | No silent fallback: "the seam never re-resolves to a different identity and never synthesises an outcome" (`register.yaml` L465–468) | ADR-0152 D-H L516–534; `register.yaml` L441–451; D-REAL-LAT-13 §6 |
| **5. Trust consumption** (D-2 of this work unit) | Layer-B gate, INV-2-established, stateless lifecycle | **FF-10** — "trust evaluation returns refusal" (D-8 L443); **FF-9** as cause (unanswerable provenance); **FF-3** as cause (authority origin cannot be established / claims contradict, L441–442); **FF-8** as cause (malformed boundary construct, L432–437) | Refusal is typed, loud, a condition-not-record; no degraded use, no fallback input set | ADR-0157 D-3 L266–285; D-8; D-2 §7 |

**No new classes.** The integrated model's class set is exactly the union
of the consumed layer sets — {FF-1, FF-2, FF-3, FF-4, FF-5, FF-6, FF-7,
FF-8, FF-9, FF-10} as owned per the precedence rules, plus E-classified
addressability grammar refusals, which "keep their E-* classification
unchanged" (`register.yaml` L449–451). No class is created, merged,
renamed or re-scoped by this integration (ADR-0157 D-8 L428–430; ADR-0152
D-H L512–514).

## 4. Cross-layer worked examples (composition without contradiction)

| # | Scenario | Layer-by-layer classification | Composition determination |
|---|---|---|---|
| W-1 | An artefact reference designates a class identity that was valid when carried but is absent at the pinned revision at use-time (stale/dangling reference) | Admission (:8:3 V-3) checks well-formedness only → **passes admission**; discovery stage never re-entered; at use, the seam consults the pinned revision → **FF-4** (`FailureUnresolved`, `seam.go` L101–105) | Classified **exactly once, at the earliest applicable layer that can observe it** (resolution). Admission was correct to pass it: V-3 never promised future resolvability (:8:1 D-5 §3 — "stale/dangling references fail loudly and typed at use ... no proactive repair exists"). No layer reclassifies the FF-4; trust is never reached |
| W-2 | A carriage-floor element's question is unanswerable at a use point | Admission validated carriage structure (F-1..F-12 scope); provenance carriage delivered the element (PR complete *as carried*); at Layer-B evaluation the element **cannot be evaluated** → **FF-9** | Owned by the **trust** layer at evaluation time (D-8 L438–440). The provenance layer's carriage guarantee (completeness as carried) and the trust layer's evaluability requirement (answerability at use) are different obligations, both intact: the chain was complete; evaluation still fails closed |
| W-3 | `plugins://` designation at a use point | Grammar admits the form (reserved mode); seam consults the designated authority → "none-realised-locally" → **FF-4** (`FailureNoAuthority`, `seam.go` L97–100; `register.yaml` L434–440) | Loud, typed, FF-classified; no fallback route exists; Layer B never evaluates |
| W-4 | A malformed carriage construct reaches an evaluation that depends on it | **FF-8**, with boundary-construct precedence: "a malformed federation boundary invalidates every downstream evaluation that depends upon it" (D-8 L432–437) | Earliest-applicable-layer classification prevents any downstream layer from producing a verdict on a broken construct; exactly-once holds |
| W-5 | Register source presented at a revision other than 14 | **Construction refusal** — not a resolution failure, not FF-3 at runtime (`seam.go` L54–57, L190–193) | The FF-3 condition is structurally converted into a fail-closed construction refusal (consumed; `register.yaml` L442–448); the resolution layer's class set stays `[FF-4]` |
| W-6 | Layer B returns Exercise Refused on a fully resolved, fully answerable use point | **FF-10** (D-8 L443); condition surfaced and discarded (D-2 §4) | The refusal does not propagate, persist or downgrade; the next use re-evaluates from scratch |

In every scenario the outcome is **typed, loud, fail-closed, and recorded
nowhere** — the integrated Conditions-Not-Records posture (OC-01B/CON-5,
D-8 L445).

## 5. Fail-closed guarantees intact (C-5)

| Guarantee | Where consumed | Integration effect |
|---|---|---|
| Discovery: candidate sets only; no discovery expression persisted | :8:2 D-4 V-1..V-11; INV-8-19 | Unchanged; resolution adds no discovery form |
| Admission: unadmitted never proceeds | :8:3 D-1..D-5 (V-1..V-9, F-1..F-12) | Unchanged; resolution/trust occur strictly downstream of admission |
| Provenance: unanswerable element fails at evaluation | :8:4 D-4 FF-9 model; ADR-0157 D-5 | Unchanged; D-2 consumes FF-9 as the cause class, never a pass |
| Resolution: FF-4-only, no fallback, no synthesis | `seam.go` L108–113; `register.yaml` L441–468 | Consumed verbatim; W-1/W-3/W-5 |
| Trust: refusal is fail-closed and stateless | ADR-0157 D-3/D-8; D-2 §4, §7 | Consumed verbatim; W-6 |
| Structural: ambiguity cannot resolve | `seam.go` L88–91; ADR-0152 D-H L531–534 | Consumed verbatim; D-1 §6 |
| Structural: FF-3 unreachable at resolution | `seam.go` L108–113, L190–193 | Consumed verbatim; W-5 |

**C-5: PASS** (specification grade). Behavioural demonstration of the
integrated posture belongs to **:8:5/:8:6/:8:8 scope** and is recorded as
an obligation (D-6 DP-5-4, DP-6-5), not claimed here.

## 6. No Consumption Wave result invalidated (AC-8-7-11)

Each accepted layer's failure model is consumed in full and extended only
by composition:

| Accepted output | Disposition |
|---|---|
| :8:2 CS-1..CS-10, P-1..P-6, S-1..S-7, CCC-8-2 | Consumed unchanged; discovery layer of the integrated model (§3 row 1) |
| :8:3 V-1..V-9, CR-9 Δ1..Δ8, F-1..F-12 | Consumed unchanged; admission layer (§3 row 2); F-1..F-12 keep their :8:3 classifications |
| :8:4 PR-1..PR-6, CR-5, FF-9 model, separation review | Consumed unchanged; provenance layer (§3 row 3); this work unit's D-3 extends the :8:4 separation review without amending it |

No accepted result is redefined, reclassified or weakened. **AC-8-7-11:
PASS** (specification grade).

## 7. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-7-9 Discovery, Admission, Provenance, Resolution and Trust compose without contradiction | PASS (specification) | §2 composition law; §3 table; §4 worked examples — one precedence, exactly-once, no reclassification |
| AC-8-7-11 No accepted Consumption Wave result is invalidated | PASS (specification) | §6 |
| C-5 All fail-closed guarantees remain demonstrably intact | PASS (specification; demonstration = :8:5/:8:6/:8:8 obligation) | §5 |

*End of D-4.*
