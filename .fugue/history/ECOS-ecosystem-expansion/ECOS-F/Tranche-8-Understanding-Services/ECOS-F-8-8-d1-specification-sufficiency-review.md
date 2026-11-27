# ECOS-F:8:8 — D-1 Specification Sufficiency Review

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
> positions are consumed by citation, never reinterpreted. Any
> constitutional ambiguity encountered is routed, not resolved.
> This review assesses the completeness of the accepted ECOS-F:8
> specification corpus against commission Q1; it renders no closure
> determination (commission §9) and opens no successor work package.

---

## 1. Scope and consumed estate

This review consumes the entirety of the accepted ECOS-F:8 estate
(commission C-1). Per the tranche authority chain, work units
ECOS-F:8:0 through ECOS-F:8:7 are all **COMPLETE · ACCEPTED**
(AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01 §6 AD-1..AD-3;
AUTHORITY-ECOS-F-8-5-REVIEW-01 AD-1; AUTHORITY-ECOS-F-8-6-REVIEW-01
AD-1; AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-1). Each accepted output is
consumed as filed in this directory; nothing is re-derived, and no
accepted determination is altered (C-2).

The corpus assessed here comprises the seven specification families
named by commission Q1, plus the two cross-cutting estates (seam
resolution; invariant catalogue) that bind them:

| # | Family | Governing deliverables |
|---|---|---|
| 1 | Class definitions | :8:0 D-1 Understanding Artefact Definition Report, D-8 Artefact Specification Proposal; :8:1 D-1 Record-Class Specification, D-2 Typed Reference Model |
| 2 | Admission models | :8:1 D-4 Admission Contract Specification; :8:3 D-1 Admission Specification, D-2 Validation Obligation Realisation (V-1..V-9), D-3 CR-9 Classification Register, D-4 Admission Failure Catalogue |
| 3 | Provenance models | :8:1 D-3 Provenance Carriage Specification; :8:4 D-1 Provenance Specification, D-2 PR-1..PR-6 Carriage Model, D-3 Monotonicity Verification, D-4 FF-9 Failure Model |
| 4 | Trust models | :8:7 D-2 Trust Consumption Specification (Layer-B-only; use-time evaluation; FF-10 refusal posture), D-3 Trust–Provenance Separation Review |
| 5 | Replay models | :8:5 D-1 Deterministic Replay Specification (RP-1..RP-6; §5 pinned inputs; §6 replay phases; §7 what replay does not do), D-2 Replay Identity & Equivalence Model, D-6 Replay Failure Catalogue (FM-1..FM-5), D-7 M6-10 Evidence Model (E-1..E-5) |
| 6 | Boundary models | :8:0 D-6 Engram Boundary Review; :8:6 D-1 Engram Boundary Specification (B-1..B-5), D-2 Understanding–Engram Interaction Model (IP-1..IP-6; IX-1..IX-8), D-6 Boundary Violation Catalogue (BV-1..BV-12), D-7 B-1..B-5 Evidence Model (EB-1..EB-8) |
| 7 | Certification mappings | :8:1 D-7 Certification Mapping Matrix (M6-1..M6-10; CP4-C1..CP4-C8; Understanding Capability Extension); per-work-unit evidence packages :8:2 D-5, :8:3 D-5, :8:4 D-6, :8:5 D-8, :8:6 D-8, :8:7 D-5 |
| 8 | Discovery consumption (cross-cutting) | :8:2 D-1 Discovery Candidate-Set Consumption Specification (CS-1..CS-10), D-2 Discovery Surface Classification Report, D-3 Candidate Consumption Contract (consumer obligations S-1..S-8), D-4 Discovery-Prohibition Verification |
| 9 | Seam resolution (cross-cutting) | :8:1 D-5 Registry Seam Resolution Specification; :8:7 D-1 Registry Seam Consumption Specification (Revision-14 baseline; FF-4; FF-3 structurally unreachable; §7 no persisted locator) |
| 10 | Invariant catalogue (cross-cutting) | :8:1 D-6 Invariant Catalogue (I-A..I-F; INV-8-1..INV-8-29, corrected per AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01 AN-1) |

## 2. Q1 assessment — completeness by family

### 2.1 Class definitions — COMPLETE

:8:1 D-1 defines the record class as a deterministic, grant-free,
provenance-carried, admission-governed, seam-resolved,
certification-traceable durable descriptive output record of an
Understanding Event (SP-1 posture), with:

- identity binding `{namespace, name, version}` with namespace fixed
  `ecos/understanding` (SP-2) and version-in-identity (D-1; :8:1 D-1
  §4, Identity binding table row D-1);
- a classification dimension (§3.1), contract structure (§5), record
  lifecycle representation (§6) and invariant set (§7);
- typed reference form `understanding:ecos/understanding/<name>@<version>`
  under ADR-0151/0152 (:8:1 D-1 §4; :8:1 D-2).

The class is canonical record-class status (SP-3) and is bounded by
the Understanding Boundary Clause (SP-7) and DI-C's exactly-one-class
rule. No second class, no class ambiguity, and no unspecified
lifecycle state was found.

### 2.2 Admission models — COMPLETE

:8:3 D-1 specifies stage-by-stage integration with the named pipeline
Construct → Ingest → Validate → Arbitrate → Coerce **without
modification** (consumption-wave review RF-3), including the concrete
admission path for `ecos/understanding/<name>@<version>` (§5),
validation obligations V-1..V-9 (D-2), CR-9 classification of every
admission delta (D-3), and a typed fail-closed failure catalogue with
denials persisting nothing (D-4). No admission redesign and no open
admission question remains.

### 2.3 Provenance models — COMPLETE

:8:4 specifies PR-1..PR-6 carriage on every Understanding Artefact
(D-2, element-by-element), CR-5 monotonicity (chains extend, never
rewrite; D-3 verification), the FF-9 fail-closed posture (D-4), and
trust/provenance separation (D-5, reaffirmed at :8:7 D-3: no trust
value enters provenance; no provenance value becomes trust). The
consumption-wave review RF-4 accepts this estate unchanged.

### 2.4 Trust models — COMPLETE

:8:7 D-2 specifies the Layer-B-only consumption lifecycle — No Trust
State → Resolution → Use-Time Evaluation → Trust Disposal — with
trust evaluated at every use event, never cached, never propagated,
never persisted (SP-6), and the FF-10 refusal posture as the
fail-closed floor. AUTHORITY-ECOS-F-8-7-REVIEW-01 RF-3/RF-4 accepts
this unchanged.

### 2.5 Replay models — COMPLETE as specification; one routed item

:8:5 D-1 specifies RP-1..RP-6 (artefacts replayed, provenance
replayed, references replayed, Registry Seam requirements reused,
Layer-B trust re-evaluated, trust verdicts not replayed — accepted
per AUTHORITY-ECOS-F-8-5-REVIEW-01 RF-2/RF-3), the pinned replay
input set (§5), replay phases (§6), what replay does not do (§7), the
typed failure catalogue FM-1..FM-5 (D-6, fail-closed: mismatch does
not degrade, retry or self-repair), and the replay-half evidence
model E-1..E-5 for M6-10 (D-7, accepted RF-7).

The replay-input carriage-shape ambiguity is **routed, unresolved by
design** (AUTHORITY-ECOS-F-8-5-REVIEW-01 AB-1/AD-9): it affects
future behavioural demonstration and is designated for
demonstration-stage evaluation under D-CON-1 CR-3. It does not affect
the accepted replay definitions and does not invalidate the replay
model. This review treats it accordingly and resolves nothing.

### 2.6 Boundary models — COMPLETE; one routed item

:8:6 D-1 specifies the Engram boundary (B-1..B-5): the Understanding
Artefact is structurally, semantically and governance-distinct from
Engram Construction, Engram Candidates, Engram Governance and Engrams
(AUTHORITY-ECOS-F-8-6-REVIEW-01 RF-2), and the hand-off into Engram
Construction is a consumption event, not an artefact lifecycle
transition. D-2 defines the complete permitted interaction space
IP-1..IP-6 and prohibited space IX-1..IX-8 (RF-3); D-6 defines the
closed prohibited-crossing catalogue BV-1..BV-12 (RF-7); D-7 defines
the Engram-half evidence model EB-1..EB-8 for M6-10 (RF-8).

The RC-8-6-1 boundary-claim labelling divergence (DP-6-5 rows vs
AD-4 B-rule text) is **routed** under D-CON-1 CR-3 (AUTHORITY-ECOS-F-8-6-REVIEW-01
AB-1/AD-8): both texts are binding, both were consumed verbatim, the
evidence model covers the union of both interpretations, and no
acceptance criterion depends on local resolution. Disposition is
recommended before or during :8:8; this review cites it as routed and
does not resolve it.

### 2.7 Certification mappings — COMPLETE as preparatory estate

:8:1 D-7 maps the estate to M6-1..M6-10, the CP4-C1..CP4-C8 floor and
the Understanding Capability Extension component, preserving
three-provider equivalence (M6-9) with no new certification family
and no CP-5 (AUTHORITY-ECOS-F-8-6-REVIEW-01 RF-9). Per-work-unit
evidence packages (:8:2 D-5, :8:3 D-5, :8:4 D-6, :8:5 D-8, :8:6 D-8,
:8:7 D-5) were accepted by the Authority as **authoritative
preparatory evidence** for M6-4, M6-5, M6-6 and M6-8
(CONSUMPTION-WAVE-REVIEW-01 AD-5; :8:7 REVIEW AD-6). Final milestone
certification — critically M6-10, whose replay half (E-1..E-5) and
Engram half (EB-1..EB-8) are both now DEFINED — remains reserved to
the :8:8/:8:V-01 stages and beyond (AUTHORITY-ECOS-F-8-6-REVIEW-01
AD-9; AUTHORITY-ECOS-F-8-5-REVIEW-01 AB-2). This reservation is a
staged-certification posture recorded by authority, not a
specification omission: every element that final certification will
consume is already specified and mapped.

### 2.8 Discovery consumption and seam resolution — COMPLETE

:8:2 specifies candidate-set-only consumption (CS-1..CS-10), the
consumer contract (S-1..S-8), the surface classification (the
Understanding Event is not a discovery surface — accepted
CONSUMPTION-WAVE-REVIEW-01 RF-2), and the discovery-prohibition
verification (D-4). :8:1 D-5 and :8:7 D-1 specify resolution
exclusively through the Registry Seam at Revision 14, with FF-4 the
sole reachable resolution failure class and FF-3 structurally
unreachable, and persisted locator behaviour prohibited
(AUTHORITY-ECOS-F-8-7-REVIEW-01 RF-2). Both are consumed unchanged
and complete.

## 3. Routed open items — specification gap or implementation-stage concern?

| Open item | Routed status | Classification under Q1 |
|---|---|---|
| Serialisation format not adopted (ADR-0157 D-11; RC-3 semantic-only posture) | Routed; semantic-only posture | **Not a specification-completeness gap.** The semantic record class is fully specified without a wire format; format selection is a realisation-stage decision reserved by the semantic-only doctrine. |
| Replay-input carriage-shape ambiguity | Routed under D-CON-1 CR-3; designated for demonstration-stage evaluation (:8:5 REVIEW AB-1/AD-9) | **Not a specification-completeness gap.** RP-1..RP-6 and the pinned input set are complete; the ambiguity concerns future demonstration mechanics, not the replay obligations. |
| RC-8-6-1 boundary-claim labelling divergence | Routed under D-CON-1 CR-3; non-blocking; disposition recommended before/during :8:8 (:8:6 REVIEW AB-1/AD-8) | **Not a specification-completeness gap.** Both texts binding; union determinate; specification complete under the union reading. Disposition is an authority act this review performs not. |
| Discovery grammar / materialisation / visibility-scope / retrieval-ranking / discoverability-policy work | EX-barred (GC-12/GC-13; AC-08-2; ADR-C11 remain active constraints — CONSUMPTION-WAVE-REVIEW-01 AN-3) | **Not a gap.** Prohibition is settled doctrine; absence of these capabilities is by design. |

No routed item reopens, weakens or voids any accepted determination
(C-2 honoured).

## 4. Sufficiency verdict

**The accepted ECOS-F:8 specification estate is COMPLETE at
specification grade.** All seven Q1 families — class definitions,
admission models, provenance models, trust models, replay models,
boundary models, certification mappings — plus the cross-cutting
discovery-consumption, seam-resolution and invariant estates,
collectively form a complete, internally consistent specification of
the Understanding Artefact and its consumption of the certified
Registry Architecture estate. Every identified open item is a routed
implementation- or demonstration-stage concern under D-CON-1 CR-3 or
an EX-barred doctrine prohibition; none is a specification deficiency.

Consequently: there is **no specification gap that would require
additional specification work before any closure pathway can be
evaluated**. Whether closure requires additional *realisation*
activity is a realisation-state question answered by D-2 and D-3 of
this review, and a pathway question reserved to the Authority
(commission §9; D-4..D-6, D-8 of the :8:8 commission, outside this
review's four-file mandate).

## 5. Acceptance-criteria mapping

| Criterion | Status | Evidence |
|---|---|---|
| AC-8-8-1 — Specification sufficiency determined | DETERMINED | §2 (family-by-family completeness), §3 (routed items classified), §4 (verdict: complete at specification grade) |
| C-1 — All accepted ECOS-F:8 outputs consumed | SATISFIED | §1 table consumes all :8:0..:8:7 deliverable families plus all four authority reviews and the commission act |
| C-2 — No accepted determination altered | SATISFIED | All settled positions (SP-1..SP-7, Revision 14 baseline, routed concerns RC-1/RC-2..RC-6/RC-8-6-1/CR-3 carriage item) consumed by citation; §3 routes without resolving; no doctrine, ADR, register or accepted output amended |

*End of D-1.*
