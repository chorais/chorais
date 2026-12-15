# H3-D7 — Authority Decision Briefing

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H3)
**Date:** 2026-12-15 · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01

Classification: CLI CONTRACT ASSESSMENT AND BOUNDED CONFORMANCE — NO FROZEN-CONTRACT CHANGE AUTHORISED

Seven narrow decisions are requested from the Authority (figurativelycthulhu).
Evidence base: H3-D1 (inventory), H3-D2 (divergence record), H3-D3
(recommendation, NOT RATIFIED), H3-D4/H3-D5 (parity evidence). Each item lists
options and the Executor's recommendation.

## Q1 — Ratify or amend the `--output text|json|yaml` canonical option

- **Ratify as recommended (H3-D3 Option C):** per-command `--output` on the two
  canonical composition-output surfaces only; `--output-format` preserved as
  alias; diagnostic surfaces keep their local `--format` contracts.
- **Amend:** broaden/narrow the surface set, or pick a different canonical name.
- **Reject:** document fragmentation as accepted MVP debt in the residual
  concerns register.
- **Recommendation:** Ratify Option C. It is the smallest consistent contract
  and matches `chord run`'s existing shape exactly.

## Q2 — Authorise the bounded `chorais run` per-command `--output` flag addition

- **Authorise:** narrow amendment to protected `chorais/cli/main.py` — add
  `--output text|json|yaml` (choices, no default) to the `run` subparser
  (L239–274), resolving local-over-global; the global `--output-format`
  remains the preserved alias. No other handler touched.
- **Defer** to a future tranche.
- **Recommendation:** Authorise. Without it the canonical option exists on only
  one of the two canonical run CLIs, which is worse than neither.

## Q3 — Text-mode semantics for `chorais run`

- **T1:** keep current behaviour (`text` = indented JSON envelope) and document
  it as deliberate.
- **T2:** OUTPUTS block (authored order) + envelope summary; full envelope via
  `json`/`yaml`.
- **T3:** OUTPUTS block only (exact chord mirror).
- **Recommendation:** T2 — makes `text` mean text on both canonical run CLIs
  while preserving chorais' operational envelope context (H3-D3 §4).

## Q4 — Invalid-format fail-explicit alignment

- **Adopt:** invalid/unimplemented formats must fail explicitly everywhere —
  argparse surfaces already do (exit 2, EXECUTED); programmatic formatters
  (`format_output`, `render_result`, `report_run_result`, sutarti
  `_format_output`) must raise/reject instead of silently substituting JSON;
  the PyYAML ImportError degrade-to-JSON path must become an explicit error.
- **Adopt partially** (CLI surfaces only, leave programmatic formatters
  lenient).
- **Keep** silent substitution.
- **Recommendation:** Adopt fully (CLI-15 fail-explicit). Partial adoption
  preserves exactly the ambiguity this commission was commissioned to remove.
  Note: `pyyaml>=6.0` is a declared dependency, so the ImportError path is
  effectively dead code; converting it to an explicit error is low-risk.

## Q5 — `CHORAIS_OUTPUT_FORMAT`: implement or remove

The chord epilog (L84–95, L288, L314) documents precedence that no code reads.

- **Implement** the documented precedence chain (env var read + resolution
  order), or
- **Remove** the epilog claims (H3-D6 rows 1–3), or
- **Remove the variable's documentation and any residual intent** (cleanest).
- **Recommendation:** Remove the epilog claims now (help-text correction,
  H3-D6 plan, XM8 ledger prerequisite) and decide implementation only if a
  future need for env-var-driven presentation is demonstrated. Dead documented
  behaviour is worse than absent behaviour.

## Q6 — Does `sutarti exec` join the canonical convention post-MVP?

`sutarti exec` (sutarti/cli/main.py L737–760) executes chords remotely and
exits 0 on transport success regardless of composition status; its `yaml`
presentation is hand-rolled pseudo-YAML (L391–401), not PyYAML.

- **In scope now:** force alignment this tranche (high cost: separate CLI,
  transport-mediated status semantics).
- **Deferred candidate:** record as a post-MVP alignment candidate with
  explicit preconditions (composition status must be transportable; real YAML;
  fail-explicit formats), or
- **Permanently out of scope:** classify as a deployment/transport surface.
- **Recommendation:** Deferred candidate. It is execution-adjacent, not a
  canonical composition-output surface for the MVP (H3-D1 §4); revisit when
  remote-execution status semantics are pinned.

## Q7 — Pin terminated-exit-0 semantics explicitly

Both `chord run` and `chorais run` exit 0 when the composition `status` is
`terminated` (the normal-completion literal in `RuntimeResult`,
`chorais/runtime/runtime_loop.py` L129–139) and exit 1 only on
`status == "error"`. This was EXECUTED-verified (CLI-15) in H3-D5.

- **Pin as intended:** record that exit 0 on `terminated` is the ratified
  exit-code contract for both run CLIs.
- **Pin with qualification:** pin it and simultaneously require the
  attributable failure payload (`outputs_failures`, `__last_error__`) to carry
  the full outcome detail.
- **Reconsider:** reserve a distinct exit code for terminated-with-failures
  (breaking-adjacent; affects CI integrations).
- **Recommendation:** Pin with qualification. Exit 0 on `terminated` is
  defensible (normal completion), but the contract should be recorded
  explicitly so downstream consumers and the CLI-PARITY families (H3-D4) rest
  on a pinned semantic rather than observed behaviour. The replay-path
  unconditional-0 gap (H3-D2 §10) should be resolved under the same pinning
  decision.

## Decision record placeholder

| Decision | Ruling | Reference |
|---|---|---|
| Q1 | — | — |
| Q2 | — | — |
| Q3 | — | — |
| Q4 | — | — |
| Q5 | — | — |
| Q6 | — | — |
| Q7 | — | — |
