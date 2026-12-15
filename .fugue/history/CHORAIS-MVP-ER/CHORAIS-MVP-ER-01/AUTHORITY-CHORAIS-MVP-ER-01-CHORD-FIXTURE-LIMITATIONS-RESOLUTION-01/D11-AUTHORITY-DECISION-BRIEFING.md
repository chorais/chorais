# D11 — Authority Decision Briefing

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** RETURNED FOR AUTHORITY REVIEW

## Executive summary

All five limitations have received their directed dispositions: L-1, L-3 and
L-5 implemented and validated; L-2 accepted as an explicit boundary; L-4
formally deferred to **RC-FCP-1** (FCQR Stream G). Full regression is green
(10,196 passed / 12 skipped / 0 failures; sanity 95/95). **One Authority
decision is required before the package can be preservation-complete:** a
narrow two-entry XM8 re-pin (ST-09). WS-5 remains unopened.

## Decisions requested

**D-REQ-1 (blocking): Narrow two-entry XM8 re-pin.**
The two fixtures re-authored under L-3 are pinned in the lockdown manifest:
`tests/golden/errors/ir_error.chord` (`15f1e03b…` → `89c15117…`) and
`tests/golden/errors/validation_error.chord` (`ac96e0bf…` → `583ab009…`).
Lockdown is red on exactly these two of 397 entries. The manifest was not
modified. Proposed instrument: a narrow re-pin authorising exactly these two
entries (RC-WS4-6 five-surface precedent), membership unchanged at 397,
followed by lockdown verification and recording of the final manifest digest.

**D-REQ-2 (non-blocking): Stale golden `.json` outputs.**
`ir_error.json` / `validation_error.json` still match the manifest but record
XM7-era error text and have no consumer. Options: (a) retain as historical
records (no action), or (b) regenerate + re-pin in the same act as D-REQ-1.
No action taken without direction.

**D-REQ-3 (informational): Fixture re-authoring judgement.**
The key implementation judgement of this commission: rather than leaving
markers inert (which would force either a permanently red corpus or weakened
enforcement — both prohibited by §11.2), the two degraded fixtures were
re-authored to their declared intent with probe-verified layer-negative
constructs, after git archaeology established the degradation was post-hoc
(commit `187dcde0`) rather than original design. Full provenance in D4. If the
Authority prefers the fixtures untouched, the alternative is: revert the
re-authoring, keep the markers, accept a permanently red sanity on
`ir_error.chord`, and route the discrepancy as a future concern — this is
offered but not recommended.

**D-REQ-4 (informational): L-2 gaps.** Two recorded gaps (expansions-invalid
semantic owner; stale `.json` consumers) are tracked in D3/D9. They may be
absorbed into a future workstream's test authoring or dispositioned now;
neither blocks corpus validity.

## Implementation risks

- **Low.** The sanity mechanism change is additive and behaviour-verified by
  a 23-test conformance family; delegation preserves all existing semantics.
- The `chord-sanity-all` console-script registration in `.venv/bin/`
  materialises only at the next environment install (no install was run — out
  of scope). The wrapper script and import evidence establish the supported
  invocation now.

## Current preservation posture

- 8/8 protected digests unchanged; `chorais/**`, System Probe, grammar,
  parser, AST, EffectiveIR untouched.
- All changes committed locally (never pushed): tooling (`chord_sanity.py`,
  `pyproject.toml`, wrapper), fixtures (2), tests (3 files), FCQR records,
  commission history record, and this evidence package.
- Original commission's work-dir evidence untouched; no historical Authority
  record rewritten.

## Completion posture

- L-1: RESOLVED · L-2: ACCEPTED BOUNDARY · L-3: RESOLVED ·
  L-4: DEFERRED WITH OWNER (RC-FCP-1) · L-5: RESOLVED.
- Reassessment of the original commission: **ACCEPT WITH CARRIED CONCERNS**
  (D10) — carried concern #1 (the re-pin) is the only blocking item.
- RC-WS4-6 remains in its recorded state; WS-4 closed; WS-5 unopened; all
  standing pauses observed; no competing runtime, scheduler, plugin
  architecture or validation framework introduced.

**Recommended next Authority step:** issue the narrow two-entry re-pin
disposition (D-REQ-1, optionally folding in D-REQ-2), after which Zed
executes, verifies a fully green lockdown, records the final manifest digest,
and returns the closure recommendation for this commission.
