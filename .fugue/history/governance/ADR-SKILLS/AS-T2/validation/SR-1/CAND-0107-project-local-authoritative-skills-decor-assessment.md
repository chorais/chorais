# DECOR Assessment — CAND-0107 (SR-1 Positive Control, Path B)

**Producer:** `adr-decor` (AS-T2-D7 execution)
**Candidate:** `CAND-0107-project-local-authoritative-skills.md`
**Inputs consumed:** candidate ADR (mandatory) + `SR-1-analysis-package.md` (mandatory) + `SR-1-context-package.md` (optional)
**Determination:** **PASS WITH RISKS**
**Date:** 2026-11-04

## Lens Scores

| Lens | Score | Justification |
|---|---|---|
| Design | **4** | Strong: the decision demonstrably advances the target architecture — executable governance methodology with per-baseline reproducibility and traceability is exactly the architecture Fugue is trying to create; no drift against strategic decisions (AS-T1 IC-4 / AS-T2 scope note are consistent, and this ADR *records* rather than contradicts them). Not 5: the designation is documentary, not enforced (host resolution external) |
| Extensions | **4** | Strong: natural follow-on paths exist and are named — sync tooling for multi-repo adoption (Option C retained), a recorded alignment-act convention, per-repo baseline pinning. Future-state elements labelled E-6 where predictive. Not 5: follow-ons are conditional on adoption growth, not immediate |
| Constraints | **4** | Strong: material constraints enumerated with validity conditions — host resolution order (external, U-1), no sync tooling may be assumed (K-7), recorded authority constraints cannot be reversed, skill *content* authority remains separate from location authority. Not 5: U-2 (consumer population) is unquantified |
| Opportunities | **3** | Adequate: reuse pattern identified (project-authoritative artefact classes beyond skills), simplification of onboarding named. Honest costing: several opportunities are deferred rather than captured; upside elements are E-6-labelled. Not scored higher: no acceleration or strategic leverage beyond the skill domain is demonstrated |
| Risks | **4** | Strong: four risks named with class, consequence and mitigation posture — divergence, unenforceable designation, N-repo maintenance multiplication, misreading as content-license. The misreading risk (location-authority ≠ content-authority) is the kind of subtle exposure most ADRs miss. Not 5: no quantified likelihood anywhere |

**Total Score: 19 / 25**

## Overrides Applied

| Override | Triggered? | Detail |
|---|---|---|
| Override 1 (any lens = 0 → STRATEGIC REVIEW REQUIRED) | **No** | No lens scored 0 |
| Override 2 (Risks < 3 → capped PASS WITH RISKS) | **No** | Risks = 4 (≥ 3); cap not needed |

Banded outcome from total 19 → PASS WITH RISKS (band 15–20). Overrides did not modify it.

## Derived Outputs

**Architecture Alignment Score:** (Design 4 + Constraints 4) ÷ 10 = **0.8** — high alignment with the target architecture under its stated validity conditions.

**Strategic Risk Profile:** Risks lens 4. Named risks by consequence class —
- Operational/governance: stale global copy resolved and executed (mitigation: designation + direct-comparison visibility)
- Governance: designation unenforceable at host level (mitigation: accepted, revisit trigger named)
- Operational: N-repo maintenance multiplication (mitigation: small consumer population; follow-on trigger named)
- Governance: misreading as content-authority license (mitigation: explicit distinction recorded in the ADR)

**Future Opportunity Profile:** Extensions 4 + Opportunities 3 = 7. Named follow-on paths: sync tooling with version pinning (E-6 — predictive, conditional on adoption growth); recorded alignment-act convention (E-6); extension of the project-authoritative pattern to other cross-repo artefact classes (E-6).

**Architectural Debt Exposure:** two named future burdens with trigger conditions —
1. **Alignment debt:** manual, one-directional alignments accumulate unrecorded unless the alignment-act convention is adopted. *Becomes debt when:* alignment frequency rises beyond ad-hoc.
2. **Maintenance-multiplication debt:** per-repo skill copies must each be updated for baseline changes. *Becomes debt when:* the second active consumer repository appears (U-2 trigger).

## Per-Lens Assessments

- **Design:** coherent with architectural intent (governance fidelity, traceability); consistent with the ratified baseline it governs; no drift introduced.
- **Extensions:** the decision opens rather than forecloses paths — Option C is explicitly retained, not rejected permanently; integration path for alignment acts is plausible.
- **Constraints:** the constraint set is honest about what the repository cannot control (host resolution) and what it must not assume (tooling).
- **Opportunities:** real but modest; the main strategic value is the *pattern* (location authority + mirror discipline) rather than immediate capture.
- **Risks:** material risks are surfaced with mitigation posture; no optimism bias detected (the ADR under-claims enforceability rather than over-claiming it).

## Determination

**PASS WITH RISKS** — sound architectural move with recorded strategic risks for authority attention.

## Recommendations (advisory)

1. Adopt the alignment-act recording convention before alignment frequency makes the debt material (Debt 1 trigger).
2. Track consumer repositories (U-2) so the sync-tooling follow-on decision triggers on evidence, not surprise (Debt 2 trigger).
3. When a host-agnostic enforcement mechanism becomes available, reopen the enforcement aspect of Design.

---
End of DECOR Assessment — CAND-0107.