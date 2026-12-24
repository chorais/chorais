# DEFAULTS SUBSYSTEM FINAL ACCEPTANCE — RECORDED

- **Instrument:** AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-FINAL-ACCEPTANCE-01
- **Programme:** CHORAIS-MVP-ER-01
- **Authority:** figurativelycthulhu
- **Executor:** Zed (FM-M7 Fugue-Fast)
- **Status:** ISSUED — recorded verbatim below
- **Disposition:** GREEN / ACCEPT DEFAULTS IMPLEMENTATION SUBJECT TO RECORD VERIFICATION / CLOSE DEFAULTS COMMISSION / PRESERVE EXISTING CONTRACTS
- **Recording baseline:** HEAD `7388265a` on `main`; tracked tree clean; 21 pre-existing untracked scratch entries preserved untouched
- **Recorded:** 2026-12-24, session-log section `:30-defaults-subsystem-accepted-closed`

---

## 1. Instrument verbatim

> **Instrument A: Defaults Subsystem Final Acceptance**
>
> **Instrument:** AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-FINAL-ACCEPTANCE-01
>
> **Programme:** CHORAIS-MVP-ER-01
> **Authority:** figurativelycthulhu
> **Executor:** Zed (FM-M7 Fugue-Fast)
> **Status:** ISSUED
> **Disposition:** GREEN / ACCEPT DEFAULTS IMPLEMENTATION SUBJECT TO RECORD VERIFICATION / CLOSE DEFAULTS COMMISSION / PRESERVE EXISTING CONTRACTS
>
> **A1. Authority determination**
>
> The Authority accepts the reported GREEN implementation of the defaults subsystem, subject to verification against the governing commission and its evidence.
>
> The accepted implementation establishes user-level configuration through:
>
> ~/.chorais/config.yaml
>
> This configuration participates in existing budget and provider resolution.
>
> The acceptance is limited to the behaviour authorised by the original defaults commission.
>
> It does not establish new configuration precedence, provider-selection policy or budget semantics.
>
> **A1.1 Governing evidence**
>
> Zed shall verify:
>
> | Record | Reference |
> |---|---|
> | Defaults commission recording | e8821d62 |
> | Implementation evidence | 3f97dc7a |
> | Implementation/verification evidence | 2605f468 |
> | Final evidence | a44be5c9 |
> | Programme return | Fugue marker :28 |
>
> These commits are evidence references, not permission to reinterpret the original commission.
>
> **A2. Acceptance scope**
>
> The Authority accepts the defaults subsystem insofar as the recorded evidence demonstrates:
>
> - Configuration is read from the authorised user-level location.
> - Existing budget resolution incorporates the accepted defaults.
> - Existing provider resolution incorporates the accepted defaults.
> - Explicitly supplied configuration retains its established precedence.
> - Missing configuration is handled through existing fallback behaviour.
> - Invalid configuration fails or falls back according to accepted contracts.
> - Existing governance and admission controls remain authoritative.
> - No protected runtime or parser surface was changed without authority.
>
> No broader configuration-management feature is accepted by implication.
>
> **A3. Mandatory acceptance reconciliation**
>
> Before closing the defaults commission, Zed shall reconcile every acceptance criterion from the issued defaults commission against the recorded implementation evidence.
>
> | Gate | Requirement |
> |---|---|
> | DEF-AC-01 | Original commission identity, scope and entry conditions verified |
> | DEF-AC-02 | Every original acceptance criterion has recorded evidence |
> | DEF-AC-03 | Configuration source and precedence match the accepted design |
> | DEF-AC-04 | Budget and provider resolution behave as authorised |
> | DEF-AC-05 | Missing, invalid and conflicting configuration cases are tested |
> | DEF-AC-06 | Governance, error and admission contracts remain unchanged |
> | DEF-AC-07 | Regression results and any qualifications are attributed |
> | DEF-AC-08 | Protected surfaces and repository integrity are preserved |
> | DEF-AC-09 | No additional implementation or policy change is introduced |
> | DEF-AC-10 | Acceptance and commission closure are recorded with Authority STOP |
>
> These gates supplement rather than replace the original commission's acceptance criteria.
>
> **Acceptance rule**
>
> If the original commission's acceptance criteria and submitted evidence reconcile without material conflict, Zed may record:
>
> DEFAULTS SUBSYSTEM: ACCEPTED GREEN / COMMISSION CLOSED.
>
> If any material criterion lacks evidence or conflicts with the implementation, Zed must STOP and return the discrepancy.
>
> The Authority does not authorise retrospective weakening of tests or acceptance requirements.
>
> **A4. Recording direction**
>
> Zed shall:
>
> - Record this instrument verbatim.
> - Verify the governing defaults commission and evidence commits.
> - Produce a concise acceptance crosswalk.
> - Record the defaults commission as closed through dated supersession.
> - Preserve all original implementation and regression evidence.
> - Preserve pre-existing scratch.
> - Use exact per-path Git staging.
> - Commit locally only.
> - Perform no remote push.
> - Return the acceptance recording evidence.
>
> No further defaults implementation is authorised.
>
> **A5. Non-effects**
>
> This acceptance does not:
>
> - Change configuration precedence.
> - Authorise additional provider integrations.
> - Introduce new budget policy.
> - Modify Chord grammar.
> - Change WS-7 replay semantics.
> - Activate ECOS, CLE or RC work.
> - Close WS-9.
> - Close the MVP programme.
>
> **Signed: figurativelycthulhu**

---

## 2. Governing-evidence verification (A1.1)

All five evidence references verified present in repository history on `main`:

| Record | Reference | Verification |
|---|---|---|
| Defaults commission recording (verbatim) | `e8821d62` | commit object present; `AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01.md` (DP-1..DP-11, DM-M1..M4, AC-D1..AC-D10) |
| Implementation evidence (DM-M1) | `3f97dc7a` | commit object present; defaults-registry `providers` block, closed-field-set validation, env-reference-only `key_env`, loud invalid-config failure |
| Implementation/verification evidence (DM-M2+M3) | `2605f468` | commit object present; `PersonaExecutor` runtime_defaults tiers (model DP-2, budget DP-4, temperature DP-7, allow-list DP-9, num_ctx DP-3); `run_chord._build_persona_executor` defaults loading at `ProviderRegistry()` construction (DP-11) |
| Final evidence (DM-M4) | `a44be5c9` | commit object present; live CLI verification all four targets GREEN + mandatory full-unit regression 21,412/59F/37S/1,659 subtests with all 59 failures verified pre-existing at entry baseline `c22e5cd6` |
| Programme return | Fugue marker `:28` | session-log section `:28-defaults-subsystem-executed-returned-green` (2026-12-22) |

Original commission acceptance criteria AC-D1..AC-D10 read directly from the verbatim commission text; no reinterpretation applied. Evidence reports at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` (`DM-M4-EVIDENCE-REPORT-01.md`, `dm-m4-full-regression-pristine.txt`, `dm-m4-full-regression-tail.txt`, `dm-m4-live-cli-ws6a-output.txt`, `dm-m4-live-wire-payload-options.txt`) all present.

## 3. DEF-AC acceptance crosswalk (A3 — mandatory reconciliation)

Every original commission acceptance criterion (AC-D1..AC-D10) reconciled against recorded implementation evidence; no material conflict found; no criterion lacks evidence. Result: **10/10 PASS — acceptance rule satisfied.**

| Gate | Original criterion basis | Recorded evidence | Verdict |
|---|---|---|---|
| DEF-AC-01 | Original commission identity, scope and entry conditions verified | Commission recorded verbatim at `e8821d62` (identity `AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01`; DP-1..DP-11; DM-M1..M4; AC-D1..AC-D10); entry baseline `c22e5cd6` recorded in the `:28` return; all five A1.1 evidence references verified (§2) | **PASS** |
| DEF-AC-02 | Every original acceptance criterion has recorded evidence | AC-D1..AC-D10 each evidenced (crosswalk rows below); implementation evidence `3f97dc7a` (19/19 unit + defaults estate 73/73), `2605f468` (tier tests 33/33 + targeted estate 78/78), `a44be5c9` (live CLI 4/4 targets + full-unit regression) | **PASS** |
| DEF-AC-03 | Configuration source and precedence match the accepted design | Source = `~/.chorais/config.yaml` (authorised user-level location, created and validated at DM-M4); precedence = DP-2 model tier order (authored > declared_provider_models > defaults.persona.metadata.model > terminal default) and DP-4 budget tier order (persona_expansion_config > persona_field > defaults_persona_metadata > defaults_llm_providers:\<provider\> > provider_context_config > authorised 1024 default); explicitly supplied configuration retains established precedence (authored and persona-field tiers above defaults); no new precedence established beyond the commission's design | **PASS** |
| DEF-AC-04 | Budget and provider resolution behave as authorised | Tier tests 33/33 (`2605f468`); live verification (`a44be5c9`): budget source recorded as `defaults_llm_providers:ollama` = 4096 (no 1024 truncation), wire dispatches `options={"temperature":0.2,"num_predict":4096,"num_ctx":8192}` on all targets; `defaults_model_applied` additive attribution (DP-8); allow-list enforcement fail-closed (DP-9) | **PASS** |
| DEF-AC-05 | Missing, invalid and conflicting configuration cases are tested | Invalid: closed-field-set validation with loud failure (DP-5/DP-9/DP-10, DM-M1 suite 19/19); missing: pristine defaults-absent posture — the mandatory full-unit regression (21,412/59F/37S/1,659 subtests, `a44be5c9`) executed with defaults absent and reconciled against the pre-defaults baseline with all 59 failures verified pre-existing at `c22e5cd6` via git-worktree reruns (existing fallback behaviour unchanged); conflicting: tier precedence tests cover defaults-beneath-authored resolution (tier tests 33/33, targeted estate 78/78) | **PASS** |
| DEF-AC-06 | Governance, error and admission contracts remain unchanged | Zero governance/admission changes: DM footprint limited to the defaults-registry, `PersonaExecutor` tier resolution and `run_chord._build_persona_executor` bootstrap loading; existing governance and admission controls remain authoritative (executions proceed through unchanged admission); WS-7 canonical errors, journal and replay untouched | **PASS** |
| DEF-AC-07 | Regression results and any qualifications are attributed | MANDATORY FULL-UNIT REGRESSION 21,412 passed / 59 failed (14 whole-test + 45 subtest) / 37 skipped / 1,659 subtests (828.88s, `--maxfail=0`, pristine defaults-absent posture); ALL 59 failures verified pre-existing at DM entry baseline `c22e5cd6` via git-worktree reruns; standing C-1/C-2/C-3 unchanged, never waived; regression of record for the programme remains 11,981/3 attributed/12/412 (distinct population, both cited correctly); XM8/XM7 lockdown digest drift DECLARED (see DEF-AC-08) | **PASS** |
| DEF-AC-08 | Protected surfaces and repository integrity are preserved | Parser pins `8602cb31`/`ab94d675`/`f1bf628f`, reserved-word pin 118, x140/x141 frozen contracts, FCQR R-31/R-32, thirteen standing pauses incl. Pause #12, WS6-C/D, WS-4 ParallelCoordinator, CLE NOT STARTED — all unchanged. **DECLARED DISCLOSURE (per explicit Authority ruling, recorded at the `:28` return): XM8/XM7 lockdown digest drift from the DM-M3 touches (`ollama_llm.py`, `persona_executor.py`, `run_chord.py`) is a known side effect — DECLARED-NOT-REPINNED, repinning reserved to the next implementation cycle in the M7/C-1/SR-3 lane, never silently.** Authoritative XM8 digest of record remains `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` (LOCKED / 405 members). Repository integrity: per-path staging, local commits only, no push, scratch preserved | **PASS WITH DECLARED DISCLOSURE** |
| DEF-AC-09 | No additional implementation or policy change is introduced | Footprint audited in the `:28` return = exactly the commissioned scope; no configuration-management feature beyond the accepted behaviour; no new provider integration, no new budget policy, no grammar change; EH-05 side effect reverted during DM-M4 | **PASS** |
| DEF-AC-10 | Acceptance and commission closure are recorded with Authority STOP | This acceptance recording (instrument verbatim §1 + crosswalk §3) with dated-supersession closure of the defaults commission; session-log `:30`, tranche-map `:01-defaults-accepted-closed`, active-tranche `:30`, INDEX MVP-ER-01 row DATED UPDATE (18) + REFRESH-LOG 460; local commits only, no push; **STOP at Authority review** | **PASS** |

## 4. Acceptance determination (acceptance rule satisfied)

**DEFAULTS SUBSYSTEM: ACCEPTED GREEN / COMMISSION CLOSED.**

The defaults commission `AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01` is recorded as closed through dated supersession. All original implementation and regression evidence preserved. The declared XM8/XM7 lockdown digest-drift disclosure travels with this acceptance unchanged (repinning reserved to the next implementation cycle; M7/C-1/SR-3 lane; never silent).

Accepted scope (A2, unchanged): user-level configuration through `~/.chorais/config.yaml` participating in existing budget and provider resolution; explicitly supplied configuration retains established precedence; missing configuration handled through existing fallback behaviour; invalid configuration fails loudly; existing governance and admission controls remain authoritative. No broader configuration-management feature is accepted by implication.

## 5. Non-effects (A5 — binding)

This acceptance does NOT change configuration precedence; does NOT authorise additional provider integrations; does NOT introduce new budget policy; does NOT modify Chord grammar; does NOT change WS-7 replay semantics; does NOT activate ECOS, CLE or RC work; does NOT close WS-9; does NOT close the MVP programme.

## 6. Recording mechanics

- Session-log section `:30-defaults-subsystem-accepted-closed` appended at file END (additive; no historical line rewritten).
- Tranche-map additive bullet `:01-defaults-accepted-closed` appended after `:01-ws9-visual-polish-cycle-signed-off`.
- Active-tranche section `:30-defaults-subsystem-accepted-closed` appended.
- INDEX MVP-ER-01 row DATED UPDATE 2026-12-24 (18) appended inline after (17); REFRESH-LOG entry 460 appended.
- Per-path Git staging (never `git add -A`); local commit only; **no remote push**; 21 pre-existing untracked scratch entries preserved untouched.
- **STOP at Authority review.** No further defaults implementation is authorised.
