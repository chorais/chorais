# ECOS-F:8:0 — D-9 Authority Recommendation Package

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Deliverable D-9 (commission §5): A1 recommended
> authoritative artefact definition · A2 recommended adaptations ·
> A3 recommended non-adaptations · A4 recommended certification posture ·
> A5 recommended successor work-unit sequence.
>
> **RECOMMENDATIONS ONLY.** Nothing here grants, opens, amends or
> authorises. Authority remains external (commission §8: "No successor
> work package is implicitly authorised").

---

## A1 — Recommended authoritative artefact definition

Adopt the D-8 specification (D-8 §1–§9), whose core is:

> **The Understanding Artefact** = the durable, descriptive output record
> of an Understanding Event — the persisted realisation of the ACA-09 D-1
> output layer (Understanding Results / Candidates / Signals) — exactly
> one class for ECOS-F:8 (DI-C), deterministic, provenance-carried
> (PR-1..PR-6, CR-5), grant-free (Boundary Clause), admission-governed
> (named pipeline via ECOS-CON-ADM-01, CR-9 deltas), seam-resolved
> (M6-7), certification-traceable (CP-4 lineage + Understanding
> Capability Extension, DI-A).

Grounding: D-1 (full definition + M6 traceability), D-2 (historical
continuity — the class is the historical Understanding-output concept
preserved and re-scoped, not a redesign), D-6 (not an Engram; never
constructs), D-5 (consumption model).

## A2 — Recommended adaptations to the original design

Preservation-first; every adaptation is justified by a certified ADR,
POST-7-RESTART reconciliation finding, demo evidence or recorded
programme evidence (commission §2), with locators in D-2 §3:

| # | Adaptation | Historical concept | Certified driver |
|---|---|---|---|
| 1 | Identity encoding replaced by `namespace/name@version` | Flat `Id/Name/Version` structures (UM L1086–1143) | ADR-0151 D-1/D-3 |
| 2 | Candidate promotion re-scoped to admission-governed persistence | "Owning systems decide" promotion (UM L964–988) | ADR-0154; ECOS-CON-ADM-01 §3/§5 |
| 3 | Stored trust metadata eliminated from the artefact surface | Engram trust metadata (EM §15 L749–775); trust-keyed governance thresholds (GM §10); KF provenance/authority/confidence levels | ADR-0157 D-2/D-5/D-6; ECOS-CON-TRUST-01 §5 |
| 4 | Provenance replaced by the PR-1..PR-6 carriage floor | KF L155–183 level vocabularies; partial-lineage validity (UM L809–834) | ADR-0157 D-4/D-5 (FF-9 fail closed); CR-5 |
| 5 | Determinism confined to the deterministic profile for F:8 | Determinism-profiles menu (UM §12) | DI-C; M6-2; BC-7 |
| 6 | Discovery consumption confined to candidate sets; retrieval-optimisation/materialisation surfaces not consumed | Materialised Engram caches, decay-ranked discovery (EM L1313–1331, L1184–1198) | ADR-0156 D-1/D-3; ECOS-CON-DIS-01; GC-12/13 |
| 7 | Addressing re-scoped to typed references + Registry Seam | Direct fabric references, no seam (historical contact F.5) | ADR-0152 D-A/D-D/D-I; M6-7 |

**Authority decision items arising (recommended for settlement in the
next act):**

- **DI-N (proposed): namespace selection** for the class (ADR-0152 D-G;
  D-8 §3).
- Settlement of the D2-5 instrument-form question in the course of the
  class grant (EXEC L119–129; D-8 §8).
- Disposition of the AC-08-2/ADR-C11 live item before any
  discovery/materialisation-contact work (EXEC L301–306; D-2 RC-2) —
  may remain open for F:8's non-contacting scope, but should be recorded
  as noted by the Authority.

## A3 — Recommended non-adaptations (consumed unchanged)

The core model survives intact — adaptation was **not** required for:

1. The Understanding output model and Event→Results/Candidates/Signals
   chain (ACA-09 D-1 — binding).
2. Zero-to-many Engrams via separate Engram Construction (ACA-09 D-2).
3. The Understanding/Engram separation and reference-not-copy principle
   (IA-05 §13/§14; EM L189–233) — the Engram Boundary needed **no
   adaptation** (D-6 §5.1).
4. "Understanding may propose. Owning systems decide." (UM L986–988).
5. The Event-as-execution-artefact and Providers-not-Registry-Artefacts
   postures (UM L1020, L1148–1163).
6. Determinism-as-property-of-the-Event (UM L721–723) and the replay-is-
   an-Understanding-concern principle (UM L781–783).
7. Governance-owns-Trust (GM L70–74) — realised, unchanged, through the
   ADR-0157 layer model.
8. Record-class-grant-by-authority-determination pattern (ACA-09
   D-3..D-6) — reused for the F:8 class.
9. Dormancy-without-identity-loss (EM F:5.10) — Engram-side, untouched.

## A4 — Recommended certification posture

Adopt D-8 §8:

1. Certification shape per DI-A — CP-4 Certified Estate + Understanding
   Capability Extension; CP4-C1..CP4-C8 floor re-demonstrated; no new
   certification family/boundary.
2. Milestone evidence = M6-1..M6-10 verbatim (DI-B), with Deterministic
   Replay and Engram Boundaries closure-critical (CA-4; :8:5/:8:6).
3. Class grant via an authority determination on the ACA-09 D-3..D-6
   pattern; schema governance via the ADR-0140 contract family (ACA-09
   D-6 L404–444).
4. Replay evidence model per D-7 §2 (certified-grade re-realisation of
   demo patterns; AP-6 caveat observed).
5. Admission-delta classification through CR-9 recorded as certification
   evidence (M6-5; ECOS-CON-ADM-01 §5).

## A5 — Recommended successor work-unit sequence

Recommended sequence over the proposed chain
(`ECOS-F-8-work-package-definition.md` §2–§3), **none opened by this
package**:

| Order | Work unit | Why next | Consumes |
|---|---|---|---|
| 1 | **ECOS-F:8:1** — Understanding Artefact Class Definition | The D-8 proposal needs authority settlement (definition + DI-N namespace + grant instrument) before realisation | :8:0 deliverables; ADR-0151/0152; ACA-09 |
| 2 | :8:2 Discovery Candidate-Set Consumption · :8:3 Admission Integration · :8:4 Provenance Carriage (parallelisable) | Independent consumption surfaces; each traces to its BC record | ECOS-CON-DIS/ADM/TRUST-01 |
| 3 | :8:7 Registry Seam Resolution & Trust Consumption | Depends on the class existing and being admitted | ADR-0152/0157 |
| 4 | :8:5 Deterministic Replay · :8:6 Engram Boundaries (closure-critical) | Demonstration work units over the realised class | D-7/D-6 models; demo patterns at certified grade |
| 5 | :8:8 Certification-Extension Evidence Assembly → :8:V-01 Independent Validation | Aggregate evidence; CP-4 floor re-demonstration | DI-A model; :7 validation precedent |

Non-sequenced: RE-EVALUATE → ECOS-F:9 (R-4/EX-1); provider onboarding →
ECOS-G (BC-5/EX-5); no :8 work unit touches discovery grammar/runtime,
federation runtime, doctrine, ADRs, D-CON models or any standing pause.

## 6. Routed-concerns register (consolidated for authority attention)

| # | Concern | Source | Route |
|---|---|---|---|
| RC-1 | Stored-trust surfaces in the historical estate; any F:8 field approaching a trust surface | D-2 #19/#21/#22; D-5 §5 RC-D | D-CON-1 CR-3 at design time; ADR-0157 prevails |
| RC-2 | AC-08-2 / ADR-C11 LIVE at Medium — no ACA-09 scoping statement for discovery/visibility | EXEC L301–306 | Authority-owned live item; no F:8 work proceeds against it |
| RC-3 | ACA-09 D2-5 instrument-form question (granting instrument) | EXEC L119–129 | Authority item; settle with the class grant |
| RC-4 | Non-deterministic understanding profiles outside F:8 | D-2 #13 | Any future class requires separate authority commissioning |
| RC-5 | Namespace selection (DI-N proposed) | ADR-0152 D-G | Authority decision in the next act |
| RC-A | Arbitrate has no seam equivalent; class requires none | ECOS-CON-ADM-01 §4 D2 | New Realisation Activity if ever needed — authority-commissioned |
| RC-B | ADR-0154 D-10 migration items (OB-2/OB-4/OB-7) | ECOS-CON-ADM-01 §4 D4 | Authority-reserved; excluded from successor tranches |
| RC-6 | Historical F.12 Chord declaration format for understanding artefacts remains deliberately undefined | D-2 #28 | Serialisation/format is work-unit concern (DI-C); no corpus format adopted (ADR-0157 D-11) |

## 7. Expected successor authority act (commission §8)

The commission anticipates **AUTHORITY-ECOS-F-8-1-COMMISSION-01** or
**AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** "depending upon the findings
of ECOS-F:8:0."

**Recommendation: AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01**, acting on
the D-8 specification, because:

- The findings are complete and settled enough to approve the artefact
  specification as a whole (D-1..D-7 all answered; success conditions
  §7 of the commission met — see the execution record);
- The remaining open items (DI-N namespace; D2-5 instrument form; the
  class grant itself) are precisely the items an artefact-approval act
  settles, whereas an :8:1 commission would inherit unresolved
  definitional authority;
- Sequencing A5 keeps :8:1 as the first *execution* work unit **after**
  approval, preserving the charter discipline that class definition and
  boundary realisation precede realisation work.

This is a recommendation only; the Authority may alternatively
commission :8:1 directly.

*End of D-9.*
