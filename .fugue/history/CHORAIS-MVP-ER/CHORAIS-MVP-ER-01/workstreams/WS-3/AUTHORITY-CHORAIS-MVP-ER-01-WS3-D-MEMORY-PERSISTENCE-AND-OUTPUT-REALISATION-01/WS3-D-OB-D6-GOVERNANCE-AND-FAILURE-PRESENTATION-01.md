# WS3-D OB-D6 — Governance and Failure Presentation Report (Addendum §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Governance presentation (OUT-BLOCK-6, OB-G4)

A governance-refused declared output:

- Is **never displayed as a value** — text mode renders
  `[not resolved] <reason> (last_error: <code>)`; structured mode carries the name in
  `outputs_failures` with the attributable code only.
- Is **never converted into a successful output** at runtime
  (`test_governance_refusal_never_becomes_output`) — refusal raises before any absence
  outcome or fallback exists (D5 §5 safety rule).
- Never reaches a consuming tool via an output declaration
  (`test_mem_06_refusal_skips_adapter` — governance precedes adapter invocation).

No output formatter can restore or reveal a prohibited value: presentation consumes only
the canonical resolved channel, into which refused values never entered.

## 2. Failure presentation (OUT-BLOCK-5, OB-G5, OUT-18)

- Missing/failed declared outputs render an **explicit failure indication**, never an
  empty successful output: `test_text_block_failure_marker_with_code_no_disclosure`,
  `test_json_failures_reported_with_code`.
- The attributable diagnostic code is derived from the accepted failure shapes
  (top-level `last_error`, `accumulated_outputs.__last_error__`, `canonical_errors` —
  `_last_error_code`); none of the internal runtime state beyond the accepted failure
  shapes is printed.
- A missing terminal output stage fails the run rather than fabricating success
  (`test_failures_when_terminal_stage_missing`).
- Existing exit behaviour preserved (OB-D2 §4); the canonical payload used for exit
  decisions is never modified.

## 3. Information-visibility boundary (addendum §6)

| Information | Visibility |
|---|---|
| Declared outputs | always (when declared) |
| Output resolution failure | always, explicit |
| Governance refusal affecting output | always, safely (code only) |
| Execution trace / debug / internal state | unchanged, controlled by existing settings — none consumed by the presentation path |
| Provenance detail | existing evidence mechanisms (D15) |

## 4. Prohibited disclosures audit

The presentation path adds no new value disclosure: `outputs` contains only resolved
declared values; `outputs_failures` contains names, reasons and `last_error` codes.
Synthesized memory-write bookkeeping keys are excluded
(`test_fallback_excludes_synthesized_memory_write_keys`); reserved runtime keys are not
presented.
