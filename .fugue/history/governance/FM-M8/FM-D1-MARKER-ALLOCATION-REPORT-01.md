# FM-D1 — Fugue Methodology Marker Allocation Report (FM-M8)

Commission: AUTHORITY-FUGUE-METHODOLOGY-WORK-STATE-AND-TRANCHE-LIFECYCLE-ASSESSMENT-01 §2 · Executor: Zed · Date: 2026-12-15 · Status: REPORT — allocation recorded; ratification reserved to the Authority.

## 1. FM Register Inspection (FM-WA-01, FM-WA-14)

All FM-series identifiers verified against authoritative records (repo-wide grep for `FM-M1..M10` across `.fugue/`, `docs/`, `.agents/`; every hit inspected):

| Identifier | Status | Authoritative record(s) |
|---|---|---|
| FM-29 | Unapproved methodology finding (outside the FM-M series) | `.fugue/history/governance/FM-29_PROGRAMME_GOVERNANCE_LAYER.md`; rehearsal working state `.fugue/state/fm-29-validation/` (registry notes it is an unapproved finding) |
| FM-M1 / FM-M2 | Ratified (Ratification Directive) | `.fugue/history/governance/FM-M1_M2_RATIFICATION_DIRECTIVE.md`; disposition `AD-FM-M12-R1_FM-M1_M2_RATIFICATION_DISPOSITION.md`; trial evidence `FM-M1_M2_TRIAL_EVIDENCE.md` |
| FM-M3 | Ratified (Authority Context Capture) | `.fugue/history/governance/FM-M3_AUTHORITY_CONTEXT_CAPTURE.md`, `FM-M3_METHODOLOGY_REVIEW.md`; disposition `AD-FM-M3-R1_FM-M3_RATIFICATION_DISPOSITION.md` |
| FM-M4 | CLOSED programme (governance institutionalisation) | `.fugue/history/governance/FM-M4/` (closure `FM-M4-CLOSURE-01.md`, programme record, gap analyses) |
| FM-M5 | CLOSED programme 2026-11-03 (dormancy + programme registry capability) | `.fugue/history/governance/FM-M5/` (closure `programme-history/programme-closure-record.md`, determination `FM-M5-EVIDENCE-REVIEW-01.md`); retired working domain `.fugue/state/fm-m5/` |
| FM-M6 | CONSUMED — retired methodology programme ("FM-M6 — DECOR Model Conformance"), closed/retired 2026-11-19 | `.fugue/history/governance/FM-M6/FM-M6-T1/` (closure `FM-M6-T1-CLOSURE-01.md`, authority record, DECOR rulings M6-R1..M6-R4); retired working domain `.fugue/state/fm-m6/programme-retired.md` |
| FM-M6-CANDIDATE | OPEN future concern (concern ID, **not** a marker) | `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md` (FUTURE CONCERN — recorded; do not pursue; D-ACT-4 design-input addendum linked 2026-12-15) |
| FM-M7 | ADOPTED · ACTIVE directive + application record (Fugue-Fast Operational Model) | `.fugue/history/governance/FM-M7_FUGUE_FAST_OPERATIONAL_MODEL.md`, `FM-M7_APPLICATION-01_FUGUE_FAST_OPERATIONALISATION.md` (both recorded 2026-11-22) |
| FM-M8 | **UNALLOCATED** | Repo-wide search: zero occurrences |
| FM-M9 / FM-M10 | **UNALLOCATED** | Sole "FM-M9" occurrence is a corrected historical typo: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-3/session-log.md` L208 ("delegated under FM-M9 — correction, FM-M7"); no FM-M10 occurrences |

## 2. Allocation Convention (observed)

No separate register file formalises allocation; the convention is established by precedent across the corpus:

1. **Sequential next-unused number** in the FM-M series (M1/M2 → M3 → M4 → M5 → M6 → M7); mistaken numbers are corrected, never consumed (the DEMO-AL-3 FM-M9→FM-M7 correction demonstrates that an erroneous reference does not allocate an identifier).
2. **Records placed at `.fugue/history/governance/`** (persistent governance records; FM-M7 placement note names this convention explicitly).
3. **Programme-form markers** (M4, M5, M6) additionally receive `.fugue/history/governance/FM-M<n>/` record directories and retired working domains at `.fugue/state/fm-m<n>/`; **directive-form markers** (M7) may be recorded as single persistent records without a programme.
4. **Concern IDs are not markers**: `FM-M6-CANDIDATE` is a future-concern identifier; the M6-R4 disambiguation ruling (`.fugue/history/governance/FM-M6/FM-M6-T1/DECOR.md` L23) confirms identifier collisions resolve by citing the ruling, and future identifier collisions are resolved by citing the FM-M6-T1 Authority Record.

## 3. Allocation Determination

**FM-M8 is the next valid Fugue Methodology marker.** It is hereby **allocated and reserved** for the work-state and tranche-lifecycle methodology lineage arising from AUTHORITY-FUGUE-METHODOLOGY-WORK-STATE-AND-TRANCHE-LIFECYCLE-ASSESSMENT-01, with this package recorded at `.fugue/history/governance/FM-M8/` per convention item 2. Allocation is a recording act only (commission §2: marker allocation is not implementation authority); FM-M8 becomes operative only through a separate Authority ratification of the proposed amendment (FM-D10/FM-D12).

No identifier is duplicated (FM-WA-14); no existing methodology work is renumbered; no competing sequence is created.

## 4. Disclosed Wrinkle — "FM-M6" references in D-ACT-4

D-ACT-4 (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-4-WORK-STATE-GOVERNANCE-CLARIFICATION-01.md` §3) states "FM-M6 remains the appropriate future governance-formalisation concern" and "FM-M6 SHALL consume the D-ACT-1 execution evidence and WR-D1..D12 assessment as design inputs. FM-M6 REMAINS UNIMPLEMENTED."

Per M6-R4, the marker **FM-M6** denotes the retired DECOR Model Conformance programme and cannot host new methodology work. The D-ACT-4 reference is therefore read — consistently with its own scope enumeration (working-artefact lifecycle, programme/tranche ownership, promotion, historical preservation, reference migration, working-copy retirement, cross-programme transfer, retention, archive protection, authority requirements) and with the D-ACT-4 design-input addendum already recorded in the concern document — as referring to the **FM-M6-CANDIDATE future concern** (project scope / themes / cross-cutting artefacts), whose "Project Working Artefacts" gap is exactly the subject matter of this commission. This reading is recorded here and in FM-D4; final interpretive confirmation is reserved to the Authority (FM-D12 recommendation R-2). This is not an allocation ambiguity: the marker itself is unambiguously FM-M8.

## 5. Acceptance

FM-WA-01 PASS · FM-WA-02 PASS · FM-WA-14 PASS. FM-M6 preserved pending the FM-D4 overlap determination; FM-M6-CANDIDATE untouched.
