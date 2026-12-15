# H4-D7 — Exit-Code and Replay Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D7; gate H4-7; ratification Q7; CLI-A14/A15)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: exit-code conformance and disposition record; advisory

## 1. Gate H4-7 checklist

| # | Checklist item | Result | Evidence |
|---|---|---|---|
| 1 | Normal terminated status retains exit code 0 | PASS | CP-01/CP-06 (exit 0 with attributable refusal in payload); live fd01/fd03/fd04/fd05 runs |
| 2 | Runtime error status retains existing non-success exit behaviour | PASS | fd02 failure presentation: exit 1, `runtime.error` envelope; full regression's existing error-path tests green |
| 3 | Declared-output failures remain attributable | PASS | CP-06/CP-07: `outputs_failures` with `last_error_code`; text `[not resolved]` + error code |
| 4 | Governance refusals do not disclose restricted values | PASS | CP-06 (both CLIs): refusal code present, `stored_secret` and `fallback` absent from stdout |
| 5 | Missing outputs are not represented as successful values | PASS | CP-07: `[not resolved]`, never an empty successful value (OUT-BLOCK-5) |
| 6 | Replay-path exit behaviour assessed | SEE §2 | CP-12 |
| 7 | Any replay-path inconsistency corrected within authorised scope or returned for disposition | DISPOSITIONED — no change required | §2 |
| 8 | Existing automation compatibility preserved | PASS | no exit-code change on any pre-existing invocation; full regression green |

## 2. CLI-A15 — replay-path assessment and disposition

**Observed behaviour (executed, CP-12):**

- Successful pipeline replay (hydration/validation of a lineage envelope):
  exit 0; text mode renders the genuine envelope summary (`EXECUTION`,
  `mode: replay`, `validation: pass`); json returns the structured pipeline
  payload with `execution_mode == "replay"` and `validation.status == "pass"`.
- Ineligible envelope: exit 1 with an explicit error on stderr
  (`RuntimeCliError`/`ReplayEligibilityError` catch — pre-existing).
- Requested format cannot be produced (yaml ImportError / unknown format):
  exit 1 with explicit stderr error (H4 fail-explicit addition — the only
  replay-path behavioural addition, within Q4 scope).

**Disposition of the H3-D2 §10 "replay returns 0 unconditionally" observation:**
the current hydration-pipeline pathway couples exit to outcome (validation
success → 0; build/format failure → 1). The H3 observation described an
earlier codebase state; no change is required and none was made beyond the
Q4 fail-explicit format path. The replay pathway is a hydration/validation
pathway, not runtime execution: its exit 0 asserts successful validation,
not that every declared output of a composition resolved. Coupling the
replay exit code to `validation_report` content would be a semantic change
to the validation contract and is NOT authorised here — if the Authority
wants validation-failure exit coupling, that is a separate narrow amendment.

**`--envelope-out` note (evidence boundary):** the artefact saved by
`--envelope-out` is a minimal debug envelope, not a lineage envelope, and is
not replay-eligible; CP-12 builds lineage envelopes through the canonical
pipeline API (`build_runtime_cli_output(mode='new')`). Test-side evidence
only; no runtime change.

## 3. Q7 qualification (ratified, recorded)

A successful process exit (0) on `terminated` status is NOT proof that every
declared output resolved successfully. Consumers MUST inspect
`outputs_failures` (structured modes) or the `[not resolved]` entries (text
mode) for attributable output failures. This qualification is documented in
the docs designators (H4-D11) and asserted by CP-06/CP-07.
