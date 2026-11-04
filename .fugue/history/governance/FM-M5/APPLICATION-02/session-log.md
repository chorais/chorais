# FM-M5-APPLICATION-02 — Session Log

> Activity record. Append-only. FM-M5-APPLICATION-02 (Application
> Amendment: Programme Registry and Discovery Alignment).

## Session — 2026-11-03

1. **Commission received.** FM-M5-APPLICATION-02 authorised: establish
   `.fugue/programmes/` as the canonical programme-discovery surface,
   amend the four project-local skills to consult it, without relocating
   programmes or altering dormancy semantics.

2. **Population enumeration.** Verified live programme population from
   state domains: adr-gov (OPEN · INTER-TRANCHE, T4 CLOSED, DG-04),
   fm-m5 (OPEN · INTER-TRANCHE, M5-T1 CLOSED), ecos-readiness (readiness
   working state — not a programme), fm-29-validation (FM-29 validation
   working state — not a programme; FM-29 finding itself PROPOSED/NOT
   APPROVED), ECOS-legacy root state, HITL-3 (RETIRED 2026-10-14),
   Strategic Review Programme (closed historical evidence). Zero dormancy
   markers anywhere (fresh grep).

3. **Structural determination.** Single `INDEX.md` (state-grouped
   sections + embedded discipline) chosen over the commission's proposed
   five-file split — one-read literally (AC-01), one write point per
   transition, sufficient at current scale (5 programmes); rationale
   recorded in AP-D1 §2 under the commission's "or equivalent structure
   supported by evidence" latitude.

4. **Registry created.** `.fugue/programmes/INDEX.md`: discipline R-1…R-6
   (derived-not-authoritative; write points; additive edits; contradiction
   rule; no new lifecycle semantics; ownership attribution by act);
   sections seeded: OPEN · ACTIVE-TRANCHE (none), OPEN · INTER-TRANCHE
   (ADR-GOV, FM-M5), OPEN · DORMANT (none), CLOSED · RETIRED (HITL-3,
   Strategic Review Programme), NOT OPENED (ECOS); adjacent non-programme
   domains noted for discovery completeness.

5. **Skill amendments (core first).** fugue-governance v1.7 (§9 registry
   subsection; changelog appended — ascending); fugue-startup v1.3 (Phase
   2 Programme Registry Consult; changelog prepended); fugue-tranche-open
   v1.8 (Phase 1 read list + consult subsection after Dormancy Check;
   changelog prepended); fugue-reconcile v1.2 (Fundamental Rules #3
   extension; changelog prepended).

6. **Architecture record amended.** `.fugue/FUGUE_ARCHITECTURE_V1.md` §4
   registry bullet; §8 versions table → 1.7 / 1.3 / 1.8 / 1.2.

7. **Verification pass.** Registry consult present in all four skills +
   architecture doc (grep); versions confirmed; DORMANT → ACTIVE scan
   unchanged (same three negative assertions as APPLICATION-01); programme
   state domains byte-untouched (listings and mtimes identical pre/post).

8. **Application records created** in
   `.fugue/history/governance/FM-M5/APPLICATION-02/`:
   - `FM-M5-APPLICATION-02-assessment.md` (AP-D1, incl. structural and
     authority-visibility determinations)
   - `FM-M5-APPLICATION-02-applied-changes.md` (AP-D2)
   - `FM-M5-APPLICATION-02-acceptance-validation.md` (AP-D3, 7/7 PASS)
   - `FM-M5-APPLICATION-02-determination.md` (AP-D4: **APPLIED**)
   - `session-log.md` (this file)

9. **Working state updated.** `.fugue/state/fm-m5/active-tranche.md`
   Application section extended with the APPLICATION-02 record.

## Boundary Record

- Global skills untouched (standing project-local-only direction).
- Programme state domains untouched: C-01/AC-05 verified.
- Dormancy semantics untouched: C-02/C-03/AC-06 verified.
- Registry holds no authority: C-04 recorded in discipline and core.
- No governance created; no question resolved; no programme transitioned.

## Addendum — Registry refresh 1 (2026-11-03, authority-directed)

Authority direction post-filing: ECOS is opened, not "NOT OPENED" as
seeded. Verified fresh against the state domain (R-4): ECOS programme-open
executed 2026-10-15 (`.fugue/state/programme-open-report.md`,
ECOS-ecosystem-expansion); ECOS-A…ECOS-D CLOSED, ECOS-E…I NOT OPENED; no
active-tranche marker at root; recorded state **OPEN · INTER-TRANCHE**
(`.fugue/state/prior-tranche.md`, ECOS-D closed 2026-10-22 under
AD-ECOS-D-CLOSE-REVIEW-01). Root-level working state reclassified as
ECOS's live programme state. INDEX.md refreshed (ECOS row → OPEN ·
INTER-TRANCHE; adjacent-domains note corrected; refresh log added);
correction addendum appended to the assessment (§8). Seed error cause:
the row was derived from ECOS's readiness entry evidence rather than its
programme-open state.