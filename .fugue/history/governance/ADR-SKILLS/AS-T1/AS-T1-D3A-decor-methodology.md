# AS-T1-D3A — DECOR Methodology

## ADR-SKILLS / AS-T1 — ADR Capability Suite Design & Specification

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Tranche | AS-T1 — ADR Capability Suite Design & Specification |
| Deliverable | AS-T1-D3A — DECOR Evaluation Framework (commission Deliverables; Charter PO-4) |
| Status | COMPLETE — DECOR methodology; authority-directed, executor-drafted |
| Type | DECOR Evaluation Framework |
| Authority Basis | AS-T1-D3A Authority Direction (ISSUED, 2026-11-04 — recorded: `AS-T1-D3A-authority-direction.md`); AS-T1 Opening Commission; DECOR-ADR-SKILLS.T1 (R6, R7); AS-T1-D1 §5 Layer 5; AS-T1-D2 §8; AS-T1-D3 |
| Author | Fugue agent (executor), drafted under the AS-T1-D3A Authority Direction |
| Authority Content | Governing Principles P-01…P-03, DETERMINE dual-path resolution, six-level taxonomy affirmation — authority-verbatim (§2, §4, §5) |
| Executor Content | All scoring bands, overrides, derived-output formulae and the DETERMINE DECOR-contribution mapping — executor design proposals requiring authority ratification at reconciliation/closure (§7, §8, §12) |
| Record Date | 2026-11-04 |

---

# Recording Note

Provenance split is explicit: the AS-T1-D3A Authority Direction is authority content and is embedded verbatim where it governs (§2, §4, §5). The remainder is executor-drafted methodology implementing the direction's required outputs (Q-11 with five lenses; scoring model; assessment outputs; review workflow; pass criteria; failure indicators). Executor-designed specifics are marked at their point of use and collected in §13 for ratification. No authority outcome is rendered by this record.

---

# 1. Purpose

DECOR is the strategic architectural assessment layer of the ADR capability suite.

DECOR answers a different question from D3:

- **D3 asks:** *Is this a good ADR?*
- **DECOR asks:** *Is this a good architectural move?*

DECOR assesses Architectural Direction, Strategic Consequences and Future Position — not ADR validity.

DECOR is optional. An ADR remains valid without DECOR (P-01). DECOR supplements ADR review; it never replaces it (P-02).

# 2. Governing Principles (authority-verbatim)

| # | Principle | Content |
|---|---|---|
| P-01 | DECOR is optional | An ADR remains valid without DECOR. |
| P-02 | DECOR never determines ADR validity | DECOR supplements ADR review. DECOR does not replace ADR review. |
| P-03 | DECOR evaluates architecture; D3 evaluates ADR quality | The two concerns remain separate. |

# 3. Relationship to D3

| Concern | Methodology | Question | Output |
|---|---|---|---|
| ADR Quality | D3 (Q-01…Q-10) | Is this a good ADR? | ADR Quality Assessment (PASS / PASS WITH CONCERNS / REQUIRES REVISION / UNSUITABLE) |
| Architectural Quality | DECOR (Q-11) | Is this a good architectural move? | DECOR Assessment (PASS / PASS WITH RISKS / CONCERNS IDENTIFIED / STRATEGIC REVIEW REQUIRED) |

The two assessments are independent artefacts with independent determinations. A strong ADR (high D3 score) may still be a poor architectural move, and vice versa. Both contribute to readiness assessment (§12); neither replaces the other; DECOR is never required for ADR validity.

# 4. DETERMINE Dual-Path Model (authority-verbatim resolution)

DETERMINE shall support two valid review paths.

**Path A** (no DECOR):

```text
DISCOVER → ANALYSE → DRAFT → QUALITY → DETERMINE
```

Valid.

**Path B** (with DECOR):

```text
DISCOVER → ANALYSE → DRAFT → QUALITY + DECOR → DETERMINE
```

Valid.

Accordingly: **Missing DECOR ≠ Failure.**

When DECOR is absent, DETERMINE records:

> "No DECOR Assessment Present."

and continues.

# 5. Evidence Classification (authority-verbatim affirmation)

The six-level taxonomy from D3 §4 is adopted as an intentional refinement of the originating commission's five-class specification. **Experienced** is treated as Architectural Experience, Operational Experience, Domain Experience — requiring justification but distinct from Assumed and Speculative reasoning.

| Class | Reliability | DECOR use |
|---|---|---|
| E-1 Observed | Highest | Full basis |
| E-2 Measured | High | Full basis |
| E-3 Referenced | Moderate–High | Full basis, source-weighted |
| E-4 Experienced | Moderate | Permitted with justification recorded |
| E-5 Assumed | Low | Identified, never load-bearing without justification |
| E-6 Speculative | Lowest | Never used as assessment basis; Extensions/Opportunities reasoning must label future-state prediction as E-6 |

# 6. Q-11 — Strategic Architectural Assessment

Q-11 evaluates an ADR's decision across five lenses. Each lens is scored 0–5 using the D3 §5 anchors (0 = Absent … 5 = Excellent).

## 6.1 Design

**Question:** Does this ADR support the architecture we are trying to create?

**Evaluates:** alignment with Target Architecture; Architectural Intent; Architectural Principles; Long-Term Direction; consistency with other strategic decisions.

**Failure indicators:** conflicts with established strategic decisions; architectural drift; contradiction of accepted architectural principles; locally optimal but globally misaligned choice.

**Pass criterion:** the decision demonstrably advances the target architecture without introducing drift (score ≥ 3 with E-1–E-4 basis).

## 6.2 Extensions

**Question:** What becomes possible if this ADR succeeds?

**Evaluates:** future growth; natural follow-on work; integration paths; capability expansion.

**Failure indicators:** dead-end decision; no growth path; closed integration surface; future work blocked by the chosen option.

**Pass criterion:** credible follow-on paths exist and are named (score ≥ 3; future-state reasoning classified E-6 where predictive).

## 6.3 Constraints

**Question:** What assumptions must remain true — and what limits effectiveness?

**Evaluates:** technical constraints; operational constraints; governance constraints; delivery constraints; assumption exposure.

**Failure indicators:** unstated assumptions; hidden operational limits; constraint conflicts left unexamined; effectiveness conditions unrecorded.

**Pass criterion:** material constraints are enumerated with their validity conditions (score ≥ 3).

## 6.4 Opportunities

**Question:** What additional value could be captured?

**Evaluates:** reuse opportunities; simplification opportunities; acceleration opportunities; strategic advantages.

**Failure indicators:** missed reuse; retained unnecessary complexity; strategic benefit unrealised or unexamined.

**Pass criterion:** material opportunities identified and honestly costed (score ≥ 3; upside prediction classified E-6, never presented as benefit).

## 6.5 Risks

**Question:** What could fail, become expensive, or create future burden?

**Evaluates:** technical risk; architectural risk; operational risk; governance risk; future debt risk.

**Failure indicators:** unexamined failure modes; unmodelled cost blowout; unacknowledged future debt; optimism bias in consequence analysis.

**Pass criterion:** material risks identified with failure consequence and mitigation posture recorded (score ≥ 3).

# 7. Scoring Model *(executor design — ratification required)*

| Element | Rule |
|---|---|
| Lenses | Five (Design, Extensions, Constraints, Opportunities, Risks), each scored 0–5 per D3 §5 anchors |
| Maximum | 25 |
| Bands | **21–25** → PASS · **15–20** → PASS WITH RISKS · **8–14** → CONCERNS IDENTIFIED · **0–7** → STRATEGIC REVIEW REQUIRED |
| Override 1 | Any lens scored **0** → outcome escalates to **STRATEGIC REVIEW REQUIRED** regardless of total |
| Override 2 | Risks lens scored **< 3** → outcome capped at **PASS WITH RISKS** (a decision cannot PASS strategic review with a weak risk assessment) |

The score is diagnostic and does not replace judgement (mirroring D3 §5).

# 8. Assessment Outputs *(executor design — ratification required)*

A DECOR Assessment contains:

| Output | Derivation |
|---|---|
| Lens scores (×5) | §6 per-lens scoring with evidence classification |
| Total score (0–25) | Sum of lens scores |
| Architecture Alignment Score | (Design + Constraints) ÷ 10 — alignment with target architecture under its validity constraints |
| Strategic Risk Profile | Risks lens score + named risks with consequence class (technical / architectural / operational / governance / future-debt) |
| Future Opportunity Profile | Extensions + Opportunities lens scores + named follow-on paths (E-6-labelled where predictive) |
| Architectural Debt Exposure | Named future burdens from Risks + Constraints lenses, each with trigger condition ("becomes debt when…") |
| Anti-pattern/override register | Overrides applied and lens-level failures observed |
| Determination | §9 — exactly one of four |

# 9. Determinations

Exactly one outcome is rendered:

| Determination | Meaning |
|---|---|
| **PASS** | Sound architectural move; no strategic obstruction |
| **PASS WITH RISKS** | Sound move with recorded strategic risks for authority attention |
| **CONCERNS IDENTIFIED** | Material strategic concerns require authority visibility before readiness confidence |
| **STRATEGIC REVIEW REQUIRED** | Decision posture is strategically questionable (or override triggered); explicit authority review needed |

DECOR determinations are advisory. Authority remains external (CR-05).

# 10. Architectural Review Workflow *(executor design — ratification required)*

1. **Trigger.** DECOR is optional (P-01). It runs when: requested by authority; flagged as strategically significant during QUALITY hand-off; or under standing programme practice. Absence never blocks anything.
2. **Inputs.** ADR Draft; Architecture Analysis Package; optionally target-architecture context and governance corpus consumed by reference (R3-honouring; see §11).
3. **Per-lens evaluation.** Design → Extensions → Constraints → Opportunities → Risks, each scored with evidence classified per §5. Speculation is labelled E-6 and never presented as assessment basis.
4. **Override application.** §7 overrides applied to the banded outcome.
5. **Derived outputs.** §8 outputs composed.
6. **Determination.** §9 — exactly one outcome rendered.
7. **Consumption.** The DECOR Assessment is passed to ADR-DETERMINE (§12) and recorded as an advisory artefact — it is never merged into the ADR document itself.

# 11. Fugue-Consumption Boundary

DECOR is the suite's Fugue-specific layer and may reference Fugue artefacts (governance corpus, target-architecture records, programme registry) — always by reference, never by mutation (R1, R2, R3 honoured). Two boundaries hold:

- **DECOR outputs are advisory records, not ADR content.** They live outside the ADR document; the ADR itself remains valid and complete without them (CR-03, Q-10 unaffected).
- **DECOR creates no governance.** It consumes and references; it never modifies governance or renders governance outcomes (D2 §8 authority boundary; CR-05).

# 12. Readiness Contribution *(executor design — ratification required)*

How ADR-DETERMINE weighs a DECOR Assessment:

| DECOR determination | DETERMINE effect |
|---|---|
| PASS | Strengthens readiness confidence; recorded in the readiness recommendation |
| PASS WITH RISKS | DETERMINE may output **Ready**, with risks recorded for authority attention (advisory) |
| CONCERNS IDENTIFIED | DETERMINE cannot output Ready. Evidence-shaped concerns → **Requires Additional Evidence**; design-shaped concerns → **Requires Revision**, with DECOR findings attached |
| STRATEGIC REVIEW REQUIRED | DETERMINE cannot output Ready. Routed as above with an explicit strategic-review flag for the external authority |
| *Absent* | Path A (§4): DETERMINE records "No DECOR Assessment Present." and continues — readiness determined on QUALITY alone |

In all cases DETERMINE recommends; only external authority disposes (D2 §9; CR-05).

# 13. Executor Design Register (ratification required)

The following executor-designed specifics implement the Authority Direction but await authority ratification at reconciliation/closure:

| # | Design element | Where |
|---|---|---|
| ED-1 | Five-lens scoring anchors and per-lens pass criteria (score ≥ 3) | §6 |
| ED-2 | Score bands 21–25 / 15–20 / 8–14 / 0–7 | §7 |
| ED-3 | Override rules (lens-0 escalation; Risks < 3 cap) | §7 |
| ED-4 | Derived-output formulae (Architecture Alignment Score; Strategic Risk Profile; Future Opportunity Profile; Architectural Debt Exposure) | §8 |
| ED-5 | Review workflow trigger conditions | §10 |
| ED-6 | DETERMINE DECOR-contribution mapping (incl. CONCERNS/STRATEGIC-REVIEW → cannot-Ready rule) | §12 |

# 14. Success Criteria Assessment

| Item | Assessment |
|---|---|
| SC-04 (DECOR methodology complete) | Satisfied — Q-11 five-lens assessment, scoring model, assessment outputs, review workflow, pass criteria, failure indicators all specified |
| D2 §15 observation O-3 | **RESOLVED** (authority-verbatim, §4) — DETERMINE dual-path; Missing DECOR ≠ Failure |
| D3 §21 observation O-3 | **RESOLVED** (authority-verbatim, §5) — six-level taxonomy affirmed as intentional refinement |
| P-01…P-03 | Honoured throughout — optional, supplement-only, architecture-not-validity |
| Commission alignment | Q-11 (Design, Extensions, Constraints, Opportunities, Risks) as required; distinction between Architectural Quality and ADR Quality preserved (§3) while both contribute to readiness (§12) |

## Conclusion

DECOR is established as the suite's strategic architectural assessment layer: optional, supplement-only, and never determinative of ADR validity. It answers *Is this a good architectural move?* — Design, Extensions, Constraints, Opportunities, Risks — while D3 answers *Is this a good ADR?* Both feed readiness; authority remains external; the ADR remains the primary artefact.

---

# 15. Executor Observations (informational, non-authoritative)

| # | Observation | Basis | Disposition path |
|---|---|---|---|
| O-1 | **All executor-designed specifics are registered for ratification** (ED-1…ED-6, §13). The Authority Direction specified *what* D3A must define but not band thresholds, override rules or the DETERMINE mapping; those specifics are executor proposals. Ratification (explicit confirmation or amendment by authority) should occur at reconciliation at the latest — ideally at next authority contact. | Direction Required Outputs vs §7/§8/§12 | Authority ratification; recorded as D3A's ratification surface. |
| O-2 | **DECOR rulings verified.** P-01…P-03 restate and honour R6/R7-adjacent discipline; D1 Layer 5 determination set reproduced exactly (§9); D2 §8 authority boundary reproduced exactly (§11); no governance created; ADR-GOV/FM-M5 untouched. | D1/D2/D3 vs this record | None — consistency verified. |
| O-3 | **D2 §15 observation O-2 (QUALITY inputs) remains closed**; no further open observation from D1–D3 remains except ED ratification (O-1). The observation chain for D1–D3A is fully dispositioned. | D1 §10 → D2 §15 → D3 §21 → this §15 | Track ED-1…ED-6 as the sole open ratification item. |

---

End of AS-T1-D3A — DECOR Methodology. STATUS = COMPLETE