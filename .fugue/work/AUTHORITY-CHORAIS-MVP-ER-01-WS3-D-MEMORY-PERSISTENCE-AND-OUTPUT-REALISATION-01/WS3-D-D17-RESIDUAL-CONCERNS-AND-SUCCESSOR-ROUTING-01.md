# WS3-D D17 — Residual Concerns and Successor Routing

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Per commission §22 (D17), this report records residual concerns and successor routing
for Authority disposition. **The Executor does not close, route or prioritise; it
records.** Existing authoritative identifiers are preserved; the MVP residual-concerns
register (`.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`) should be
updated additively once the Authority accepts these entries.

## RC-WS3C-1 — `default` / `exists` (realised by WS3-D; closure recommendation)

- **Status:** OPEN → **recommended for closure** by the Authority. Realised under this
  commission (D5): both filters execute through the canonical WS3-C chain with accepted
  absence semantics; invalid inputs fail explicitly; governance refusal remains distinct
  from absence; fixtures fd08/fd09 pass; System Probe end-to-end and provenance/replay
  evidence retained.
- **Closure evidence:** D5 + D10 (ABS-01..12), D9, D12.
- The binding-safety rule (refusal never becomes a default) is structurally enforced and
  test-verified.

## RC-WS3A-2 — binding-root permission authoring (unchanged)

- **Status:** OPEN. No authored governance syntax exists in Chord for declaring
  binding-root permissions; WS3-D governance-refusal evidence is therefore executor-level
  (prohibition configured outside Chord source). Also affects DOC-EX-049 (no dedicated
  authored refusal fixture — matrix deliberately marks the fixture reference UNRECORDED).
- **Owner/Destination:** MVP-GOV1-01 (unchanged per the acceptance disposition routing
  matrix); review dependency for any successor authoring-phase commission.

## RC-WS3C-3 — legacy non-unit test population (unchanged)

- **Status:** OPEN, separate triage. Accepted drift per the acceptance disposition;
  39 failures + 1 error outside the unit-regression scope. Triaged population and owners
  per that disposition §5. Not addressed under WS3-D.

## RC-WS3C-2 — quoted filter arguments (unchanged)

- **Status:** OPEN, deferred to Chord language evolution. No change under WS3-D.

## WS3-D-scoped residuals (new, for Authority disposition)

1. **DOC-EX-049 dedicated refusal fixture:** no authored governance syntax (RC-WS3A-2)
   means refusal-at-output evidence cannot be a Chord-authored fixture today; recorded
   UNRECORDED in the matrix, flagged for generation time.
2. **Legacy metadata-embedded memory values** (`{"session": "rw"}` → normalised slot
   shape, EBC-1A): accepted normalisation contract; consumers relying on the raw legacy
   shape should be reviewed at the next memory-surface touchpoint.
3. **AL3WP3 tolerant metadata read:** the pipeline may present scena-shaped stubs
   without `.metadata`; `chord/test_runner/cli.py` reads metadata tolerantly
   (`getattr(..., None)`). Recorded as an accepted robustness contract.
4. **Parser-pin baseline move:** fa/fb/fc ac_08 pins moved to the `dbaaa60f…` baseline
   with Section 5 attribution (ratified parser change); FD-AC-09 owns the live pin. The
   Row 4 manifest pin (`6345a102…`) remains separate and was never re-fixed.
5. **WS1 memory_scopes shape update:** the accepted normalised (scope-keyed slot) shape
   replaced the legacy shape; any downstream WS1 consumers should re-verify against the
   normalised contract.
6. **Two CLI presentation fixes** applied during D5 (both recorded in commit `12e9ceee`);
   no CLI contract change beyond the addendum's bounded presentation scope.

## Successor routing

- **WS3-D → WS-3 line closure:** with D2–D5 realised, the WS-3 data-flow line (A/B/C/D)
  has delivered its principal capabilities; the XM8 consolidated re-freeze is the
  remaining WS-3-closure obligation (deferred, per commission §19).
- **WS-5 (persona/cognition):** NOT OPENED; no dependencies created.
- **ECOS-J:** remains the future documentation owner; docs-examples skill unimplemented.
- **RC-WS3C-3 triage** and the **XM8 consolidated re-freeze** are the natural next
  maintenance commissions; neither is authorised by this workstream.
