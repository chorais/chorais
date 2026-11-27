# DECOR — ECOS-F:8 Understanding Services on the Certified Registry Architecture

> **STAGING COPY — `.fugue/state/ecos/tranche-decor.md`.** Status: ACTIVE
> (staged). Verbatim copy of the authoritative DECOR filed at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-`
> `Services/DECOR.md`; the filed copy governs where the two ever diverge.
>
> DECOR anchor: **DECOR-ECOS.F-8 (ECOS-F:8 Tranche Activation)**
> Tranche: ECOS-F:8 · Programme: ECOS (ECOS-ecosystem-expansion)
> Opened 2026-11-27 under **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON
> ISSUE). Charter baseline: approved ECOS-F:8 Charter
> (AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01) — provenance **TIER-1**.
> Five-section DECOR per the Fugue DECOR model; no category omitted.
> This DECOR does not open work units and does not lift pauses.

---

## 1. Design

**Mandate.** Realise the first **Understanding Artefact class** on the
certified Registry Architecture (ECOS-F:1..:7 estate + corpus
ADR-0151..ADR-0159 + D-CON-1/2/3), under the approved charter and the
Understanding Boundary Clause. Understanding is descriptive capability,
never governance authority (charter approval §7; opening determination §5).

**Scope (reformulated baseline, TRANCHE-REFORMULATION-01 §3.1 as amended
by R-4 and accepted by AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01 F-3):**
one Understanding Artefact class consuming (i) certified discovery
candidate sets (ECOS-CON-DIS-01; ADR-0156 prohibitions intact), (ii)
Registry Seam resolution exclusively (M6-7), (iii) the named admission
pipeline per the ECOS-CON-ADM-01 mapping (M6-5, CR-9 delta
classification), (iv) PR-1..PR-6 provenance carriage with CR-5
monotonicity (M6-4). **DI-C**: exactly one artefact class; class boundary
and governing behaviour are tranche deliverables; schema/fields are
work-unit concerns.

**Exit expectations.** Tranche goal **M-6 Understanding Realised** via
M6-1..M6-10 (DI-B, verbatim, no amendment). Closure criteria
(TRANCHE-REFORMULATION-01 §3.1): artefact class deterministic, grant-free,
provenance-carried, admitted through the mapped admission surface; M-6
achieved; tranche certification extended from CP-4 (DI-A: CP-4 Certified
Estate + Understanding Capability Extension; CP4-C1..CP4-C8 floor
re-demonstrated); D-CON-1 realisation-activity traceability complete
(CR-4/CR-8); independent validation per the :7 precedent
(ECOS-F:8:V-01).

**Certification-extension model (DI-A).** No new certification family or
boundary. The governing posture is:

```text
CP-4 Certified Estate (CP4-C1..CP4-C8, floor — remains in force)
+
Understanding Capability Extension
=
ECOS-F:8 Certification Target
```

Any proposed certification model inconsistent with
AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01 routes to the Authority before
execution (opening determination §9).

## 2. Extensions

**Work-unit chain (PROPOSED — none opened; determination §8).** Detail in
`ECOS-F-8-work-package-definition.md`:

| Proposed ID | Candidate scope | Primary charter anchors |
|---|---|---|
| ECOS-F:8:0 | Charter-baseline mobilisation; Understanding Artefact class boundary establishment (DI-C) | DI-C; Understanding Boundary Clause; BC-7 |
| ECOS-F:8:1 | Understanding Artefact class definition — deterministic, grant-free, provenance-carried, admission-governed, seam-resolved, certification-traceable | DI-C §6; M6-1, M6-3 |
| ECOS-F:8:2 | Discovery candidate-set consumption per ECOS-CON-DIS-01 — candidate sets only; no discovery runtime/grammar (GC-12/13) | BC-2; M6-6; R-2/R-3 moot posture |
| ECOS-F:8:3 | Admission integration via the mapped admission surface; CR-9 classification of admission deltas | BC-1; M6-5 |
| ECOS-F:8:4 | Provenance carriage PR-1..PR-6; CR-5 monotonicity | M6-4; BC-7 |
| ECOS-F:8:5 | Deterministic Replay (closure-critical) | M6-2, M6-10 |
| ECOS-F:8:6 | Engram Boundaries (closure-critical); trace ACA-09 D-1/D-2 Understanding-output doctrine | M6-10; M6-3 |
| ECOS-F:8:7 | Registry Seam resolution consumption; Layer-B trust consumption only (evaluated at use, never cached, never propagated) | M6-7, M6-8; BC-3, BC-4 |
| ECOS-F:8:8 | Certification-extension evidence assembly — CP4-C1..CP4-C8 floor re-demonstration + understanding extension component | DI-A; M6-9 |
| ECOS-F:8:V-01 | Independent validation (per ECOS-F:7 precedent) | Closure criteria; charter F-3 |

**Dependency graph:** ECOS-F:7 (closed, CP-4/M-5) → ECOS-F:POST-7-RESTART
(closed, reconciliation) → **ECOS-F:8** (this tranche) → ECOS-F:9
(consumes understanding outputs). Within the chain: :8:0 → :8:1 →
{:8:2, :8:3, :8:4, :8:7} → {:8:5, :8:6} → :8:8 → :8:V-01. Consumes Lattice
estate at preservation commit 68f3ae61 (TRANCHE-REFORMULATION-01 §3.1).

**Routed items received from POST-7-RESTART:** ECOS-CON-ADM-01,
ECOS-CON-DIS-01, ECOS-CON-TRUST-01 (admitted as governing charter
constraints BC-1..BC-3); reformulated scope §3.1 (R-4 amendment applied:
RE-EVALUATE explicitly routed OUT to ECOS-F:9 — not an F:8 objective).

## 3. Constraints

- **GC-1..GC-14** (opening determination §6): corpus ADR-0151..0159 frozen
  and normative; D-CON-1/2/3 frozen; Register Revision 12 generation
  baseline (R-1; Rev 11 conformance-exercise only); ECOS-CON-ADM-01 /
  ECOS-CON-DIS-01 / ECOS-CON-TRUST-01 govern admission/discovery/trust
  activity; **thirteen standing pauses UNLIFTED**; trust propagation
  prohibited; no doctrine amendment; no ADR amendment; no provider
  onboarding; no discovery grammar; no discovery runtime; no federation
  runtime.
- **BC-1..BC-8** (charter approval §8), incl. BC-5 (provider onboarding →
  ECOS-G), BC-6 (RE-EVALUATE → ECOS-F:9), BC-7 (D-CON-1 stage discipline +
  contract-versioning traceability for all implementation commissions).
- **Understanding Boundary Clause** (charter approval §7; determination
  §5): descriptive capability only; never grants authority, replaces
  determinations/reviews/approval acts, or alters trust posture, admission
  outcomes, provenance, resolution decisions or governance state.
  Boundary-approaching proposals route to Authority under D-CON-1 CR-3.
- **Excluded scope EX-1..EX-6** (determination §7).
- **ADR-0156 prohibitions** intact (M6-6): discovery candidate sets remain
  candidate sets only; no discovery expression persisted as a reference;
  discovery never grants.
- **Trust model**: Layer-B consumption only — evaluated at use, never
  cached, never propagated (M6-8; ECOS-CON-TRUST-01; GC-8).
- **Doctrine contact discipline**: D-CON-1 CR-1..CR-9; any unresolved
  doctrine contact routes to the Authority and pauses affected work (CR-3).

## 4. Opportunities

- **ACA-09** (`ECOS-F/ECOS-F-ACA-09-...-authority-determination.md`,
  D-1..D-10): inherited ECOS-F authority doctrine settling Understanding
  output doctrine (D-1: "Understanding does not directly produce Engrams"
  — Understanding Event model), Engram construction, Evolution/Maturity/
  Dissonance artefact authority (D-3..D-5), canonical schema authority
  (D-6), placement doctrine (D-7), lifecycle reconciliation (D-8).
  Consumed as binding Understanding-behaviour doctrine for the artefact
  class boundary; Engram Boundary work traces to D-1/D-2.
- **`ECOS-F/shared-understanding/`** (13 model docs; F:5/F:6 era;
  Status: Discovery Draft — e.g. `understanding-model.md`,
  `engram-model.md`): conceptual models consumed as **interpretation aids
  only** — non-normative, never overriding the certified corpus, the
  approved charter, or ACA-09.
- **Deterministic Replay + Engram Boundaries machinery** demonstrated in
  the certified :7 / Alpha Demo estate — consumed, not rebuilt
  (integration-first posture; TRANCHE-REFORMULATION-01 F:8 verdict).
- **CP-4 certification lineage** provides the certification floor and
  validation machinery — extended, not duplicated (DI-A).

## 5. Risks

- **Understanding = highest programme-risk capability** (BRIEF watch item;
  PART-II-LATTICE-RECONSTRUCTION-01 §3 F:8): scope-aggregation and
  boundary-drift risk toward governance capability. Mitigation: Understanding
  Boundary Clause + CR-3 routing; exactly one artefact class (DI-C).
- **Deterministic Replay and Engram Boundaries are closure-critical**
  (BRIEF L162–182; charter approval DI-B M6-10): failure in either blocks
  M-6. Sequenced as dedicated work units (:8:5, :8:6).
- **Understanding provider ownership is unowned** (F9-FC6 / ACA-11, per
  PART-II-LATTICE-RECONSTRUCTION-01 §3 F:8 operational assumptions): the
  understanding provider framework has no recorded owner. M6-9 (provider
  equivalence preserved) consumes the existing three-provider fixture
  posture; any *new* provider-framework ownership question routes to the
  Authority — provider onboarding itself is excluded (GC-11/BC-5).
- **Admission-surface mapping risk** (ECOS-CON-ADM-01): mapping historical
  ECOS admission surfaces onto the named ADR-0154 pipeline is a
  classification of record; implementation must consume the mapping, not
  reinterpret it (BC-1/GC-4). Unmapped deltas route under CR-9.
- **Corpus freeze interaction**: any new architecture finding discovered
  during realisation routes to the Authority; it never amends the corpus
  (GC-9/GC-10; F:13 posture precedent).

---

*End of DECOR — DECOR-ECOS.F-8.*
