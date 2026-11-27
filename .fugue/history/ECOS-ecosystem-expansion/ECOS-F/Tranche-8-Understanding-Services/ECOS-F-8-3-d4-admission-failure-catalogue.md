# ECOS-F:8:3 — D-4 Admission Failure Catalogue

> Work unit: **ECOS-F:8:3** — Admission Integration.
> Commission: **AUTHORITY-ECOS-F-8-3-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-3-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION REALISATION RECORD — SPECIFICATION ONLY.** This deliverable
> implements no code, alters no admission semantics or admission stage,
> and amends no doctrine. It catalogues typed fail-closed admission
> failures for `ecos/understanding/<name>@<version>` (commission §4/D-4),
> classifying every failure into the canonical failure registry
> FR-CAN-1 — no new failure classes.

---

## 1. Commission question answered

Commission §4/D-4: "Admission Failure Catalogue — typed fail-closed
behaviour." :8:1 D-4 §5 fixes the failure-class posture ("No new failure
classes are created; all classification is into the canonical failure
registry FR-CAN-1"); this catalogue enumerates every admission failure
condition of the class, its canonical typed class, its stage, its
posture, and its invariant and trace.

## 2. Classification law (consumed unchanged)

- **FR-CAN-1** is the canonical failure registry (AUTHORITY-AD-RA-FED-5-CLOSURE-01 §9 RF-1, Adopted Registry): **FF-1** Advertisement ·
  **FF-2** Discovery · **FF-3** Authority · **FF-4** Resolution ·
  **FF-5** Convergence · **FF-6** Compatibility · **FF-7** Policy ·
  **FF-8** Governance · **FF-9** Provenance · **FF-10** Trust.
  Semantic meaning is authoritative; ordinals are secondary.
- **No new classes** (ADR-0157 D-8: "NO NEW CLASSES"; ADR-0154 D-6:
  "The overlay introduces NO new failure classes").
- **Earliest-applicable-layer ownership; single classification**
  (ADR-0157 D-8: "classified at the earliest applicable layer; the same
  condition classified exactly once"; ADR-0154 D-6 closing: "none may
  be reclassified downstream").
- **Typed, Fail Closed, Conditions-Not-Records** (OC-01B; CON-5;
  ADR-0157 D-8). Denials persist nothing (INV-8-13). Certified
  structural classifications (E-*, ET-1) are kept where the certified
  estate assigns them — grammar-level structural failures keep their
  E-* classification (`register.yaml` L62–63); collisions are ET-1 at
  record identity (ECOS-CON-ADM-01 §2A).

## 3. Admission failure catalogue (F-1..F-9)

| # | Failure condition | Stage | Typed class | Posture on occurrence | Invariant | Trace |
|---|---|---|---|---|---|---|
| **F-1** | Identity malformed: tuple inexact, namespace not `ecos/understanding`, empty `name`/`version`, category present in identity (V-1 violation) | Construct → Validate | **FF-8** Governance Failure — malformed construct (ADR-0157 D-8: "FF-8 malformed boundary/carriage construct") | Fail closed; loud; the candidate persists nothing | INV-8-1, INV-8-2, INV-8-3 | ADR-0151 D-1; ADR-0152 D-B; SP-2 |
| **F-2** | Carriage-floor element unanswerable: any of PR-1..PR-6 missing or unanswerable from the candidate as received (V-2 violation); partial lineage never lowers the floor | Validate | **FF-9** Provenance Failure — "required provenance unavailable or cannot be evaluated (including any unanswerable carriage-floor element per D-5)" (ADR-0157 D-8; ADR-0157 D-5: "Where the floor cannot be met, the condition is FF-9 — Typed Failure, Fail Closed") | Fail closed; nothing persists | INV-8-9; INV-8-6 | ADR-0157 D-4/D-5; `register.yaml` L233–240; :8:0 D-2 #17 |
| **F-3** | Authority origin unestablishable or authority claims contradict: PR-1 cannot be answered from the candidate (V-2, PR-1-specific) | Validate | **FF-3** Authority Failure — "authority origin cannot be established, or authority claims contradict" (ADR-0157 D-8; `register.yaml` L339–343: "FF-3... for an unanswerable PR-1") | Fail closed; nothing persists | INV-8-9 | ADR-0157 D-8; `register.yaml` L339–343 |
| **F-4** | Reference malformed: a persisted reference is not an L2 reference over an L1 identity, is a discovery expression, or is a locator (V-3 violation) | Validate | **FF-8** Governance Failure — malformed construct (ADR-0157 D-8) | Fail closed; nothing persists | INV-8-18, INV-8-19, INV-8-20 | ADR-0152 D-A/D-C/D-I; :8:1 D-2 §3 |
| **F-5** | Trust content detected in carriage: a trust verdict, authority grant, interpretation or acceptance decision appears in any provenance element or record field (V-4 violation) | Validate | **FF-9** Provenance Failure — a violation of the provenance carriage rule itself (ADR-0154 D-6 classification-map precedent: "Provenance override violation → FF-9 Provenance Failure"; the breach is of ADR-0157 D-5 MUST NOT travel, not of a use-time trust evaluation, which has not occurred) | Fail closed; the record is inadmissible; nothing persists; design-intended occurrences route per D-CON-1 CR-3 (:8:1 D-4 §5) | INV-8-8 | ADR-0157 D-5 (MUST NOT travel, L339–343); :8:1 D-3 §4 |
| **F-6** | Prohibited machinery present: trust fields, Engram machinery, governance fields or self-owned lifecycle machinery found on the candidate (V-5 violation) | Validate | **FF-8** Governance Failure — malformed construct carrying prohibited content | Fail closed; nothing persists | INV-8-15..INV-8-17, INV-8-26 | :8:1 D-1 §3; B-1; Boundary Clause (SP-7); L-4; AD-6/AN-1 |
| **F-7** | Duplicate/collision at record identity | Validate/Arbitrate (refusal) | **ET-1** (certified Store-seam classification at record identity — consumed, not reclassified) | Fail-closed refusal, typed; nothing persists | INV-8-13 | ECOS-CON-ADM-01 §2A/§3 row 3 |
| **F-8** | Lineage missing on an identity-constituting event: `supersedes`/`derived_from` absent (V-6 violation) | Validate | **FF-9** Provenance Failure — the lineage element of the carriage floor is unanswerable for the event (ADR-0157 D-8 FF-9 definition) | Fail closed; nothing persists | INV-8-4 | ADR-0151 D-3/D-4; :8:1 D-3 §1 PR-3 |
| **F-9** | Source completeness failure: zero R-C1 source references (V-7 violation) — nothing describes nothing; or PR-4 has no determinate answering surface | Validate | **FF-9** Provenance Failure — PR-4 Evidence unanswerable | Fail closed; nothing persists | :8:1 D-2 §R-C1 | ADR-0157 D-5; `register.yaml` L277–284 (PR-4 answering surfaces) |
| **F-10** | Output-integrity failure: coerced record fails round-trip byte-identity on re-read (V-8 violation) | Coerce | **FF-8** Governance Failure — output-integrity failure at the certified Coerce posture | Fail closed; nothing divergent persists | INV-8-6 (identity never rewritten); :8:1 D-4 §2 Coerce row | ECOS-CON-ADM-01 §2A/§3 row 4; R-5 |
| **F-11** | Integrity-context failure: canonical production digest absent or unverifiable (V-9 violation) | Validate / Coerce | **FF-9** Provenance Failure — PR-6 unanswerable | Fail closed; nothing persists | INV-8-21 | ADR-0157 D-4; `register.yaml` L295–307 (PR-6 answered_by_envelope); R-C5 |
| **F-12** | Replay-input unpinable: a replay-required input cannot be pinned to provenance or canonical digest | Validate (carriage) → replay (R-6 posture) | **FF-9** class on the unpinable element; replay itself fails closed, typed — never approximates or substitutes inputs | Fail closed; nothing persists | INV-8-21, INV-8-23 | R-2/R-6; :8:0 D-7; :8:1 D-2 §R-C5 |

## 4. Posture guarantees demonstrated (AC-8-3-3, AC-8-3-4)

- **Every failure class is typed (AC-8-3-3).** Each catalogue row carries
  one canonical class (FF-3/FF-8/FF-9 or the certified ET-1); no row is
  untyped, unclassified, or classified into a new class. Single
  classification per condition, earliest applicable layer (§2).
- **Denials persist nothing (AC-8-3-4).** Every row's posture is fail
  closed with nothing persisted: "Every overlay failure is a raised
  condition at admission or access time, never a persisted permission
  record" (ADR-0154 D-4); "Denied candidates persist nothing"
  (INV-8-13; ECOS-CON-ADM-01 §2A). Failure records are not created,
  persisted or admitted anywhere in this catalogue.
- **No bypass; no default-admit.** There is no catalogue entry reachable
  by skipping Validate — every durable record traversed the pipeline
  (INV-8-11) — and no entry has a fallback, default-admit or
  best-effort branch. Ambiguity defaults closed; missing information
  defaults failure (F-2/F-8/F-9/F-11 are all missing-information →
  failure rows).
- **No fail-closed weakening (C-4).** The catalogue adds failure
  conditions *on the candidate*; it removes or weakens none of the
  certified pipeline's failure behaviours. Every class added to the
  certified estate is a narrowing (a refusal that did not previously
  exist for this class), consistent with the additive-and-tightening
  posture of the certified admission machinery (`register.yaml` L81–83:
  "Additive and tightening only (CR-2)").

## 5. Out-of-scope failure conditions (consumed boundaries)

- **Stale/dangling references** fail loudly and typed **at use time**
  (FF-4 class; ADR-0151 D-4) — admission checks well-formedness only
  (V-3; D-2 §4). Not an admission failure condition.
- **Trust refusal at use** is FF-10 (ADR-0157 D-8: "trust evaluation
  returns refusal") — a Layer-B use-time concern (:8:7 scope, M6-8),
  never an admission event for this class.
- **Registry Seam resolution failures** are FF-4, seam-owned
  (`seam.go` L108–113: "FF4 is the only resolution failure class
  reachable through the local seam") — resolution machinery, not
  admission machinery.
- **D-10 migration items** (OB-2/OB-4/OB-7 alignment failures, test
  rework) are authority-reserved and unexecuted (ADR-0154 D-10) — no
  catalogue entry exists for them.

*End of D-4.*
