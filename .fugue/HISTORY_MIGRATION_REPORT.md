# History Root Migration Report

**Date:** 2026-10-13
**Objective:** Move the historical governance corpus from `conversation_history/` to `.fugue/history/` while preserving provenance, compatibility, and referential integrity.
**Nature:** Operational migration record. This is not a tranche, closure, ratification, or authority artefact. No governance state was created or modified by this migration.

---

## 1. Final State

| Location | Role | Contents |
|---|---|---|
| `.fugue/history/` | Canonical history root | Complete corpus (671 files / 115 dirs / 11,969,830 bytes) |
| `archive/conversation_history/` | Retired original (non-destructive) | Byte-identical corpus as it stood at retirement |
| `conversation_history/` | Retired location | `RELOCATED.md` pointer only |

Mapping: `conversation_history/<X>` ≡ `.fugue/history/<X>`.

No files were deleted. Retirement was relocation only.

---

## 2. Method

1. Created `.fugue/history/` and copied the corpus into it.
2. Verified the copy (recursive diff, file/dir/byte counts, SHA-256 on representative artefacts).
3. Retired the original: created `archive/conversation_history/` and moved each of the 28 top-level corpus items individually into it.
4. Verified retirement (retired root empty; archive counts identical; archive diffs clean against canonical).
5. Created `conversation_history/RELOCATED.md` (pointer to `.fugue/history/`, mapping, archive location, this report).
6. Re-ran the live-reference scan (excluding `archive/`, `.fugue/history/`, `conversation_history/`, `graphify-out/`, virtualenvs, build/generated dirs) and updated live references outside the corpus.
7. Re-verified; documented and justified every remaining reference.
8. Produced this report. No git commit was made (not requested).

---

## 3. Copy Verification

| Check | Result |
|---|---|
| `diff -rq conversation_history .fugue/history` | clean (exit 0) |
| Files | 671 / 671 |
| Dirs | 115 / 115 |
| Bytes | 11,969,830 / 11,969,830 |

SHA-256 (identical on both sides):

| Artefact | SHA-256 (prefix) |
|---|---|
| `INDEX.md` | `f1b2763179608c2f…` |
| `HITL/HITL-3.0-session-log.md` | `0281abd8dabd8c64…` |
| `HITL-3/Batch-P/closure-record.md` | `29e4b21aa214c5644…` |
| `RC-Journey/ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` | `93bd24d209ac98e3…` |

---

## 4. Retirement Verification

- All 28 top-level items moved individually to `archive/conversation_history/` (per-item moves to avoid nesting).
- `conversation_history/` confirmed empty before the pointer file was created.
- `archive/conversation_history`: 28 top-level items / 671 files / 115 dirs / 11,969,830 bytes.
- `diff -rq archive/conversation_history .fugue/history`: clean (exit 0).
- `.DS_Store` handling: the corpus `.DS_Store` moved with the retirement (it is included in the 671/11,969,830 figures). A regenerated Finder `.DS_Store` appeared in the emptied retired root after the move; it was relocated (not deleted) to `archive/.DS_Store` to keep the retired root clean. Zero corpus files were deleted at any point.

---

## 5. Live-Reference Updates

Provenance rule applied: no text inside the corpus copies (`.fugue/history/**`, `archive/conversation_history/**`) was rewritten. Only live files outside the corpus were updated.

Bulk replacement: `conversation_history/` → `.fugue/history/` (with a protection pass preserving former-location citations `docs/conversation_history/`), applied to `docs/**`, `scripts/**`, `chord/**`, `chorais/**`, `README.md`, `CHANGELOG.md`, `.coveragerc`, `.gitignore`, and the Batch-N handoff contract test.

### 5.1 Operational code (13 files)

| File | Change |
|---|---|
| `cognition/verification/session_log.py` | tranche-log path → `.fugue/history/.jsonl` |
| `scripts/generate_canon_status.py` | `DEFAULT_LOG_PATH` → `.fugue/history/BRANCH-0_core-runtime/…` |
| `scripts/testing/test_ciet_2_10_3_execution.py` | output dir → `.fugue/history/CIET-2.10` |
| `scripts/testing/test_ciet_2_10_4_execution.py` | output dir → `.fugue/history/CIET-2.10` |
| `scripts/testing/test_ciet_2_10_5_execution.py` | 3 report paths → `.fugue/history/CIET-2.10` |
| `scripts/testing/test_ciet_2_10_6_execution.py` | 3 report paths → `.fugue/history/CIET-2.10` |
| `scripts/testing/test_ciet_2_10_7_execution.py` | 3 report paths → `.fugue/history/CIET-2.10` |
| `chorais/runtime/output_conformance.py` | work-unit docstring pointer |
| `chorais/runtime/parsing_robustness.py` | work-unit docstring pointer |
| `chorais/runtime/structured_consumption.py` | work-unit docstring pointer |
| `chord/ir/builder.py` | contract-location docstring pointer |
| `tests/meta/test_canon_status_generation_x4113.py` | `SESSION_LOG_PATH` → `.fugue/history/BRANCH-0_core-runtime/…` |
| `tests/meta/test_session_log_is_current_x4113.py` | `SESSION_LOG_PATH` → `.fugue/history/…` (mechanical mapping) |
| `tests/test_hitl_3_batch_n_n6_handoff_contract.py` | contract docstring pointer |

### 5.2 Configuration (4 files)

- `ruff.toml` — lint exclude → `".fugue/history"`
- `.dockerignore` — exclude → `.fugue/history`
- `.coveragerc` — coverage omit → `.fugue/history/*`
- `.gitignore` — comment updated only (`# DO NOT ignore .fugue/history/ — all session logs are tracked`); no ignore rules changed

### 5.3 Root documentation (2 files)

- `README.md` — index and series links (4 references)
- `CHANGELOG.md` — session-log pointer (1 reference)

### 5.4 `docs/**` (bulk sweep + individual fixes)

Bulk sweep applied to all `docs/` files containing slash-form references (79 files matched the scan; slash-form references updated).

Individual follow-ups:

- `docs/governance/ci_regression_forward_concerns.md` — normative instruction "Record results in the active ticket log in conversation_history." → `in .fugue/history.`
- `docs/glossary.md` — CEIT attestation citation repointed to the verified current location: `.fugue/history/CIET-2.5/2026-07-13-CIET1.x-2.4-session-log.md`
- `docs/audit/CIET1.x-2.4-alignment-report.md` — 2 session-log citations repointed to `.fugue/history/CIET-2.5/2026-07-13-CIET1.x-2.4-session-log.md` (file verified present at that path)
- `docs/audit/CIET2.4.2-semantic-audit-quiz-gate.md` — 1 session-log citation repointed (same target)

### 5.5 `.fugue/` live files (6 files)

- `.fugue/FUGUE_ARCHITECTURE_V1.md` — 3 normative programme-record references → `.fugue/history/`
- `.fugue/state/prior-tranche.md` — Batch P/O/M closure-record and ruling-location pointers → `.fugue/history/`
- `.fugue/state/tranche-map.md` — batch record-location pointers → `.fugue/history/`
- `.fugue/repository-map.md` — History tier block updated (Compatibility row replaced by a `Retired` row); History Root "typical locations" updated with a dated retirement note
- `.fugue/codebase-guide.md` — 5 canonical-history references → `.fugue/history/`; historical "Consolidated history" narrative preserved verbatim; dated relocation note appended to that bullet
- `.fugue/fugue-config.yaml` — `locations.history`: compatibility-tier entry for `conversation_history/` removed (`.fugue/history/` remains `canonical`; `archive/` remains `legacy`); `protected.normally`: protection moved from `conversation_history/` to `.fugue/history/` (exception text unchanged); convention key `conversation_history_is_primary_record` → `canonical_history_is_primary_record` (no code consumers of the old key existed)

### 5.6 Skills

Chorais repository:

- `.agents/skills/fugue-governance/SKILL.md` — History Root Resolution Rule updated: retired candidate `3. conversation_history/` removed (candidates now: fugue-config path, `.fugue/history/`); dated relocation note added. `## Governance Changelog` section untouched.

Global skill copies (`~/.agents/skills/`, real files, not symlinks — these were the referencers flagged in the pre-migration scan):

- Path references swept to `.fugue/history/` in 11 files across 6 skills: `fugue-governance` (SKILL.md, work-model.md, procedures/baseline-review.md, procedures/successor-charter-formation.md, procedures/charter-evaluation.md, contracts/closure-output-contract.md), `fugue-initialise/SKILL.md`, `fugue-reconcile/SKILL.md`, `fugue-startup/SKILL.md`, `fugue-tranche-closure/SKILL.md`, `fugue-tranche-open/SKILL.md`.
- A dated relocation note appended to each of the 6 SKILL.md files (mapping, archive location, this report). Changelog sections untouched.

---

## 6. References Preserved Verbatim (justified)

The post-migration scan leaves exactly these classes of `conversation_history` mentions outside the retired locations:

1. **Corpus copies** — `.fugue/history/**` and `archive/conversation_history/**` preserve historical text verbatim (provenance rule).
2. **`conversation_history/RELOCATED.md`** — the pointer itself.
3. **Recorded test evidence** — 14 files under `tests/results/HITL-3/**` (git-ignored generated evidence; not modified).
4. **Dated analysis artefact** — `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` (root; historical analysis, left untouched).
5. **Dated tree snapshots** — `artefacts.txt`, `doc-files.txt`, `documentation-files.txt`, `docs/references/trees/chorais-current-tree.txt`, `docs/references/trees/chorais-docs-tree.txt` (point-in-time structure snapshots, already stale before this migration; left unmodified rather than partially rewritten).
6. **Dated analyses, bare-word prose and code identifiers** — `docs/design/cognition/m3-*` (8 files), `m5s4d5-validation-report.md`, `docs/implementation/cleanup-plan.md`, `docs/implementation/cleanup-plan-original.md`, `docs/audit/rc-reconciliation/{COMPARISON_MATRIX.md, HITL-TRANCHE-PLAN.md, README.md, documentation-promises.md}`. Includes Python identifiers (`test_conversation_history_accumulation`, `get_conversation_history`) that are not paths.
7. **Former-location citations preserved** — `docs/conversation_history/…` references in `state-of-the-union.md`/`.txt` (CEIT provenance row), `m3-arbitration-lineage.md`, `m3-arbitration-capability-analysis.md`, `m3-cognition-cli-alignment.md`, `cleanup-plan-original.md`: historical narrative about locations that no longer exist; rewriting them would falsify the records.
8. **Generated packaging artefact** — `chorus_runtime.egg-info/PKG-INFO` (regenerates from `README.md` on the next build; not edited).
9. **Intentional retirement notes** — `.fugue/repository-map.md`, `.fugue/codebase-guide.md`, `.agents/skills/fugue-governance/SKILL.md`, and the 6 global skill relocation notes mention `conversation_history/` as part of the dated retirement record itself.

---

## 7. Known Conditions (pre-existing, noted, not altered)

- `tests/meta/test_session_log_is_current_x4113.py` points at a session-log path at the corpus root (`.fugue/history/2026-03-31-branch-0-task-x4-runtime-integration-session-log.md`) that is not present there (the file lives under `BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/`). This condition existed before the migration; the reference was mapped mechanically.
- The CIET-2.10 execution scripts write their reports into the history corpus directory. Pre-existing design; mapped mechanically (now `.fugue/history/CIET-2.10/`).

---

## 8. Git State (informational; no commit made)

- 665 tracked deletions recorded under `conversation_history/` (the corpus as git tracked it).
- A small number of corpus files had never been git-tracked; they moved as filesystem state.
- New untracked trees: `.fugue/history/**`, `archive/conversation_history/**`, `conversation_history/RELOCATED.md`, this report.
- `.fugue/` is not git-ignored; the canonical copy will be tracked when staged.
- Working tree also carries pre-existing uncommitted Batch P work; none of it was disturbed.

---

## 9. Completion Record

| Required check | Result |
|---|---|
| Create `.fugue/history/` | Done |
| Copy history corpus | Done (flat, 28 top-level items) |
| Verify file counts | 671 / 671 |
| Verify byte counts | 11,969,830 / 11,969,830 |
| Verify directory structure | 115 / 115 dirs; `diff -rq` clean |
| Verify representative artefacts | 4 × SHA-256 identical |
| Update remaining live references | Done (code, configs, docs, `.fugue/`, skills) |
| Produce migration report | This document |
| Retire original to `archive/conversation_history` | Done (28 items moved individually) |
| Retirement verified (files moved accordingly) | Done (counts + diff clean; retired root empty) |
| `conversation_history/RELOCATED.md` created | Done |
| No files deleted | Confirmed — relocation only; both full copies exist |

**Migration completed: 2026-10-13.**