# V-2 Resolution Record — Baseline-Model Integrity and Provenance

**Record class:** Programme record (governance) — `conversation_history/governance/`
**Created:** 2026-10-12 (system clock; the FM-10 dating caveat applies to every date in this record — `FUGUE_BASELINE.md` §Freeze Integrity Baseline L39 records the Oct-6/Oct-7 clock divergence)
**Authority basis:** Baseline Review Acceptance (figurativelycthulhu, Tech Lead, 2026-10-12): "Proceed with: V-2 investigation and resolution. Following resolution, prepare a promotion-application package for authority review." The directive fixed the order: resolve V-2 → verify provenance → re-capture freeze hashes → prepare the package.
**Status:** RESOLVED — D1 (Ratify) recorded 2026-10-12, see §10. Classification: Documented Amendment.
**Write discipline:** read-only investigation. No model file, Core, procedure, `FUGUE_BASELINE.md`, or tranche record was modified. This record and its companion `PROMOTION_APPLICATION_PACKAGE.md` are this phase's only writes — both new files under `conversation_history/governance/`.

Every conclusion cites `<artefact path> <locator>`. Every locator was verified by direct read this session (2026-10-12) except where marked. Hash outputs are recorded verbatim.

---

## 1. The Variance (as accepted)

`BASELINE_REVIEW.md` §V-2 (L232–241), the accepted statement (abridged, wording preserved):

> **V-2 — Baseline-model integrity and provenance (new; Authority Relevant).** … (a) execution-model.md has been modified since the freeze capture; the visible candidate delta is §10 "Capability Assessment Model" (content matching the Batch-O-era §O.16/§O.17 governance and reconcile Phase 3B); no recorded promotion, amendment record, or commit provenance for the change was located (the file is untracked in git). (b) work-model.md is unchanged since the freeze capture, yet contains §5 "Status Authority" — while FM-1's source reports assert "No model rule designates one as authoritative" (N2 C.2 L44–45; N3 C.1; N5 C.1). The intra-day provenance of §5 … is not determinable from available evidence. … This review's SUPERSEDED dispositions for FM-1 and BO-01 rest on the verified *presence* of the replacement text, not on the resolved *provenance* of that text.

O-4 (L117): "Resolution — confirming the amendment's authority, recording provenance, or restoring — is an authority determination this review neither performs nor pre-judges."

This record performs the evidence half of that resolution and hands the determination (§8) to the owning authority.

---

## 2. Integrity Evidence Chain

### 2.1 Verification timeline

| When | Event | Result | Evidence (path + locator) |
|---|---|---|---|
| 2026-10-07 ~13:36 (+0100) | Freeze declaration and capture: four SHA-256 hashes recorded; all four mtimes then ≤ 13:22, predating the freeze-artefact writes (13:36) | Baseline established | `FUGUE_BASELINE.md` §Freeze Integrity Baseline L28–30; hashes L32–35 |
| 2026-10-07 16:30:39 | N.10 pre-mutation re-verification | All four MATCH | `conversation_history/HITL-3/Batch-N/session-log.md` L645 |
| 2026-10-07, session end | N.10 session-end re-verification | All four MATCH | Batch-N `session-log.md` L691 |
| 2026-10-08 | Batch O opened (Fugue Tranche Open v1.3) | **No freeze re-verification performed** — no freeze-hash or re-verification mention exists in any Batch O record | Batch-O `session-log.md` and records (grep this session: zero hits for the freeze hashes); `.fugue/state/tranche-open-report.md` (no hash table) |
| 2026-10-12 (review session) | Re-hash | SKILL MATCH · decor MATCH · work MATCH · execution **MISMATCH** | `BASELINE_REVIEW.md` L239 (§V-2 L232–241) |
| 2026-10-12 (this session) | Fresh re-capture | Confirmed (§2.2) | This record |

The modification window for `execution-model.md` is therefore bounded: **after the last recorded MATCH (2026-10-07, N.10 session end) and at or before the mtime 2026-10-12 10:27:02** — i.e. inside the Batch-O governance window. FM-10 caveat: the mtime is a filesystem-clock reading, not an authority record.

### 2.2 Re-capture — this session, verbatim

```
b269a46712fe872537d344db63309ce2acaca76dc00008dd8feb645d5001f680  SKILL.md            MATCH    (FUGUE_BASELINE.md L32)
856f09fcfc13e6157996e3058fb67916e9ebab8662a7251c3ccd25090b094570  decor-model.md      MATCH    (L33)
b179e6d2e6a4bc741c02c3866be99212a29ef1d562b724c6ddaee2af1c1ef286  work-model.md       MATCH    (L34)
f71d8e5f61c85999530347039e1fc599d85ec2c95ad5bfb2d1610595b9e4fbe9  execution-model.md  MISMATCH (freeze cf1cbc2350cebfd39d1654008a6fdd7e62f392acca113c7ff76b7f1394ed627b, L35)
```

### 2.3 Filesystem and git provenance (mtime readings this session; FM-10 caveat applies)

| File | Born | Last modified | Git-tracked? |
|---|---|---|---|
| `SKILL.md` | 2026-10-06 15:03:20 | 2026-10-07 12:37:38 | Yes — commit `e7ba38a1` only |
| `decor-model.md` | 2026-10-07 09:22:04 | 2026-10-07 13:38:39 | No |
| `work-model.md` | 2026-10-07 10:12:24 | 2026-10-07 13:38:38 | No |
| `execution-model.md` | 2026-10-07 12:17:46 | **2026-10-12 10:27:02** | No |

Notes:

- decor/work mtimes (13:38:38/39) post-date the freeze-artefact writes (13:36) although both hashes match the freeze table ⇒ those files were re-saved content-identically after the capture. **Hash, not mtime, is the integrity evidence**; `FUGUE_BASELINE.md` L30's mtime check was accurate at capture time.
- Git: only `SKILL.md` is tracked — `git ls-files .agents/skills/fugue-governance/` returns exactly that path; commit `e7ba38a1` "Add Fugue Governance Core v1.0" (2026-10-06 15:24:11 +0100). The three models are untracked, so the recorded hashes are their only integrity evidence — as `FUGUE_BASELINE.md` L37 itself states.
- The `SKILL.md` working-tree diff vs `e7ba38a1` was verified by direct read this session (`git diff e7ba38a1`): **+30/−1** — the §Governance Reference Models insertion plus a trailing-newline fix — matching `FUGUE_BASELINE.md` L32's parenthetical ("30-insertion/1-deletion") exactly. Pre-freeze (mtime 12:37 < 13:36); recorded as provenance context, not as a variance.
- Recovery paths checked: **no** local APFS/Time Machine snapshots exist (`tmutil listlocalsnapshots /` → none); `execution-model.md` has exactly one copy in the repository; `.fugue/` holds no model copies. The freeze-state bytes are therefore not recoverable from this machine's evidence.

---

## 3. Execution-Model Delta — Content Identification

### F-1 — §10 "Capability Assessment Model" is present and is a post-freeze addition
(Presence KNOWN; authoring window INFERRED; actor UNKNOWN)

- Present at `execution-model.md` L528–575 (final section; trailing `---` at L575), read directly this session. Content mirrors Batch-O-era governance in substance: "Capability assessment discovers. It does not decide." (Batch-O `session-log.md` §O.16 L1204–1239 — locator verified in the review session); the not/may-not lists match the quote the review verified at L556–573 (`BASELINE_REVIEW.md` L103); the operational companion is `fugue-reconcile` Phase 3B (Batch-O `reconciliation-report.md` L80–95).
- **No record of any authoring event exists**: no Batch N or Batch O record cites §10 or any execution-model section by line number beyond the frozen layout; a repo-wide phrase search this session finds "Capability Assessment Model" only in the review itself and the file's own heading. First citation of §10 anywhere is the review (`BASELINE_REVIEW.md` L103, 2026-10-12).
- Classification: presence — **KNOWN**; authored during the Batch-O governance window (after the 2026-10-07 N.10 session-end verification; at/before the 2026-10-12 10:27:02 mtime) — **INFERRED**; actor — **UNKNOWN**.

### F-2 — The delta is NOT a pure append (KNOWN)

Reconstruction tests this session, all against the freeze hash `cf1cbc23…627b`:

| Test | Result |
|---|---|
| sha256 of every byte-prefix of the current file at every line boundary (575 lines; perl scan) | **No match** |
| Same scan with the trailing newline removed at every boundary (chomped) | **No match** |
| Targeted variants: lines 1–525 / 1–526 / 1–527, each with and without trailing newline, and with a `---` terminator appended (6 variants) | **No match** |

Conclusion: the freeze-state file is not recoverable from the current file by truncation at any point ⇒ **at least one non-tail region of `execution-model.md` differs from its freeze state**, in addition to the §10 append.

### F-3 — Candidate second delta: §3 "## Regression Evidence" (L229–246) — UNRESOLVED (INFERRED candidate only)

- The review flagged this block's provenance as subject to V-2 (`BASELINE_REVIEW.md` row 8 / FM-14, L154: "regression-scope Declaration/Justification/Recording is already present (§3 'Regression Evidence' L230–243 — provenance of that text subject to V-2)").
- Supporting the candidacy: F-2 proves a non-tail delta exists; a whole-file flavor scan this session finds no other region with post-freeze-flavored content — every "capability/assessment" hit is §10 (L530–563) and the only "full-suite" hit is inside the §3 block (L241); the block's subject (declared regression scope) belongs to the FM-12/FM-14 promotion family.
- Against confirmation: the block's structure and style are indistinguishable from pre-freeze authoring (the sibling "### Dark Validation" block uses the same pattern, L216–226); no Batch N record cites §3 sub-blocks by line number, so no documentary pin exists either way; no reference copy of the freeze file exists (§2.3).
- Determination: **UNKNOWN** — the block may be pre-freeze original content or the second unrecorded delta. Only the authority determination (or a diff against a reference copy the authority may hold) settles it.

### F-4 — No other post-freeze-flavored content found

Whole-file scan (`skip`, `full-suite`, `declared scope`, `capability`, `assessment`, `corpus`, `Batch O`, `O-R`, `consensus`, `Charter Evaluation`): all hits are §10 or the §3 candidate block. Nothing in §1–§2 or §4–§9 shows Batch-O-era content.

---

## 4. Work-Model §5 Provenance Finding (V-2 component b)

### F-5 — §5 "Status Authority" was present in the frozen model (KNOWN — hash chain)

Direct read this session (`work-model.md` L165–181): the subsection designates the Work Unit mutation history as the authoritative status location; other status mentions are "informative projections"; disagreement resolves "Mutation History > Projected Status".

Hash chain: `work-model.md` content today == content at the freeze capture (2026-10-07 ~13:36) == content at both N.10 verifications (16:30:39; session end) — hash `b179e6d2…ef286` at every recorded verification (`FUGUE_BASELINE.md` L34; Batch-N `session-log.md` L645, L691; §2.2 above). Therefore §5 was present in the frozen model throughout all post-freeze Batch N execution.

### F-6 — The FM-1 sources' premise is inconsistent with the frozen model; intra-day provenance stays UNKNOWN (bounded)

- FM-1's sources assert "No model rule designates one as authoritative" (N2 `PROCESS_REPORT.md` C.2 L44–45 and N3 C.1 L42–43 — phrase re-confirmed by grep this session; N5 C.1 carries the same finding — `BASELINE_REVIEW.md` L241).
- Two explanations remain: (a) the reports mis-observed the model (premise text template-carried across reports); or (b) §5 was added during the pre-freeze authoring window after the early reports were written, without record.
- Bound: `work-model.md` was born 2026-10-07 10:12:24 and frozen 13:36 the same morning; any insertion occurred **before the freeze capture** ⇒ **no post-freeze Directive 1 breach is evidenced for `work-model.md`**, whichever explanation holds. No pre-freeze hash or edit record exists, so (a) vs (b) is **UNKNOWN**.
- Context: N1 `PROCESS_REPORT.md` A4 (L19) cites "work-model §5" as the transition basis for Active → COMPLETE — consistent with §5 as the states section (L163) either way; it neither confirms nor excludes the subsection.
- Impact on accepted dispositions: **NONE.** FM-1's SUPERSEDED disposition rests on the verified presence of the replacement text, explicitly "not on the resolved *provenance* of that text" (`BASELINE_REVIEW.md` L241). This record strengthens the presence evidence (hash chain) and records the mis-observation candidate in the methodology record. No tranche record is modified.

---

## 5. Contradiction Record (governance-core format)

- **Source A:** `FUGUE_BASELINE.md` §Freeze Integrity Baseline L35 (execution-model freeze hash `cf1cbc23…627b`) + Batch-N `session-log.md` L645/L691 (verified twice, 2026-10-07).
- **Source B:** live file hash `f71d8e5f…4fbe9` (re-captured 2026-10-12 twice: `BASELINE_REVIEW.md` L239; §2.2 of this record).
- **Conflict:** the same file path carries two different recorded contents across the verification chain.
- **Confidence Impact:** −20.
- **Status:** SURFACED — never auto-resolved (per the freeze's own rule, `FUGUE_BASELINE.md` L37). Content identified (F-1/F-2); the second delta's location and the actor remain UNKNOWN (F-3); ratification or restoration is the authority determination (§8).
- Note (from the review, `BASELINE_REVIEW.md` L241): the Directive 1 freeze governed Batch N execution, which closed 2026-10-08 — a post-closure modification would not be a live breach of an in-force freeze; it is nonetheless surfaced and resolved only by authority.

---

## 6. Determinations Summary (Known / Inferred / Unknown)

| Item | Classification |
|---|---|
| SKILL / decor / work integrity since freeze | **KNOWN** — intact (hash chain, §2.2) |
| `execution-model.md` modified after last recorded verification | **KNOWN** (hash mismatch, §2.2) |
| Modification window | **KNOWN** bounded — after 2026-10-07 N.10 session end, at/before 2026-10-12 10:27:02 (mtime; FM-10 caveat) |
| §10 Capability Assessment Model added post-freeze | Presence **KNOWN**; authoring window **INFERRED** (Batch-O governance window); actor **UNKNOWN** |
| Additional non-tail delta exists | **KNOWN** (reconstruction scans, F-2); location **UNKNOWN**; §3 Regression Evidence block is the **INFERRED** candidate (F-3) |
| `work-model.md` §5 present in the frozen state | **KNOWN** (hash chain, F-5) |
| §5 present from creation vs added pre-freeze | **UNKNOWN** — bounded to before the freeze capture (F-6); no breach evidenced post-freeze |
| All timestamps | Subject to FM-10 (system clock / filesystem clock) |

---

## 7. Process Observations (recorded; no action taken)

1. **Batch O opening performed no freeze re-verification.** The freeze's verification rule (`FUGUE_BASELINE.md` L37) had no recorded execution between 2026-10-07 (N.10) and 2026-10-12 (review session). A tranche-open-time re-hash would have bounded the modification window to a single day. Candidate procedure note for a future governance-maintenance pass; not executed here.
2. **The pre-freeze authoring pattern left no per-edit records** (models untracked; SKILL's +30/−1 diff recorded only parenthetically at capture, `FUGUE_BASELINE.md` L32). The freeze capture is the integrity boundary; F-6's bounded UNKNOWN is a consequence. Future model amendments should be recorded per edit under mutation discipline.

---

## 8. Requested Authority Determination (single decision, confirmable)

The tech lead is asked to record ONE of:

- **D1 — Ratify.** The post-closure `execution-model.md` amendments (§10 "Capability Assessment Model"; plus the second delta once confirmed — the §3 "Regression Evidence" block is the candidate) are ratified as recorded promotions under this ruling; provenance recorded as "post-closure amendment, ratified 2026-10-12, actor unrecorded". V-2 is thereby RESOLVED as a documented amendment, and the promotion-package preconditions are satisfied.
- **D2 — Restore, then re-apply.** The unrecorded deltas are reverted to the freeze state (hash `cf1cbc23…627b` restored and verified), and the §10 content — if still wanted — is re-introduced through the promotion package as an authored, recorded promotion.

Either determination may also record, at the authority's discretion:

- the disposition of F-3 (§3 block: ratified / accepted as pre-freeze original / reverted);
- the F-6 note on `work-model.md` §5 (bounded UNKNOWN; no breach evidenced);
- whether Observation 1 (tranche-open freeze re-verification) is routed to governance maintenance.

**On either determination, the next step is the separate authority review of `PROMOTION_APPLICATION_PACKAGE.md`** (per the acceptance directive: "A separate authority review will determine whether the approved promotions are then applied"). No promotion is applied by this record.

---

## 9. Effect on the Promotion Package

- **P1 (V-2 resolved)** — satisfied only by the §8 determination; the investigation is complete and this record is the resolution input.
- **P2 (provenance verified)** — evidenced by §2–§4 of this record.
- **P3 (freeze hashes re-captured)** — §2.2 stands as the current re-capture; a fresh re-hash immediately before application is part of the package procedure.
- **P4 (package prepared)** — `PROMOTION_APPLICATION_PACKAGE.md`, same directory.

---

## 10. Authority Determination — V-2 RESOLVED (D1 — Ratify)

Recorded from the tech lead's determination (figurativelycthulhu, 2026-10-12; recorded substantially as issued):

> **Decision: D1 — Ratify**
>
> Rationale: the investigation demonstrates a provenance gap rather than an integrity failure. The content is: known; visible; reviewed; exercised during Batch O; consistent with subsequent governance evolution.
>
> The most likely origin of the amendments is the Batch O governance refinement cycle itself, including: Charter Evaluation; Capability Assessment governance; Capability Assessment Consumption; Execution Standards development; associated governance discussions. The exact amendment chain was not recorded to the standard now expected. That is a provenance deficiency. It is not sufficient grounds for restoration.
>
> Accordingly: `execution-model.md` is accepted in its current form. The Capability Assessment Model (§10) is ratified as a documented amendment. The existence of an additional non-tail delta is acknowledged and accepted as part of the same historical amendment window. No restoration is authorised. No rollback is authorised.

**Additional Context (recorded verbatim, as directed):**

> "The authority notes that the most probable origin of the post-freeze amendments is the active Batch O governance-evolution process. The content aligns with governance concepts introduced and refined during the Batch O lifecycle and associated governance discussions. The variance therefore represents incomplete amendment provenance rather than unexplained content introduction. The content is accepted; the missing record chain is retained as a historical governance observation."

**Dispositions recorded with the determination:**

| Item | Disposition |
|---|---|
| V-2 | **RESOLVED** — Classification: Documented Amendment; `execution-model.md` accepted in current form; §10 ratified as a documented amendment; the additional non-tail delta (F-2/F-3) acknowledged and accepted within the same historical amendment window; no restoration, no rollback |
| F-3 (§3 Regression Evidence candidate) | Accepted current content; no further reconstruction effort required; no restoration authorised |
| F-6 (work-model §5 bounded UNKNOWN) | Accepted; no further action required; FM-1 remains correctly SUPERSEDED |
| Process Observation 1 (tranche-open freeze re-verification) | Accepted — routed to **Governance Maintenance Candidate** (topic: Freeze Integrity Re-Verification during tranche opening); no immediate implementation authorised |
| P1 (promotion-package precondition) | **Satisfied** — proceed to the separate authority review of `PROMOTION_APPLICATION_PACKAGE.md` |

**Effect:** the contradiction record (§5) closes as surfaced-and-resolved-by-authority; the Confidence Impact (−20) is discharged by the recorded ratification. The missing amendment record chain is retained as a historical governance observation per the Additional Context note. Application of the twelve approved promotions remains governed by `PROMOTION_APPLICATION_PACKAGE.md` and its separate authority review — nothing is applied by this record.

---

## Appendix — Verification Commands and Outputs (this session, trimmed)

- `shasum -a 256` of the four files → §2.2 (verbatim).
- Byte-prefix scans (with and without chomped trailing newline), 575 lines each → no match (F-2).
- Targeted boundary variants (lines 1–525/526/527, ± trailing newline, ± `---` terminator) → no match (F-2).
- `git ls-files`; `git show -s e7ba38a1`; `git show e7ba38a1:.agents/skills/fugue-governance/SKILL.md | shasum -a 256` (= `4c6d5deb…`, ≠ frozen `b269a467…`, confirming the recorded pre-freeze diff); `git diff e7ba38a1` (+30/−1, Governance Reference Models) → §2.3.
- `tmutil listlocalsnapshots /` → none; repo-wide search for `execution-model*` → single copy; `.fugue/` listing → no model copies (§2.3).
- Greps: freeze/current hashes across `conversation_history/` and `.fugue/` (hits only where cited above); Batch-O records (no hash mentions; no execution-model citations); "Capability Assessment Model" phrase (review + file heading only); outlines and flavor scans (F-1/F-3/F-4); Batch N FM-1 premise sources (F-6).
- `stat` born/mod readings → §2.3 (filesystem clock).