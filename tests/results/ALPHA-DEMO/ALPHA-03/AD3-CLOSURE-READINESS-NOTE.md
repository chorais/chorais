# AD3 — Closure Readiness Evidence Note

**Programme:** ALPHA-DEMO
**Tranche:** ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
**Authority Act Satisfied:** Pre-Closure Determination (2026-11-23, session-log §6.22)
**Status:** COMPLETE — C-1 and C-2 evidenced; tranche returned for Closure Determination
**Date:** 2026-11-23

---

## Purpose

This note records completion evidence for the two closure conditions (C-1, C-2) attached to the **ALPHA-DEMO:3 Pre-Closure Determination**, and returns the tranche to the Authority for the **ALPHA-DEMO:3 Closure Determination under FM-M7**. No implementation, demonstration or presentation work was performed; all actions were governance, baseline-preservation and documentation acts.

---

## C-1 — ALPHA-D3 Baseline Preservation: SATISFIED

The completed ALPHA-DEMO:2/:3 implementation state and the full governance/evidence record are committed and pushed, per Directive ALPHA-D3 and the Pre-Closure Determination.

### chorais — 4 commits on `main`, pushed to origin

| Commit | Content |
|---|---|
| `415e85ce` | ALPHA-DEMO implementation delta: congregation execution surface, live operator channels, presence routes, replay/visualiser corrections (incl. the ratified import-json Truthfulness Correction), SPA rebuild, replay-golden CI matrix — 96 files |
| `46910558` | ALPHA-DEMO governance and evidence records: ALPHA-01..03 history, ALPHA-D3 directive and rename record, session-log updates, ALPHA-03 evidence suite incl. the C-2 runbook amendments — 67 files |
| `b5ac5dde` | `.gitignore`: ignore `.venv_py312/` local virtualenv — hygiene only |
| `b47c1a05` | Preserve `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` (historical analysis, 2026-10-13; pre-ALPHA-DEMO provenance, verified from content) |

- `origin/main` = `b47c1a05` (push verified; remote `github.com-fig:chorais/chorais.git`).
- Prior baseline `bb596dbe` ("Staring the ALPHA-DEMO programme") is the direct ancestor — lineage `ECOS-F closure → bb596dbe → :2/:3 delta (415e85ce..b47c1a05)` is fully traceable.

### lattice — 1 commit on `main`, pushed to origin

| Commit | Content |
|---|---|
| `f46fc39` | ALPHA-DEMO fabric delta: `internal/fabric/` package (+ tests), registergen/contract updates, lattice CLI demonstration visualisation wiring — 6 files |

- `origin/main` = `f46fc39` (push verified; remote `github.com-fig:chorais/lattice.git`).
- Prior baseline `a48b2e4` (ALPHA-D1 hygiene) is the direct ancestor.

### C-1 outcome matrix

| Requirement | Evidence |
|---|---|
| **Committed** | All ALPHA-DEMO implementation and governance paths staged and committed in both repositories; working trees contain only disclosed scratch (below) |
| **Recoverable** | Both repositories pushed to their remotes; any commit above is recoverable by hash from `origin` or local clone |
| **Referenced** | Commit messages reference "C-1 ALPHA-D3 baseline preservation"; this note is the referencing record |
| **Traceable** | Commits are single-purpose, message-attributed to the determination, and sit in an unbroken lineage from the ALPHA-D1/ECOS-F baselines |

### Observations recorded (non-blocking)

1. **GitHub large-file warning:** `fugue_docs/session_logs/tranche-X.9/2026-05-29-branch-0-x9-session-log.md` is 95.62 MB (already tracked pre-dating this delta). Push succeeded; it is under GitHub's 100 MB hard limit but above the 50 MB recommendation. Flagged for any future repository-hygiene disposition; no action taken (not within this determination's scope).
2. **`outputs/traces/` remains git-ignored by standing policy** (`.gitignore`: runtime evidence ≠ test evidence). The E2E trace artefacts (e.g. `exec-0.json`, trace hashes `c0b37adc…` / `32281b01…`) exist on disk and are referenced from the evidence records; they are intentionally not tracked.

### Deliberately untracked local scratch (disclosed, not deleted — Authority's files)

`_diag_golden.py`, `AUDIT_SUMMARY.txt`, `FINAL_VERIFICATION.txt`, `activate.sh`, `artefacts.txt`, `audit.jsonl`, `cognition-existing.txt`, `doc-files.txt`, `documentation-files.txt`, `uv.lock`, `vis.json` — one-off working/audit notes with no programme standing. `.venv_py312/` is now ignored.

---

## C-2 — Runbook Amendments: SATISFIED

Applied to `AD3-WP5-OPERATOR-RUNBOOK.md` (additive, dated 2026-11-23, documentation only; landed inside commit `46910558`):

1. **§1.4 Staging directories / §5 Stage 5 — sqlite directory note:** `mkdir -p /tmp/ad3-s4/sqlite` performed up front; the sqlite provider writes its store **into** this directory so the parent must exist. Its absence was Run 1's only staging fault; the note names it as such so it can never be narrated as a capability fault.
2. **§4 Beat 1 — verified typo-staging recipes (C-2 amendment):** both verified `sed` recipes recorded verbatim (`typo_stage.chord` — misspelled stage name, **closing brace preserved**; `typo_kw.chord` — misspelled keyword at line 28), with the verified failure mode stated: omitting the closing brace in recipe 1 changes the parse error and silently breaks the staging. `mkdir -p /tmp/ad3-verify` added since both recipes write there.

---

## C-3 — FM-M3 First-Public-Delivery Observations: RESTATED NON-BLOCKING

Per the Pre-Closure Determination, C-3 remains an observational activity only and requires no further rehearsal. No action taken under this note.

---

## Closure Readiness Posture

```text
C-1  ALPHA-D3 baseline preservation   SATISFIED (evidenced above)
C-2  Runbook amendments               SATISFIED (evidenced above)
C-3  FM-M3 first-delivery observations  NON-BLOCKING (observational only)

ALPHA-DEMO:3
Eligible For Closure Determination (FM-M7)

ALPHA-DEMO
Eligible For Programme Success Assessment
```

The tranche is returned to the Authority. Closure, programme success assessment and any demonstration declaration remain reserved Authority acts.

---

**Postscript:** this note, session-log §6.22 and the evidence-dir index row were committed after the C-1 baseline commits as the records of this determination's execution: chorais `records` commit (see `git log` for the ALPHA-DEMO:3 closure-readiness note) on `main`, pushed to origin.
