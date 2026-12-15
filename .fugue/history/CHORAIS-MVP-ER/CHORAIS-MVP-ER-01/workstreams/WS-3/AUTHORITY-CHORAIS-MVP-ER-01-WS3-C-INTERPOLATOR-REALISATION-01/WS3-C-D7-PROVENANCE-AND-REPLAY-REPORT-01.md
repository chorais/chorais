# WS3-C D7 — Provenance and Replay Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Provenance model

Additive-only provenance, applied **only when an authored chain is present**:

- `authored_marker` — the byte-exact authored marker text
  (e.g. `${inputs.query | trim | upper}`), rendered from IR by the production renderers
  (`chorais/scena/ast.py` / `chorais/runtime/hydration.py`, byte-mirrored).
- `transformation` — ordered `filters` list (name + rendered arguments), `input_type`
  (resolved value type at chain entry), `output_type` (final type delivered to the consumer).

Chain-free markers (the entire WS3-A/B surface) emit **byte-identical** events to the accepted
baseline — asserted by `test_int_07_no_filter_events_byte_identical_shape`. No prior provenance
field is reinterpreted or repositioned.

## 2. Replay determinism

- `test_int_08_replay_identical_event_ids_with_chain`: repeated execution with a chain present
  produces identical event ids — transformation decisions are deterministic and
  replay-compatible.
- `test_int_16_repeated_execution_stable`: stable results and evidence across repeats.
- Filter application is ordered and side-effect-free (FilterRegistry pure builtins); name
  normalisation (strip+lower) is deterministic.

## 3. Renderer mirror contract (AD-2)

`chorais/scena/ast.py` (XM8 Row 14) and `chorais/runtime/hydration.py` (unpinned) were verified
for **OUTPUT equality** — both renderers produce identical authored-marker text for identical
IR; docstrings differ by design. This guarantees replay evidence rendered from either surface
is identical.

## 4. Evidence links

- Provenance assertions: INT-01 (`authored_marker`), INT-02/04/15 (`input_type`/`output_type`),
  INT-03 (ordered filters), INT-07 (block presence + byte-identity negative).
- Fixture-linked provenance: fc01/fc02/fc03/fc04/fc05 runtime tests in
  `test_ws3c_fixture_corpus_fc.py` assert `authored_marker` and `transformation` fields
  against the authored fixture text.
- SP evidence: SP-C1..C5 (D5) demonstrate the same provenance-bearing pathway end-to-end.
