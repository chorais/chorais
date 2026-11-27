# ECOS-F:8:8 — D-8 Authority Recommendation Package

> Work unit: **ECOS-F:8:8** — Specification Sufficiency & Realisation
> Readiness Review (review commission). Commission:
> **AUTHORITY-ECOS-F-8-8-COMMISSION-01** (verbatim at this directory:
> `ECOS-F-8-8-commission-authority-act.md`). Date: 2026-11-27.
>
> **REVIEW COMMISSION — REVIEW ONLY.** This package synthesises the
> findings of D-1..D-7 into findings, unresolved concerns and
> recommendations. It implements no runtime machinery and no
> Understanding capability; it alters no replay, trust or provenance
> doctrine, no Registry Architecture, no accepted ECOS-F:8 output, no
> ADR and no D-CON register (commission §6). Settled authority
> positions are consumed by citation, never reinterpreted. Every
> recommendation herein is RECOMMENDATION ONLY — the Authority
> determines; nothing is self-executing, and no pathway is selected by
> this work unit (commission §9: it shall not itself determine tranche
> closure).

---

## 1. Findings

**F-1 — Specification completeness (D-1; AC-8-8-1).**
The accepted ECOS-F:8 specification estate is **complete at
specification grade**. All seven governing model families (class
definition, admission, provenance, trust, replay, boundary,
certification mapping) plus the discovery-consumption, seam-resolution
and invariant estates (INV-8-1..INV-8-29) collectively form a complete
specification. Every open item (serialisation format; replay-input
carriage shape; RC-8-6-1 labelling divergence; EX-barred discovery
grammar) is a routed implementation/demonstration-stage concern or a
doctrine prohibition — **none is a specification-completeness gap**.

**F-2 — Capability realisation state (D-2; AC-8-8-2).**
All thirteen capability rows of the realisation matrix (record class;
identity/addressability; typed references; admission V-1..V-9; CR-9
classification; discovery consumption CS-1..CS-10; provenance
PR-1..PR-6, CR-5, FF-9; seam resolution FF-4; Layer-B trust
consumption; replay RP-1..RP-6, E-1..E-5; Engram boundary B-1..B-5,
EB-1..EB-8, BV-1..BV-12; invariants INV-8-1..29; certification mapping
M6-1..M6-10 / CP4-C1..C8) stand at **Specified**. Four rows (admission,
provenance carriage, seam resolution, trust consumption) sit over
realised certified Registry-Architecture substrate and are recorded as
**Specified (substrate realised; artefact path unexercised)**. Nothing
in ECOS-F:8 is Realised, Validated or Certified in the
Understanding-Artefact sense. **No accepted determination was altered**
(C-2).

**F-3 — Understanding does not exist as realised capability (D-3;
Q3).**
The Understanding Artefact **cannot currently be instantiated** within
the certified estate. Ground truth at lattice `68f3ae6` (clean,
read-only): zero occurrences of `ecos/understanding` in any Go source;
no UnderstandingArtefact type; no Understanding Event production,
persistence, replay or consumption machinery; no Engram-side
consumption path. The only Understanding-adjacent code is
`FA-UNDERSTANDING-EVENT` — a post-ratification-fabric **demo class**
(register notes record Understanding as a standing-paused deferred
surface) — plus boundary-exclusion language in
`internal/behaviour/collection.go` (ADR-0125). All six Q3 operations
(create, persist, admit, inspect, replay, consume) are **not
currently executable** for the Understanding Artefact.

**F-4 — Unrealised Understanding Capability catalogue (D-4; Q4;
AC-8-8-3).**
Five obligations, none realised:
- **UUC-1** Understanding Artefact realisation (create/persist/admit/
  inspect/replay/consume) — specified only.
- **UUC-2** Behavioural evidence production — E-1..E-5 (:8:5 AD-7) and
  EB-1..EB-8 (:8:6 AD-6) are defined, unproduced.
- **UUC-3** Certified-grade re-realisation of demonstration machinery
  (AP-6 evidence patterns).
- **UUC-4** Certification-evidence assembly (the originally anticipated
  :8:8 activity) — displaced by this commission's re-scope, not
  executed.
- **UUC-5** Understanding provider framework (**F9-FC6**, ACA-11) —
  recorded unowned, never assigned by any ratified act.

**F-5 — Implementation ownership (D-4; Q5; AC-8-8-4; C-4).**
RECOMMENDATION — AUTHORITY DETERMINES:
- **UUC-1..UUC-4 → ECOS-F:8**, as Authority-commissioned :8:9+
  realisation work under D-CON-1. Grounds: M-6 is ratified to :8; :8's
  closure criteria require the artefact path; the adopted evidence
  models designate their own production sites; DP-5/DP-6 dependency
  chains are binding (:8:7 review AD-7/AD-8). Transfer to :9 is
  unsupported: :9 *consumes* understanding outputs (the mandatory
  F:8→F:9 edge; TRANCHE-REFORMULATION-01 §3.2) and does not implement
  them.
- **UUC-5 → unowned**; requires explicit Authority disposition (ACA-11
  O6 recommends provider-architecture candidate commissioning when
  Understanding build begins).
- Flagged for any :8:9 commission: EX-2..EX-4 of the :8 work-package
  definition bars runtime/lifecycle work from :8; an explicit Authority
  ruling in the commission text prevents implicit scope aggregation
  (C-5).

**F-6 — Validation readiness (D-5; Q6; AC-8-8-5).**
**ECOS-F:8:V-01 is NOT READY.** Four record-cited grounds:
(1) no behaviour exists to validate — a :7-precedent validation would
validate documents, not capability; (2) the certification package
V-01 exists to validate was never assembled (UUC-4); (3) M6-10 is
expressly uncertifiable until evidence exists (:8:5 review AB-2; :8:6
review AB-3); (4) the routed concerns governing evidence quality are
anchored to demonstration/assembly stages that have not run. A
specification-grade validation is *possible* but would be a different,
Authority-re-scoped activity — recorded for C-3 completeness, not
recommended as a substitute.

**F-7 — Comparative delivery posture (D-7; AC-8-8-7).**
ECOS-F:5, F:6 and F:7 each attained **realised, validated and closed**
delivery (CP-2/M-3 with V-01 PASSED; CP-3/M-4 with adversarial V-01
PASSED; CP-4/M-5 with 0 blockers/0 material findings). ECOS-F:8 stands
at **specified, not realised**, with validation and closure pending —
a deliberate integration-first posture, but a materially different
delivery grade from its three predecessors.

**F-8 — Architectural preservation (C-2, C-6).**
No accepted :8 output, doctrine, ADR, D-CON register or Registry
Architecture element was altered. No implementation work was performed
(C-6). Routed concerns remain routed: RC-1 CLOSED; RC-2..RC-6
unchanged; RC-8-6-1 routed (non-blocking; :8:6 review AD-8);
replay-input carriage-shape ambiguity routed (:8:5 review AD-9,
designated for its demonstration stage).

## 2. Unresolved concerns (all routed — none resolved locally)

1. **RC-8-6-1** — boundary-claim labelling divergence (DP-6-5 rows vs
   AD-4 B-rule text): remains routed under D-CON-1 CR-3; disposition
   recommended before or during realisation-stage work.
2. **Replay-input carriage-shape ambiguity** — must be exercised by the
   demonstration stage it is designated for (:8:5 review AD-9).
3. **Serialisation posture** — ADR-0157 D-11 semantic-only stands; a
   demonstration-scoped canonical representation for byte-identity
   evidence is an Authority-visible decision (EP set, D-6 §7).
4. **F9-FC6 ownership** — unassigned; requires explicit Authority
   disposition (finding F-5).
5. **EX-2..EX-4 clarification** — any :8:9 realisation commission
   should rule explicitly on the boundary between record-capability
   realisation and barred runtime/lifecycle work (C-5).

## 3. Recommended closure pathway (Q7; D-6; AC-8-8-6)

**RECOMMENDATION — AUTHORITY DETERMINES. Path B, staged as a Path D
hybrid**, in four sequenced stages:

1. **Routed-concern dispositions** — RC-8-6-1 and any pre-realisation
   determinations the Authority elects (serialisation posture; F9-FC6;
   EX-2..EX-4 ruling).
2. **:8:9+ realisation package** — Authority-commissioned realisation
   of UUC-1..UUC-3 within ECOS-F:8 under D-CON-1, with prerequisites
   IP-1..IP-6 observed (D-6 §7).
3. **Certification evidence assembly** — production of E-1..E-5 and
   EB-1..EB-8 behavioural evidence; advancement of M6-4/5/6/8 beyond
   preparatory status; assembly of the M6-10 package (UUC-4).
4. **ECOS-F:8:V-01 Independent Validation** — against realised
   behaviour and the assembled certification package (VP-1..VP-5).

Path A (proceed directly to Validation) is impossible today — no
behaviour and no certification package exist to validate — and reduces
to the tail of this pathway. Path C (transfer to :9) inverts the
ratified ladder (M-6/:8 vs M-7/:9), circularises the mandatory F:8→F:9
consumption edge, walks into :9's recorded scope-aggregation watch
item (BRIEF; reformulation §3.2), and would require charter amendments
with no supporting record. Every element of the recommended pathway is
already ratified in kind: obligations fixed by adopted binding
evidence models, mechanism provided by D-CON-1 authority-commissioned
realisation activity, ownership fixed by the ratified baseline, and
commission S-6 itself anticipates ":8:9+ realisation work".

**Recommended tranche disposition:** ECOS-F:8 remains **OPEN ·
ACTIVE-TRANCHE**; closure is not yet ripe. The next eligible Authority
action is consideration of an **:8:9 realisation commission** (stage 2),
optionally preceded by the RC-8-6-1 disposition (stage 1). No successor
work package is opened by this review.

## 4. Prerequisites summary (Q7; full catalogue in D-6 §7)

- **Closure** — CP-1..CP-8: M-6 achieved; CP-4 extension with no CP-5;
  both M6-10 halves certified; M6-4/5/6/8 advanced from preparatory;
  M6-9 equivalence; CR-4/CR-8 traceability; pauses remain UNLIFTED.
- **Validation** — VP-1..VP-5: evidence assembly before validation;
  :7-precedent commissioning discipline; AC-08-2/ADR-C11 bar
  inherited; CR-3 routing discipline.
- **Implementation** (conditional on Path B/D) — IP-1..IP-6: Authority
  commission; EX-2..EX-4 ruling; F9-FC6 disposition; AP-6 re-realisation
  and admission-pipeline evidence; canonical-representation decision;
  no pause lifts.
- **Evidence** — EP-1..EP-8, including the Authority-electable
  dispositions listed in §2 above.

## 5. Acceptance-criteria mapping

| Criterion | Status | Evidence |
|---|---|---|
| AC-8-8-8 Authority recommendations complete | **PASS** | §1 F-1..F-8; §3 pathway + disposition; §4 prerequisites |
| C-1 All accepted ECOS-F:8 outputs consumed | **PASS** | §1 F-1/F-2 (D-1/D-2 corpora); D-1..D-7 inputs |
| C-2 No accepted determination altered | **PASS** | §1 F-8; consumed by citation only |
| C-3 All closure pathways evaluated | **PASS** | §3 (A, B, C, D evaluated with grounds) |
| C-4 Implementation ownership assessed explicitly | **PASS** | §1 F-5 per-obligation determination |
| C-5 No scope aggregation performed implicitly | **PASS** | §1 F-5 flag; §3 transfers recommendation-only |
| C-6 No implementation work performed | **PASS** | §1 F-8; review-only execution |

## 6. Success-condition support

S-1 (realisation state explicit): §1 F-2/F-3. S-2 (implementation gap
identified): §1 F-4. S-3 (ownership explicit): §1 F-5. S-4 (validation
readiness explicit): §1 F-6. S-5 (closure readiness explicit): §3, §4.
S-6 (Authority can determine next activity): §3 recommendation with the
decision reserved to Authority.

*End of D-8.*
