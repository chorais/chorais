# ECOS-F:12:A — D-6: Chartering Recommendation

**Tranche:** ECOS-F:12 — Topology and Knowledge-System Architecture
**Work unit:** ECOS-F:12:A — Deferred Concern and Future-Scope Analysis
**Commissioned by:** AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 (AD-12-A-1)
**Deliverable:** D-6 of D-1..D-6 (commission §4)
**Date:** 2026-12-01
**Classification:** Recommendation-grade — **this document is NOT the F:12 charter.** Per SD-12-A-1 the analysis is reviewed with the Authority first; per SD-12-A-2 the charter is drafted only after that review. Commission §7 restrictions observed throughout: no doctrine defined, no architecture approved, no capability implemented, no final charter drafted.

---

## 0. Inputs

D-1 (deferred concerns DC-1..DC-12) · D-2 (routed estate, four obligation
classes) · D-3 (fifteen-area capability map, dependency spine) · D-4 (gap
register GA-1..GA-9, unknowns U-1..U-4) · D-5 (F:12/F:13 boundary).
Verified anchors: F12-RFC-REG-01 record; AUTHORITY-ECOS-F-12-MANDATE-REVISION-01
(§5, §6, §7); PROGRAMME-COMPLETION-PATH-01 §1/§2/§3; F:11 closure chain
(AD-CLOSE-1, SD-CLOSE-2); HN-1..HN-3; RC-11-1..RC-11-3; FL-11-1.

---

## 1. Mandatory questions (commission §5) — answers

**Q1. What belongs in F:12?**
Determination work over the deferred/routed estate: topology model
determination (GA-9); sub-lattice semantics in/out for 1.0 (GA-3, mandate
F12-A/B); addressing scheme determination (GA-6); registry architecture,
families and taxonomy review (F12-RFC-REG-01 areas); federation, mesh and
authority-delegation determinations under the mandate §6 distinction; the
F12-C materialise/skip determination (PATH-01 §3); Lattice ↔ Chorais
boundary determination (GA-7); disposition of unknowns U-1..U-4. Full
allocation table: D-5 §3.

**Q2. What must not belong in F:12?**
Anything requiring a pause lift; distributed execution, agent coordination,
workflow orchestration or Chorais-side capability (mandate §5/§6); F:13's
whole-register conformance and CP-F certification; ECOS-G/H/I; Register
mutation; premature chartering (this charter recommendation included —
SD-12-A-2 governs). D-5 §4.

**Q3. What must be deferred to F:13?**
Integration, hardening, whole-register conformance and CP-F programme
certification (PATH-01 §1/§2); M-9; certification of any surface F:12
determines should exist. Realisation of F12-C capabilities, if ever
determined necessary, would follow separate authorisation and pause
disposition — not bundled into F:12's review.

**Q4. What dependencies exist?**
The spine (D-3 §2): topology → sub-lattices → addressing → discovery →
registry architecture → federation → mesh, with governance (trust
boundaries, delegation) and collaboration (knowledge-system discovery,
Lattice ↔ Chorais) as converging side-spines. Procedural dependency: any
Store-semantics touch triggers RC-11-1..RC-11-3.

**Q5. What architectural principles connect these concerns?**
The estate already holds them: repository truth first and fail-closed
(INV/FP estate); registry posture never grants authority (RM-5); no
operation mutates the register (RM-12); single-node refusals until topology
is determined (GE-13); mesh reasoning ≠ mesh execution (mandate §6);
SP-4 non-assessment for any future record surface (FL-11-1); CR-5
provenance monotonicity and CR-8 additive versioned evolution as the only
sanctioned change modes.

**Q6. Can a coherent topology model be identified?**
Ingredients exist (GA-9); the model itself does not. Analysis finding: yes,
a coherent model is *identifiable in principle* — the mandate's sub-lattice
definition plus the estate's single-node refusals give it a boundary — but
producing it is precisely F:12's first review outcome, and it must be
review-grade, not doctrinal, until the Authority adopts it.

**Q7. Can mesh concerns be reduced to sub-lattice concerns lifted across
trust boundaries?**
Unproven (U-1). The estate is consistent with the reduction (mandate §5
defines sub-lattices without mesh; §6 separates reasoning from execution;
AD-12-OPEN-3 records the hypothesis) but nothing demonstrates it. D-6
recommends this as the F:12 charter's **first review question**, not its
premise.

**Q8. Is discovery a prerequisite for federation?**
Analysis finding: yes at the architecture level — federation requires
discovering what exists beyond the local estate, and the estate's discovery
(F:6) is single-estate. Subject to Authority determination.

**Q9. Is federation a prerequisite for mesh participation?**
Analysis finding: yes for cross-lattice mesh; no for intra-lattice mesh —
mandate §6 permits mesh *reasoning* within a single lattice without
federation, which is the exact shape of the AD-12-OPEN-3 hypothesis.
Subject to Authority determination.

**Q10. What is required for Lattice ↔ Chorais alignment?**
Minimum: a determined collaboration boundary (GA-7) — what each system
exposes to, consumes from, and may mutate in the other; a shared addressing
or naming reference if any cross-system reference is permitted (GA-6); and
a decision on whether registry interoperability (F12-RFC-REG-01) is part of
1.0. Nothing in the estate today defines any of these; the mandate places
Chorais outside sub-lattice non-scope, so the boundary is currently
"separate systems" by default, not by determination.

---

## 2. Recommended F:12 Charter (shape only — NOT the charter)

**Recommended tranche thesis:** *F:12 determines the 1.0 shape of the
lattice — which foundational capabilities exist, which are explicitly
deferred, which are recorded as not needed — preserving the mandate §6
distinction and leaving F:13 a fully determined estate to certify.*

**Recommended charter shape** (work units, subject to Authority amendment):

| Proposed work unit | Content | Authority gate |
|---|---|---|
| :12:1 — Topology determination | Produce a review-grade topology model from GA-9 ingredients; answer Q7 (AD-12-OPEN-3 hypothesis) explicitly | Review + Authority determination before :12:2 |
| :12:2 — Sub-lattice and addressing determination | In/out determination for 1.0 (GA-3, GA-6); if "in", specification estate per F:11 precedent (definition → spec → realisation → verification → certification → validation chain) | Separate Authority commission for any realisation |
| :12:3 — Registry architecture review | Disposition each F12-RFC-REG-01 capability area individually (families, taxonomy, federation, delegation, interoperability) against RM doctrine and CR-8 | Review; no Register mutation without Authority act |
| :12:4 — F12-C terminal-state determination | Materialise / skip-with-record / defer determination per PATH-01 §3; no pause lift | Authority act for any materialise |
| :12:5 — Collaboration boundary determination | Lattice ↔ Chorais boundary (GA-7) + SP-4 observability posture determination (GA-5) | Review |
| :12:6 — 1.0 completeness determination | Disposition U-1..U-4; assemble the determined 1.0 shape; confirm no dangling references | Authority determination of record |

**Recommended charter restrictions** (in addition to standing ones): no
pause lift; no doctrine adoption without Authority act; no Store-contract
modification outside CR-8; no realisation without a separate commission;
restart chain binding on any Store-semantics change.

**Recommended success criteria:** every spine item (D-3 §2) carries an
explicit determination; every unknown U-1..U-4 dispositioned; F:13
receives no undetermined architecture (D-5 B-R-4); PATH-01 §3 terminal
state reachable.

---

## 3. Recommended F:13 backlog (for the F:13 charterer, not binding)

1. Whole-register conformance estate (PATH-01 §2) against whatever register
   shape F:12 leaves.
2. Integration and hardening of the full realised estate, including
   provider equivalence continuation (filesystem/SQLite/PostgreSQL posture).
3. Certification of any SP-4-conformant observability surface if :12:5
   determines one should exist.
4. Digest-depth assurance scoping decision (FL-C-1 / POST-1.0 routing).
5. M-9 acceptance-model proposal (F:13 completion milestone) — following
   the M-8/M-11 precedent of proposal → ratification.
6. CP-F assembly against the certified corpus.

---

## 4. Recommended deferrals

- **DP-1/DP-V-4 `ecos/platform` registration** — keep separable from
  architecture review; schedule as a routine Register-governance decision
  (D-1 DC-2).
- **F12-C realisation** — defer behind :12:4's terminal-state determination
  and standing pauses (TA-01, IA-01, ADR-0137, six-peer-root adjacency).
- **GA-1 identity and GA-2 snapshot runtime** — defer capability work;
  record attachment points (HN-1, HN-3) in the :12:1 topology model.
- **L2-R-1..R-4 mandate risks** — carry into :12:4 as 2.0-trajectory
  context, not 1.0 scope.

---

## 5. Recommended future reviews

- **Federated Registry Architecture review** (F12-RFC-REG-01 areas, :12:3)
  — the review the deferred record has awaited since F:11 (SD-CLOSE-2).
- **Mesh-semantics review** (:12:1) — first review question: the AD-12-OPEN-3
  reduction hypothesis, per Q7.
- **F:12/F:13 boundary confirmation review** — after :12:2/:12:4
  determinations, confirm the F:13 entry estate before F:13 chartering
  (D-5 §5 B-R-4).
- **Lattice ↔ Chorais alignment review** (:12:5) — with Chorais-side
  participation determined by the Authority (U-4 scope question).
- **POST-1.0 assurance review** — digest-depth and observability posture
  continue their recorded routing.

---

## 6. Executor posture statement

This recommendation: defines no doctrine, approves no architecture,
implements nothing, drafts no final charter, lifts no pause, mutates no
Register, exercises no F:12 authority beyond the opened review domain and
this commissioned analysis. Lattice `56e0536` clean throughout; Register
Revision 14; thirteen pauses UNLIFTED. The estate is submitted for
Authority review per **SD-12-A-1**; charter drafting awaits **SD-12-A-2**.

*End of ECOS-F-12-A-d6-chartering-recommendation.md — recommendation-grade; awaiting Authority review.*
