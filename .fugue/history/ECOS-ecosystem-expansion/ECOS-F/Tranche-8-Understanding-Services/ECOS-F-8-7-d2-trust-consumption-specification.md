# ECOS-F:8:7 — D-2 Trust Consumption Specification

> Work unit: **ECOS-F:8:7** — Registry Seam Resolution & Trust Consumption.
> Commission: **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-7-commission-authority-act.md`). Date: 2026-11-27.
>
> **INTEGRATION RECORD — SPECIFICATION ONLY.** This deliverable integrates
> Layer-B trust consumption into the approved Understanding Artefact
> posture. It implements no code, creates no discovery, execution, Engram
> or replay runtime or capability, persists no trust state, propagates no
> trust outcome, amends no doctrine, and alters no ADR-0157 trust
> semantics (commission §6). Layer B is consumed exactly as adopted
> (ADR-0157 D-3); nothing is added to, or subtracted from, the trust
> model. Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q2** — "How does Layer-B trust evaluation occur at use-time?"
(commission §4, L105–107). Sub-questions from commission §5 D-2 (L147–156):
evaluation timing, Layer-B obligations, prohibition verification,
consumption lifecycle. Acceptance criteria served: **AC-8-7-5..AC-8-7-8**
(commission §7, L275–290) and AC-8-7-9 (composition, jointly with D-4).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| ADR-0157 D-3 | Use Trust is the Layer B gate — purpose "May This Capability Be Used?"; inputs Current Context, Policy, Access, Compatibility, Authority Trust; established through INV-2; output Exercise Permitted or Exercise Refused; "Use Trust is local, sovereign and independent of federation arrangements"; "Use Trust outputs are conditions, not records" | `docs/adr/ADR-0157-registry-trust-and-provenance-model.md` D-3 L266–285 |
| ADR-0157 D-2 | Authority Trust is an *input* to Layer B evaluation, evaluated under the authority-trust model; never carried as a verdict | same, D-2 L245–265 |
| ADR-0157 D-5 | "trust verdicts, authority grants, interpretations or acceptance decisions MUST NOT travel as provenance"; "Carried provenance is NOT trusted provenance ... the carriage floor establishes EVALUABILITY ... may satisfy the complete carriage floor and still result in Authority Rejected" | same, D-5 L339–353 |
| ADR-0157 D-8 | Trust failure classes FF-8/FF-9/FF-3/FF-10 through FR-CAN-1; NO NEW CLASSES; ownership precedence Discovery → Resolution → Trust → Compatibility; classified at the earliest applicable layer, exactly once | same, D-8 L425–452 |
| ADR-0157 D-11 | No serialisation/envelope/transport format selected; requirement-form only | same, D-11 L515–538 |
| AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01 | Layer-B-only trust determination for the class; AN-2 bar (AC-08-2/ADR-C11 territory excluded) | `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` (AD-2..AD-10) |
| ECOS-CON-TRUST-01 | Consumption rule: trust consumed at use; no trust metadata on ECOS artefact classes | `ECOS-F/POST-7-RESTART/ECOS-CON-TRUST-01.md` §3, §5 |
| :8:1 D-6 I-F | INV-8-26 (zero trust storage), INV-8-27 (evaluated only at use), INV-8-28 (zero propagation paths), INV-8-29 (no Layer-A surface) | `ECOS-F-8-1-d6-invariant-catalogue.md` L80–86 |

## 3. Layer-B-only posture (AD-2/AD-6 consumed)

The class realises **Layer B only**. Layer A remains an admission-side
concern and is absent from the artefact:

> **INV-8-29**: "No Layer-A surface is created by the class; Layer A
> remains admission-side and absent from the record" — :8:1 D-6 I-F.

Integration determination: nothing in the Consumption Wave introduces a
Layer-A surface. :8:3 admission integration validated admission-side
obligations only; :8:4 provenance carriage carried no trust elements
(D-3 of this work unit). The artefact's sole trust relationship is as the
**evaluated subject** of a Layer-B gate at use-time — never as a trust
evaluator, never as a trust carrier.

## 4. Evaluation timing and the consumption lifecycle (Q2 — "evaluation timing", "consumption lifecycle")

Layer-B evaluation occurs **exclusively at use**. The lifecycle has four
phases; each is specified as consumed behaviour, with no trust state
created, held or surviving at any phase boundary:

| Phase | State at phase entry | What happens | State at phase exit |
|---|---|---|---|
| **Pre-use** | Artefact admitted (:8:3 V-1..V-9 complete), provenance chain complete and answerable (PR-1..PR-6, :8:4), references deterministic-in-intent (INV-8-20) | A use point arises in a consuming context; **zero trust state exists** anywhere in the stack — artefact, consuming context or machinery | Unchanged: no trust value exists |
| **Resolution (pre-condition of evaluation)** | Deterministic reference pending | Reference resolves through the Registry Seam (D-1 §4). The seam outcome is a condition that "grants no authority, no capability and no trust" (`register.yaml` L457–460; L406–411) | Resolution condition available locally; no trust state created |
| **At-use (evaluation)** | Local use context established; all five D-3 inputs locally available | **Layer B evaluates locally from its D-3 inputs** — Current Context, Policy, Access, Compatibility, Authority Trust (ADR-0157 D-3 L273–277). Authority Trust is itself evaluated at this point under D-2, from locally available authority evidence — never from a carried verdict | Verdict: Exercise Permitted or Exercise Refused — "conditions, not records" (D-3 L283–284) |
| **Post-use** | Verdict held only as a live local condition | The verdict governs the use (exercised or refused, fail-closed). It is **discarded**: never cached, never persisted, never written into the artefact, never written into provenance, never propagated across any boundary | **No trust state survives evaluation** (AC-8-7-8) |

The load-bearing integration determination: **the entire trust lifecycle is
stateless.** Evaluation is a function of (use context, D-3 inputs) →
condition, computed fresh at every use point. Because no verdict survives
a use point, the next use point re-evaluates from scratch — which is
exactly the consumed TR-3 posture: "trust is evaluated, not propagated"
(ADR-0157 D-5 L352–353).

### 4.1 Evaluation timing constraints

| Constraint | Consumed basis |
|---|---|
| Never before use (never at production, admission or carriage) | INV-8-27: "evaluated only at use ... never before, never at production, never cached" (:8:1 D-6 I-F); :8:3 admission validated admission obligations, not trust |
| Never at resolution | The seam outcome grants no trust (`register.yaml` L406–411, L457–460); resolution is an input-completing step, not an evaluation |
| Never at replay except at replay-time use points | INV-8-25 (replay produces no governance effect); DP-5-3 in D-6 of this work unit |
| Never across domains (federation never evaluates, carries or harmonises Use Trust) | ADR-0157 D-3 L279–282 |
| Every use point re-evaluates | Stateless lifecycle (§4); INV-8-26 zero trust storage |

## 5. Layer-B obligations (Q2 — "Layer-B obligations")

The obligations Layer B imposes on the integrated artefact posture, each
consumed and unchanged:

| # | Obligation | Consumed basis |
|---|---|---|
| LB-1 | The artefact presents itself for evaluation with **complete, answerable provenance** (PR-1..PR-6): every carriage-floor element's question must be answerable at the receiving domain | ADR-0157 D-5 floor (L319–343); :8:4 PR-1..PR-6 carriage |
| LB-2 | The artefact carries **no trust element of any kind** that could substitute for evaluation: zero trust fields, metadata, verdicts, postures (INV-8-26) | :8:1 D-6 I-F |
| LB-3 | The artefact contributes **Authority Trust evidence only as carriage**, never as verdict: authority claims travel as provenance elements; their verification is a local evaluation act | ADR-0157 D-2 (input) + D-5 MUST-NOT-travel (L339–343) |
| LB-4 | Evaluation is **INV-2-established** and local: the consuming context owns the gate; the artefact cannot self-evaluate, pre-evaluate or delegate evaluation | ADR-0157 D-3 L276–277 ("Established through: INV-2") |
| LB-5 | On refusal, behaviour is **fail-closed, typed, FF-10-classified** — the refusal is a condition, surfaced loudly, never converted into a weaker outcome, a retry path or a record | ADR-0157 D-8 (FF-10, L443); OC-01B/CON-5 (D-8 L445) |
| LB-6 | On unanswerable provenance at evaluation, the condition is **FF-9** — required provenance unavailable or cannot be evaluated — never a silent pass | ADR-0157 D-8 (FF-9, L438–440); :8:4 D-4 |

## 6. Prohibition verification (Q2 — commission §5 D-2)

| Prohibition | Invariant / criterion | Verification against the integrated posture | Disposition |
|---|---|---|---|
| No trust state persists | INV-8-26; AC-8-7-8; C-3 | §4 lifecycle: verdict exists only as a live condition inside a single use point; artefact carries zero trust fields (:8:1 D-1 record structure); seam persists nothing (`seam.go` L139–143) | PASS (specification) |
| No trust value travels with the artefact | INV-8-28; AC-8-7-6 | The artefact's carriage set is exactly PR-1..PR-6 (:8:4); ADR-0157 D-5 MUST-NOT-travel excludes verdicts/grants/interpretations/decisions from that set; nothing else is carried | PASS (specification) |
| No trust value enters provenance | INV-8-28; AC-8-7-7; CR-5 | Provenance chains extend only (CR-5) with provenance-class elements; a trust verdict is not a provenance element class (D-5 L339–343); no append path exists for one | PASS (specification) |
| No trust value survives evaluation | AC-8-7-8 | Post-use phase discards the condition (§4); no cache, no store, no return channel | PASS (specification) |
| Evaluation only at use | INV-8-27; AC-8-7-5 | §4.1 timing table: no evaluation exists at production, admission, carriage, resolution or replay-except-use | PASS (specification) |
| No Layer-A surface on the artefact | INV-8-29 | §3 — admission-side Layer A absent from the record | PASS (specification) |

## 7. FF-10 refusal posture and the fail-closed floor

Where Layer B returns Exercise Refused:

- The refusal is **typed and loud** — FF-10, "trust evaluation returns
  refusal" (ADR-0157 D-8 L443), classified through FR-CAN-1 with no new
  classes (L428–430).
- The refusal is a **condition, not a record** (D-3 L283–284): it is
  surfaced to the use point and discarded with it.
- There is **no fallback**: no degraded use, no partial exercise, no
  re-evaluation against a softer input set. This preserves the tranche's
  fail-closed posture (C-5) at the trust layer exactly as :8:3/:8:4
  preserved it at the admission and provenance layers.
- Where the *cause* of refusal is unanswerable provenance, the condition
  classifies **FF-9** at the trust layer (LB-6); ownership precedence
  (Discovery → Resolution → Trust → Compatibility) and
  earliest-applicable-layer classification apply (D-8 L446–451; D-4 of
  this work unit composes the full model).

## 8. Interaction with resolution (integration seam)

Resolution and trust compose in a strict order with a one-way condition
flow and zero state flow:

```
deterministic reference (INV-8-20)
        │  at use point
        ▼
Registry Seam resolution (D-1 §4)  ──►  resolution condition (no trust content)
        │
        ▼
Layer B evaluation (D-3 inputs, local) ──► Exercise Permitted / Refused (condition)
        │
        ▼
use governed ──► condition discarded (no state survives)
```

The seam outcome is an input to the evaluation context; it is not itself a
trust verdict and cannot short-circuit Layer B ("resolution ... never
grants authority, capability or trust", `register.yaml` L457–460). Failure
at resolution (FF-4) means Layer B is never reached: the use point fails
closed at the earliest applicable layer (ADR-0157 D-8 L446–451; ADR-0152
D-H precedence summary L550–555).

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-7-5 Layer-B evaluation occurs exclusively at use | PASS (specification) | §4, §4.1, §6 row 6 — INV-8-27; ADR-0157 D-3 |
| AC-8-7-6 No trust value travels with the artefact | PASS (specification) | §6 — INV-8-28; ADR-0157 D-5 L339–343 |
| AC-8-7-7 No trust value enters provenance | PASS (specification) | §6 — CR-5 extension-only chains; D-5 exclusion classes |
| AC-8-7-8 No trust value survives evaluation | PASS (specification) | §4 post-use phase; INV-8-26; C-3 |
| AC-8-7-9 (trust half) — composes without contradiction | PASS (specification) | §8 — one-way condition flow, zero state flow |

Behavioural demonstration of the lifecycle (verdicts observed and
discarded at real use points) belongs to **:8:5/:8:6/:8:8 scope** and is
recorded as an obligation, not claimed here (D-6 DP-5-3, DP-6-2).

*End of D-2.*
