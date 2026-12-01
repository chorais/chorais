# ECOS-F:11 — D-3: Risk and Assumption Register

> Work unit: ECOS-F:11 (definition estate, commissioned by
> **AUTHORITY-ECOS-F-11-COMMISSION-01** §4).
> Deliverable: D-3 Risk and Assumption Register.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: definition-only. All entries are executor-proposed candidates,
> **PROVISIONAL pending Authority acceptance** at
> AUTHORITY-ECOS-F-11-REVIEW-01.

## 1. Risk Register (F11-R-1 .. F11-R-8)

### F11-R-1 — Scope Concentration

- **Risk:** F:11 carries the Repository Operations Authority for the
  entire platform (BRIEF Track 3); the BRIEF's own Authority Watch
  Item records that F:11 may become disproportionately important, and
  future readiness reviews should explicitly reassess scope
  concentration.
- **Source:** `ECOS-F/ECOS-F-authority-brief-ECOS-FILE-FORMATS.md`
  Track 3 (L255-294).
- **Required response:** scope-tension reconciliation recorded in D-2
  §1.1 and routed to Authority disposition; readiness reviews to
  reassess concentration; operative baseline kept at the narrowest
  constraint-bearing reading (§3.4) until the Authority dispositions
  otherwise.
- **Severity (proposed):** HIGH (programme-shaping).

### F11-R-2 — Store-Seam Contract Drift

- **Risk:** operations added on the certified Store seam may drift into
  unversioned contract change or in-place semantic swaps.
- **Source:** TRANCHE-REFORMULATION-01 §3.4 (D-CON-1; non-objectives);
  E2 contract-freeze lineage.
- **Required response:** D-CON-1 binds — CR-5 provenance monotonicity
  (chains extend, never rewrite); CR-8 versioned contract change only;
  no in-place semantic swaps.
- **Severity (proposed):** HIGH (constitutional).

### F11-R-3 — Pause-Boundary Erosion

- **Risk:** scope formulation may blur the line between routing
  pause-gated OP items to F:12 and effectively realising them.
- **Source:** act BC-11-2/BC-11-3; P-01 D-4 O-1..O-9 gate map.
- **Required response:** routing ≠ lift posture; pause-gated items
  (OP-7 IA-01, OP-8/OP-9 ADR-0137, OP-11 TA-01 D-7, OP-10 Fabric-era)
  identified as F:12-routed carve-outs only (D-2 §2).
- **Severity (proposed):** HIGH (doctrine).

### F11-R-4 — IC-1 / P-CON-06 Reintroduction

- **Risk:** definition work on record-structure items (OP-13..OP-16)
  may reintroduce a discharged constraint (IC-1; P-CON-06 lineage —
  discharged at ECOS-F:3 and never reintroduced).
- **Source:** P-CON-06 lineage; PCSA A→C→D sequencing (L399-403 —
  collections/relationships sequenced LAST, highest scope risk).
- **Required response:** non-reintroduction obligation recorded
  (DECOR §Extensions); OP-13..OP-16 excluded pending disposition
  (D-2 §3).
- **Severity (proposed):** MEDIUM.

### F11-R-5 — Packaging-Truth Divergence

- **Risk:** capability packages carrying new OP fixtures may diverge
  from repository truth (the F:10 primary operational risk, recurring
  for F:11 when realisation begins).
- **Source:** F10-R-5 lineage; F:10 ISR SRF-3 (SP-3 evolved into an
  implemented platform invariant).
- **Required response:** SP-3 Repository-Truth Posture applied as
  precedent (BC-11-1) — clean/commit-state requirements,
  REGENERATION GATE, fail-closed divergence handling.
- **Severity (proposed):** MEDIUM at definition; HIGH at realisation.

### F11-R-6 — Observability-to-Assessment Drift

- **Risk:** operational records produced by future repository
  operations may drift into assessment input.
- **Source:** F10-R-8 lineage; F:10 ISR SRF-3 (SP-4 as implemented
  invariant); PB-11 evidence-class separation.
- **Required response:** SP-4 Non-Assessment Marker applied as
  precedent (BC-11-1).
- **Severity (proposed):** MEDIUM (doctrine-sensitive; requires
  continued review).

### F11-R-7 — Premature Milestone Ratification

- **Risk:** the provisional M-11 candidate may be treated as
  authoritative before Authority determination; milestone wording and
  acceptance model are Authority acts.
- **Source:** P-01 D-6 (M-11 lineage); P-03 L480-486; FM milestone
  doctrine.
- **Required response:** M-11 recorded PROVISIONAL, NOT ratified
  (D-5); final wording/acceptance model determined at Authority
  review.
- **Severity (proposed):** MEDIUM.

### F11-R-8 — Record-Envelope Coupling

- **Risk:** OP-13/OP-14 are deferred with the record-envelope
  programme; premature inclusion would create an unmanaged dependency
  on a programme that has not opened.
- **Source:** OP register (lattice); P-01 D-4 O-8.
- **Required response:** default posture exclusion-pending-disposition
  (D-2 §3); any inclusion requires explicit Authority determination.
- **Severity (proposed):** LOW-MEDIUM.

## 2. Assumption Register (A-1 .. A-6)

- **A-1 — Certified Store seam stability.** Assumption: the certified
  Store seam remains the realisation substrate and is not redefined by
  any F:11 work. Basis: PATH-01 §1 ("on the certified Store seam");
  TRANCHE-REFORMULATION-01 §3.4. If false: tranche mandate collapses
  to a seam-redefinition programme (Authority escalation).
- **A-2 — Provider-set stability.** Assumption: no provider-set
  expansion occurs within F:11 (three-provider equivalence maintained;
  new semantics cost fixtures, not providers). Basis: §3.4 closure
  criteria; ECOS-G boundary. If false: scope expansion beyond F:11
  authority — escalate.
- **A-3 — Pause posture stability.** Assumption: the thirteen standing
  pauses remain UNLIFTED throughout F:11 definition, and the
  pause-gated OP carve-outs remain F:12-routed. Basis: act BC-11-2/§7.
  If false: only an explicit Authority action can alter the posture;
  F:11 does not act on it.
- **A-4 — IC-1 non-reintroduction.** Assumption: P-CON-06 remains
  discharged and is not reintroduced by F:11 work. Basis: ECOS-F:3
  discharge lineage. If false: F11-R-4 crystallises — escalate to
  Authority.
- **A-5 — F:13 ordering.** Assumption: F:11 → F:13 remains mandatory
  (repository-operations authority posture must exist before
  whole-register conformance). Basis: PATH-01 §2. If false: programme
  re-sequencing is an Authority act.
- **A-6 — Register Revision 14.** Assumption: Register Revision 14
  governs and is not bumped by F:11 activity. Basis: act BC-11-2; RC-1
  lineage. If false: programme-level revision event — outside F:11
  authority.

## 3. Register Disposition

This register is a **candidate** register. Acceptance, amendment or
rejection of each risk/assumption — and any severity re-grading — is an
Authority act at AUTHORITY-ECOS-F-11-REVIEW-01. No risk response
constitutes a pause lift, an F:12 action, or an amendment of any prior
tranche determination.

---
*End of D-3. PROVISIONAL pending AUTHORITY-ECOS-F-11-REVIEW-01.*
