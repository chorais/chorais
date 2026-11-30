# ECOS-F:9:V-01 — D-1: Independent Validation Report

> Work unit: ECOS-F:9:V-01 — Independent Validation. Commission:
> AUTHORITY-ECOS-F-9-V-01-COMMISSION-01, deliverable D-1. Executor:
> Fugue agent (validator role) · 2026-11-30. VALIDATION grade —
> adversarial, disproof-favouring, read-only (review constraint 1).
> Consumes: the assembled :9:6 estate (D-1..D-8), EV-9-B/X/C,
> M7-1..M7-10, CP4-C1..CP4-C8, REQ-9-01..10 and all accepted F:9
> authority acts. This report modifies nothing.

## 1. Validation posture

Validation was executed against the certified repository state
(`lattice` — no code change performed; register Revision 14; working
tree clean apart from programme records in `chorais`). Every target
was exercised by independent measurement, not by re-reading :9:4/:9:5
self-reports. Findings are recorded as challenge outcomes
(**held / broken**), per review constraint 2.

## 2. Target outcomes (VT-1 .. VT-7)

| Target | Claim challenged | Method | Outcome |
|---|---|---|---|
| **VT-1** Zero Grant Paths | REQ-9-05 structurally enforced | Exhaustive constructor/payload inspection + repository-level grant-key mutation hunt | **HELD** |
| **VT-2** Pinned Replay | REQ-9-08 pinned, deterministic, fail-closed | Fresh determinism corpus; independent byte-digest comparison; replay-phase code audit | **HELD** |
| **VT-3** RI-5 Fail-Closed Posture | Stimulus events unrepresentable; no bypass | Closed-target-set inspection + admissibility-stage audit over all A-1..A-7 paths | **HELD** |
| **VT-4** Governed Progression | M7-8 governed, auditable, monotonic | Lineage-only audit reconstruction; monotonicity source audit; T-PROG-1/2 fresh runs | **HELD** |
| **VT-5** Trust Refusal During Open Review | No trust persistence/escape/mutation | Trust-separation repository scan; replay trust-phase audit; review-open posture audit | **HELD** |
| **VT-6** Lifecycle Boundary Preservation | No BX-9/SR violation on any surface | Prohibited-vocabulary sweep; wall-clock/randomness sweep; evaluation-surface uniqueness audit | **HELD** |
| **VT-7** Understanding Integration Contracts | Understanding consumed, never regenerated | Generation-path hunt (`gen.Understanding` construction); pinned-reference audit; discovery-expression refusal audit | **HELD** |

Per-target detail, evidence and reproduction steps are recorded in
D-2 (Validator Challenge Log). Measured gate results are recorded in
D-3 (Repository Truth Assessment).

## 3. Validation questions (VQ-1 .. VQ-9)

- **VQ-1** Does RE-EVALUATE maintain zero grant paths? **YES.** Routing
  payloads are constructed with literal-false `executed`/`grants`/
  `executes` constants in both packages; repository-wide search found
  zero mutation sites for those keys in non-test code; the sole
  non-construction reference (`lifecycle/evidence.go:162`) is itself an
  enforcement that *refuses* truthy grant keys.
- **VQ-2** Does replay remain pinned, deterministic, fail-closed?
  **YES.** P-1..P-4 phase order every-phase-typed-fail-closed
  (FM-1/FM-2/FM-4); nil-resolver fail-closed posture (VL-9 lineage);
  `DigestMatch` is set only after a real recomputed comparison, not
  asserted; estate drift fails closed (FM-2). Byte-identical CLI
  behaviour reproduced independently (D-3).
- **VQ-3** Is the RI-5 fail-closed posture genuinely enforced? **YES —
  structurally.** The closed typed target estate contains no
  stimulus-event class; classification can never yield RI-5; anything
  outside the five classes resolves through typed refusal (INV-9-2).
  There is no relaxation path (admission-never-resolves posture, :9:4
  CR-9-2 accepted).
- **VQ-4** Does progression remain governed, auditable, monotonic?
  **YES.** The audit reconstructs the chain from DerivedFrom lineage
  only (no stored progression state), detects cycles typed, and
  *computes* monotonicity (state ordering + issuance-sequence
  non-decreasing) rather than asserting it; all progression paths
  terminate only in Record Outcome, Re-Evaluation Outcome or Governance
  Act. One observation-level nuance recorded (O-2, D-4) — not a
  challenge failure.
- **VQ-5** Does trust refusal during open review preserve trust
  separation, lineage integrity and boundary compliance? **YES.** Trust
  is re-evaluated at the use point and the verdict is discarded after
  use (report flag only); an FF-10 refusal appends nothing further — the
  review remains open with the pre-use lineage as its only records.
- **VQ-6** Are lifecycle surfaces free of boundary violations, governance
  escapes and implicit grants? **YES.** No wall-clock or randomness
  source exists in either package's non-test code; pause-gated,
  machinery, inference and content vocabularies are scanned and refused
  typed (SA-9-3/4/7, SCR-9-6, BPC-9-3); machinery declares requests and
  never invokes the engine (TRG-9-2); the review is the sole lifecycle
  evaluation surface; every transition is an appended record, never an
  authority effect (RST-9-A).
- **VQ-7** Do Understanding integration contracts remain correct under
  adversarial use? **YES.** The lifecycle package constructs no
  `gen.Understanding` anywhere; consumption is through pinned typed
  references over the closed target set; discovery-expression forms are
  refused; CR-5 AppendOnlyLineage is preserved (T-INT-4).
- **VQ-8** Do any blocker-level findings exist? **NO.** Zero
  blocker-level findings. (D-4/D-6.)
- **VQ-9** Do any certification conclusions require amendment? **NO.**
  The accepted certification conclusions stand. Four observations are
  recorded, none of which amends a certification conclusion (D-4 §2).

## 4. Known assurance limitations — VL-10 digest depth

Per commission §6 and review constraint 3, the inherited VL-10
digest-depth limitation is reported honestly:

- **Digest presence:** demonstrated.
- **Digest recomputation match:** demonstrated (P-4 performs a real
  recomputed comparison; `DigestMatch=true` is earned, not asserted).
- **Deep verification:** remains future assurance scope.

**Determination:** this limitation does **not** affect the
certification conclusions drawn here. The replay properties validated
(VT-2) are pinned-input determinism and fail-closed replay handling,
both demonstrated at the claimed depth; deep-content verification is a
future assurance obligation, already narrowed and recorded in the
accepted lineage. Carried as observation O-1 (D-4).

## 5. Risks (VR-1 .. VR-7)

| Risk | Commissioned concern | Disposition |
|---|---|---|
| VR-1 Hidden grant path | VT-1 | Not realised — no mutation site exists |
| VR-2 Replay equivalence failure | VT-2 | Not realised — byte-identical reproduction |
| VR-3 Admissibility bypass | VT-3 | Not realised — no RI-5 class; no relaxation path |
| VR-4 Progression integrity failure | VT-4 | Not realised — computed monotonicity held |
| VR-5 Trust-separation failure | VT-5 | Not realised — verdict discarded post-use |
| VR-6 Boundary escape | VT-6 | Not realised — vocabulary scans + surface uniqueness |
| VR-7 Understanding regeneration | VT-7 | Not realised — no construction path exists |

## 6. Finding

**F-9-V-01-D1-1.** All seven validator targets were exercised and all
held under adversarial, disproof-favouring examination. VQ-1..VQ-9 are
answered; no blocker exists; no certification conclusion requires
amendment. The observed estate is consistent with the accepted F:9
specification estate and with M7-1..M7-9 at validation grade. M7-10's
validation condition is served by this work unit; M-7 *achievement*
remains an Authority determination. AC-V01-1, AC-V01-2 and AC-V01-4
are served.

*End of D-1.*
