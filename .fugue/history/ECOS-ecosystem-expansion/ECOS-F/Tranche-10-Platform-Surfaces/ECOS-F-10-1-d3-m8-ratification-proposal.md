# ECOS-F:10:1 — D-3: M-8 Ratification Proposal

> Deliverable of ECOS-F:10:1 — Boundary Ratification
> (commission AUTHORITY-ECOS-F-10-1-COMMISSION-01 §4 D-3; ratification
> scope only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligations served: BQ-6 (AC-10-1-4); §7 ratification-frame
> evaluation (AC-10-1-1).
> Status: **PROPOSED** — becomes the authoritative M-8 definition only
> upon Authority ratification at AUTHORITY-ECOS-F-10-1-REVIEW-01
> (RV-1 disposition, D-2 §2).

## 1. Determination

The :10:0 refined wording (D-7 §2, adopted in direction by the :10:0
review AD-9) **should become the official milestone definition**. No
edit is proposed: the wording already satisfies every evaluation axis
named by the commission, and no constitutional conflict was discovered.
Per the commission's ratification expectations, the amendment burden
(Problem / Impact / Reason / superiority proof) was tested against each
axis and was **never met** — ratification is superior to amendment in
every case.

## 2. Evaluation against the six commission axes

| Axis | Wording element | Evaluation | Amendment candidate? |
|---|---|---|---|
| Distribution | "…distributed…" | Present — R-a refinement (added at :10:0 because PS-6 is a distinct failure domain from PS-5). Verified against D-1 §2.1 ratification. | No — already covers the axis; adding more would duplicate the acceptance model (M8-1). |
| Reproducibility | "…reproducibly packaged…" | Present — R-b refinement; anchored objectively by the REGENERATION GATE (empty-diff) demonstrated across the F:8/F:9 estates and re-verified this session (gate PASS at lattice `ed01f50`). | No — the objective anchor exists; wording amplification would add no verifiable content. |
| Governance doctrine | "…without violating governance doctrine…" + "consuming … rather than redefining them" | Present — bound below by PB-1/PB-4/PB-8/PB-9 and OB-1..OB-6; the operator plane inherits REQ-9-05 (zero grant) via PB-9/M8-11. | No — the binding constraints are the operative content; prose expansion would risk contradicting them. |
| Trust doctrine | "…without violating … trust doctrine" | Present — bound by PB-2 (secrets never create trust), PB-3 (authentication ≠ identity), PB-10 (fail-closed); trust use-time doctrine carried unchanged (ECOS-CON-TRUST-01 lineage). | No. |
| Replay doctrine | "…without violating … replay doctrine" | Present — bound by PB-6 (pinned replay REQ-9-08; AppendOnlyLineage), PB-12 (REGENERATION GATE), OC-5 (restart purity); M8-7 makes the through-platform chain a condition. | No. |
| Surface-consumption posture | "with every platform surface consuming the validated estates rather than redefining them" | Present — verbatim clause; the defining property of the F:10 perimeter (D-1 §2 membership test). | No. |

**Conclusion:** the wording is complete on all six axes; each axis maps
to at least one ratified binding constraint that makes the prose
enforceable. No amendment is justified.

## 3. Relationship to the commission §7 frame

The commission §7 ratification frame reads:

> "A validated capability estate — ecos/understanding, ecos/reeval,
> ecos/lifecycle upon the certified registry architecture — can be
> reproducibly packaged, distributed, configured, authenticated,
> deployed and operated under production conditions without violating
> governance doctrine, boundary doctrine, trust doctrine, replay
> doctrine and with all platform surfaces consuming validated capability
> estates without redefining them."

This is materially identical to the :10:0 D-7 §2 wording (differences
are conjunction and clause-order only, with no semantic delta). The
proposal therefore **adopts the :10:0 D-7 §2 wording verbatim** as the
final candidate — the commission §7 frame and the :10:0 proposal converge
on the same definition, which is itself evidence of stability.

## 4. Final proposed M-8 wording (verbatim from :10:0 D-7 §2)

> **M-8 — Platform Operational Readiness**
>
> A validated capability estate — `ecos/understanding`, `ecos/reeval`,
> `ecos/lifecycle` upon the certified registry architecture — can be
> **reproducibly packaged, distributed, configured, authenticated,
> deployed and operated** in production conditions **without violating
> governance, boundary, trust or replay doctrine**, with every platform
> surface consuming the validated estates rather than redefining them.

## 5. Explicit statement of edits from :10:0 D-7

**None.** The proposed final wording is byte-identical to the :10:0
D-7 §2 proposal. Edits identified: zero. The wording's provenance is
therefore single-source (:10:0, accepted estate) and its ratification
path is clean: :10:0 proposed → :10:0 review adopted the direction
(AD-9) with the milestone left provisional (RV-1) → :10:1 proposes it
unchanged as final → ratification at AUTHORITY-ECOS-F-10-1-REVIEW-01
completes RV-1.

## 6. Binding frame after ratification

Upon ratification, the milestone is enforced through the ratified
acceptance model **M8-1..M8-12** (D-4) — including the mandatory
**M8-11** (zero grant propagation on the platform plane) and **M8-12**
(Class-X dark-test estate passes) conditions — and demonstrated through
the evidence architecture (D-5). The Implemented-vs-Validated
distinction carries from the F:9 precedent: all conditions other than
M8-10 are satisfiable at implementation grade; **M-8 remains UNACHIEVED
until :10:V-01 independent validation succeeds**.

## 7. What this proposal does not do

- It does not ratify: ratification is an Authority act (this document
  proposes only).
- It does not modify M-6 or M-7: both remain governed by their accepted
  definitions and achieved status.
- It does not create specifications, implementation or tooling (D-6
  sets the specification-readiness determination only).

*End of D-3.*
