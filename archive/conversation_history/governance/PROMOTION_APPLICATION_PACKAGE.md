# Promotion Application Package — Baseline Review Approved Promotions (12)

**Record class:** Programme record (governance) — `conversation_history/governance/`
**Created:** 2026-10-12 (system clock; FM-10 dating caveat applies)
**Status:** PREPARED — **NOT EXECUTED**. P1 closed: V-2 RESOLVED by D1 (Ratify), 2026-10-12 (`V2_RESOLUTION_RECORD.md` §10). Awaiting the separate authority review approving application. Preparing this package modified no model, Core, procedure, `FUGUE_BASELINE.md`, or tranche record.

**Authority basis:** Baseline Review Acceptance (figurativelycthulhu, Tech Lead, 2026-10-12): "The review is accepted. Promotion application is not yet authorised. … Before promotions are applied: 1. Resolve V-2. 2. Verify provenance. 3. Re-capture required freeze hashes. 4. Prepare the promotion package. A separate authority review will determine whether the approved promotions are then applied." This package executes step 4 and evidences steps 2–3; step 1 is satisfied only by the authority determination recorded against `V2_RESOLUTION_RECORD.md` §8.

Every locator cited below was verified by direct read this session unless marked.

---

## 1. Precondition Checklist (mirrors the directive's four steps)

| # | Precondition | State | Evidence |
|---|---|---|---|
| P1 | V-2 resolved | **CLOSED — D1 (Ratify) recorded 2026-10-12; V-2 RESOLVED, classification Documented Amendment** | `V2_RESOLUTION_RECORD.md` §10 |
| P2 | Provenance verified | **EVIDENCED** — integrity chain, git facts, content identification, bounded UNKNOWNs | `V2_RESOLUTION_RECORD.md` §2–§4, §6 |
| P3 | Freeze hashes re-captured | **RE-CAPTURED 2026-10-12** — SKILL/decor/work MATCH; execution MISMATCH (the V-2 subject). A fresh re-hash of all application targets is mandatory immediately before application (§3 step 2) | `V2_RESOLUTION_RECORD.md` §2.2 (verbatim outputs) |
| P4 | Package prepared | **THIS DOCUMENT** | — |

---

## 2. Scope — the Twelve Approved Promotions (verbatim; no rewording)

Copied verbatim from `BASELINE_REVIEW.md` §Promotions Approved (L145–158). This package does not re-litigate, reword, or re-prioritise them.

| # | Finding | Target | Content to record |
|---|---|---|---|
| 1 | FM-4 | `work-model.md` §9 | Acceptance-oracle precedence: recorded corpus/derivation is the oracle; contradicting fixtures are corrected (surfaced, never absorbed); machine-readable oracles are replayed directly without transcription; shared-construction call sites assert per-row parity |
| 2 | FM-5 | `work-model.md` §8 | Authority-consumption calculus for design forks: evidence-resolvable within grants / authority-gated / non-gating-rides-OPEN with options and decision authority |
| 3 | FM-6 (amended) | `work-model.md` §9 | Resumption discipline — claims extension: handoff claims, especially negative claims, require direct-read falsification at resumption (locator half already present at §9 L300–303) |
| 4 | FM-7 (amended) | `procedures/evidence-session-bundle.md` | Status: Experimental → adopted procedure (its Origin: FM-7 header makes it the finding's realisation). The fugue-verify skill component is explicitly **not** created or authorised here |
| 5 | FM-8 (amended) | `work-model.md` §4 | Media-span completeness consideration for the Evidence link (guidance-level; cosmetic severity) |
| 6 | FM-12 | `execution-model.md` §3/§4 | Live-evidence gating convention: declared gate, property assertions, disclosed non-executed skip path; persist live-crossing response content when the evidence grade requires it |
| 7 | FM-13 | `work-model.md` §9 | Derivation-provenance rule: recorded derivations replayed read-only via their recorded executable implementation; re-implementation requires disclosed divergence + oracle check |
| 8 | FM-14 (amended) | `execution-model.md` §3 | Basis-election disclosure: designating primary vs secondary validation bases, or electing not to re-run an available cross-check, is disclosed with reasons (regression-scope Declaration/Justification/Recording already present at L230–243) |
| 9 | FM-16 | `work-model.md` §9 | Evidence-artefact anti-transcription: counts generated from recorded execution outputs, never hand-typed |
| 10 | FM-20 (amended) | `work-model.md` §9 | Derived-locator hazard: single-line locators never derived from search-tool block ranges; derive-then-verify is not verification |
| 11 | FM-23 | `work-model.md` §7 | Unit-scoped standing-pause lifts bind through their own exclusion clauses; the unit quotes and applies exclusions verbatim as scope boundaries |
| 12 | BO-04 (amended) | `work-model.md` §2 | Superseded working-state projections/staging mirrors are retired after preservation is verified; the authoritative record lives in programme records |

**SUPERSEDED register** — replacement identified and verified; **no edit required** (`BASELINE_REVIEW.md` L160): FM-1 → work-model §5 Status Authority; FM-22 → Governance Core §8 Lifecycle Rules L280; FM-25 → FM-6's adopted form; FM-26 → FM-4's adopted form; BO-01 → execution-model §10 + fugue-reconcile Phase 3B; BO-02 → successor-charter-formation.md + closure-skill Phase 9 wiring + tranche-open charter fallback chain.

**Explicit exclusions:**

- No `fugue-verify` skill is created or authorised (FM-7 amendment, row 4).
- No edit to `BASELINE_REVIEW.md`, `FUGUE_BASELINE.md`, or any Batch N/O tranche record. The `FUGUE_BASELINE.md` version table records the frozen v1.0 states and stays untouched; post-application version divergence is recorded in the application record instead (§3 step 6).
- No V-2 revert or §10/§3 disposition is executed by this package — that is the D1/D2 determination (`V2_RESOLUTION_RECORD.md` §8).
- Deferred findings (18) are not applied; they remain recorded in the review.

---

## 3. Application Procedure (mutation discipline)

Each edit is recorded with: **what** (insertion + locator), **why** (finding ID + `BASELINE_REVIEW.md` row), **authority** (the application-approval ruling, verbatim), **evidence** (before/after sha256 + direct-read verification of the inserted text).

1. **Authority approval recorded** — the separate authority review's grant captured verbatim (who, ruling reference, date), plus the V-2 determination (D1 or D2) linked by path + locator. P1 must be CLOSED before any edit.
2. **Pre-state capture** — `shasum -a 256` of `work-model.md`, `execution-model.md`, `procedures/evidence-session-bundle.md` (recorded in the application record). **Recommended:** `git add .agents/skills/fugue-governance/ && git commit` as the pre-application integrity snapshot — the corpus is currently untracked except `SKILL.md`, so a commit provides the only rollback capability. Requires authority consent at application time (it is a repository write).
3. **Apply promotions one file at a time, bottom-up within each file** (so earlier insertions do not shift later anchors): `work-model.md` rows 9 → 7 → 5 → 2 order: FM-4/FM-6/FM-13/FM-16/FM-20 (§9, L293–315) → FM-5 (§8, L257) → FM-23 (§7, L236) → FM-8 (§4, L129–162) → BO-04 (§2, L79) → header version bump; then `execution-model.md`: FM-12 (§4, L286–313, or §3 per content fit — record the anchor chosen) → FM-14 (§3, adjacent to the Regression Evidence block L229–246) → header version bump; then `procedures/evidence-session-bundle.md`: FM-7 Status line (L5). After each file: re-hash, record, and verify the insertion by direct read.
4. **Version bumps** (part of the same mutation record): `work-model.md` v1.0 → v1.1; `execution-model.md` v1.0 → v1.1; `evidence-session-bundle.md` Status: Experimental → adopted procedure (review wording, row 4).
5. **Post-application verification** — re-run section outlines; confirm every insertion at its recorded locator; diff against the pre-state snapshot to confirm nothing else moved.
6. **Post-application integrity record** — create `conversation_history/governance/PROMOTION_APPLICATION_RECORD.md`: per-edit table (what/why/authority/evidence), final sha256 table, the authority grant quoted, and the post-application versions.
7. **Recommended:** `git commit` the post-application corpus (integrity evidence), per authority consent.

**Rollback:** restore from the pre-application commit (step 2); re-hash and record the rollback as its own mutation record.

**Faithfulness rule:** the review's "Content to record" wording is the approved content. Adapting formatting to the target file's style is permitted; any semantic rewording requires re-approval.

---

## 4. Application Sheets — Targets and Anchors (verified this session)

| Row | File + anchor (verified) | Notes |
|---|---|---|
| 1 FM-4 | `work-model.md` §9 Evidence Discipline (L293–315) — append as a rule alongside the existing locator/evidence rules (L295–314) | Oracle precedence; evidence: `BASELINE_REVIEW.md` L147 + Batch N sources N3/N4/N5/N6 |
| 2 FM-5 | `work-model.md` §8 Work Unit Mutation (L257–292) — append as a rule | Fork calculus; evidence: L148 + N3/N1/N4/N7 |
| 3 FM-6 (amended) | `work-model.md` §9 — extend the existing resumption rule at L301–302 ("Locators recovered from prior artefacts, handoffs, or session summaries are treated as unverified until re-checked") with the claims extension | Evidence: L149; locator half verified present this session |
| 4 FM-7 (amended) | `procedures/evidence-session-bundle.md` L5 `Status: Experimental` → adopted procedure (Origin: FM-7 at L7, retained) | Status-line edit only; no skill created; evidence: L150 + header read this session |
| 5 FM-8 (amended) | `work-model.md` §4 Required Fields (L129–162) — media-span note for the Evidence link fields | Guidance-level; evidence: L151 |
| 6 FM-12 | `execution-model.md` §4 Validation Gates (L286–313) — live-evidence gating convention (declared gate, property assertions, disclosed non-executed skip path; persist live-crossing content per evidence grade); §3 acceptable if content fits better — record the anchor chosen | Evidence: L152; Batch O posture citations in the review row |
| 7 FM-13 | `work-model.md` §9 — append as a rule | Derivation-provenance reuse; evidence: L153 + N4 report |
| 8 FM-14 (amended) | `execution-model.md` §3 — basis-election disclosure adjacent to the Regression Evidence block (L229–246) | Evidence: L154. **V-2 interaction:** the "already present" premise refers to the Regression Evidence block whose provenance was F-3 — resolved by D1 (ratify): the block is accepted as part of the documented amendment window (`V2_RESOLUTION_RECORD.md` §10); the promotion adds the basis-election delta regardless |
| 9 FM-16 | `work-model.md` §9 — append as a rule | Anti-transcription; evidence: L155 |
| 10 FM-20 (amended) | `work-model.md` §9 — append as a rule | Derived-locator hazard; evidence: L156 |
| 11 FM-23 | `work-model.md` §7 Work Unit Authorisation (L236–256) — append as a rule | Exclusion binding; evidence: L157 |
| 12 BO-04 (amended) | `work-model.md` §2 Work Unit Ownership (L79–99) — append the retirement rule | Evidence: L158; Batch O reconcile working-state supersession context |

Anchors are re-verified by direct read at application time; line numbers may shift as earlier rows land (hence the bottom-up order).

---

## 5. Non-Goals

- No tranche-record write; no `.fugue/state/` write; no `BASELINE_REVIEW.md` / `FUGUE_BASELINE.md` edit; no closure, reconciliation, or ratification action; no implementation work; no new skill.
- This package does not resolve V-2, revert anything, or apply any promotion. Execution is a separate, authority-directed event recorded per §3.