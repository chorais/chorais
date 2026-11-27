# ECOS-F:8:8 — D-5 Validation Readiness Review

> Work unit: **ECOS-F:8:8** — Specification Sufficiency & Realisation
> Readiness Review (review commission). Commission:
> **AUTHORITY-ECOS-F-8-8-COMMISSION-01** (verbatim at this directory:
> `ECOS-F-8-8-commission-authority-act.md`). Date: 2026-11-27.
>
> **REVIEW COMMISSION — REVIEW ONLY.** This deliverable performs
> assessment only: it implements no runtime machinery and no
> Understanding capability; it alters no replay, trust or provenance
> doctrine, no Registry Architecture, no accepted ECOS-F:8 output, no
> ADR and no D-CON register (commission §6). Settled authority
> positions are consumed by citation, never reinterpreted. It scopes
> nothing implicitly: ownership transfers and pathway selections are
> recommendations for Authority determination only.
> **D-5-specific disclaimer:** the readiness verdict below is advisory
> evidence for the Authority's successor determination (commission §9);
> it commissions no validation work package, re-scopes no :8:V-01
> charter, and does not open, defer or redefine any validation
> activity. Routed concerns are cited as routed and are never resolved
> here.

---

## 1. Commission question answered

This deliverable answers commission §4 **Q6** ("Is Independent
Validation possible today? — Evaluate whether ECOS-F:8:V-01 can
meaningfully validate the accepted estate in its present form"). It
serves acceptance criterion **AC-8-8-5** (Validation readiness
determined), formal criterion **C-3** (All closure pathways evaluated —
in the specific sense that the validation gate of every pathway is
assessed), and success conditions **S-4** (Validation readiness is
explicit) and **S-6** (the Authority can determine whether :8:V-01 is
the next activity) (commission §7, §8).

## 2. What :8:V-01 is, per the record

- The work-package definition reserves `ECOS-F:8:V-01` as "Independent
  Validation" — "Independent validation of the tranche claims and
  certification package, **per the ECOS-F:7 precedent**"
  (work-package-definition §2, §1). The :7 precedent validated a
  realised, CP-4-certified estate: the claims :8:V-01 exists to
  validate are claims about **capability**, not merely about documents.
- The accepted record sequences V-01 after a certification package:
  the wave review §7 (:8:8 then :8:V-01), :8:7 review §5 (L337–347),
  :8:5 review §6, and :8:6 review §6 (L414–417: :8:8 "is expected to
  prepare ECOS-F:8:V-01") all position :8:V-01 downstream of
  Certification Evidence Assembly consuming produced evidence.
- :8:1 D-7's evidence-integrity rule fixes the division of labour:
  "no claim made by the matrix — **:8:8 assembles, :8:V-01 validates**."

## 3. The estate in its present form (consumed posture)

The tranche's accepted posture is specification-complete and
zero-code:

- :8:0..:8:7 all COMPLETE · ACCEPTED; the closure-critical sequence is
  "complete **at specification grade**" with "final certification
  reserved to later stages" (:8:6 review AD-9, L335–351).
- Zero code files amended; Lattice at certified commit 68f3ae6; no code
  implementation authorised or accepted under ECOS-F:8 (wave review
  RF-8; :8:6 review §5 L377).
- M6-4/M6-5/M6-6/M6-8 hold **accepted preparatory evidence only**,
  with "Final milestone certification remains future work" (wave
  review AD-5, L229–241).
- M6-10 has both evidence halves **defined**: replay half E-1..E-5
  (adopted :8:5 review AD-7) and Engram half EB-1..EB-8 (adopted :8:6
  review AD-6) — but both models state the evidence is
  "Obligation recorded — behavioural demonstration grade", not
  produced (:8:5 D-7 §5; :8:6 D-7 §6).
- CP4-C1..C8 floor intact; no CP-5 introduced (:8:6 review RF-9,
  L158–190).
- Lattice check (D-4 §2): no Understanding production machinery, no
  `ecos/understanding` namespace, no provider framework in the
  certified estate; Understanding is a recorded standing-pause surface
  in the FA contract file (`fa-knowledge.yaml` L10–14, L708–712,
  L843–859).

## 4. Q6 — Verdict: :8:V-01 is **not ready** in the present form

**Verdict: NOT READY — Independent Validation of the tranche claims is
not meaningful today.** RECOMMENDATION — AUTHORITY DETERMINES. Four
grounds, all record-cited:

1. **There is no behaviour to validate.** The tranche claims M6-1..M6-10
   make are claims about realised capability (class deterministic,
   admission-governed, provenance-carried, replay-demonstrated,
   boundary-integrity demonstrated). The certified estate contains no
   instance of the Understanding Artefact class and no machinery that
   could produce one (D-4 §2, §3 UUC-1). A :7-precedent validation
   over this estate would validate **documents** — the specification
   estate's internal coherence — not behaviour. That is a different
   activity from the V-01 of record (§2 above).
2. **The certification package V-01 exists to validate does not exist.**
   :8:V-01 validates "the tranche claims **and certification package**"
   (WPD §2). The certification-evidence assembly (the original :8:8
   activity) was displaced by this commission's re-scope and is not yet
   executed (D-4 §3 UUC-4); :8:6 review §6 expected :8:8 to consume
   "E‑1..E‑5 replay evidence, EB‑1..EB‑8 boundary evidence" — none of
   which has been produced (:8:5 D-7 §5; :8:6 D-7 §6). Running V-01 now
   would invert the recorded sequence (assemble → validate) into
   (validate → nothing assembled).
3. **M6-10 is expressly uncertifiable until its evidence exists.**
   :8:5 review AB-2: "M6-10 cannot yet be certified" pending :8:6
   completion and evidence; :8:6 review AB-3: "M6-10 cannot yet achieve
   final certification until evidence assembly and validation complete."
   Both reviews mark this "a tranche-level closure dependency." The
   dependency ordering is evidence-production → assembly → validation;
   validation cannot precede its own input.
4. **The routed-concern posture makes premature validation
   evidence-unsafe**, not merely incomplete (§5 below): the
   carriage-shape ambiguity is "designated for demonstration-stage
   evaluation" (:8:5 review AB-1, AD-9) — the demonstration stage has
   not run — and RC-8-6-1's disposition is "recommended before or
   during :8:8" (:8:6 review AB-1), i.e. before the assembly V-01 would
   validate.

### 4.1 What the routed concerns imply for validation evidence

| Routed concern | Recorded posture (cited, never resolved) | Implication for :8:V-01 |
|---|---|---|
| **RC-8-6-1** boundary-claim labelling divergence (DP-6-5 rows vs AD-4 B-1..B-5 labels) | Routed under D-CON-1 CR-3; non-blocking for evidence production and assembly (:8:6 review AB-1, AD-8); the evidence model covers the union of both texts (:8:6 D-7 §3–§4); disposition "recommended before or during :8:8" (:8:6 review AB-1) | Validation of B-1..B-5 claims is labelling-independent if the EB-union corpus is produced, but an **undisposed labelling divergence inside a certification package** handed to an independent validator is avoidable ambiguity — disposition before assembly keeps the validated claims unambiguous |
| **Replay-input carriage-shape ambiguity** | Routed under CR-3; "designated for demonstration-stage evaluation"; "the ambiguity affects future behavioural demonstration" but not the accepted replay definitions (:8:5 review AB-1 L204–227; AD-9 L315–321) | The ambiguity is scoped **to the demonstration stage** — the very stage whose absence makes V-01 premature. E-1..E-5 evidence (byte-identity replay, pinned-input carriage) is exactly the activity it affects; validation before the demonstration stage would validate against an unexercised ambiguity |
| **Serialisation format NOT adopted** (RC-3 semantic-only posture; ADR-0157 D-11 "explicit and permanent for this ADR"; :8:2 D-1 §6) | No serialisation, envelope or transport format is adopted or recommended anywhere in the accepted estate; the specification is semantic-only (ADR-0151 D-8 semantic conformance) | E-1's byte-identity replay demonstration ("verified by canonical-digest comparison", :8:5 D-7 §3 E-1) presupposes a canonical representation of the artefact at demonstration time. With no format adopted, the realisation/evidence work must either adopt a demonstration-scoped canonical representation (an Authority-visible decision, since the corpus posture is "no corpus format adopted", :8:0 D-9 RC-6) or re-scope byte-identity to the semantic-equivalence surface. This is an evidence-design question the Authority should see before V-01; it is flagged, not resolved |
| **AC-08-2 / ADR-C11 bar** (RC-4, :8:1 D-8 register; standing per wave review AN-3) | Discovery-materialisation, visibility-scope, retrieval-ranking and discoverability-policy work is barred; "no F:8 work proceeds against it" | V-01's scope must inherit the bar: independent validation must not contact the barred territory, and any validation finding that pulls it toward that territory routes (CR-3), never proceeds |

### 4.2 Could a specification-grade validation be meaningful?

For completeness (C-3): the Authority *could* commission an
independent validation scoped to the **specification estate** — e.g.
coherence of the accepted specifications against ADR-0151..0159 and the
D-CON models, invariant-catalogue completeness, dependency-chain
consistency. The record supports the estate's specification quality
(all :8 work units accepted; DP chains adopted as governing, :8:7
review AD-7/AD-8), so such a validation is *possible*. But it would not
be the V-01 of record (which validates "the tranche claims and
certification package, per the ECOS-F:7 precedent", WPD §2) and would
require an explicit Authority re-scoping act. This review records the
option for completeness without recommending it as a substitute for
behavioural validation of the M6 family — that judgement is the
Authority's (commission §9).

## 5. Validation prerequisites (what would make :8:V-01 meaningful)

In recorded order (consumed from the accepted sequence; full
prerequisites catalogue with closure/implementation/evidence split is
D-6 §7):

1. Behavioural evidence corpora produced at certified grade:
   **E-1..E-5** (DP-5-5-a..e realised) and **EB-1..EB-8** (DP-6-5 rows
   realised) — including certified-grade re-realisation of
   demonstration machinery (AP-6) and evidence entering through the
   admission pipeline (:8:5 D-7 §4; :8:6 D-7 §5).
2. The certification package assembled (the original :8:8 activity:
   CP4-C1..C8 floor re-demonstration + Understanding Capability
   Extension, M6-9 three-provider equivalence preserved; no new
   certification family, no CP-5 — :8:6 review RF-9).
3. Routed-concern dispositions the Authority elects to require before
   validation: RC-8-6-1 (recommended before/during :8:8, :8:6 review
   AB-1); the carriage-shape ambiguity (must be exercised and resolved
   by, or during, the demonstration stage it is designated for — :8:5
   review AD-9); a canonical-representation decision for byte-identity
   evidence consistent with the RC-3 semantic-only posture.
4. F9-FC6 provider-framework disposition where realisation exercises
   providers (E-5 provider-independence evidence needs an owner of
   record — D-4 §4 UUC-5).
5. :8:V-01 commissioned per the :7 precedent, with scope inheriting the
   AC-08-2/ADR-C11 bar (§4.1) and the thirteen pauses untouched.

## 6. Summary determination (recommendation posture)

**:8:V-01 is NOT READY.** The estate is specification-complete and
zero-code; both M6-10 evidence halves are defined but unproduced; the
certification package V-01 exists to validate has not been assembled;
the routed concerns that govern evidence quality (carriage shape,
RC-8-6-1, serialisation posture) are all anchored to the demonstration
or assembly stages that have not yet run. Validation today would be
validation of documents under the name of a validation-of-behaviour.
The readiness gap is closable — the prerequisites are catalogued and
trace to adopted, binding evidence models — but closing it is
realisation work (D-4 UUC-1..UUC-4; pathway analysis in D-6). This
verdict is evidence for the Authority's determination; it commissions
nothing (commission §9).

## 7. Acceptance-criteria mapping

| Criterion | Status | Evidence |
|---|---|---|
| AC-8-8-5 Validation readiness determined | **SATISFIED** | §4 verdict (NOT READY) with four record-cited grounds; §4.1 routed-concern implications; §5 prerequisites |
| C-3 All closure pathways evaluated (validation gate of each) | **SATISFIED** | §4.2 (specification-grade validation option recorded for completeness); §4–§6 (validation gate assessed for the present estate); pathway-level evaluation itself is D-6's subject, cross-referenced |
| S-4 Validation readiness is explicit | **SATISFIED** | §4, §6 |
| S-6 Authority can determine whether :8:V-01 is the next activity | **SATISFIED** | §4 verdict + §5 prerequisites; S-6's alternative (":8:9+ realisation work") analysed in D-6 |

*End of D-5.*
