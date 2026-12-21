# RC-WS5A Phase A Baseline Record

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-PRODUCTION-CONFORMANCE-REGRESSION-FIXTURE-AUTHORITY-01
Date: 2026-12-21
Executor: Zed (FM-M7 Fugue-Fast)
Concern: RC-WS5A-TOOL-BINDING-01

## RC-TST-AC01 — Inventory of the ten affected shipped examples

| # | Label | Path (repo-relative) |
|---|-------|----------------------|
| 1 | onboarding-1 | `ensemble/onboarding/examples/example1_basic/input.chord` |
| 2 | onboarding-2 | `ensemble/onboarding/examples/example2_provider_persona/input.chord` |
| 3 | onboarding-3 | `ensemble/onboarding/examples/example3_scena_library/input.chord` |
| 4 | gallery-basic-syntax | `ensemble/examples/language/basic_syntax/source.chord` |
| 5 | gallery-governance-transitions | `ensemble/examples/language/governance_transitions/source.chord` |
| 6 | gallery-persona-compatibility | `ensemble/examples/personas/persona_compatibility_workflow/source.chord` |
| 7 | gallery-provider-selection | `ensemble/examples/providers/provider_selection_workflow/source.chord` |
| 8 | gallery-cli-pipeline | `ensemble/examples/cli/cli_pipeline_walkthrough/source.chord` |
| 9 | gallery-lsp-editor | `ensemble/examples/lsp/lsp_editor_workflow/source.chord` |
| 10 | gallery-scena-template-two-stage | `ensemble/examples/scena_library/template_two_stage/source.chord` |

All ten author `provider_id: "provider.default"` on tool stages.

## RC-TST-AC03 — Baseline failure identities (Phase A runner evidence)

Runner: `baseline-runner.py` (originally `phase-a-baseline-runner.py`; renamed at
Phase B to avoid phase-prefix collision — it writes `phase-a-<label>` artifacts
to preserve the baseline naming contract); aggregate artifact: `phase-a-baseline-summary.json`;
per-example artifacts: `phase-a-<label>.{json,err}` + `phase-a-<label>-summary.json`.

Invocation (identical to the conformance tests): ordinary documented CLI,
`.venv/bin/python -m chorais.cli.main run <file> --output json`,
NO plugin posture (`CHORAIS_LOCAL_DEVELOPMENT_PLUGINS` absent), `PYTHONPATH` popped.

**Result: 10/10 exit 1 with exactly `runtime.binding.provider_not_found`** (exit code 1,
canonical error code `runtime.binding.provider_not_found`, `runtime_result.status = error`,
`termination_reason = unhandled_error`, origin `provider_binding_v1`, hint
`provider.default`). No distinct blocker identities were observed; all ten failures are
the single attributed provider-binding defect covered by the Option C commission.

## RC-TST-AC04 — Strict xfail design

Test file: `test_rc_ws5a_production_conformance.py`
(ten parametrised tests, one per example, class-level
`pytest.mark.xfail(strict=True, reason="RC-WS5A-TOOL-BINDING-01 ...")`).

Verification run (2026-12-21, pytest 9.2.0 / Python 3.12.13):

```
10 xfailed in 5.62s
```

Zero XPASS at baseline. `strict=True` guarantees that a post-Option C success is
reported as XPASS(strict) → suite failure → Phase B transition evidence, after
which the marker is removed and the tests must pass as ordinary positive tests
(RC-TST-AC07/AC08). Permanent xfail for a corrected example is prohibited by the
instrument (§16).

## RC-TST-AC02 — Historical originals preserved

The ten shipped examples are NOT modified by this fixture authority. Unmodified
MVP-R2 copies of the affected examples also remain under
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-R2-FIXTURES/originals/`.
No golden assertions are altered.

## RC-TST-AC05 — No unrelated failure masked

The strict markers are scoped to this file and to the single attributed
`provider_not_found` identity. Any other failure mode in any example produces a
real test failure (or, at baseline, remains a genuine xfail only for the
attributed identity — the success assertions require full success, so any
non-attributed failure cannot pass through an xfail once Option C lands; during
Phase A any example failing with a DIFFERENT identity would have surfaced in the
runner output above, and none did).

## Phase gating

- Phase A (this record): 10 strict xfail, baseline identities recorded. COMPLETE.
- Phase B: COMPLETE — post-Option C rerun of the ordinary CLI produced 10/10
  exit 0 (artifacts `phase-b-*`, incl. `phase-b-baseline-summary.json`), and the
  strict-xfail suite reported 10/10 XPASS(strict) (suite failure) — transition
  evidenced exactly as the instrument requires.
- Phase C: COMPLETE — strict marker removed; all ten tests pass as ordinary
  positive conformance tests (`10 passed`).
