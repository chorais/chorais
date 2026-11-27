# ECOS-F:8:4 — D-4 FF-9 Failure Model

> Work unit: **ECOS-F:8:4** — Provenance Carriage.
> Commission: **AUTHORITY-ECOS-F-8-4-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-4-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION / SPECIFICATION RECORD.** This deliverable establishes
> **FF-9** unanswerable-provenance behaviour for the Understanding
> Artefact (commission §2/D-4): required provenance element
> unanswerable → typed failure, fail closed, nothing persists. It
> implements no code, creates no trust records, amends no doctrine, and
> introduces no new failure classes (ADR-0157 D-8).

---

## 1. FF-9 as consumed

```text
FF-9    required provenance unavailable or cannot be evaluated
        (including any unanswerable carriage-floor element per D-5)
```
— ADR-0157 D-8, `docs/adr/ADR-0157-registry-trust-and-provenance-model.md`
L437–440; carriage floor condition: "Where the floor cannot be met, the
condition is FF-9 — Typed Failure, Fail Closed" (D-5 L329–331). All
trust/provenance failures remain Typed, Fail Closed, Conditions-Not-
Records, classified into the canonical registry FR-CAN-1 with **no new
classes** (D-8 L445–451). The class inherits this classification exactly;
failure ownership follows the ADR-0153 precedence — Discovery →
Resolution → Trust → Compatibility — classified at the earliest
applicable layer, each condition classified exactly once.

## 2. Element-level failure conditions

A required element is unanswerable when its question cannot be answered
from the record's declared surfaces as received
(`register.yaml` `provenance_chain` `carriage_model` `must_answer`
L234–240). Per-element behaviour:

| Element unanswerable | Behaviour | Class | Trace |
|---|---|---|---|
| PR-1 Authority Origin not establishable, or authority claims contradict | **FF-3** — Authority Rejected posture; fail closed, nothing persists | FF-3 | ADR-0157 D-8 L440–442; `register.yaml` must_answer note (FF-3 where the element is Authority Origin) L234–240 |
| PR-2 Authority Domain not answerable | **FF-9** — typed failure, fail closed; nothing persists | FF-9 | ADR-0157 D-5/D-8; INV-8-9 |
| PR-3 Lineage partial or absent where the floor demands it | **FF-9**; the historical "partial lineage is valid" principle **never lowers the carriage floor** | FF-9 | :8:0 D-2 #17; INV-8-9; :8:1 D-3 §4 |
| PR-4 Evidence unanswerable (e.g. zero source references) | **FF-9**; a record with zero source references is inadmissible (nothing describes nothing) | FF-9 | INV-8-9; V-7 (:8:1 D-4 §3); :8:1 D-2 §R-C1 |
| PR-5 Delegation unanswerable (no authority posture declared) | **FF-9**; direct authority is a valid answer — the element asks the question, it does not require a delegation chain | FF-9 | `register.yaml` PR-5 surface_note L290–294; INV-8-9 |
| PR-6 Integrity Context unanswerable (production/input digests absent or unverifiable) | **FF-9**; no mechanism substitution is offered (change-detectability is a requirement, not a mechanism) | FF-9 | V-9 (:8:1 D-4 §3); ADR-0157 D-4/D-11 |

## 3. Failure by lifecycle point

| Point | Condition | Behaviour |
|---|---|---|
| Production | An element cannot be produced (e.g. an unpinable replay-required input) | The candidate is not produced for admission; typed failure; nothing persists (R-6; INV-8-23) |
| Validate (admission) | Floor incomplete or unanswerable (V-2) | **FF-9 at the earliest failing stage**; the denial persists nothing (INV-8-12/8-13; :8:1 D-4 §5) |
| Arbitrate | N/A — conformant-by-absence; no provenance evaluation occurs here | :8:1 D-4 §2 |
| Coerce | Absence-guarantee or digest verification failure | Typed failure; nothing persists (V-5/V-8/V-9) |
| Replay | A replay-required input cannot be pinned | Replay fails closed, typed; **no approximation, no substitution** (R-6; INV-8-23; :8:1 D-3 §4) |
| Use | A carried element is unreadable/corrupt in the received form | Fail closed at the consuming side's evaluation; the chain itself was never mutated (INV-8-10) |
| Extension time | An attempted chain extension is unanswerable or carries prohibited content | Extension rejected, typed (INV-8-7/8-8; D-3 S-10) |

## 4. Fail-closed properties (C-4)

- **Provenance requirements are never optional.** The floor is a
  MUST-answer condition on every durable record at every stage
  (ADR-0157 D-5); there is no flag, mode, configuration or authority
  waiver that lowers it.
- **Nothing persists on failure.** A failed candidate leaves no record,
  no chain fragment, no cache entry (INV-8-13; ADR-0154 fail-closed).
- **No partial-lineage exceptions.** Partial lineage never lowers the
  floor (:8:0 D-2 #17; INV-8-9); "partial lineage is valid" governs
  historical interpretation only, never carriage.
- **No ambiguity default open.** Where answerability is unclear, the
  element is unanswerable — fail closed.
- **No approximation or substitution.** Replay never substitutes inputs;
  integrity context never adopts a mechanism to satisfy itself
  (R-6; ADR-0157 D-11).
- **No new failure classes.** All classification is into FR-CAN-1
  (FF-3/FF-9 here); nothing in this model widens or redefines the
  canonical registry (ADR-0157 D-8; ADR-0152 D-H posture).

## 5. Certification contact (C-5)

| Claim | Contact |
|---|---|
| **M6-4** | §2/§3 — FF-9 is the failure half of the M6-4 provenance claim (floor + failure behaviour) |
| **M6-8** | Failure outputs are conditions-not-records; a FF-9 denial creates no trust or provenance residue (ADR-0157 D-8 CON-5 posture) |
| **CP4-C3** | Trust consumption floor unchanged — failure classification never becomes trust evaluation |
| **CP4-C6** | §3 Replay/Use rows — failure behaviour is provider-independent and restart-stable |

*End of D-4.*
