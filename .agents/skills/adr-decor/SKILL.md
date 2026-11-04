---
name: adr-decor
description: Perform strategic architectural assessment (Q-11 five lenses - Design, Extensions, Constraints, Opportunities, Risks) with ratified scoring bands and ED overrides. Produces a DECOR assessment sidecar. Optional; never determines ADR validity.
---

# ADR-Decor

**Version: 1.0**

## Purpose

Perform strategic architectural assessment using the ratified D3A DECOR methodology.

DECOR is Layer 5 of the ADR capability suite. It answers a different question from ADR-Quality:

- **D3 asks:** *Is this a good ADR?*
- **DECOR asks:** *Is this a good architectural move?*

DECOR assesses Architectural Direction, Strategic Consequences and Future Position — not ADR validity, and not documentation quality.

DECOR is **optional** (P-01). Its absence never blocks anything. Its presence supplements quality review; it never replaces it (P-02).

## Governing Principles (ratified, authority-verbatim)

| # | Principle | Content |
|---|---|---|
| P-01 | DECOR is optional | An ADR remains valid without DECOR. |
| P-02 | DECOR never determines ADR validity | DECOR supplements ADR review. DECOR does not replace ADR review. |
| P-03 | DECOR evaluates architecture; D3 evaluates ADR quality | The two concerns remain separate. |

## Inputs

| Input | Required | Source |
|---|---|---|
| Candidate ADR | **Mandatory** | `.fugue/work/adr-candidates/` |
| Architecture Analysis Package | **Mandatory** | `adr-analyse` output |
| ADR Context Package | Optional | `adr-discover` output |

The skill evaluates **architecture**. It does not evaluate document quality — that is ADR-Quality's concern (Q-01…Q-10).

**Trigger (ED-5):** DECOR runs when requested by authority, flagged as strategically significant during the quality hand-off, or under standing programme practice. Its absence never blocks any pipeline stage.

## Behaviour (ED-5 workflow)

1. **Read both mandatory inputs in full.** : Assess architecture against the analysis package, not the ADR text alone.
2. **Evaluate each of the five lenses** (Q-11, D3A §6) in order: Design → Extensions → Constraints → Opportunities → Risks. Score each 0–5 with evidence classified per the E-1…E-6 taxonomy; E-6 (Speculative) is labelled and never used as assessment basis — Extensions/Opportunities predictions are recorded as E-6 where predictive.Every assessment conclusion must identify the evidence basis supporting it.
3. **Apply the ratified overrides** (ED-3, see below).
4. **Compose the derived outputs** (ED-4, see below).
5. **Render exactly one determination** from the four-band model, after overrides.
6. **Write the DECOR sidecar**: `CAND-<NNNN>-<slug>-decor-assessment.md`.
7. **Pass the assessment to ADR-Determine** per the ratified §12 contribution mapping. The DECOR assessment is never merged into the ADR document itself.

## Q-11 — The Five Lenses (ED-1)

### Design

**Question:** Does this ADR support the architecture we are trying to create?

**Evaluates:** alignment with target architecture, architectural intent, architectural principles, long-term direction; consistency with other strategic decisions; architectural coherence; fit to stated problem; structural consistency; long-term viability.

**Failure indicators:** conflicts with established strategic decisions; architectural drift; contradiction of accepted architectural principles; locally optimal but globally misaligned choice.

**Pass criterion:** the decision demonstrably advances the target architecture without introducing drift (score ≥ 3 with E-1–E-4 basis).

### Extensions

**Question:** What becomes possible if this ADR succeeds? What becomes easier later?

**Evaluates:** future extensibility, capability growth, evolution potential, architectural flexibility; natural follow-on work; integration paths.

**Failure indicators:** dead-end decision; no growth path; closed integration surface; future work blocked by the chosen option.

**Pass criterion:** credible follow-on paths exist and are named (score ≥ 3; future-state reasoning classified E-6 where predictive).

### Constraints

**Question:** What becomes harder later? What assumptions must remain true — and what limits effectiveness?

**Evaluates:** new limitations, lock-in, coupling, architectural restrictions; technical, operational, governance and delivery constraints; assumption exposure.

**Failure indicators:** unstated assumptions; hidden operational limits; constraint conflicts left unexamined; effectiveness conditions unrecorded.

**Pass criterion:** material constraints are enumerated with their validity conditions (score ≥ 3).

### Opportunities

**Question:** What new possibilities appear? What additional value could be captured?

**Evaluates:** new capabilities, future platform opportunities, strategic leverage points, emergent benefits; reuse, simplification and acceleration opportunities.

**Failure indicators:** missed reuse; retained unnecessary complexity; strategic benefit unrealised or unexamined.

**Pass criterion:** material opportunities identified and honestly costed (score ≥ 3; upside prediction classified E-6, never presented as benefit).

### Risks

**Question:** What future problems are being created? What could fail, become expensive, or create future burden?

**Evaluates:** future debt, architectural fragility, strategic exposure, long-term costs; technical, architectural, operational, governance and future-debt risk.

**Failure indicators:** unexamined failure modes; unmodelled cost blowout; unacknowledged future debt; optimism bias in consequence analysis.

**Pass criterion:** material risks identified with failure consequence and mitigation posture recorded (score ≥ 3).

## Scoring Framework (ED-1, ED-2)

Each lens is scored using the D3 §5 anchors:

- **0** = Absent · **1** = Poor · **2** = Weak · **3** = Adequate · **4** = Strong · **5** = Excellent

Total possible: **25**. The score is diagnostic and does not replace judgement (mirroring D3 §5).

### Determination Bands (ED-2 — ratified, do not redesign)

| Total Score | Determination |
|---|---|
| 21–25 | **PASS** — sound architectural move; no strategic obstruction |
| 15–20 | **PASS WITH RISKS** — sound move with recorded strategic risks for authority attention |
| 8–14 | **CONCERNS IDENTIFIED** — material strategic concerns require authority visibility before readiness confidence |
| 0–7 | **STRATEGIC REVIEW REQUIRED** — decision posture is strategically questionable; explicit authority review needed |

### Ratified Overrides (ED-3 — implemented exactly)

**Override 1:** Any lens scored **0** ⇒ outcome escalates to **STRATEGIC REVIEW REQUIRED**, regardless of total score.

**Override 2:** Risks lens scored **< 3** ⇒ outcome is **capped at PASS WITH RISKS** — a decision cannot PASS strategic review with a weak risk assessment.

Overrides are applied to the banded outcome after scoring. Every override applied is recorded in the sidecar.

## Derived Outputs (ED-4)

| Output | Derivation |
|---|---|
| **Architecture Alignment Score** | (Design + Constraints) ÷ 10 — alignment with target architecture under its validity constraints |
| **Strategic Risk Profile** | Risks lens score + named risks with consequence class (technical / architectural / operational / governance / future-debt) |
| **Future Opportunity Profile** | Extensions + Opportunities lens scores + named follow-on paths (E-6-labelled where predictive) |
| **Architectural Debt Exposure** | Named future burdens from Risks + Constraints lenses, each with trigger condition ("becomes debt when…") |
| **Override Register** | Overrides applied and lens-level failures observed |

## Output Contract

Produce a **DECOR Assessment** containing:

- **Lens Scores** — Design, Extensions, Constraints, Opportunities, Risks, each with score and evidence classification
- **Total Score** (out of 25)
- **Overrides Applied**
- **Architecture Alignment Score**
- **Strategic Risk Profile**
- **Future Opportunity Profile**
- **Architectural Debt Exposure**
- **Per-Lens Assessments** — Design, Extensions, Constraints, Opportunities, Risks
- **Determination** — exactly one of PASS / PASS WITH RISKS / CONCERNS IDENTIFIED / STRATEGIC REVIEW REQUIRED
- **Recommendations** — strategic actions for authority attention (advisory)

## Output Artefact

The assessment is written as the DECOR sidecar, beside the candidate:

```
.fugue/work/adr-candidates/CAND-<NNNN>-<slug>-decor-assessment.md
```

completing the CM-3 (DN-3) sidecar set alongside `-quality-review.md` and `-readiness-determination.md`. Location: `.fugue/work/adr-candidates/` **only**.

## DECOR→DETERMINE Contribution (ED-6 — ratified)

How ADR-Determine weighs this assessment:

| DECOR determination | DETERMINE effect |
|---|---|
| PASS | Strengthens readiness confidence; recorded in the readiness recommendation |
| PASS WITH RISKS | DETERMINE may output Ready, with risks recorded for authority attention |
| CONCERNS IDENTIFIED | DETERMINE cannot output Ready — evidence-shaped concerns → Requires Additional Evidence; design-shaped concerns → Requires Revision |
| STRATEGIC REVIEW REQUIRED | DETERMINE cannot output Ready — routed as above with an explicit strategic-review flag |
| Absent | Path A — DETERMINE records "No DECOR Assessment Present." and continues |

In all cases DETERMINE recommends; only external authority disposes (CR-05).

## Fugue-Consumption Boundary

DECOR is the suite's Fugue-specific layer and may reference Fugue artefacts (governance corpus, target-architecture records, programme registry) — always **by reference, never by mutation**. Two boundaries hold:

- DECOR outputs are **advisory records, not ADR content** — they live outside the ADR document; the ADR remains valid and complete without them (CR-03; Q-10 unaffected).
- DECOR **creates no governance** — it consumes and references; it never modifies governance or renders governance outcomes.

## Constraints

adr-decor may:

- Assess architecture
- Identify strategic risks
- Identify opportunities
- Recommend strategic review

adr-decor may **not**:

- Score ADR quality (that is ADR-Quality)
- Determine readiness (that is ADR-Determine)
- Accept ADRs
- Reject ADRs
- Promote ADRs
- Modify ADRs — including the candidate under assessment
- Create governance

**Write boundary:** the only permitted write is the DECOR sidecar in `.fugue/work/adr-candidates/`.

## Failure Modes

- **Strategic Drift**: the decision advances local goals while contradicting target-architecture direction — surface under Design with named conflicting decisions (by reference).
- **Unrecognised Constraints**: assumptions that must remain true are unstated — surface under Constraints with validity conditions.
- **Future Debt**: burdens that will become expensive are unacknowledged — surface under Risks and Architectural Debt Exposure with trigger conditions.
- **Architectural Misalignment**: the decision is a poor architectural move while remaining a well-written ADR — record it; the two concerns are independent (D3A §3). Do not let document quality soften a strategic finding, or vice versa.

## Governance Independence

DECOR is the one suite layer permitted to reference Fugue context — but its architectural findings must still stand on their own: the lens scores, profiles and determination must remain meaningful as a strategic assessment independent of Fugue structures. Fugue references are context, not justification (AP-10 discipline applies to DECOR's own reasoning).

## Relationship To The Suite

ADR-Decor is consumed by:

- **ADR-Determine** (Path B — per the ED-6 contribution mapping)

ADR-Decor consumes:

- **ADR-Draft** output (candidate — mandatory)
- **ADR-Analyse** output (Architecture Analysis Package — mandatory)
- **ADR-Discover** output (Context Package — optional)

DECOR supplements ADR review. It is not required for ADR validity (P-01, P-02).
