# AC-D6 — WS-E Scope Impact Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) — impact of AC-D1..D5 on the WS-E-SR scope recommendation -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** AC-D1..D5; WS-E-SR-D1..D8 (`../WS-E-SR/`)

---

## 1. Net effect on the WS-E-SR recommendation

The scope review's **architecture survives; its universality claim does not.** The SR recommendation ("YES — WS-E is an Evolution Engine") remains valid **for the knowledge-evolution branch**, which is where WS-E's commission (Engram Maturity · Derived Assertions · Re-Evaluation · Confidence-Aware Retrieval · Interpretive Discovery) actually lives. The amendments below re-scope the behavioural *plane* that branch runs on.

No WS-E-SR deliverable is invalidated. Six require amendment; the remaining two stand as written.

## 2. Amendment register

| SR artefact | Impact | Amendment (RECOMMENDED) |
|---|---|---|
| **D1 Signal Family Inventory** | Extended | Derivation authority gains a fifth dimension: families govern **outcome spaces** (Permitted/Required/Prohibited per AC-D3 §2). Inventory text otherwise stands. |
| **D2 Behaviour Flow Matrix** | Amended | Preamble reworded: flows instantiate the **universal law** `Stimulus → Signal → Handler → Outcome`, with the evolution branch as the specialised pathway. BF-9's "None" consequence is confirmed correct and becomes the exemplar, not the exception. CX-8 (dead-letter) added as a flow. |
| **D3 Signal Type Catalogue** | Minor | Each type's "Expected behaviour" cell gains its outcome class per its family matrix. No type added or removed. |
| **D4 Handler Signature Catalogue** | Amended | HR-1 retitled (recorded, classified outcome); HR-3 rewritten per AC-D4 §3.2; HR-8 (escalation discipline) added; `DEAD-LETTER` handler added to the production set (operational Router). |
| **D5 Evolution Ownership Matrix** | Unchanged | Concerns remain doctrine-owned; the matrix already described hybrid governance-driven execution — the challenge confirms candidacy/decision/execution as the *specialised branch*. |
| **D6 Replay & Audit Requirements** | Strengthened | Terminal outcomes (Observational/Operational) are explicitly within replay/audit/explain scope; RA-5 (Runtime) and RA-8 (Replay) gain the dead-letter ledger and outcome-class recording requirements. |
| **D7 Recommended Scope** | Amended | See §3. |
| **D8 Recommended Roadmap** | Amended | See §4. |

## 3. Scope changes (D7)

**Added to Core WS-E:**

1. **Outcome classification formalisation** — the four classes + Recording/Closure invariants (AC-D5 §2) adopted into the WS-E-1 governing model.
2. **Family outcome matrices** — Permitted/Required/Prohibited per family (AC-D3 §2) as part of the family-conformance check.
3. **`DEAD-LETTER` handler** — operational ledger for `DISPATCH_UNROUTED`/typed failures, formalising the realised closed outcome space (CX-8). Small, but it is the estate's dead-letter surface and belongs in the production set.

**Added to Future Concern:**

4. **Security monitoring / security watches** — corpus SILENT; no ratified security surface exists in F:15 (CX-11). If the Authority ever commissions one, it classifies Observational/Operational with prohibited knowledge-plane effects — but commissioning it is outside this review.
5. **Alerting surface** — the *outcome* class exists (Operational), but a dedicated alerting delivery surface is corpus SILENT; alert delivery remains a WS-F consumer concern until commissioned.

**Unchanged:** all nine original Core items (handlers, candidate machinery, RS-16 decision surfaces, replay execution, T-2 retrieval, audit trail, etc.); WS-F/WS-S consumer postures; the prohibited-scope list (reaffirmed and sharpened).

## 4. Roadmap changes (D8)

- **WS-E-1** gains: outcome-classification adoption + family outcome matrices in the conformance check.
- **WS-E-2** gains: `DEAD-LETTER` handler in the production set; handler declarations of outcome class verified against family matrices.
- **WS-E-3..E-7**: unchanged in content; WS-E-6 (replay execution) now explicitly records outcome classes for terminal outcomes (RA-5/RA-8 additions).
- Sequencing principle amended: *"candidacy before decision, decision before execution, replay throughout"* becomes *"**recording throughout**; candidacy before decision; decision before execution"* — terminal outcomes no longer wait on the evolution branch.

## 5. Risks the challenge retires (and one it creates)

- **Retired:** the risk that WS-E would force every operational/observational signal through governance intake — an over-governed, un-minimal behavioural plane the Authority explicitly signalled against (§9 intent).
- **Retired:** ambiguity in BF-9-class flows.
- **Created (manageable):** outcome-class misdeclaration at handler registration. Mitigated by the WS-E-1 conformance check; residual risk is low because the four classes are total over the realised outcome space (`DispatchOutcome` + SCR-9-2 + candidate intake + governance records).

## 6. Acceptance contribution

Closes the commission: the challenge's effect on WS-E scope is enumerated, bounded, and requires **no reopening of any closed gate** — every amendment cites ratified doctrine already in force.

*End of AC-D6.*
