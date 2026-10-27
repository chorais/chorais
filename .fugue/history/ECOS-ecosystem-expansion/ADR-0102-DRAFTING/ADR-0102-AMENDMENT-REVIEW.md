# ADR-0102 Amendment Review

**Subject:** `docs/adr/ADR-0102-capability-trait-architecture.md` (amended; 1306 lines, Status: Draft unchanged)
**Commission:** Authority direction — ADR-0102 Amendment Commission (no AD- disposition ID minted; gap recorded per established handling)
**Date:** 2026-10-27
**Executor:** Current Fugue Executor
**Constraints honoured:** amendment and validation only — no architectural redraft, no scope change, no successor ADR drafting, no implementation planning, no implementation work, no status change, no README edit, no commit
**Pre-amendment state:** 1114 lines, untracked, verified before first edit (header Status: Draft; L4)

---

## Executive Summary

**Verdict: PASS.**

All twelve accepted amendments were applied to the live draft: the three mandatory amendments (A-1, A-2, A-8) and the nine clarification amendments (A-3, A-4, A-5, A-6, A-7, A-9, A-10, A-11, A-12). Each application was verified by marker grep with line numbers and by junction reads of the two fenced-block insertions.

The core architecture is unchanged. The Capability / Trait / Resource question triad, NR-1 through NR-8, RA-1 through RA-9, BC-1 through BC-4, and §23 Outcome are untouched. No contradiction was introduced against ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, or ADR-0101. Boundaries against ADR-0103 through ADR-0106 remain clean.

The file grew from 1114 to 1306 lines (+192), all additive or clarifying. Status remains `Draft`; ratification remains a separate authority act.

---

## Amendments Applied

All applications Observed. Line references are to the amended file.

| ID | Class | Disposition | Location |
|---|---|---|---|
| **A-1** [R] | Mandatory | Applied — new §14A "Relationship To ADR-0095 Through ADR-0100" | §14A (L815–886) |
| **A-2** [R] | Mandatory | Applied — §8 PD-1 Disposition block + OQ-1 rewritten with PD-1 citation; §8 harmonised ("Within the model defined by this ADR…") resolving B-3 | §8 (L476–491), OQ-1 (L1204–1212) |
| **A-3** | Clarification | Applied — §11.4 "Trait Filtering" (position stated: participates in the matching stage) + §9.1 pointer | §11.4 (L671ff), §9.1 (L526–527) |
| **A-4** | Clarification | Applied — §10.4 "Declaration Location" + new OQ-7 | §10.4 (L608ff), OQ-7 (L1256–1262) |
| **A-5** | Clarification | Applied — §12 outcome-deferral paragraph (No Candidate / Unsatisfied Dependency / Prerequisite Failure owned by ADR-0104; SU §12 leaning recorded as input, not decision) | §12 (L745ff approx.) |
| **A-6** | Clarification | Applied — §14 cross-reference line + new OQ-8 (versioning interaction with ADR-0006 and ADR-0101 recorded; no version model created) | §14 (L811), OQ-8 (L1266–1276) |
| **A-7** | Clarification | Applied — §7.2 normative controlled-vocabulary statement (SHALL NOT become uncontrolled free-form strings; core + extensible per SU §6.2; governance mechanics deferred OQ-3/OQ-4) | §7.2 (L420–424 approx.) |
| **A-8** [R] | Mandatory | Applied — §13.3 requirement that successor work disposition ADR-0068 (consume or supersede) before introducing any new capability register or catalogue; disposition itself not performed | §13.3 Consumption Principle (L780–781) |
| **A-9** | Clarification | Applied — §5.3 `hasCmd(...)` replaced with declarative `command_runtime`; boundary line added (probing is Resource Observation, owned by ADR-0103 per BC-1) | §5.3 (L305–322 approx.) |
| **A-10** | Clarification | Applied — §13.3 consumption-inventory guardrail (SHALL inventory existing capability-enforcement surfaces and record per-surface consume/supersede dispositions; known surfaces enumerated descriptively; architectural governance only) | §13.3 Consumption Principle (L774–782 approx.) |
| **A-11** | Clarification | Applied — new §3A "Illustrative Syntax" (examples non-normative; naming convention belongs to OQ-4) + header field `Precedes:` → `Blocks:` per ADR-0101 convention | §3A (L133ff), header L9 |
| **A-12** | Clarification | Applied — §7.3 manifest-prerequisite estate note (no manifest capability/dependency fields exist today; successor prerequisite, not an ADR defect) | §7.3 (L446–450 approx.) |

**Verification method:** marker greps (PD-1, §14A, OQ-7, OQ-8, `Blocks:`, §3A, §11.4, SHALL inventory, ADR-0068, SHALL NOT become uncontrolled, Manifest-level) returned all expected hits with no duplicates; leftover checks confirmed zero remaining occurrences of `Precedes` or `hasCmd`; junction reads confirmed clean rendering of §8, §14A, and the OQ section.

---

## Amendment Review Objectives

### 1 — Mandatory amendments applied

Confirmed. A-1, A-2, and A-8 are all present with the substance the commission required:

- **A-1:** §14A acknowledges the ADR-0095 four-domain model (Capability / Trait / Constraint / Identity) with the canonical question table, states the posture (formalises and extends; does not merge, rename, or re-scope; exercises ADR-0095 Decision 4's dedicated-ADR clause without collapse), records the Capability Requirement ↔ Constraint relationship, binds vocabulary through ADR-0099 following the ADR-0101 §6.1 precedent, and positions the ADR against ADR-0096, ADR-0097, ADR-0098, ADR-0100, and (cross-reference) ADR-0006.
- **A-2:** §8 quotes PD-1 verbatim, records the current-architecture posture, states explicitly that the ADR neither adopts nor rejects PD-1, and routes the dedicated-category question to OQ-1, which now cites PD-1. The prior silent divergence (B-2) and the §8-vs-OQ-1 tension (B-3) are both resolved.
- **A-8:** §13.3 records the consume-or-supersede requirement for ADR-0068 without performing the disposition, exactly as the commission directed.

### 2 — Core architecture unchanged

Confirmed. Sections untouched by amendment: §2 Context, §3 Problem Statement (§3A was inserted after it), §4 Decision, §4A NR-1 through NR-8, §6 Architectural Separation, §9.2–9.3, §10.1–10.3, §11.1–11.3, §13.1–13.2, §14 (one additive line), §15–§19, §17A BC-1 through BC-4, §20 Consequences, §21 RA-1 through RA-9, §22 OQ-2 through OQ-6 (OQ-1 amended, OQ-7/OQ-8 added), §23 Outcome.

Principles P-1 through P-5 each confirmed intact:

- **P-1** Capability ≠ Trait ≠ Resource — §5, §6, §23 unchanged; the Trait question phrasing "How does it do it?" is preserved everywhere it appeared (§5.2, §6, §23); §14A reconciles the phrasing against ADR-0095/0099 without altering it.
- **P-2** Matching ≠ Selection — §11.3, §12, §17, BC-2 unchanged; §11.4 and §12 additions reinforce the separation (filtering without scoring; outcomes deferred).
- **P-3** Capability Dependencies preferred — §10.1 unchanged; §10.4 adds only the unresolved declaration-location question.
- **P-4** ADR-0006 compatibility ownership — NR-8 and §14 unchanged; OQ-8 and §14A explicitly defer to ADR-0006.
- **P-5** Commissioned scope — no expansion into Resources, Selection, Resolution, Trust, or Query Language; every new statement either defers outward or records a posture.

### 3 — No contradiction against the ratified baseline

Checked per ADR; none found (Observed).

- **ADR-0006:** §14/NR-8 intact; OQ-8 explicitly creates no version model and defers interaction to ADR-0006.
- **ADR-0095:** §14A quotes the domain table verbatim from ADR-0095 (Interpretation, VT-6) and declares the Decision-4 posture; no domain is collapsed, renamed, or re-scoped; the Trait-question phrasing difference is declared and reconciled rather than silently asserted.
- **ADR-0096:** §14A records that matching output precedes the ratified deterministic selection stage without modifying it.
- **ADR-0097:** §14A positions OQ-1/OQ-2 within the RegistryHub role model; no registry category is introduced.
- **ADR-0098:** §14A records participation flows through existing machinery; nothing redefined.
- **ADR-0099:** §14A binds Capability and Trait definitions into the resolution vocabulary consistent with ADR-0099's canonical definitions (#8/#9), with ADR-0099 remaining the vocabulary baseline where phrasing differs; §11.4 aligns trait filtering with ADR-0099's Filtering definition (narrowing by property tests without scoring).
- **ADR-0100:** §14A reaffirms the RA-5 prohibition (no generic Trait→Identity resolution); no identity mechanism introduced.
- **ADR-0101:** §15 unchanged; §7.3 and §14A consume Plugin/Manifest/Identity without redefining them; header now uses ADR-0101's `Blocks:` convention.

### 4 — Boundaries remain clean against ADR-0103–0106

Confirmed. BC-1 through BC-4 are untouched. New material was checked against each boundary:

- **ADR-0103 (Resources):** §5.3 now explicitly routes observation to ADR-0103 (strengthening BC-1); no resource semantics defined.
- **ADR-0104 (Selection/Resolution/Admission/Candidate Sets):** §12 defers outcome ownership (No Candidate / Unsatisfied Dependency / Prerequisite Failure) explicitly; §11.4 keeps trait filtering inside matching and outside selection; BC-2 intact.
- **ADR-0105 (Trust/Integrity):** §13.3's inventory guardrail is governance posture, not trust behaviour; BC-3 intact.
- **ADR-0106 (Query Surfaces):** §11.4 defers query/operator syntax to ADR-0106; §3A declares all example syntax non-normative; BC-4 intact.

### 5 — No new architectural drift

Confirmed (Observed, with one Inferred note). The amendments introduce no new architectural mechanism. The new normative statements are of two kinds only:

1. **Posture statements** (A-7 controlled vocabulary; §14A baseline relationship) — authority positions recorded, mechanics deferred.
2. **Successor-work requirements** (A-8 ADR-0068 disposition; A-10 surface inventory) — explicitly labelled architectural governance, not implementation mandates.

The A-3 position (trait filtering belongs to the matching stage) is evidence-backed rather than invented: SU §4.1 ("Traits are expected to be used as filters during matching") and SU §8.2 (Capability Match → Trait Filter → Candidate Set pipeline). It preserves the filtering/selection distinction defined by ADR-0099.

---

## Remaining Concerns

All Inferred; none ratification-blocking.

- **M-7 (Capability Engine disposition) — not commissioned, unapplied.** The review recommended a one-line disposition of the SU §14 "Capability Engine" concept (M-7, low severity). The commission's accepted amendment set (A-1 through A-12) does not include it, so it was not applied. The concept's responsibilities are already distributed consistently (matching/filtering → ADR-0102; selection/resolution → ADR-0104), so the omission leaves no contradiction; it may be added at final validation if the authority wishes.
- **§3A wording note.** The sentence "successor work reconciles them rather than inheriting any example spelling from this ADR" is governance guidance applied as accepted; if the authority prefers stricter neutrality it can be trimmed at final validation. Minor.
- **PD-1 remains open.** §8/OQ-1 record PD-1 without deciding it. Ratifying ADR-0102 therefore does not settle whether Capabilities become a dedicated RegistryHub category — that decision remains an authority act and a consumer concern for ADR-0104 and RegistryHub work.
- **Estate conflicts C-1 through C-8 unchanged.** They remain successor-migration class (ECOS-E), correctly outside amendment scope. A-10 and A-12 now record the two most load-bearing of them (test-only enforcement surfaces; missing manifest declaration fields) inside the ADR as successor prerequisites.
- **Git posture.** ADR-0101 and ADR-0102 both remain untracked; commits remain pending an explicit authority request. Unrelated untracked artefacts (including `docs/adr/image.png`) are untouched.

---

## Boundary Confirmation

Observed. The amendment cycle strengthened rather than weakened the boundary set:

- **BC-1 (Resource):** reinforced by §5.3's declarative-example rule and explicit Resource Observation routing.
- **BC-2 (Selection):** reinforced by §11.4's "does not select, resolve, or admit" and §12's explicit outcome deferral.
- **BC-3 (Trust):** unchanged; no trust semantics touched.
- **BC-4 (Language):** reinforced by §3A (all example syntax non-normative) and §11.4's syntax deferral.

§14A adds a *baseline* boundary statement (ADR-0095 domains not collapsed) which is complementary to, not in tension with, the successor-ADR boundaries.

---

## Ratification Readiness Assessment

**Verdict: PASS.**

**Why PASS:** every mandatory amendment (A-1, A-2, A-8) is applied with the substance the commission required; every accepted clarification (A-3…A-7, A-9…A-12) is applied; the core architecture, normative spine, rejection set, and boundary set are unchanged; no contradiction was introduced against any ratified baseline ADR; no new architectural mechanism or drift was introduced. The three ratification-material findings from the draft review (B-1, B-2, M-6) are each resolved by the applied amendments.

**Why not PASS WITH MINOR AMENDMENTS:** no remaining finding requires ADR text changes. The residual items (M-7 optional disposition, §3A wording trim option) are optional authority choices, not defects.

**Why not REQUIRES REWORK:** nothing structural was touched and nothing failed validation.

**Consequence per the commission:** a PASS verdict indicates readiness to proceed to ratification-package preparation using the ADR-0101 precedent. ADR-0102 status remains `Draft`; ratification, status change, README indexing, and any commit remain separate authority acts.

---

**Discipline record:** amendments were applied only to `docs/adr/ADR-0102-capability-trait-architecture.md`; the phase directory gained only this review artefact; no status fields, README entries, Filed stamps, or git operations were performed. All findings are labelled Observed / Inferred per the established pattern.