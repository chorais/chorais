# ECOS-F:11:2 — D-2: Registry Mode Specification

> Work unit: ECOS-F:11:2 — Repository Capability Specification, executed
> under **AUTHORITY-ECOS-F-11-2-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Deliverable: D-2 Registry Mode Specification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: specification-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-2-REVIEW-01.

## 1. Scope and Mandate

This deliverable specifies **Registry Mode** — the registry-conformant
operation posture of the certified Store seam within the ratified F:11
operative baseline (AD-11-1). It answers: what registry-mode behaviour
is permitted, what is refused, what invariants hold, and what authority
the registry does and does not confer.

## 2. Grounding

- The **Canonical Contract Register (CCR)** (`contracts/register.yaml`)
  is a **derived artefact with no authority beyond the contracts**; a
  divergence between Register and record resolves to the record
  (ADR-0140 Determination 11; risk R-3 discipline).
- Contract version = register revision + the set of owning
  determinations each entry derives from (WP-02 §6.1 V-1). Contract
  change enters only via owning-record amendment → register amendment
  → regeneration (S-4; D2-5; WP-02 §6.1 V-2) — **CR-8**.
- Every interchange document carries the **WP-04 envelope**:
  `revision` (the CCR revision the document was generated against),
  `type` (contract class identifier), `object` (the record).
  `ParseEnvelope` performs shape extraction only; conformance is
  decided exclusively by the generated validator.
- The register is "edited by register maintenance only (WP-04
  directive A-1); generated artefacts are never edited by hand."
- Registry-authority constraint (POST-7-RESTART §3.3): **no
  registry-authority expansion** — surfaces never grant themselves
  admission/resolution/trust powers.

## 3. Definition

**Registry Mode** is the named operation posture in which Store-seam
operations validate document envelopes against the Canonical Contract
Register revision and contract-class set **in force** before (and in
addition to) generated-validator conformance. Registry Mode makes the
register-revision conformance of the repository's contents an explicit,
declared, testable property of the seam, rather than an implicit
convention of callers.

Registry Mode is a **mode of existing operations**, not a new mutation
authority: it constrains admission, update and enumeration behaviour;
it creates no new write path.

## 4. Requirements

| Req | Requirement | Normative content |
|---|---|---|
| RM-1 | Revision conformance | In Registry Mode, a document whose envelope `revision` does not equal the CCR revision in force is refused admission/update **fail closed (ET-1)**, typed as a revision-conformance violation. The refusal occurs before record-state effects; a refused document leaves the estate unchanged (INV-11-5). |
| RM-2 | Class conformance | A document whose envelope `type` is not a contract class declared in the CCR in force is refused ET-1 (unknown-class structural refusal). |
| RM-3 | Register-in-force discipline | The register revision in force is read from the recorded CCR (never invented by the provider — TA-04 D-5 constraint preserved: "the provider never invents a revision"). |
| RM-4 | Mode declaration | Registry Mode is an explicitly declared store capability/posture (declared, never implied — IA-01 §14 posture). A store not declaring Registry Mode does not perform revision conformance and is not eligible for registry-mode-dependent operations. |
| RM-5 | No authority expansion | Registry Mode grants no surface any admission, resolution or trust power it did not already hold under the certified posture. Registry Mode **constrains**; it never empowers (registry-authority-expansion constraint). |
| RM-6 | Record precedence | Where Register and record diverge, the record resolves (ADR-0140 Determination 11). Registry Mode never treats register state as a substitute for record truth; RM-1/RM-2 refusals are admission-gate conformance, not truth determinations. |
| RM-7 | Versioned tolerance model | Any revision tolerance (e.g. accepting documents one revision behind during a recorded migration window) must be (a) explicitly specified as a versioned contract change (CR-8), (b) bounded in time/scope by the owning change record, and (c) fail closed outside the recorded window. No tolerance is implied by default: strict equality is the default posture. |
| RM-8 | Envelope shape unchanged | Registry Mode consumes the WP-04 envelope shape rules unchanged (SSI-4). Registry Mode adds no envelope fields; envelope change is an owning-record amendment matter (CR-8). |
| RM-9 | Interaction with generated validation | Registry Mode composes with, and never replaces, generated-validator conformance: a document passes registry-mode gates **and** full conformance before admission. Either failing is ET-1; the two gates are independently typed for evidence separation. |
| RM-10 | Provider neutrality | Registry Mode behaves identically on all three providers for identical inputs and register state (three-provider equivalence). |
| RM-11 | Enumeration disclosure | Enumeration outcomes in Registry Mode disclose the register-revision posture of the listing (per the realised contract) — registry posture is observable, never hidden (supporting CP4-C8 repository-truth inspection lineage). |
| RM-12 | No registry mutation | Registry Mode performs no register mutation. Register change remains exclusively the recorded register-maintenance pathway (CR-8); no store operation edits the register. |

## 5. Allowed / Refused Behaviour Summary

| Behaviour | Posture |
|---|---|
| Admission of a document whose envelope revision and class match the CCR in force and which passes full conformance | Allowed (existing admission contract) |
| Admission of a document with a stale or forward `revision` | **Refused** ET-1 (RM-1; recorded tolerance windows excepted per RM-7) |
| Admission of a document with an undeclared `type` | **Refused** ET-1 (RM-2) |
| Update successor or tombstone admission | Subject to the identical registry gates (UPS-2/DEL-5 compose with RM-1/RM-2) |
| Register edit from any store operation | **Refused** — no such operation exists (RM-12; AUP-2) |
| Register-state-driven trust, identity or resolution grants | **Refused** — registry confers nothing (RM-5; CC-11-3) |

## 6. Failure Posture

- Revision/class conformance failures are **ET-1 fail closed**, typed
  distinctly from validator conformance failures for evidence
  separation (RM-9).
- Absence of a declared registry capability in a non-registry-mode
  store encountering a registry-mode-dependent operation is **ET-2
  explicit degradation** (never success-shaped).
- Refused documents never produce partial state effects (INV-11-5;
  admission atomicity preserved).

## 7. Risk Linkage (act §9)

| Risk | Disposition |
|---|---|
| F11-R-2 Store-Seam Contract Drift | Mitigated — RM-8 (no envelope change), SSI-2 (CR-8 only) |
| F11-R-3 Pause-Boundary Erosion | Constrained — RM-5 refuses registry-driven empowerment; no F:12 posture is affected |
| F11-R-5 Packaging-Truth Divergence | Mitigated — RM-3/RM-11 make register posture explicit and testable (repository-truth-first lineage) |
| F11-R-6 Observability-to-Assessment Drift | Constrained — RM-11 disclosure is operational-plane; assessment routing per AUP-5 (D-1) |

---
*End of D-2. PROVISIONAL pending AUTHORITY-ECOS-F-11-2-REVIEW-01.*
