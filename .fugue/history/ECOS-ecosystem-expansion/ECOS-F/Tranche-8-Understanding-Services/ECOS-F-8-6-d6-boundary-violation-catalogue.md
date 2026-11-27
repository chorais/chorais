# ECOS-F:8:6 — D-6 Boundary Violation Catalogue

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission §6 **D-6** by cataloguing prohibited
> boundary crossings, escalation conditions and CR-3 conditions. It
> creates no Engram capability, no Engram persistence and no Engram
> governance mechanism; it does not redefine Understanding, replay,
> trust, provenance or Registry Seam behaviour; it introduces no
> authority-granting semantics; it amends no ADR, no D-CON register and
> no B-1..B-5 rule (commission §7). It introduces **no new failure
> class**: every violation below realises through the accepted class set
> (FF-1..FF-10, E-classified refusals, typed invariant failures) under
> the :8:7 five-layer integrated failure model and the :8:5 replay
> failure classes FM-1..FM-5 — consumed, never redefined. DP-6-1..DP-6-5
> are consumed exactly as adopted (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8).
> Replay concerns are settled by AUTHORITY-ECOS-F-8-5-REVIEW-01 and
> consumed, never governed (commission §10). Semantic-only specification:
> no serialisation format is adopted (ADR-0157 D-11; routed concern
> RC-3, :8:1 D-8).

---

## 1. Deliverable definition

Commission §6 D-6 (L199–207): a **Boundary Violation Catalogue**
including *prohibited crossings, escalation conditions, CR-3
conditions*. Acceptance criteria served: **AC-8-6-7** (boundary-violation
catalogue is complete), **S-6** (boundary violation catalogue
established). Common criteria served: C-1 (no accepted baseline
weakened — the catalogue classifies through consumed models only),
C-3 (boundary doctrine unchanged), C-5 (fail-closed posture).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| B-1..B-5 (AD-4, ratified binding) | The artefact never constructs or stages an Engram; it is consumable by Engram Construction without conferring authority; it exercises no governance authority; linkage is typed-references-only; boundary ambiguity routes to Authority review | `ECOS-F-8-artefact-approval-determination-authority-act.md` §4; `ECOS-F-8-0-d6-engram-boundary-review.md` §3 |
| :8:7 D-4 five-layer integrated failure model | Ownership precedence Discovery → Resolution → Trust → Compatibility; classification at the earliest applicable layer, exactly once; class set {FF-1..FF-10} ∪ E-classified; **no new classes**; malformed constructs are FF-8 with boundary precedence; refusal is FF-10 (ADR-0157 D-8; ADR-0152 D-H precedence) | `ECOS-F-8-7-d4-integrated-failure-model.md` §2–§3 |
| :8:5 D-6 (accepted) | Replay failure classes FM-1..FM-5, typed, fail-closed, conditions-not-records | `ECOS-F-8-5-d6-replay-failure-catalogue.md` §2–§5 |
| DP-6-2-e | Boundary failures classify through FR-CAN-1 with no new classes | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 DP-6-2-e L112 |
| D-2 of this work unit | Prohibited interaction classes IX-1..IX-8 | `ECOS-F-8-6-d2-understanding-engram-interaction-model.md` §5 |
| D-3/D-4 of this work unit | Prohibited trust interactions T-X1..T-X7; provenance transition violations (PT-3) and limitations PL-1..PL-6 | `ECOS-F-8-6-d3-trust-interaction-review.md` §4; `ECOS-F-8-6-d4-provenance-interaction-review.md` §3–§4 |
| D-5 of this work unit | Prohibited reference forms RF-X1..RF-X6 | `ECOS-F-8-6-d5-registry-reference-interaction-review.md` §5 |
| D-CON-1 CR-3 | Constitutional ambiguity routes to Authority review — never resolved locally (BP-5; B-5) | D-CON-1, consumed |
| :8:1 D-6 | Invariant catalogue INV-8-1..INV-8-29 (typed failure surfaces) | `ECOS-F-8-1-d6-invariant-catalogue.md` |

## 3. Prohibited boundary crossings (catalogue)

Every entry is a **condition, not a record**: the crossing is refused
typed and fail-closed; nothing persists, nothing mutates, nothing is
granted. Failure realisation uses the accepted class set only.

| ID | Prohibited crossing | Violation class (source) | Failure realisation (earliest layer, exactly once) |
|---|---|---|---|
| **BV-1** | The artefact performs, invokes, extends or pre-stages Engram Construction; any Engram Candidate staging machinery on the record | IX-1 (**B-1**; BP-2/BP-3; AD-3; INV-8-15) | Typed structural invariant failure at admission (INV-8-15); record inadmissible — the crossing never exists |
| **BV-2** | The artefact exercises governance authority — satisfies, replaces or alters any governance decision, including Engram governance | IX-2 (**B-3**; BP-4; INV-8-16) | Typed invariant failure (INV-8-16); any governance-adjacent surface is a Compatibility-layer refusal (FF-10) |
| **BV-3** | Consumption confers authority — Engram Construction treating artefact presence, content, provenance or reference resolution as authorising its outcome | IX-3 (**B-2**; designation ≠ grant, `register.yaml` L420–425/L457–460) | Governance-authority attempt → BV-2 class realisation; **escalates** (EC-2) |
| **BV-4** | Trust carriage across the boundary — a verdict, grant, interpretation or acceptance decision travelling with the artefact, in its provenance, or into an Engram-side record via the crossing | IX-4 / T-X class (INV-8-28; INV-8-8; ADR-0157 D-5 MUST-NOT-travel) | Typed invariant failure; where manifested as a refusal surface, FF-10 (Trust layer, earliest-applicable precedence) |
| **BV-5** | Layer-A trust surface on the artefact, or trust stored on the record or any cache of it | T-X class (INV-8-29; INV-8-26; DP-6-2-a/b) | Typed invariant failure (INV-8-29/8-26); Trust layer, fail-closed |
| **BV-6** | Untyped or non-deterministic linkage — embedded copy, persisted locator, persisted discovery expression | IX-5 / RF-X1/X2/X4 (**B-4**; INV-8-18/8-19/8-20) | Typed structural invariant failures; such forms never resolve (D-5 §5) |
| **BV-7** | Resolution-side widening — cached resolution state, persisted seam outcome, second resolution pathway, remote consultation, federation or cross-domain resolution | IX-6 / RF-X3/X5 (INV-8-20; `seam.go` L139–143; `register.yaml` L452–468; DP-6-4-a/d) | FF-4 posture violated → typed refusal at the Resolution layer; no fallback, no synthesis |
| **BV-8** | Replay-side conversion — replay converting a replayed artefact into an Engram, producing Engram Candidates, or yielding any governance effect at the boundary | IX-7 (INV-8-25; R-4; DP-6-1-d; DP-6-5 B-3 row) | Typed behavioural invariant failure (:8:5 D-5 §4 posture); the divergent run produces no valid evidence; FM-classes consumed unchanged |
| **BV-9** | Lifecycle transmutation — consumption treated as an artefact lifecycle transition; the artefact "becoming" an Engram Candidate or mutating upon consumption | IX-8 (AD-3; INV-8-17; :8:0 D-6 §3; CR-5) | Typed invariant failures (INV-8-5/8-6/8-7/8-17); artefact immutable under consumption |
| **BV-10** | Provenance chain mutation across the crossing — append-from-the-other-side, merge, cross-chain graft, rewrite or truncation | PT-3 violation (CR-5; INV-8-7; :8:0 D-6 §3) | Typed invariant failure (INV-8-7 class); chain untouched by any lawful crossing |
| **BV-11** | Provenance floor lowering or silent acceptance of an unanswerable element at a boundary-side evaluation | PL-3/PC-5 violation (INV-8-9; DP-6-3-c; ADR-0157 D-8 L438–440) | **FF-9**, typed, loud, fail-closed — never silent acceptance |
| **BV-12** | Trust-class content in provenance — a verdict, grant, interpretation or acceptance decision carried as a provenance element on either side | PL-1 violation (INV-8-8; ADR-0157 D-5) | Typed invariant failure (INV-8-8); content-class violation is structural, fails at admission or at the crossing evaluation |

**Catalogue closure:** BV-1..BV-12 are jointly exhaustive of the
prohibited space this commission can reach: they instantiate every
D-2 prohibited class (IX-1..IX-8), the trust prohibitions (D-3 §4), the
provenance prohibitions (D-4 §3–§4) and the reference prohibitions
(D-5 §5). No crossing outside these classes exists under the consumed
law; a proposed crossing that appears to fall outside the catalogue is
itself a CR-3 routing condition (CC-3).

## 4. Failure-class mapping — no new classes

| Violation group | Realises through | Layer ownership |
|---|---|---|
| BV-1, BV-9, BV-10, BV-12 (structural/content) | Typed invariant failures (INV-8-15/8-17/8-7/8-8 and kin); inadmissibility | Discovery/admission layer (earliest applicable) |
| BV-7 (resolution widening) | FF-4 posture + typed refusal; E-classified grammar refusals preserved | Resolution layer |
| BV-4, BV-5 (trust carriage/storage) | Typed invariant failures; FF-10 where refused at a use point | Trust layer |
| BV-2, BV-3 (governance authority) | Typed invariant failure (INV-8-16); FF-10 refusal surface | Compatibility layer (authority/compatibility refusal) |
| BV-6 (untyped linkage) | Typed structural invariant failures; never-resolve exactness | Discovery/Resolution (earliest applicable) |
| BV-8 (replay conversion) | Typed behavioural invariant failure; FM-1..FM-5 consumed unchanged | Replay path — Understanding concerns only (R-4) |
| BV-11 (silent acceptance attempt) | FF-9 fail-closed | Provenance evaluation at the receiving domain |

Consistency claims: (i) every realisation above is a member of the
accepted class set {FF-1..FF-10} ∪ E-classified ∪ typed-invariant
failures — **no new failure class** is introduced (DP-6-2-e; :8:7 D-4);
(ii) classification follows the consumed precedence (earliest applicable
layer, exactly once); (iii) replay-path violations classify through
FM-1..FM-5 as consumed, with no boundary exception (:8:5 D-6; commission
§10).

## 5. Escalation conditions

A typed, fail-closed refusal is **local containment**. Escalation is a
separate, governed act — the violation (or its proposal) is routed, not
absorbed. Escalation occurs when:

| ID | Condition | Route |
|---|---|---|
| **EC-1** | A boundary violation is observed in an accepted artefact, accepted realisation or certified estate element (i.e. the accepted baseline itself appears to violate BV-1..BV-12) | D-CON-1 **CR-3** → Authority review (B-5); never patched locally; the affected baseline's accepted status is suspended for the affected concern pending disposition |
| **EC-2** | A violation attempt implies an authority-flow claim (BV-3) — some actor treats designation, consumption, resolution or provenance as conferring authority | **CR-3** (B-5): authority-granting semantics are barred (C-4) and only the Authority can dispose of an authority claim |
| **EC-3** | A proposed mechanism would require a crossing outside BV-1..BV-12 or a failure class outside the accepted set (i.e. the catalogue appears incomplete) | **CR-3**: the gap is a constitutional question about the boundary model, never resolved by local invention |
| **EC-4** | Recurrence: the same violation class recurs across distinct accepted consumers, suggesting the consumed doctrine under-determines the boundary | **CR-3** with recurrence evidence; systemic, not local |

Escalation never executes the prohibited crossing "to see what
happens": the fail-closed refusal stands at every stage of escalation.

## 6. CR-3 routing conditions

D-CON-1 CR-3 is the sole route for constitutional ambiguity at the
Engram Boundary (BP-5; B-5). Routing conditions:

| ID | Condition | Instance in this work unit |
|---|---|---|
| **CC-1** | A construct cannot be classified as artefact-side or Engram-side under the consumed definitions (AD-2/AD-3) without local invention | None encountered — classification was determinate for every examined construct |
| **CC-2** | Consumed governing texts diverge in what they label or require, and consuming both verbatim is indeterminate without reinterpretation | **RC-8-6-1** — DP-6-5's boundary-claim rows and the AD-4 ratified B-1..B-5 rule text assign the same labels to differently-scoped subjects; D-7 handles this by covering the union of both readings and routing the divergence (D-7 §3; D-9 §3) |
| **CC-3** | A proposed crossing or failure falls outside the closed catalogues (§3 closure condition) | EC-3 |
| **CC-4** | Applying consumed law to a concrete case is indeterminate — two verbatim-consistent readings yield different fail-closed outcomes | None encountered beyond CC-2 |

Routing discipline: CR-3 routing **resolves nothing locally**; it
records the ambiguity, the consumed texts, and the indetermination, and
places disposition with the Authority. The fail-closed posture holds
while routed.

## 7. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-7 Boundary-violation catalogue is complete | **PASS** (specification grade; behavioural witnesses are :8:8/:8:V-01 obligations, D-7 EB-7) | §3 (BV-1..BV-12 with closure claim), §5 (escalation), §6 (CR-3 conditions) |
| S-6 Boundary violation catalogue established | **PASS** | §3–§6 |
| C-1 No accepted baseline weakened | **PASS** | §2–§4 — classification through consumed models only; no model amended |
| C-3 Boundary doctrine remains unchanged | **PASS** | B-1..B-5 applied as ratified; §3 maps violations *to* doctrine, never rewrites it |
| C-5 Fail-closed posture maintained | **PASS** | §3 (all realisations fail closed), §5 (escalation never executes the crossing) |

*End of D-6.*
