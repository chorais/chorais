# P3 Verbose/Debug Characterisation Record — HITL-3 Batch P (2026-10-12)

Work unit: P3 — CLI Persistence, Trace Retrieval & Observability (`CHARTER_EVALUATION.md` §8 row P3).
Authority: P-R5 P3 commencement (verbatim, `session-log.md` §9.1; DECOR.md P-R5 row), bounded by the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; no authority beyond P3.
Design ruling: P-R6 **D6** (verbatim, `session-log.md` §9.2): "Attempt evidential resolution first. Only invoke the recorded A3.3 bound if evidence cannot be obtained." Preferred order: 1. Determine if verbose exists; 2. Determine if debug exists; 3. Characterise behaviour; 4. Record findings.
Anchor: DECOR-X.9.1. Closure target: §9 PC3 — "A bare published-CLI cluster run yields retrievable per-run evidence (trace content), and the Q7 verbose/debug half becomes evidential or is explicitly bounded."

---

## Step 1 — Determine if verbose exists

**Finding: NO verbose surface exists on the cognition bridge.**

Evidence (read; grep-verified; parser-introspection pinned):

- The wired cognition registration (`chorais/cli/cognition_integration.py`, `register_cognition_subcommand`) defines exactly three subcommands — `run` (grammar: `query`, `--persona`/`--cluster` mutually exclusive, `--provider`, and the P3 `--trace-out`), `inspect` (`artifact` ∈ {personas, clusters, providers}), and the P3 `trace` (`--trace-hash`, `--trace-root`). No `--verbose` option exists on any of them.
- The retained unwired alternate registration (`chorais/cli/cognition_commands.py`, `setup_cognition_commands` — R6) defines `run` (`file`, `--persona`, `--provider`). No `--verbose` option.
- Pinned empirically: `tests/test_hitl_3_batch_p_p3_cli_trace_persistence.py::TestP3VerboseDebugCharacterisation::test_no_verbose_or_debug_surface_on_the_cognition_bridge` (parser introspection over the wired registration: no option string starting `--verbose`/`--debug` on any cognition subcommand).

## Step 2 — Determine if debug exists

**Finding: NO debug surface exists on the cognition bridge.**

Evidence:

- As above: no `--debug` option on any cognition subcommand (wired or alternate registration).
- The existing `chorais debug` subcommand (`chorais/cli/main.py` `_build_parser`, debug parser block) is **Runtime Debugger v1** over Chord assemblies (`.chord`/`.json` artifacts; flags `--format`, `--cmd`, `--replay-trace`, `--trace-output`, `--hydration`, `--validation`, `--envelope`, `--replay`, `--drift`). It cannot execute a cognition cluster delegation (no `--persona`/`--cluster` grammar) and is a distinct surface. Pinned empirically: `TestP3VerboseDebugCharacterisation::test_existing_verbose_debug_surfaces_are_distinct_from_cognition`.

## Step 3 — Characterise behaviour

**Finding: the cognition run output is the REAL delegation response envelope in the requested representation; per-run evidence is now persisted and retrievable.**

- The global `--output-format` flag (`chorais/cli/main.py` L130–137; choices text/json/yaml, default json) is a **representation selector**, not a verbosity mechanism: json/yaml print the response envelope as received across the boundary; text prints minimal key=value lines including `trace_hash` (`chorais/cli/cognition_integration.py`, `emit_delegation_response`; R1 — one delegation representation, no re-wrapping, no fabricated fragments).
- Per-run evidence (P3, this work unit): every successful CLI cognition run persists the per-run trace artefact (the D3 evidence object) at the D4 default deterministic location `outputs/traces/<execution_id>.json` (or the `--trace-out` override); `chorais cognition trace --trace-hash <hash>` retrieves it, re-verifying both trace-hash ↔ trace-content chains from the stored content before emitting (Additional Constraint: retrieval is trace-hash-driven). Pinned by the P3 suite (19 tests).
- The observability tool family (`chorais trace|profile|distributed|replay|determinism|lineage`) consumes envelopes from disk (post-hoc analysis surfaces) — none is a per-run verbose/debug output of a cognition cluster run.
- The Mode A clean-room developer harness (`cognition/cli/main.py` — prints `trace_hash` among key=value lines at its `run`) is a separate surface, unchanged, outside the published `chorais` CLI grammar.
- The Batch-O assessment's §7 item-1 state is thereby superseded for the per-run-evidence half: a bare published-CLI cluster run NOW yields retrievable per-run evidence (trace content) — both chains (response-envelope and engine-trace) verify from stored content.

## Step 4 — Record findings (this record)

- Verbose/debug: **no such surface exists on the cognition bridge** (wired or alternate registration; grep-read + parser-introspection evidence above). The existing `--verbose` (on `chorais validate`) and `chorais debug` (Runtime Debugger v1) surfaces are distinct from cognition cluster execution and do not affect it.
- The Q7 verbose/debug half therefore resolves **evidentially**: there is no verbose/debug output to assess because the request mechanism does not exist on the surface; the evidence-bearing outputs that DO exist (the response envelope; the P3 per-run trace artefact and hash-driven retrieval) are characterised and chain-verified above.
- Any affirmative verbose/debug claim remains unsupported until such a surface is built under separate recorded authority — closing the Batch-O assessment §10 item-4 premature-claim concern with a precise characterisation instead of a claim.
- The DECOR routed-items row 3 disposition ("C2 accepted as SHOULD-scope open item (A3.3)") stands as recorded — this record does not silently resolve it; reconciliation dispositions the row with this record as input.

## Disposition

**EVIDENTIAL — the recorded A3.3 bound is NOT exercised.** D6's condition ("only if genuine evidence cannot be obtained") is not met: genuine evidence was obtainable and is recorded here (steps 1–4 with file+line cites and parser-introspection pins). The verbose/debug characterisation record satisfies the P3 exit evidence ("verbose/debug characterisation record or explicit bound") via its evidential branch.