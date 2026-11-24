# DEMO-AL2 E-4 Completion Record

**Work Item:** E-4 (Narrative Estate Reconciliation)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** AD-DEMO-AL2-FINAL-CYCLE-01 §5 (FM-M7 delegated completion)
**Date:** 2026-11-24

---

## 1. Purpose

Record the execution of E4-W1 through E4-W5, the E4-AC-1 through E4-AC-5
acceptance assessment, and the FM-M7 delegated completion determination for
the narrative estate reconciliation: F-1 relabelling, correction of claims
staled by the E-2 and E-3A corrections, citation-drift spot-checks,
committed-artifact verification, and runbook/playbook reconciliation.

## 2. Work Item Execution

### E4-W1 — F-1 Relabelling (relabel, disclose, preserve)

Verified before writing (DA-P1): the displayed confidence/dissent values are
pipeline defaults hardcoded at **three** sites —
`cognition/engine/orchestrator.py` `_execute_personas` (:500,
`confidence=0.5, dissent=False`), `execute_personas_via_provider` (:623,
same defaults), and `cognition/engine/runtime.py` `execute_persona_only`
(:150, `confidence=1.0, dissent=False`). The ratified ALPHA-03 finding F-1
(`tests/results/ALPHA-DEMO/ALPHA-03/README.md:55`) and disposition
"relabel, disclose, preserve" apply.

Executed in `presence/src/routes/personas/+page.svelte` — presentation only,
data and behaviour unchanged:

| Change | Before | After |
|---|---|---|
| Field label | `Persona-reported confidence` | `Confidence (pipeline default)` |
| Field label | `Recorded dissent` | `Dissent (pipeline default)` |
| Visible disclosure | (none) | New panel note, rendered whenever confidence or dissent is displayed: "Confidence and dissent shown are pipeline defaults — not live governance signals or persona self-reports." |
| Source comment | described the fields as "a persona-reported confidence and recorded dissent" | now states the F-1 provenance: pipeline defaults (all three verified sites), never persona self-reports or model-calibrated confidence |

No implication of live measurement remains on the surface. The raw-output
container, values, and all behaviour are preserved.

**Same pattern in ALPHA-03 narrative records — checked and corrected:**

- `tests/results/ALPHA-DEMO/ALPHA-03/README.md` artefact table described the
  WP5D gate as "persona-reported values" — the checklist it describes
  (`AD3-WP5-AP1-CHECKLIST.md:8`) actually reads "PIPELINE DEFAULTS, never
  self-reports". Corrected to "pipeline-default confidence/dissent values
  (F-1 — never presented as self-reports or live signals)". (Verified stale
  against the checklist text before correcting.)
- `AD3-WP1-NARRATIVE-V1.md` §4.1 already stated the defaults honestly; its
  code locator was verified incomplete (see E4-W3) and an amendment note
  recording the executed relabelling was added (see below).

### E4-W2 — Stale Documentation Claims (post-E-2 and post-E-3A)

**Search scope:** `examples/demo/` (all files), ALPHA-03 `README.md` and
`AD3-WP1-NARRATIVE-V1.md`. Every candidate claim verified against repository
state before any correction.

| Claim family (E-2 / E-3A origin) | Search result | Action |
|---|---|---|
| Registry export/merge fabricated success (now structured 501 `not_implemented`, `sutarti/web/api.py`) | No claims about registry export/merge exist anywhere in the edit scope (grep: zero hits) | Nothing to correct |
| OAuth front-end residue in `presence/src/lib/api/auth.ts` (now removed, archived) | No OAuth claims in the edit scope; all OAuth references in the narrative estate live in DEMO-ALIGNMENT records, which already describe the removal accurately | Nothing to correct |
| `chord visualise` default view (E-3A: canonical execution plan; zero-node renders impossible) | One stale descriptive comment: `examples/demo/README.md:95` `# compiler explains itself` | Corrected (see below) |

**Executed correction** — `examples/demo/README.md:95`, Beat 1 demo commands:

- Before: `.venv/bin/chord visualise examples/chord/basic.chord  # compiler explains itself`
- After: `# canonical execution plan (plan-only, not an execution record — E-3A default view)`
- Verification: the command was run live (2026-11-24, venv) — exit 0, three
  `[authored]` nodes, header `Execution Plan (canonical, via chord_to_scena
  lowering) — plan only, not an execution record`. The corrected comment
  matches the actual render.
- The Beat 1 stage direction in `AD3-WP1-NARRATIVE-V1.md` (:52) makes no
  claim about the visualise output's content and required no change; the
  presenter guide's beat-1 narration ("this graph is generated from the real
  source, not documentation") remains true under the plan view and is outside
  this work item's edit scope (verified, no correction required).

### E4-W3 — Citation-Drift Spot-Check

Sample of file/line/symbol locators in scope, each verified against the
repository (correct only what is verified stale; mark anything unverifiable):

| Locator | Verdict | Action |
|---|---|---|
| `AD3-WP1-NARRATIVE-V1.md` §4.1 — defaults "hardcoded in `cognition/engine/orchestrator.py` `execute_personas_via_provider`" | **STALE-INCOMPLETE** — the same defaults also exist at `_execute_personas` (:500) and the single-persona path default `confidence=1.0` at `cognition/engine/runtime.py` `execute_persona_only` (:150) | Corrected to cite all three verified sites, with a dated amendment note |
| `examples/demo/README.md:98` — "the CLI has no `chord validate` subcommand" | TRUE — `chord validate` absent from the CLI usage subcommand list (verified live) | None |
| `examples/demo/README.md` sed recipes — `28s/stage ReadFile/stge ReadFile/` and `stage Complete {}` → `stage Complet {}` | TRUE — line 28 of `examples/chord/basic.chord` is `stage ReadFile`; `stage Complet {}` present in `typo_stage.chord:39`; both typo files lint-fail with `"status": "fail"` (verified live) | None |
| `AD3-WP1-NARRATIVE-V1.md` §2 beat 1 — "run `chord visualise`" | TRUE (no output-content claim made) | None |
| `ALPHA-03/README.md:55` — session-log §6.13–§6.14 and scenario script §8 | TRUE — `§6.13`/`§6.14` headings exist in `.fugue/history/ALPHA-DEMO/ALPHA-03/session-log.md` (read-only check) | None |
| `ALPHA-03/README.md` artefact paths (`AD3-SCC-LIVE-REHEARSAL.py`/`.log`, `assets/alpha-congregation.json`, E2E poller assets, closure records) | TRUE — all cited paths exist (read-only checks) | None |
| `examples/demo/README.md` Beat 4 asset citations (`tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json`, `AD3-SCC-LIVE-REHEARSAL.py`) | TRUE — exist | None |

No unverifiable locator was encountered in scope; nothing was marked
"unverified". One drift recorded elsewhere (U-3, register line citations)
belongs to the register stream and was not touched.

### E4-W4 — Committed-Artifact Verification

Verified: `git show --stat 975f6c7e` — commit `975f6c7e` ("DEMO-AL:2 E2-W1:
commit narrative estate") contains **exactly 40 files**, all under
`examples/demo/`, `tests/results/ALPHA-DEMO/ALPHA-04/`, and
`tests/results/ALPHA-DEMO/ALPHA-03/README.md`, matching the demo kit's
"committed, versioned artefacts" claim (`examples/demo/README.md:5`).

**Commit-interaction note (recorded honestly):** the E-4 edits to
`examples/demo/README.md` and `tests/results/ALPHA-DEMO/ALPHA-03/README.md`
are **uncommitted working-tree changes layered on top of commit `975f6c7e`**,
made under AD-DEMO-AL2-FINAL-CYCLE-01 §5. They do not contradict the commit
of record — the committed 40-file state stands; the corrections are later
working-tree deltas awaiting their own commit under separate authority. The
F-1 relabelling edit is to `presence/src/routes/personas/+page.svelte`,
which is itself an **untracked** surface (not part of any commit); the
relabelling therefore exists only in the working tree. **No commits were made
by E-4.**

### E4-W5 — Runbook / Playbook Reconciliation

Reconciliation targets checked against the corrected narratives:

| Artefact | Instruction text affected? | Disposition |
|---|---|---|
| `examples/demo/README.md` (the demo-kit runbook) | Yes — the Beat 1 visualise comment | Reconciled (E4-W2 correction) |
| `AD3-WP5-AP1-CHECKLIST.md` | No — already binds the F-1 discipline ("PIPELINE DEFAULTS, never self-reports", sanctioned phrasings); the E-4 relabelling implements what it prescribes | No change; verified consistent |
| `AD3-WP5-PRESENTER-GUIDE.md` | No — beat-1 visualise narration remains true under the plan view; AP-1 phrasing guidance already matches F-1 | No change; verified consistent |
| `AD3-WP2-SCENARIO-A-DEVELOPER.md:144` ("Renders live Mermaid of ReadFile → ValidateAndSplit → Complete") | No — verified true against the live plan render (same three nodes) | No change; verified |
| `AD3-WP2-SCENARIO-C-ENDUSER.md` | Yes — the interim instruction "Until relabelled, the presenter must describe them as …" (§5 annotation, lines 69–70) is **superseded by the E-4 relabelling** | **Outside E-4 write scope** (ALPHA-03 edits limited to `README.md` + `AD3-WP1-NARRATIVE-V1.md`) — recorded as an open item, not edited |

## 3. Acceptance Assessment

| Criterion | Verdict | Evidence |
|---|---|---|
| E4-AC-1 — no stale claims remain (in scope) | **PASS** | Scope-wide greps for export/merge, OAuth, visualise and confidence-claim patterns; the only verified stale claim in scope (README.md:95 comment) corrected; no uncorrected stale claim found |
| E4-AC-2 — F-1 relabelling complete | **PASS** | Both field labels relabelled, visible disclosure added, source comment corrected; three hardcoded-default sites verified in code; data/behaviour preserved (presentation-only diff) |
| E4-AC-3 — citation drift reconciled | **PASS** | Seven-locator spot-check table in §2/E4-W3; one verified-stale locator corrected (§4.1), six verified true, none unverifyable |
| E4-AC-4 — documented claims match repository state | **PASS** | Every corrected claim verified against live command output or code before writing (DA-P1); commit `975f6c7e` claim re-verified (40 files) |
| E4-AC-5 — no narrative regression introduced | **PASS** | Presentation-only Svelte change; production build passes and the personas page compiles (`presence` vite build, 2026-11-24); narrative edits are additive amendments with dated provenance; no governance, tranche, register, or archive record touched |

## 4. Exception Triggers Review

| Trigger | State |
|---|---|
| New capability proposed | Not triggered — presentation/labelling only |
| New route introduced | Not triggered |
| Unresolvable truthfulness conflict | Not triggered — F-1's ratified disposition executed as written |
| Narrative claim lacks disposition | Not triggered — every changed claim carries verified grounding or a recorded open-item destination |
| Approval-gated estate touched | Not triggered — `archive/`, `docs/adr|design|architecture`, `docs/guides/web-ui.md`, register, beat inventory, session log, sutarti/chorais backend code: untouched |

**No exception-triggered authority review is required.**

## 5. FM-M7 Completion Determination (Delegated)

Under the completion delegation of AD-DEMO-AL2-FINAL-CYCLE-01 §5, all five
acceptance criteria PASS and no exception triggers fire. Therefore:

```text
E-4 = COMPLETE
```

recorded by the executor 2026-11-24.

## 6. Deliverables Index

| Artefact | Work Item |
|---|---|
| `presence/src/routes/personas/+page.svelte` — F-1 relabel + disclose (untracked surface; working tree only) | E4-W1 |
| `tests/results/ALPHA-DEMO/ALPHA-03/README.md` — WP5D checklist description corrected to pipeline-defaults wording | E4-W1 |
| `tests/results/ALPHA-DEMO/ALPHA-03/AD3-WP1-NARRATIVE-V1.md` — §4.1 locator corrected (three verified sites) + E-4 relabelling amendment | E4-W1/W3 |
| `examples/demo/README.md` — Beat 1 visualise comment corrected to E-3A truth | E4-W2 |
| `DEMO-AL2-E4-COMPLETION.md` — this record | Completion record |

## 7. Open Items and Carried Observations

| Item | State | Destination |
|---|---|---|
| `AD3-WP2-SCENARIO-C-ENDUSER.md` interim "until relabelled" presenter instruction (lines 69–70) is now superseded by the E-4 relabelling | Outside E-4 write scope; not edited | Small ALPHA-03 narrative amendment under a follow-up authority act (or next narrative-estate commit cycle) |
| `AD3-SCC-LIVE-REHEARSAL.py` output labels print "persona-reported confidence" / "recorded dissent" (:20, :187–189) — same F-1 labelling pattern in a rehearsal harness script | Outside E-4 write scope (evidence artefact with recorded run output; editing would alter the recorded-evidence script) | Authority to rule: harness-script label refresh vs. preserve-as-evidence |
| `/personas` page header tagline ("every answer carries its governance evidence and trace hash") | Not part of the ratified F-1 disposition and not staled by E-2/E-3A; left unchanged. Flagged: F-3 records that governance outcomes may be absent on some paths, so the tagline warrants authority review | Authority / future narrative-alignment cycle |
| Presence static-adapter build output (`chorais/web/static/`) was regenerated as a side effect of build validation (by-design origin serving per C9 intake R-item) | The 71 tracked-deletion working-tree entries under `chorais/web/static/` pre-date E-4 (AL:1 Phase 4 state, untouched); the regenerated output includes the relabelled personas page | None — disclosed for cross-stream awareness; any commit of that output happens under separate authority |
| Recalibration of the underlying default confidence/dissent values | Unauthorised and unimplemented (F-1 preserves data) | Authority-owned wiring-gap disposition |

## 8. Next Authority Event

Per the determination: authority review of this completion bundle alongside
the other DEMO-AL:2 stream records. Commit of the E-4 working-tree changes
(including the untracked `/personas` surface) occurs under separate authority.
