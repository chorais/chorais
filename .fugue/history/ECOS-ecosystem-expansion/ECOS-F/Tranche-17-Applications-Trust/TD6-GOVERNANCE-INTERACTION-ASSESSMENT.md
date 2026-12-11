# TD6 — Governance Interaction Assessment

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP8 (Governance Interaction)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Question

Determine whether tension **informs** governance, **influences** governance,
**drives** governance, or **blocks** governance.

## 2. Determination

**Tension informs governance. It is an advisory signal. It never influences,
drives or blocks a governance decision.**

The Authority stated it "expects strong justification for any position
beyond: advisory signal." No such justification exists — and the evidence
runs strongly the other way:

1. **ADR-0124 D-3 (propose/decide split), binding.** The deriving side may
   propose; only governance decides. If tension *influenced* decisions, the
   deriving service would be manufacturing decision-shaping evidence —
   exactly the discipline the propose/decide split exists to prevent.
   SYN-TP1 condition 2 already pins this: Synaptic may propose tension
   signals data-only (`executed: false, grants: false`).
2. **The primitive is derived, non-authoritative (TD4).** An advisory status
   is the only status consistent with a signal that carries no authority and
   is recomputable at will. Granting an authoritative, recomputable artefact
   influence over decisions would let a cache shape doctrine.
3. **Stewardship boundaries are closed (I05, DESIGN-04 dispositions).**
   Governance owns admissibility (C-3, binding). Tension does not evaluate
   admissibility — it measures unresolved opposition *below* the point where
   admissibility evaluation begins.
4. **Contradiction doctrine already draws this line.** Contradiction
   surfacing (I05) *proposes* escalation postures; governance classifies.
   Tension sits strictly beneath that line: sub-conflict pressure, offered
   for visibility, never for determination.

## 3. Interaction Model (what "informs" means, precisely)

Permitted governance interactions of tension:

- **TI-1 Visibility.** Tension may be surfaced to governance as part of the
  evidence landscape of a claim (alongside contradictions, confidence and
  provenance).
- **TI-2 Routing hint.** Tension magnitude may *support* a routing posture
  (e.g. review-required vs escalation) as one recorded input among the
  declared policy inputs — the routing decision itself remains governed by
  the policy of record (synaptic Stage-4 policy; reeval governance routing).
  The tension contributes signal; the policy decides.
- **TI-3 Impact assessment input.** Downstream impact assessment (CE-6
  posture — "downstream impact visible, impact assessment recorded") may
  include tension as a derived observation in the impact map.
- **TI-4 Escalation prompt.** Tension may prompt a human reviewer's
  attention (an explanation field, a review flag) without altering the
  classification space.

Prohibited interactions:

- **PX-1** Tension may not add, remove or alter governance outcomes
  (auto-accept / review / escalation / rejection classes are policy-owned).
- **PX-2** Tension may not gate, veto, defer or block any governance
  decision, admission, promotion or handoff.
- **PX-3** Tension may not appear as a *deciding* element in any governance
  record's acceptance basis. Where tension was considered, it is recorded as
  considered-context, not as basis.
- **PX-4** Tension may not be manufactured by the deciding side
  (governance-derived tension used as deciding evidence violates ADR-0124
  D-3).

## 4. Resolution Discipline

Because governance is the only resolver (TD1 §5): when governance adjudicates
the underlying opposition, tension resolves as a side effect of recorded
state — never by a governance act *upon* the tension signal itself. There is
no "accept tension" or "reject tension" operation; there is only adjudication
of the underlying elements.

## 5. Determination

Governance interaction determined: **informs governance (advisory signal)**
under interactions TI-1..TI-4, with prohibitions PX-1..PX-4.

AC-T6 (governance interaction determined): SATISFIED.
